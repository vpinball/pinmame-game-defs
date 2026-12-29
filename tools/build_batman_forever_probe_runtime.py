"""Recompute the Batman Forever evidence on the cannon's safety switch and the coin inputs from retained runs.

Two cannon runs show when the ROM lets the gun trigger fire the Batwing Cannon, and a third the service menu's cannon test. The
coin run of ``batmanf`` and the same run of 17 other sets show whether a coin or the start button moves the printer lines 37-44.
The runs stay external; the builder refuses changed runs and checks every step that a claim rests on.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "evidence/runtime/data-east/batman-forever-batmanf-cannon-and-coin-runs.json"
SERVICE_SEED = ROOT / "tools/seeds/sega/batman-forever-1995-runtime-readings.json"
SCENARIOS = "tools/harness-scenarios/data-east/batmanf-{}.json"
DIRECTORY = "batman-forever-1995/runs"
MANIFEST_SHA = "c7ad20354cefab6e64fbe29aa048a3e1331450e61716599c306669ab1a9c639f"
REVISION = "97aa922bf8e4b6970126192ec1ac1fb0305a4f62"
KEY = "sega.batman-forever.1995"
OTHER_SETS = ("batmanf1", "batmanf2", "batmanf3", "bmf_at", "bmf_be", "bmf_ch", "bmf_cn", "bmf_de", "bmf_fr", "bmf_it", "bmf_jp", "bmf_nl", "bmf_no", "bmf_sp", "bmf_sv", "bmf_time", "bmf_uk")
PRINTER = set(range(37, 45))
# Frames of the service menu's cannon test, read by eye: the box before the closed switch is crossed, the other two are empty.
TEST_FRAMES = {
	"loaded-closed": (44, "SWITCH #44 - CANNON LOADED", "f61099317d1c188b9ef3ac0765fc2eb9b88b41cb4d51ebd1018857415e16f77b"),
	"safety-closed": (45, "SWITCH #45 - CANNON SAFETY", "c3b649e28e161b5d734fd721686d9bfa3d90fc396e2cb8a57ad8315122e151c7"),
	"home-closed": (46, "SWITCH #46 - CANNON HOME", "63d35527e47ebb505f2f0efc93d083a3f958998635a59831cd185cb77509cdda"),
}
SAFETY, HOME, LOADED, TRIGGER, MOTOR, LAUNCH = 45, 46, 44, 49, 14, 15


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def seen(run: dict[str, Any]) -> set[int]:
	return {event["number"] for event in run["events"] if event["event"] == "solenoid"}


def step(run: dict[str, Any], label: str) -> dict[str, Any]:
	matches = [item for item in run["steps"] if item["label"] == label]
	if len(matches) != 1:
		raise ValueError(f"expected one step {label}")
	return matches[0]


def fired(run: dict[str, Any], label: str, address: int) -> bool:
	return any(item["number"] == address and 1 in item["states"] for item in step(run, label)["transitions"]["solenoids"])


def cannon(run: dict[str, Any], order: list[tuple[str, int, int]], shot: bool) -> list[dict[str, Any]]:
	"""Check one swing: the switch steps in their order, no shot with 45 closed, and ``shot`` after it has opened."""
	labels = [item["label"] for item in run["steps"]]
	if [labels.index(label) for label, _, _ in order] != sorted(labels.index(label) for label, _, _ in order):
		raise ValueError("the switch steps of the cannon run changed their order")
	for label, switch, state in order:
		item = step(run, label)
		if (item["switch"], item["state"], item["observed_state"]) != (switch, state, state):
			raise ValueError(f"{label}: switch {switch} did not reach {state}")
	if not fired(run, "motor", MOTOR) or labels.index("motor") > labels.index(order[-1][0]):
		raise ValueError("the cannon's motor did not start")
	closed, opened = (next(label for label, switch, value in order if (switch, value) == (SAFETY, state)) for state in (1, 0))
	if not labels.index(closed) < labels.index("t45on-1") < labels.index(opened) < labels.index("t45off-1") or any(step(run, label)["switch"] != TRIGGER for label in ("t45on-1", "t45off-1")):
		raise ValueError("the gun trigger is no longer pulled once with 45 closed and once after it")
	if fired(run, "t45on-1", LAUNCH) or fired(run, "t45off-1", LAUNCH) != shot or (LAUNCH in seen(run)) != shot:
		raise ValueError("the gun trigger's effect on the cannon changed")
	return [
		{
			"label": label, "input_kind": "switch", "input_address": TRIGGER, "observed_switch_addresses": [], "host_stimulus_switch_addresses": switches,
			"active_solenoid_addresses": [], "transitioned_solenoid_addresses": [LAUNCH] if fired(run, label, LAUNCH) else [], "result": result,
		}
		for label, switches, result in (("t45on-1", [LOADED, SAFETY, TRIGGER], "no_matching_transition"), ("t45off-1", [LOADED, TRIGGER], "observed" if shot else "no_matching_transition"))
	]


def service_test(run: dict[str, Any], frames: Path) -> list[dict[str, Any]]:
	"""Check the service menu's cannon test: each frame shows the one closed switch, and the trigger fires with 45 open and closed."""
	readings = []
	for label, (address, text, pixels) in TEST_FRAMES.items():
		(snap,) = [item for item in run["snapshots"] if item["label"] == label]
		(frame,) = frames.glob(f"*-{label}-display-0.pgm")
		closed = [item["number"] for item in snap["watched_switches"] if item["state"]]
		if closed != [address] or snap["displays"][0]["pixel_sha256"] != pixels or hashlib.sha256(frame.read_bytes()[-192 * 64:]).hexdigest() != pixels:
			raise ValueError(f"{label}: the frame or its switch changed")
		readings.append({"label": f"cannon-test: {label}", "display_index": 0, "pixel_sha256": pixels, "interpreted_text": f"BATWING CANNON TEST; RUN MOVES CANNON; TRIGGER FIRES CANNON; crossed box: {text}", "active_solenoid_addresses": snap["active_solenoids"]})
	if not all(fired(run, label, MOTOR) for label in ("run-1", "run-2")) or not all(fired(run, label, LAUNCH) for label in ("trigger-safety-open", "trigger-safety-closed")):
		raise ValueError("the outputs of the cannon test changed")
	return readings


def build(review_root: Path) -> dict[str, Any]:
	base, service = review_root / DIRECTORY, read_json(SERVICE_SEED)
	if check_manifest(base, "batmanf") != MANIFEST_SHA:
		raise ValueError("the manifest of the retained runs changed")
	runs = {name: read_json(base / f"{name}.json") for name in ("cannon-safety-arm", "cannon-safety-disarm", "cannon-test", "coin-inputs")}
	others = {name: read_json(base / "coins" / f"{name}.json") for name in OTHER_SETS}
	for name, run in [*runs.items(), *others.items()]:
		if run["failure"] or run["handle_mechanics"] != 0 or run["library_sha256"] != service["library_sha256"] or run["game"] != (name if name in others else "batmanf"):
			raise ValueError(f"{name}: not a successful run of the pinned library")
	for name, run in runs.items():
		if digest(ROOT / SCENARIOS.format(name)) != run["scenario"]["sha256"]:
			raise ValueError(f"{name}: the scenario changed")
	pulses = [(item["type"], item.get("switch"), item.get("hold_ms")) for item in runs["coin-inputs"]["steps"]]
	if {switch for kind, switch, _ in pulses if kind == "pulse"} != {2, 3, 4, 5, 6}:
		raise ValueError("the coin run no longer reaches the four coin inputs and the start button")
	for name, run in others.items():
		if [(item["type"], item.get("switch"), item.get("hold_ms")) for item in run["steps"]] != pulses:
			raise ValueError(f"{name}: the coin run differs from that of batmanf")
	for name, run in [*runs.items(), *others.items()]:
		if seen(run) & PRINTER:
			raise ValueError(f"{name}: a printer line moved")
	actions = {
		"cannon-safety-arm": cannon(runs["cannon-safety-arm"], [("loaded", LOADED, 1), ("both-closed", SAFETY, 1), ("home-opens", HOME, 0), ("safety-opens", SAFETY, 0)], True),
		"cannon-safety-disarm": cannon(runs["cannon-safety-disarm"], [("loaded", LOADED, 1), ("away", HOME, 0), ("safety-on", SAFETY, 1), ("safety-off", SAFETY, 0)], False),
	}
	readings = service_test(runs["cannon-test"], base / "cannon-test-dmd")
	notes = {
		"cannon-test": "The service menu's BATWING CANNON TEST. RUN pulses motor relay 14, and the gun trigger fires output 15 whether 45 is open or closed: only the game itself blocks the shot.",
		"cannon-safety-arm": "A ball loads the cannon at 44 and motor relay 14 starts. 45 is closed when home 46 opens. The gun trigger 49 does nothing while 45 is closed. After 45 has opened, the next pull fires output 15.",
		"cannon-safety-disarm": "Home 46 opens with 45 open. Then 45 closes for 3 s and opens again. The trigger fires nothing while 45 is closed and nothing after it has opened: one closing ends the shot for this swing.",
		"coin-inputs": f"One coin on each of the inputs 6, 4, 5 and 2, then the start button 3. None of 37-44 moves. The same steps were run on {', '.join(OTHER_SETS)} with the same result.",
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_batman_forever_probe_runtime.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"review-artifacts/{DIRECTORY}", "sha256": MANIFEST_SHA,
			"quality": "observed", "license": "NOASSERTION", "attribution": "Curator; user-authorized existing ROMs",
			"manifest_algorithm": "tools/build_external_evidence_manifest.py --game batmanf; case-sensitive relative POSIX sort, path/size/SHA256 per file, canonical JSON plus LF; manifest.json/manifest.sha256 excluded.",
		},
		"driver_ids": ["batmanf"], "machine_ids": [KEY], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": "batmanf", "rom_archive_sha256": service["rom_archive_sha256"],
			"emulator": {"binary": "pinmame64.dll", "sha256": service["library_sha256"], "built_from_revision": REVISION},
			"raw_runs": [
				{
					"name": name, "sha256": digest(base / f"{name}.json"), "self_test_pulses": 0, "scenario_path": SCENARIOS.format(name), "scenario_sha256": run["scenario"]["sha256"],
					"action_count": run["scenario"]["action_count"], "snapshot_count": len(run["snapshots"]), "watch_switches": run["watch_switches"], "initial_switches": run["initial_switches"],
					"nvram_initialization": "New empty run-specific state directory; no inherited NVRAM.", "boot_wait_s": 2,
				}
				for name, run in runs.items()
			],
			"command_template": "python tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game batmanf --rom-path <authorized-existing-rom-root> --work-dir <new-empty-state-directory> --scenario <raw_run.scenario_path> --dmd-dir <external-run-dmd> --output <external-run.json>. Keyboard handling off, mechanisms off, default 2 s boot wait.",
			"observations": {
				"diagnostic_snapshots": readings,
				"solenoid_addresses_seen": sorted(set().union(*map(seen, runs.values()))),
				"runs": {name: {"solenoid_addresses_seen": sorted(seen(run)), "note": notes[name], **({"named_action_observations": actions[name]} if name in actions else {})} for name, run in runs.items()},
			},
		},
	}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--review-root", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	payload = (json.dumps(build(args.review_root), indent=2, sort_keys=True) + "\n").encode()
	if args.check:
		if OUTPUT.read_bytes() != payload:
			raise ValueError("the evidence of the cannon and coin runs drifted")
	else:
		OUTPUT.write_bytes(payload)


if __name__ == "__main__":
	main()

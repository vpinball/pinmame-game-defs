"""Derive the compact NASCAR runtime evidence documents from the retained raw harness runs.

Each raw run is a ``run.json`` the pinned LibPinMAME build wrote under the external review-artifacts root
(``nascar-2005/harness/<run>/``), beside a copy of its scenario, its DMD frames, isolated state and a canonical
directory manifest. This tool produces one runtime-evidence document per booted ROM set (``nascar`` 4.50,
``nas400`` 4.00 and ``nas301`` 3.01), checks that every run executed its committed scenario on the pinned binary
with built-in mechanisms disabled and without a failure block, verifies every cited DMD frame's 128x32 pixel
SHA-256 against ``tools/seeds/stern/nascar-2005-frame-readings.json``, and writes the per-step output transitions
and diagnostic snapshots a curator cites. ``--check`` refuses drift between the raw runs and the committed documents.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.nascar.2005"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS_DIRECTORY = "nascar-2005/harness"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/nascar-2005-frame-readings.json"

# Document path -> (game, ROM archive SHA-256, {retained run directory: manifest.json SHA-256}).
DOCUMENTS: dict[str, tuple[str, str, dict[str, str]]] = {
	"evidence/runtime/whitestar/nascar-service-tests-and-gameplay.json": (
		"nascar",
		"3b54fcbeacbb01cc2ea80ed1113da709dc56b761f808c27c0214f9c84c06614f",
		{
			"nascar-stacking-opto": "cb57486c642446d37a491cd9ee8f025cd0b96db09c6668666d6ee1a273eb1b51",
			"nascar-stacking-opto-boot-active": "ae56aefc9c78eef29c96ae97296827a6d97cc0b35b86af409421cb80b75abd9f",
			"nascar-gameplay": "da216991dba06812c8a28ff577a1a86f7ac65241e2776fd716a0a071a6c7a483",
			"nascar-single-coil-test": "6573ca088710ee1984792025cd285c1a933abf4192fd43637f4b028d3b1b4f11",
		},
	),
	"evidence/runtime/whitestar/nascar-nas301-lower-magnets.json": (
		"nas301",
		"d2f6f6e37898315d97073e3a926ffb02fe656469c926b6d06921371cb5fd9e0b",
		{
			"nas301-lower-magnets-gameplay": "883e836f26998ac902cb861a08560614b809df756ecf243d88ba2c9b9ea30257",
			"nas301-lower-magnets-coil-test": "659131b6323ab9a11f129a37867bf888edcf6792b50651b41a7f4b3e1619cc55",
		},
	),
	"evidence/runtime/whitestar/nascar-nas400-lower-magnets.json": (
		"nas400",
		"f30c57b522b3a2220d41d8970750ca2fca47e9e9701a97f36f0696b48abcf171",
		{
			"nas400-lower-magnets-gameplay": "42a6b781c7e343f9f26cba05ac930f0b0d561ba975bc93f7868bdd0d581715b9",
			"nas400-lower-magnets-coil-test": "fa7a5ca73ea4f58e0e85b01cab8ae4bcc183c4d7fa93df47e7eecf1a913d82bf",
		},
	),
}
# Convenience alias for the primary nascar 4.50 run manifests.
RUNS = DOCUMENTS["evidence/runtime/whitestar/nascar-service-tests-and-gameplay.json"][2]

ATTRIBUTION = (
	"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch "
	"writes are host stimuli, never ROM observations. Each run directory's manifest (tools/build_external_evidence_manifest.py) "
	"lists the raw trace, the copied scenario, the DMD frames and the isolated mutable state, with no ROM bytes."
)


def _sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def review_artifacts_root(required: bool) -> Path | None:
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained NASCAR harness runs")
		return None
	return Path(value).expanduser().resolve()


def _load_run(root: Path, name: str, game: str, manifest_sha256: str) -> tuple[dict[str, Any], dict[str, str]]:
	directory = root / HARNESS_DIRECTORY / name
	manifest = directory / "manifest.json"
	if _sha256(manifest) != manifest_sha256:
		raise RuntimeError(f"{name}: retained manifest does not match its pinned SHA-256")
	listed = {entry["path"]: entry["sha256"] for entry in load_json(manifest)["files"]}
	for relative, digest in listed.items():
		if _sha256(directory / relative) != digest:
			raise RuntimeError(f"{name}: retained file {relative} changed")
	run = load_json(directory / "run.json")
	scenario = ROOT / SCENARIO_DIRECTORY / f"{name}.json"
	if load_json(directory / "scenario.json") != load_json(scenario):
		raise RuntimeError(f"{name}: the retained scenario differs from the committed one")
	if run.get("failure") is not None or run.get("game") != game or run.get("library_sha256") != LIBRARY_SHA256 or run.get("handle_mechanics") != 0:
		raise RuntimeError(f"{name}: not a successful pinned run of {game} with built-in mechanisms disabled")
	return run, listed


def _diagnostics(root: Path, name: str, run: dict[str, Any], listed: dict[str, str], pins: dict[str, dict[str, str]]) -> list[dict[str, Any]]:
	snapshots = []
	for snapshot in run["snapshots"]:
		pin = pins.get(snapshot["label"])
		if pin is None:
			continue
		label = snapshot["label"]
		displays = [item for item in snapshot["displays"] if item["index"] == 0]
		if len(displays) != 1:
			raise RuntimeError(f"{name}: snapshot {label!r} must carry display 0 exactly once")
		relative = "dmd/" + Path(displays[0]["artifact"].replace("\\", "/")).name
		if relative not in listed:
			raise RuntimeError(f"{name}: the frame for {label!r} is not in the run's manifest")
		data = (root / HARNESS_DIRECTORY / name / relative).read_bytes()
		pixels = data[len(data) - 128 * 32:]
		if not data.startswith(b"P5\n128 32\n") or hashlib.sha256(pixels).hexdigest() != displays[0]["pixel_sha256"]:
			raise RuntimeError(f"{name}: the retained frame for {label!r} does not carry the snapshot's pixels")
		if displays[0]["nonzero_pixels"] == 0 or not any(pixels):
			raise RuntimeError(f"{name}: a reading cannot cite a blank frame: {label!r}")
		if pin["pixel_sha256"] != displays[0]["pixel_sha256"]:
			raise RuntimeError(f"{name}: snapshot {label!r} does not carry the frame the curator read as {pin['reading']!r}")
		snapshots.append({
			"label": f"{name} snapshot: {label}",
			"display_index": 0,
			"pixel_sha256": displays[0]["pixel_sha256"],
			"nonzero_pixels": displays[0]["nonzero_pixels"],
			"interpreted_text": pin["reading"],
			"active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
		})
	if len(snapshots) != len(pins) or len({item["label"] for item in snapshots}) != len(pins):
		raise RuntimeError(f"{name}: every pinned frame must be exactly one snapshot of the run")
	return snapshots


def _actions(name: str, run: dict[str, Any]) -> list[dict[str, Any]]:
	scenario = load_json(ROOT / SCENARIO_DIRECTORY / f"{name}.json")
	if len(scenario["actions"]) != len(run["steps"]):
		raise RuntimeError(f"{name}: the run's steps do not match the scenario's actions")
	# Track the host switch states actually held at each step so no observation claims future switches.
	held: dict[int, int] = {int(item["switch"]): int(item["state"]) for item in scenario.get("initial_switches", [])}
	sole_boot_probe = len(scenario["actions"]) == 1 and scenario["actions"][0].get("type") == "wait"
	observations = []
	for action, step in zip(scenario["actions"], run["steps"]):
		action_type = action.get("type")
		if "switch" not in action:
			if not sole_boot_probe:
				# Generic passive wait steps stay in the retained raw run.json trace without fabricating a switch input.
				continue
			# Single-step boot probe (nascar-stacking-opto-boot-active) specifically observes initial switch 15 held at 1.
			active_held = sorted(sw for sw, st in held.items() if st)
			transitions = step.get("transitions", {})
			changed = sorted(item["number"] for item in transitions.get("solenoids", []))
			active = sorted(item["number"] for item in transitions.get("solenoids", []) if any(item["states"]))
			label = f"{name} step {step['step']}: {step['label']}"
			gi = [item for item in transitions.get("gis", []) if item["number"] == 0]
			if gi:
				label += f"; GI 0 states during the step: {', '.join(str(state) for state in gi[0]['states'])}"
			observations.append({
				"label": label,
				"input_kind": "switch",
				"input_address": 15,
				"observed_switch_addresses": [],
				"host_stimulus_switch_addresses": active_held,
				"active_solenoid_addresses": active,
				"transitioned_solenoid_addresses": changed,
				"result": "observed" if changed else "no_matching_transition",
			})
			continue
		sw = int(action["switch"])
		if action_type == "set_switch":
			held[sw] = int(action["state"])
		step_stimuli = sorted({s for s, st in held.items() if st} | {sw})
		transitions = step.get("transitions", {})
		changed = sorted(item["number"] for item in transitions.get("solenoids", []))
		active = sorted(item["number"] for item in transitions.get("solenoids", []) if any(item["states"]))
		label = f"{name} step {step['step']}: {step['label']}"
		gi = [item for item in transitions.get("gis", []) if item["number"] == 0]
		if gi:
			label += f"; GI 0 states during the step: {', '.join(str(state) for state in gi[0]['states'])}"
		observations.append({
			"label": label,
			"input_kind": "switch",
			"input_address": sw,
			"observed_switch_addresses": [],
			"host_stimulus_switch_addresses": step_stimuli,
			"active_solenoid_addresses": active,
			"transitioned_solenoid_addresses": changed,
			"result": "observed" if changed else "no_matching_transition",
		})
	return observations


def _addresses(run: dict[str, Any], kind: str) -> list[int]:
	return sorted({event["number"] for event in run["events"] if event["event"] == kind})


def build_document(root: Path, game: str, rom_archive_sha256: str, runs: dict[str, str]) -> dict[str, Any]:
	frame_readings = load_json(FRAME_READINGS_PATH)["runs"]
	raw_runs = []
	observations: list[dict[str, Any]] = []
	diagnostic_snapshots: list[dict[str, Any]] = []
	lamps: set[int] = set()
	solenoids: set[int] = set()
	gis: set[int] = set()
	displays: set[int] = set()
	for name, manifest_sha256 in runs.items():
		run, listed = _load_run(root, name, game, manifest_sha256)
		run_sha256 = listed["run.json"]
		scenario_path = f"{SCENARIO_DIRECTORY}/{name}.json"
		raw_runs.append({
			"name": name,
			"retained_from": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{name}/run.json",
			"sha256": run_sha256,
			"scenario_path": scenario_path,
			"scenario_sha256": _sha256(ROOT / scenario_path),
			"initial_switches": run["initial_switches"],
			"nvram_initialization": "empty; each run created its own isolated PinMAME state directory",
			"action_count": len(run["steps"]),
			"self_test_pulses": 0,
		})
		observations.extend(_actions(name, run))
		if name in frame_readings:
			diagnostic_snapshots.extend(_diagnostics(root, name, run, listed, frame_readings[name]))
		lamps.update(_addresses(run, "lamp"))
		solenoids.update(_addresses(run, "solenoid"))
		gis.update(_addresses(run, "gi"))
		displays.update(event["index"] for event in run["events"] if event["event"] == "display_available")
	primary_run = f"{game}-gameplay" if f"{game}-gameplay" in runs else next(iter(runs))
	primary_manifest = runs[primary_run]
	return {
		"format": "pinmame-machine-evidence",
		"version": 1,
		"machine_ids": [MACHINE_ID],
		"driver_ids": [game],
		"extractor": {"id": "tools/nascar_runtime_evidence.py", "version": 1},
		"switches": [],
		"outputs": [],
		"mechanisms": [],
		"states": [],
		"recreation_notes": [],
		"runtime": {
			"game": game,
			"command_template": (
				f"python tools/run_pinmame_harness.py --library <libpinmame> --game {game} --rom-path <vpinmame-roms> --work-dir "
				"<new-isolated-state> --ready-timeout 30 --scenario tools/harness-scenarios/whitestar/<run>.json --dmd-dir "
				"<external-dmd-dir> --output <external-run.json>; built-in mechanisms stay disabled (--handle-mechanics 0) and "
				"keyboard handling stays off"
			),
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"rom_archive_sha256": rom_archive_sha256,
			"raw_runs": raw_runs,
			"observations": {
				"display_indices_seen": sorted(displays),
				"lamp_addresses_seen": sorted(lamps),
				"solenoid_addresses_seen": sorted(solenoids),
				"gi_addresses_seen": sorted(gis),
				"diagnostic_snapshots": diagnostic_snapshots,
				"named_action_observations": observations,
			},
		},
		"source": {
			"kind": "runtime_scenario",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": REVISION,
			"path": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{primary_run}/manifest.json",
			"sha256": primary_manifest,
			"license": "NOASSERTION",
			"quality": "validated",
			"attribution": ATTRIBUTION,
		},
	}


def build_all(root: Path) -> dict[str, dict[str, Any]]:
	all_runs = {name for _, _, runs in DOCUMENTS.values() for name in runs}
	frame_runs = set(load_json(FRAME_READINGS_PATH)["runs"])
	if not frame_runs <= all_runs:
		raise RuntimeError(f"NASCAR frame readings name unknown runs: {sorted(frame_runs - all_runs)}")
	return {relative: build_document(root, game, rom_sha, runs) for relative, (game, rom_sha, runs) in DOCUMENTS.items()}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="Refuse drift between the raw runs and the committed evidence")
	args = parser.parse_args()
	root = review_artifacts_root(required=True)
	assert root is not None
	built = build_all(root)
	if args.check:
		for relative, document in built.items():
			path = ROOT / relative
			if not path.is_file() or path.read_bytes() != canonical_bytes(document):
				raise SystemExit(f"NASCAR runtime evidence drift: {path}")
		print("NASCAR runtime evidence documents match the retained raw runs.")
		return
	for relative, document in built.items():
		path = ROOT / relative
		write_json(path, document)
		print(f"Wrote {path}")


if __name__ == "__main__":
	main()

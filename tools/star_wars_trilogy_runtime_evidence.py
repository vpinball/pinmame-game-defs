"""Derive the compact Star Wars Trilogy runtime evidence documents from the retained raw harness runs.

Each raw run is a ``run.json`` the pinned LibPinMAME build wrote under the external review-artifacts root
(``star-wars-trilogy-1997/harness/<run>/``), beside a copy of its scenario, its DMD frames, isolated state and a
canonical directory manifest. This tool writes one runtime-evidence document per booted ROM set (``swtril43`` 4.03
and ``swtril41`` 4.01). It checks that every run executed its committed scenario on the pinned binary with built-in
mechanisms disabled and without a failure block, and that every cited DMD frame carries the 128x32 pixels pinned with
its reading in ``tools/seeds/sega/star-wars-trilogy-1997-frame-readings.json``. ``--check`` refuses drift between the
raw runs and the committed documents.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "sega.star-wars-trilogy.1997"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS_DIRECTORY = "star-wars-trilogy-1997/harness"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"
FRAME_READINGS_PATH = ROOT / "tools/seeds/sega/star-wars-trilogy-1997-frame-readings.json"

# Document path -> (game, ROM archive SHA-256, {retained run directory: manifest.json SHA-256}).
DOCUMENTS: dict[str, tuple[str, str, dict[str, str]]] = {
	"evidence/runtime/whitestar/star-wars-trilogy-swtril43-service-tests-and-gameplay.json": (
		"swtril43",
		"f91ed40c66016aeabced38aa9b437b720b6b3e9090146790317775098ac77dcb",
		{
			"swtril43-gameplay": "1633819d832d194db6edd7ef681e00ce82dde4319761de3c13ffe1acb89393dd",
			"swtril43-single-coil-test": "a5a4e4d02d289152ef2f71f5c4686bf7667b581c52db75e2a18853640d116f5b",
			"swtril43-single-lamp-test": "cc581084ea4d91cdfc88a83bd58862aaf004a032e2ef4f68898a6365240d523a",
			"swtril43-switch-test": "ddd9c25ab35f97881b51d3e80d2c7d4414bf5f30be5de1e97768743339d8eada",
			"swtril43-dedicated-switch-test": "ea53c185aadafe6c0c58cb0e4b0224c40d9ed0773c2bd99b078d6a215aa3ed28",
			"swtril43-cannon-diverter-test": "4609f70d32296b027031b60bb19dcd6cfd5b5f7358897f7f7361c28fed0261b6",
		},
	),
	"evidence/runtime/whitestar/star-wars-trilogy-swtril41-gameplay.json": (
		"swtril41",
		"ae6113097c3978757b45808d3602c63cefd5eebfe1bad6eace5a80b69c7bd91f",
		{"swtril41-gameplay": "660310474916a69bc55adcfb3e592df6d7b336e57f26b7f316b176c483bd54fe"},
	),
}
LAMP_TEST_RUN = "swtril43-single-lamp-test"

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
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained Star Wars Trilogy harness runs")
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


def _test_lamps(step: dict[str, Any]) -> list[int]:
	"""The lamps a Single Lamp Test step switched on, required to include the step's own number."""
	if not step["label"].endswith(" lit"):
		return []
	lit = sorted(item["number"] for item in step.get("transitions", {}).get("lamps", []) if any(item["states"]))
	number = int(step["label"].split()[-2])
	if number not in lit:
		raise RuntimeError(f"{LAMP_TEST_RUN}: step {step['label']!r} did not light public lamp {number}")
	return lit


def _actions(name: str, run: dict[str, Any]) -> list[dict[str, Any]]:
	scenario = load_json(ROOT / SCENARIO_DIRECTORY / f"{name}.json")
	if len(scenario["actions"]) != len(run["steps"]):
		raise RuntimeError(f"{name}: the run's steps do not match the scenario's actions")
	# Track the host switch states actually held at each step so no observation claims future switches.
	held: dict[int, int] = {int(item["switch"]): int(item["state"]) for item in scenario.get("initial_switches", [])}
	observations = []
	sw: int | None = None  # a wait observes the last switch written before it
	for action, step in zip(scenario["actions"], run["steps"]):
		if "switch" in action:
			sw = int(action["switch"])
		elif sw is None:
			# The boot wait follows no input; it stays in the retained raw trace.
			continue
		if action["type"] == "set_switch":
			held[sw] = int(action["state"])
		step_stimuli = sorted({s for s, st in held.items() if st} | {sw})
		transitions = step.get("transitions", {})
		changed = sorted(item["number"] for item in transitions.get("solenoids", []))
		active = sorted(item["number"] for item in transitions.get("solenoids", []) if any(item["states"]))
		label = f"{name} step {step['step']}: {step['label']}" + ("" if "switch" in action else " (no new input)")
		gi = [item for item in transitions.get("gis", []) if item["number"] == 0]
		if gi:
			label += f"; GI 0 states during the step: {', '.join(str(state) for state in gi[0]['states'])}"
		if name == LAMP_TEST_RUN:
			lit = _test_lamps(step)
			if lit:
				label += f"; lamps switched on during the step: {', '.join(map(str, lit))}"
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
		"extractor": {"id": "tools/star_wars_trilogy_runtime_evidence.py", "version": 1},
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
		raise RuntimeError(f"Star Wars Trilogy frame readings name unknown runs: {sorted(frame_runs - all_runs)}")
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
				raise SystemExit(f"Star Wars Trilogy runtime evidence drift: {path}")
		print("Star Wars Trilogy runtime evidence documents match the retained raw runs.")
		return
	for relative, document in built.items():
		path = ROOT / relative
		write_json(path, document)
		print(f"Wrote {path}")


if __name__ == "__main__":
	main()

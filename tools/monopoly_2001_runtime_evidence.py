"""Derive the compact Monopoly runtime evidence documents from the retained raw harness runs.

Each raw run is a ``run.json`` the pinned LibPinMAME build wrote under the external review-artifacts root
(``monopoly-2001/harness/<run>/``), beside a copy of its scenario, its DMD frames, isolated state and a canonical
directory manifest. This tool produces one runtime-evidence document per booted ROM set (``monopoly`` 3.20 and
``monop233`` 2.33), checks that every run executed its committed scenario on the pinned binary
with built-in mechanisms disabled and without a failure block, verifies every cited DMD frame's 128x32 pixel
SHA-256 against ``tools/seeds/stern/monopoly-2001-frame-readings.json``, and writes the per-step output transitions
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
MACHINE_ID = "stern.monopoly.2001"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS_DIRECTORY = "monopoly-2001/harness"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"
# The Water Works Test snapshots record the home contact the library's own simulation writes.
HOME_SWITCH = 30
HOME_SWITCH_RUNS = ("monopoly-water-works-test", "monopoly-switch-test")
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/monopoly-2001-frame-readings.json"

# Document path -> (game, ROM archive SHA-256, {retained run directory: manifest.json SHA-256}).
DOCUMENTS: dict[str, tuple[str, str, dict[str, str]]] = {
	"evidence/runtime/whitestar/monopoly-2001-service-tests-and-gameplay.json": (
		"monopoly",
		"f94360f576c9e6653b743c28a746b584699204375c908e9a96672929da20cf20",
		{
			"monopoly-single-coil-test": "9c460d67138e0d3c598719b4422f553fc947f65fcdf3d2a9f276cd78a1985087",
			"monopoly-single-lamp-test": "002f46ab1e9f424990b7aa252bfb231392e406860350df698202ea3bd1a16951",
			"monopoly-switch-test": "0b052b040071bf0dd60828916158cbf7c282e404d1410e23c52b6c270de80e34",
			"monopoly-dedicated-switch-test": "f65b599d13479432a9aaad84390e2bddde718216b1e0a5ed1dd77496b7455dc8",
			"monopoly-water-works-test": "78c65f99b523d6bbbb1f22e0f3b74f9c42935f59b13f9253ee87945be5bce838",
			"monopoly-bank-door-test": "d565f496345336ab912d4e4ce567812dccd7becfe6744387e555dd991e8f4274",
			"monopoly-electric-company-test": "86e3d19d15cbe6398a7f11d43a9d90bfb905fd04f382d411d87d56cd1fc81698",
			"monopoly-stacking-opto": "0bdf25a174ff14c43f0a13e2d3ad840668c260d0c20a723708f0c921ded0db81",
			"monopoly-lock-kicker": "898d46bd8ede3fccef2d77ce476249716cf1e8c9a1724ad775b1d4d222f8ebde",
			"monopoly-shots-gameplay": "91bd7461809f9d4a2753d54b41a6821080d5d0b2d9ddf0ebf2f03c5a276e5629",
			"monopoly-ramps-and-orbits": "c2ecf89ab5a4416d708ffecaa181e20b1e519a3bd5aa2f34dcf23fedfe39c422",
			"monopoly-bank-door-gameplay": "67a440654edd0f11f2e913e16c75f4c41b1a5427d53f9b42dd5343d7c5a40844",
			"monopoly-locks-and-multiball": "12161fc4de62b8d85e61520524a42ba7c363943caee9f63a2854de1d36388a7b",
			"monopoly-flippers-and-tilt": "bd284bc368381825ad4c5fba6e0fbdf9730e166b9fc0ce7e402c9ac13d86923c",
		},
	),
	"evidence/runtime/whitestar/monopoly-2001-monop233-flippers.json": (
		"monop233",
		"07cc202fabde68c4c7771a078dda397ee7abd81e1fe3c6796bd761177bf60bf0",
		{
			"monop233-flippers-and-tilt": "cd8cac233dbb46a8ae4b8c54490355358386de3c8842168c0336ad51945ae9ca",
		},
	),
}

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
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained Monopoly harness runs")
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
	if not _sha256(directory / "scenario.json") == _sha256(scenario) == run["scenario"]["sha256"]:
		raise RuntimeError(f"{name}: run.json does not record the digest of the retained and committed scenario")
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
		home = "".join(
			f"; public 30 reads {item['state']}" for item in snapshot["watched_switches"] if item["number"] == HOME_SWITCH and name in HOME_SWITCH_RUNS
		)
		snapshots.append({
			"label": f"{name} snapshot: {label}{home}",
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
	observations = []
	for action, step in zip(scenario["actions"], run["steps"]):
		action_type = action.get("type")
		if "switch" not in action:
			# Passive waits stay in the retained raw run.json without fabricating a switch input.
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
	primary_run = next(iter(runs))
	primary_manifest = runs[primary_run]
	return {
		"format": "pinmame-machine-evidence",
		"version": 1,
		"machine_ids": [MACHINE_ID],
		"driver_ids": [game],
		"extractor": {"id": "tools/monopoly_2001_runtime_evidence.py", "version": 1},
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
		raise RuntimeError(f"Monopoly frame readings name unknown runs: {sorted(frame_runs - all_runs)}")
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
				raise SystemExit(f"Monopoly runtime evidence drift: {path}")
		print("Monopoly runtime evidence documents match the retained raw runs.")
		return
	for relative, document in built.items():
		path = ROOT / relative
		write_json(path, document)
		print(f"Wrote {path}")


if __name__ == "__main__":
	main()

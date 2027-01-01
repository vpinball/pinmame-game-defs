"""Derive the compact RollerCoaster Tycoon runtime evidence documents from the retained raw harness runs.

Each raw run is a ``run.json`` the pinned LibPinMAME build wrote under the external review-artifacts root
(``rollercoaster-tycoon-2002/harness/<run>/``), beside a copy of its scenario, its DMD frames, isolated state and a
canonical directory manifest. This tool checks that every run executed its committed scenario on the pinned binary
with built-in mechanisms disabled and without a failure block, verifies every cited DMD frame's 128x32 pixel
SHA-256 against ``tools/seeds/stern/rollercoaster-tycoon-2002-frame-readings.json``, and writes one document per
booted ROM set (``rctycn`` 7.02 and ``rct400`` 4.00) with the per-step output transitions and diagnostic snapshots a
curator cites. ``--rom-names`` compares the device names in the display ROMs of the four program versions. ``--check``
refuses drift between the raw runs and the committed documents.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import zipfile
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.rollercoaster-tycoon.2002"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS_DIRECTORY = "rollercoaster-tycoon-2002/harness"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/rollercoaster-tycoon-2002-frame-readings.json"

# Document path -> (game, ROM archive SHA-256, {retained run directory: manifest.json SHA-256}).
DOCUMENTS: dict[str, tuple[str, str, dict[str, str]]] = {
	"evidence/runtime/whitestar/rollercoaster-tycoon-2002-service-tests-and-gameplay.json": (
		"rctycn",
		"104575309da3646f44f2c4f2cd4144de3158ccaa5c1d52dcf82c82e36b9d5440",
		{
			"rctycn-single-coil-test": "acc832b0acc22fcfa23c20f2a26999cb9c06639f539f50976d0ccbbf90bbe3a2",
			"rctycn-single-lamp-test": "06e965853e97cad4b5f4a7e8d7f30fe46b8db674c3a00ef2fd667233180e4d6a",
			"rctycn-switch-test": "32e276116522fc6e08fe3b43f3bbe2436455594b3cd72e5936cded540a20e1b0",
			"rctycn-dedicated-switch-test": "c41de718fd63d4ce5b2a5fb4529a73243ba366cfde3ae53319f0a70ff39a747f",
			"rctycn-stacking-opto": "96461dc8a5a43c4efa597d8e887244c95f646adb02b7327d87c389923ac9998a",
			"rctycn-sweeper-opto": "bbe507c276830e6d45d1bbb97a355480536ba3c1e4bcc4e3680dad0e20c411d7",
			"rctycn-shots-gameplay": "3cbe8d499c8388b95b51c1705defcf9b2a6dfef5c09f8bb31c12d4d750175c35",
			"rctycn-ghost-and-ramps": "cb63371e60c0dfb9690a7f62f3c20588079e100cd8ef3749c494efa174cda394",
			"rctycn-lockup-and-multiball": "d174e0d01a8c9d57c4457559d75238c71eb6933a181cab385425324a0a2eac2c",
			"rctycn-ramp-multiball": "be659d0da81a2309722ebf8c1ecce232420f5f1b22b3bbc7caca8c5e4cec8dae",
			"rctycn-flippers-and-tilt": "78f18d08d92020ffee055b09bd2ca2a1377f9680d6de6f992669bfa2e82a6ffa",
		},
	),
	"evidence/runtime/whitestar/rollercoaster-tycoon-2002-rct400-flippers.json": (
		"rct400",
		"0dd23dfcc252ea5d9ad8d41c81ecd529805fd9d03cc3ce63bf5dfc70616b8767",
		{
			"rct400-flippers-and-tilt": "efbcb69878e2d9613f57fd170fb949f4b2f6727d554fcdd0b156361599c04793",
		},
	),
}

# The English display ROM of each program version, and the first name and the length of its three name lists.
NAME_ARCHIVES = ("rctycn.zip", "rct701.zip", "rct600.zip", "rct400.zip")
NAME_LISTS = {"switch": (b"LT BUTTON (UK ONLY)", 64), "lamp": (b"2X BONUS\x003X BONUS", 80), "coil": (b"TROUGH UP-KICKER", 35)}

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
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained RollerCoaster Tycoon harness runs")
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
		"extractor": {"id": "tools/rollercoaster_tycoon_runtime_evidence.py", "version": 1},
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
		raise RuntimeError(f"RollerCoaster Tycoon frame readings name unknown runs: {sorted(frame_runs - all_runs)}")
	return {relative: build_document(root, game, rom_sha, runs) for relative, (game, rom_sha, runs) in DOCUMENTS.items()}


def rom_names(archive: Path) -> dict[str, list[str]]:
	"""The 64 switch, 80 lamp and 35 coil names that the service tests print, in the order of the archive's display ROM."""
	with zipfile.ZipFile(archive) as content:
		(name,) = [name for name in content.namelist() if name.startswith("rctdisp")]
		data = content.read(name)
	lists = {}
	for kind, (first, count) in NAME_LISTS.items():
		start = data.index(first)
		lists[kind] = [item.decode("latin-1") for item in data[start:].split(b"\0", count)[:count]]
	return lists


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="Refuse drift between the raw runs and the committed evidence")
	parser.add_argument("--rom-names", type=Path, metavar="ROM_FOLDER", help="Compare the service-test names of versions 7.02, 7.01, 6.00 and 4.00 in a folder of ROM archives")
	args = parser.parse_args()
	if args.rom_names:
		lists = {archive: rom_names(args.rom_names / archive) for archive in NAME_ARCHIVES}
		if any(item != lists[NAME_ARCHIVES[0]] for item in lists.values()):
			raise SystemExit("The display ROMs do not hold the same device names")
		print(f"{len(lists)} display ROMs hold the same names: " + ", ".join(f"{len(names)} {kind}" for kind, names in lists[NAME_ARCHIVES[0]].items()))
		return
	root = review_artifacts_root(required=True)
	assert root is not None
	built = build_all(root)
	if args.check:
		for relative, document in built.items():
			path = ROOT / relative
			if not path.is_file() or path.read_bytes() != canonical_bytes(document):
				raise SystemExit(f"RollerCoaster Tycoon runtime evidence drift: {path}")
		print("RollerCoaster Tycoon runtime evidence documents match the retained raw runs.")
		return
	for relative, document in built.items():
		path = ROOT / relative
		write_json(path, document)
		print(f"Wrote {path}")


if __name__ == "__main__":
	main()

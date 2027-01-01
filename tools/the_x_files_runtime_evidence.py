"""Derive the compact The X Files runtime evidence documents from the retained raw harness runs.

Each raw run is a ``run.json`` the pinned LibPinMAME build wrote under the external review-artifacts root
(``the-x-files-1997/harness/<run>/``), beside a copy of its scenario, its DMD frames, isolated state and a
canonical directory manifest. This tool checks that every run executed its committed scenario on the pinned binary
with built-in mechanisms disabled and without a failure block, verifies every cited DMD frame's 128x32 pixel
SHA-256 against ``tools/seeds/sega/the-x-files-1997-frame-readings.json``, and writes one document per
booted ROM set (``xfiles`` 3.03, ``xfiles2`` 2.04 and ``xfiles20`` 2.00) with the per-step output transitions and diagnostic snapshots a
curator cites. ``--rom-names`` compares the device names in the display ROMs of the three program versions. ``--check``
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
MACHINE_ID = "sega.the-x-files.1997"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS_DIRECTORY = "the-x-files-1997/harness"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"
FRAME_READINGS_PATH = ROOT / "tools/seeds/sega/the-x-files-1997-frame-readings.json"

# Document path -> (game, ROM archive SHA-256, {retained run directory: manifest.json SHA-256}).
DOCUMENTS: dict[str, tuple[str, str, dict[str, str]]] = {
	"evidence/runtime/whitestar/the-x-files-1997-service-tests-and-gameplay.json": (
		"xfiles",
		"0d34f4e9eb0f1f3fa97032aac0608c46c0a911d8234edd3ad94b85d0fcbcde18",
		{
			"xfiles-single-coil-test": "d122421398a04ecfebc44e04b0b7d3a54ece7b3c391198130a37249349b41a1f",
			"xfiles-single-lamp-test": "43660c642d815796f58c77c540784dbeaa1ac90d3f157a6285ff57921df5ef7d",
			"xfiles-switch-test": "f356cc0e227ed95521fcb570a3a9d34e70f2d817bc97295383a00376ab34eb3d",
			"xfiles-dedicated-switch-test": "29181d3c14629814fbe171f7d66a3151e40092fb4875e76b92ccfd44a3212f4e",
			"xfiles-stacking-opto": "5b20260cf5983d8ca225cdbd5f83fe361f2accbed09f8701b5aaff50604bb231",
			"xfiles-shots-gameplay": "ec064c44ccbc456f8c942e12458f01ad685dd6c59fc8accac927c777584494ea",
			"xfiles-cabinet-multiball": "30f95a4aed350a82809a5a99a5fe5eeb4f740b5e74c3ae6b7a8187e682aef992",
			"xfiles-cabinet-home": "00ffac3da3af7680bc01a8bb99ed594ef31c91efc85135494146783108d0c316",
			"xfiles-flippers-and-tilt": "2ca2f3d2d1f0239103b1ac4779a3932ce7cc35fdf6ab689136dff596b96cef9f",
		},
	),
	"evidence/runtime/whitestar/the-x-files-1997-2-04-flippers.json": (
		"xfiles2",
		"8e59bc6cb780696e6e2c2f966147f2a9f52839a8bfa7cfccc4a2749d970a94e9",
		{
			"xfiles2-flippers-and-tilt": "ca83fc35ac700c525e028a1b401ecaf0f4a206b882a6147b6930a7213ae221cc",
		},
	),
	"evidence/runtime/whitestar/the-x-files-1997-2-00-flippers.json": (
		"xfiles20",
		"7ff477866d85f0a441d3186953bae5f972fa1b1b336a08065bb716d8ce95bc2d",
		{
			"xfiles20-flippers-and-tilt": "31b0a484de6eaaec88d112da0b291088b213d209930ab711a41e70f464532d41",
		},
	),
}

# The display ROM of each program version, and the first name, the length of a name's prefix and the number of names in its three lists.
# A name stands once in the switch and the lamp list; the program points to NOT USED from every unused position.
NAME_ARCHIVES = ("xfiles.zip", "xfiles2.zip", "xfiles20.zip")
NAME_LISTS = {"switch": (b"4TH COIN SLOT", 0, 51), "lamp": (b"X: BOTTOM LEFT", 0, 70), "coil": (b"TROUGH UP-KICKER", 3, 32)}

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
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained The X Files harness runs")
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
		"extractor": {"id": "tools/the_x_files_runtime_evidence.py", "version": 1},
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
		raise RuntimeError(f"The X Files frame readings name unknown runs: {sorted(frame_runs - all_runs)}")
	return {relative: build_document(root, game, rom_sha, runs) for relative, (game, rom_sha, runs) in DOCUMENTS.items()}


def rom_names(archive: Path) -> dict[str, list[str]]:
	"""The switch, lamp and coil names that the service tests print, in the order of the archive's display ROM."""
	with zipfile.ZipFile(archive) as content:
		(name,) = [name for name in content.namelist() if name.startswith("xfildsp")]
		data = content.read(name)
	lists = {}
	for kind, (first, prefix, count) in NAME_LISTS.items():
		start = data.index(first)
		lists[kind] = [item[prefix if index else 0:].decode("latin-1").strip() for index, item in enumerate(data[start:].split(b"\0", count)[:count])]
	return lists


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="Refuse drift between the raw runs and the committed evidence")
	parser.add_argument("--rom-names", type=Path, metavar="ROM_FOLDER", help="Compare the service-test names of versions 3.03, 2.04 and 2.00 in a folder of ROM archives")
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
				raise SystemExit(f"The X Files runtime evidence drift: {path}")
		print("The X Files runtime evidence documents match the retained raw runs.")
		return
	for relative, document in built.items():
		path = ROOT / relative
		write_json(path, document)
		print(f"Wrote {path}")


if __name__ == "__main__":
	main()

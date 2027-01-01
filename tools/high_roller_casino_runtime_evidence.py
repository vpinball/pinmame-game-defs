"""Derive the compact High Roller Casino runtime evidence documents from the retained raw harness runs.

Each raw run is a ``run.json`` the pinned LibPinMAME build wrote under the external review-artifacts root
(``high-roller-casino-2001/harness/<run>/``), beside a copy of its scenario, its DMD frames, isolated state and a
canonical directory manifest. This tool checks that every run executed its committed scenario on the pinned binary
with built-in mechanisms disabled and without a failure block, verifies every cited DMD frame's 128x32 pixel
SHA-256 against ``tools/seeds/stern/high-roller-casino-2001-frame-readings.json``, and writes one document per
booted ROM set (``hirolcas`` 3.00 and ``hirol210`` 2.10) with the per-step output transitions and diagnostic snapshots a
curator cites. ``--rom-names`` compares the device names in the English display ROMs of the three program versions. ``--check``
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
MACHINE_ID = "stern.high-roller-casino.2001"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
HARNESS_DIRECTORY = "high-roller-casino-2001/harness"
SCENARIO_DIRECTORY = "tools/harness-scenarios/whitestar"
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/high-roller-casino-2001-frame-readings.json"

# Document path -> (game, ROM archive SHA-256, {retained run directory: manifest.json SHA-256}).
DOCUMENTS: dict[str, tuple[str, str, dict[str, str]]] = {
	"evidence/runtime/whitestar/high-roller-casino-2001-service-tests-and-gameplay.json": (
		"hirolcas",
		"7ae2db107a17db25802f66d2aee7848a2e086323a347f47a65367b6e5500d795",
		{
			"hirolcas-single-coil-test": "b910e48494e990b5282b8a0fbb464ea26b090f85809ac305b7192fda1172d372",
			"hirolcas-single-lamp-test": "ec18918da9d9aeddcc30fa941fa04f768f06c864ee449af2be2d3b53f813cd09",
			"hirolcas-switch-test": "b86757423fc39bbd8fb48380afada907184d191aa6271dd552b3d59b96d5fcb3",
			"hirolcas-dedicated-switch-test": "33ae4e37bcb866a23185e2be307a97b2bc5150450d3e08c3627abc374399408c",
			"hirolcas-stacking-opto": "8ecccb1a637dd2252d1b74b1843a448e5898872d752097586ed3d5155c8b319c",
			"hirolcas-roulette-opto-test": "78b5a4466581d880542c5285901e0659052d33bc74b8926e16bb28e4498c9043",
			"hirolcas-stepper-motor-test": "0ae49016891172126702a86db3a94d52688a0ada39db6205f8795fa12a31a56c",
			"hirolcas-shots-gameplay": "68a578b20338dc238385428de85156e0a26bb6fe81dec3b60d70dc68b75dfc2b",
			"hirolcas-slot-machine-multiball": "4d3b582f7afc317cd93b123199dfe3a5377393fb9cf3bbc4e6f3aaccdf945a3e",
			"hirolcas-flippers-and-tilt": "a71b789b70a8d02c88d8b2a4db16fb3c28647e577b15961bc37a541bd876f3c3",
		},
	),
	"evidence/runtime/whitestar/high-roller-casino-2001-hirol210-flippers.json": (
		"hirol210",
		"bc074a2184a1d6bd3998bbcbe6b267319bbea3e7c9b1b6e8e103781be36937ab",
		{
			"hirol210-flippers-and-tilt": "90d979ef11c4f42508392d28f37e52f39aef60c3e4eeaa5dd1984d7f48c9ba7e",
		},
	),
}

# The English display ROM of each program version, and the first name and the length of its three name lists.
NAME_ARCHIVES = ("hirolcas.zip", "hirolcat.zip", "hirol210.zip")
# Version 2.10 ends its switch list at 62; 3.00 adds NOT USED twice.
NAME_LISTS = {"switch": (b"LT BUTTON (UK ONLY)", 62), "lamp": (b"WON SLOT MACHINE", 80), "coil": (b"TROUGH UP-KICKER", 35)}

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
			raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to read the retained High Roller Casino harness runs")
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
		"extractor": {"id": "tools/high_roller_casino_runtime_evidence.py", "version": 1},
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
		raise RuntimeError(f"High Roller Casino frame readings name unknown runs: {sorted(frame_runs - all_runs)}")
	return {relative: build_document(root, game, rom_sha, runs) for relative, (game, rom_sha, runs) in DOCUMENTS.items()}


def rom_names(archive: Path) -> dict[str, list[str]]:
	"""The 62 switch, 80 lamp and 35 coil names that the service tests print, in the order of the archive's display ROM."""
	with zipfile.ZipFile(archive) as content:
		(name,) = [name for name in content.namelist() if name.startswith("hrcd")]
		data = content.read(name)
	lists = {}
	for kind, (first, count) in NAME_LISTS.items():
		start = data.index(first)
		lists[kind] = [item.decode("latin-1") for item in data[start:].split(b"\0", count)[:count]]
	return lists


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="Refuse drift between the raw runs and the committed evidence")
	parser.add_argument("--rom-names", type=Path, metavar="ROM_FOLDER", help="Compare the service-test names of versions 3.00, 3.00 TEST BUILD and 2.10 in a folder of ROM archives")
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
				raise SystemExit(f"High Roller Casino runtime evidence drift: {path}")
		print("High Roller Casino runtime evidence documents match the retained raw runs.")
		return
	for relative, document in built.items():
		path = ROOT / relative
		write_json(path, document)
		print(f"Wrote {path}")


if __name__ == "__main__":
	main()

"""Derive the compact Dracula G.I. test evidence from the retained raw harness run.

The document reads one successful run of the pinned LibPinMAME build (a ``run.json`` under the external review-artifacts
root), checks that it ran the committed scenario, the pinned binary and the expected mechanism mask, and writes the derived
observations beside the other WPC-Fliptronic runtime evidence. A diagnostic snapshot's ``interpreted_text`` is the curator's
visual reading of that snapshot's retained DMD frame, pinned by its pixel SHA-256 in a committed seed; a run whose frame or
reading differs is refused until the new frame has been read again and the seed updated by hand. The tool also refuses a
raw run whose transitions no longer support a stated observation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, write_json
from build_external_evidence_manifest import check_manifest

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.bram-stoker-s-dracula.1993"
GAME = "drac_l1"
REVISION = "97aa922bf8e4b6970126192ec1ac1fb0305a4f62"
LIBRARY_SHA256 = "dfcd9f9407dcb4e107d6ea066ceaccdb07333b552cd30fc1bfc491a385a4dead"
ROM_ARCHIVE_SHA256 = "4aeb9bea019f5a553529b876c932506b9d9f2b9f1d1fd85d5f6c7aa7559e7156"
HARNESS_DIRECTORY = "dracula/harness"
RUN_DIRECTORY = "gi-test/drac_l1"
SCENARIO = "tools/harness-scenarios/wpc-fliptronic/drac-gi-test.json"
EVIDENCE_PATH = ROOT / "evidence/runtime/wpc-fliptronic/dracula-drac_l1-gi-test.json"
FRAME_SEED_PATH = ROOT / "tools/seeds/williams/bram-stoker-s-dracula-1993-frames.json"
ATTRIBUTION = (
	"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are "
	"host stimuli, never ROM observations. The runner can checkpoint only segment-display text, so the DMD service-menu navigation "
	"is counted pulses; every diagnostic snapshot's interpreted_text is the curator's visual reading of its retained DMD frame, "
	"identified by its pixel SHA-256. The exact external directory manifest (built by tools/build_external_evidence_manifest.py) "
	"lists the raw trace, the copied scenario, the DMD frames and the isolated mutable state, with no ROM bytes."
)
NVRAM_NOTE = (
	"empty; the run created its own isolated PinMAME state directory, so the ROM restored its factory settings before the "
	"scenario left the message loop with Escape"
)
COMMAND = (
	"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game drac_l1 --rom-path <vpinmame-roms> "
	"--work-dir <new-isolated-state> --handle-mechanics 0 --scenario tools/harness-scenarios/wpc-fliptronic/drac-gi-test.json "
	"--dmd-dir <external-dmd-dir> --watch-switch 5 --watch-switch 7 --watch-switch 8 --watch-switch 22 --output <external-run.json>. "
	"T.6 in stop mode first steps all illumination through its brightness levels, then each circuit in turn; "
	"while a circuit is selected its brightness steps change that one public G.I. output alone, and the step that selects the "
	"next circuit can change both."
)
MENU_LABEL = "Enter 3 (past the game identification)"
MENU_TEXT = "PRESS \"ENTER\" / FOR MAIN MENU"
ALL_LABEL = "T.6 step 1, frame 2"
ALL_TEXT = "All Illumination / T.6 BRIGHT=2 STOP"
# T.6: (public G.I. output, snapshot read, ROM text). Each circuit takes eight steps, the first of which selects it.
GI_CIRCUITS = (
	(0, "T.6 step 9, frame 2", "1,Plyfld.A/Insert.A / T.6 BRIGHT=2 STOP / WHT-BRN BRN"),
	(1, "T.6 step 17, frame 2", "2,Plyfld.B/Insert.B / T.6 BRIGHT=2 STOP / WHT-ORN ORN"),
	(2, "T.6 step 25, frame 2", "3,Plyfld.C/Insert.C / T.6 BRIGHT=2 STOP / WHT-YEL YEL"),
	(3, "T.6 step 33, frame 2", "4,Insert / T.6 BRIGHT=2 STOP / WHT-GRN GRN"),
	(4, "T.6 step 41, frame 2", "5,Insert / T.6 BRIGHT=2 STOP / WHT-VIO VIO"),
)
STEPS_PER_CIRCUIT = 8


def _sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		for chunk in iter(lambda: stream.read(1024 * 1024), b""):
			digest.update(chunk)
	return digest.hexdigest()


def _load_run(directory: Path) -> dict[str, Any]:
	run_path = directory / "run.json"
	run = json.loads(run_path.read_bytes())
	scenario_path = ROOT / SCENARIO
	if run.get("failure") is not None or run.get("game") != GAME:
		raise ValueError(f"not a successful Dracula {GAME} run: {run_path}")
	if run.get("library_sha256") != LIBRARY_SHA256:
		raise ValueError(f"wrong pinned emulator binary: {run_path}")
	if run["scenario"]["sha256"] != _sha256(scenario_path) or _sha256(directory / "scenario.json") != _sha256(scenario_path):
		raise ValueError(f"scenario identity drift: {run_path}")
	if run.get("handle_mechanics") != 0:
		raise ValueError(f"unexpected built-in mechanism mask in {run_path}")
	run["_directory"] = directory
	return run


def _frame_matches(run: dict[str, Any], display: dict[str, Any]) -> bool:
	"""Whether the retained PGM frame reproduces the snapshot's pixel SHA-256.

	run_pinmame_harness.py hashes the raw levels and writes them to the PGM unchanged when any exceeds the layout's depth, or
	scaled to 0-255 (level * 255 / max_level) otherwise; either encoding is accepted.
	"""
	path = run["_directory"] / "dmd" / display["artifact"].replace("\\", "/").rsplit("/", 1)[1]
	layout = display["layout"]
	header = f"P5\n{layout['width']} {layout['height']}\n255\n".encode("ascii")
	data = path.read_bytes()
	if not data.startswith(header) or len(data) != len(header) + layout["width"] * layout["height"]:
		raise ValueError(f"unexpected DMD frame file: {path}")
	payload = data[len(header):]
	max_level = max((1 << max(int(layout.get("depth", 1)), 1)) - 1, 1)
	candidates = {hashlib.sha256(payload).hexdigest(), hashlib.sha256(bytes(round(value * max_level / 255) for value in payload)).hexdigest()}
	return display["pixel_sha256"] in candidates


def _snapshot(run: dict[str, Any], label: str) -> dict[str, Any]:
	matches = [item for item in run["snapshots"] if item["label"] == label]
	if len(matches) != 1:
		raise ValueError(f"expected one snapshot labelled {label!r}, found {len(matches)}")
	return matches[0]


def _step(run: dict[str, Any], label: str) -> dict[str, Any]:
	matches = [item for item in run["steps"] if item["label"] == label]
	if len(matches) != 1:
		raise ValueError(f"expected one step labelled {label!r}, found {len(matches)}")
	return matches[0]


def _changed(step: dict[str, Any], channel: str) -> set[int]:
	return {item["number"] for item in step["transitions"][channel]}


def _diagnostics(run: dict[str, Any], readings: dict[str, str]) -> list[dict[str, Any]]:
	"""Pin each reading to its frame; one interpreted text must always come from one frame."""
	result = []
	by_text: dict[str, str] = {}
	for label, text in readings.items():
		snapshot = _snapshot(run, label)
		displays = [item for item in snapshot["displays"] if item["index"] == 0]
		if len(displays) != 1:
			raise ValueError(f"snapshot {label!r} must carry display 0 exactly once")
		pixel = displays[0]["pixel_sha256"]
		if not _frame_matches(run, displays[0]):
			raise ValueError(f"retained DMD frame of snapshot {label!r} does not reproduce its pixel SHA-256")
		if by_text.setdefault(text, pixel) != pixel:
			raise ValueError(f"the reading {text!r} is pinned to two different frames (at {label!r})")
		result.append({
			"active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
			"display_index": 0,
			"interpreted_text": text,
			"label": label,
			"nonzero_pixels": displays[0]["nonzero_pixels"],
			"pixel_sha256": pixel,
		})
	return result


def _observation(label: str, inputs: list[int]) -> dict[str, Any]:
	return {
		"active_solenoid_addresses": [],
		"host_stimulus_switch_addresses": inputs, "input_address": inputs[0], "input_kind": "switch",
		"label": label, "observed_switch_addresses": [], "result": "observed",
		"transitioned_solenoid_addresses": [],
	}


def build_observations(run: dict[str, Any]) -> dict[str, Any]:
	readings = {MENU_LABEL: MENU_TEXT, ALL_LABEL: ALL_TEXT}
	named = []
	for step in range(1, 7):
		if _changed(_step(run, f"T.6 step {step}"), "gis") != {0, 1, 2, 3, 4}:
			raise ValueError("T.6 All Illumination must step public GI 0-4 together")
	named.append(_observation("T.6 All Illumination steps the brightness of public GI 0, 1, 2, 3 and 4 together", [7]))
	previous = {0, 1, 2, 3, 4}
	for channel, label, text in GI_CIRCUITS:
		readings[label] = text
		first = STEPS_PER_CIRCUIT * (channel + 1)
		if _changed(_step(run, f"T.6 step {first}"), "gis") != previous | {channel}:
			raise ValueError(f"selecting {text} must change public GI {sorted(previous | {channel})} alone")
		if _snapshot(run, f"T.6 step {first + STEPS_PER_CIRCUIT - 1}")["active_gis"] != [channel]:
			raise ValueError(f"{text} at full brightness must light public GI {channel} alone")
		# Six steps raise the brightness; the last one stays at the full level.
		changed = [_changed(_step(run, f"T.6 step {first + offset}"), "gis") for offset in range(1, STEPS_PER_CIRCUIT)]
		if changed != [{channel}] * 6 + [set()]:
			raise ValueError(f"T.6 {text} must step public GI {channel} alone, saw {changed}")
		previous = {channel}
		name, _, wires = text.split(" / ")
		named.append(_observation(f"T.6 {name} ({wires}): Up steps the brightness of public GI {channel} alone", [7]))
	if _changed(_step(run, f"T.6 step {STEPS_PER_CIRCUIT * 6}"), "gis") != {0, 1, 2, 3, 4}:
		raise ValueError("the step after the last circuit must return T.6 to All Illumination")
	seen = sorted({event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"]})
	return {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": seen}


def _check_pinned_frames(observations: dict[str, Any]) -> None:
	pinned = json.loads(FRAME_SEED_PATH.read_bytes())[EVIDENCE_PATH.name]
	read = {item["label"]: {"pixel_sha256": item["pixel_sha256"], "reading": item["interpreted_text"]} for item in observations["diagnostic_snapshots"]}
	if read != pinned:
		changed = sorted(label for label in set(read) | set(pinned) if read.get(label) != pinned.get(label))
		raise ValueError(f"{EVIDENCE_PATH.name}: readings or frames differ from the pinned seed at {changed[:5]}")


def build(review_root: Path) -> dict[str, Any]:
	path = review_root / HARNESS_DIRECTORY / RUN_DIRECTORY
	check_manifest(path, GAME)
	run = _load_run(path)
	observations = build_observations(run)
	_check_pinned_frames(observations)
	run_sha = _sha256(path / "run.json")
	manifest_sha = _sha256(path / "manifest.json")
	return {
		"driver_ids": [GAME],
		"extractor": {"id": "tools/dracula_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": COMMAND,
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"game": GAME,
			"observations": observations,
			"raw_runs": [
				{
					"action_count": run["scenario"]["action_count"],
					"initial_switches": run["initial_switches"],
					"name": "drac_l1-gi-test",
					"nvram_initialization": NVRAM_NOTE,
					"retained_from": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{RUN_DIRECTORY}/run.json",
					"scenario_path": SCENARIO,
					"scenario_sha256": run["scenario"]["sha256"],
					"self_test_pulses": 0,
					"sha256": run_sha,
					"snapshot_count": len(run["snapshots"]),
					"watch_switches": run["watch_switches"],
				}
			],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": f"{ATTRIBUTION} Exact external directory manifest {RUN_DIRECTORY}/manifest.json SHA-256 {manifest_sha}.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"path": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{RUN_DIRECTORY}",
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": REVISION,
			"sha256": run_sha,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--review-root", type=Path, default=None)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--write", action="store_true")
	args = parser.parse_args()
	root = args.review_root or (Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"]) if os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT") else None)
	if root is None:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT or --review-root is required")
	document = build(root)
	if args.write:
		write_json(EVIDENCE_PATH, document)
	elif not EVIDENCE_PATH.is_file() or EVIDENCE_PATH.read_bytes() != canonical_bytes(document):
		raise SystemExit(f"Dracula compact runtime evidence drift: {EVIDENCE_PATH}")
	else:
		print("Dracula G.I. test runtime evidence matches the retained run.")


if __name__ == "__main__":
	main()

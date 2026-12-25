"""Derive the compact Judge Dredd runtime evidence from the retained raw harness runs.

Five runs of the ROM's own T.1 SWITCH EDGES test show the name each of the ROMs L-1, L-4, L-5, L-6 and L-7 prints for the ramp and magnet
switches that changed between them. Those of L-1 and L-7 also cover the other positions that the manual prints as not used, the crane and
globe optos and the trough. One run of T.6 GENERAL ILLUMINATION shows which
public string lights while the ROM prints each string's number and wire colours. One run of T.4 SOLENOID TEST shows that the ROM also pulses
the two drivers without a load, 12 and 14. An ``interpreted_text`` is the curator's reading of the
retained DMD frame that its ``pixel_sha256`` pins. The tool refuses a raw run that no longer supports a stated observation.
"""

from __future__ import annotations

import argparse
import functools
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_json

from build_external_evidence_manifest import check_manifest
from demolition_man_runtime_evidence import _diagnostic, _observation, _same_top_line, _snapshot

ROOT = Path(__file__).resolve().parents[1]
MACHINE_IDS = {"jd_l1": "bally.judge-dredd-prototype.1993"}
PRODUCTION_ID = "bally.judge-dredd.1993"
REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
LIBRARY_SHA256 = "deb2c99f44af3ae669a716943e737aca4b6b5126d5a786544206d0e7bd77e83c"
HARNESS_DIRECTORY = "judge-dredd-1993/harness-20261225"
SCENARIO_DIRECTORY = "tools/harness-scenarios/wpc-dcs"
EVIDENCE_DIRECTORY = "evidence/runtime/wpc-dcs"
ROM_ARCHIVES = {
	"jd_l1": "b38d4d83b8a27225f1f564d3072546d6a513de8b0c5bac9b73c5a68f76131ba8",
	"jd_l4": "49533c876b4cbc851cd29344c0d96014d4f3b72e9c0fdc3c85673770f432d00f",
	"jd_l5": "85cf15ac5f04b1f07625722b1391dedb5d987e963a53ee10598444a857094937",
	"jd_l6": "5fd12093d7ffd9d77f564586d7ae873a05644d84df291a5b4599531c3f14eeb8",
	"jd_l7": "8ab79bfd1d1066af97cdaff9acd9a7aa2ea81f48a35daca582627bee4fb36d84",
}
# Retained run -> (ROM, SHA-256 of its manifest.json).
RUNS = {
	"jd-l1-switch-edges-fitment": ("jd_l1", "c730b4a23b847ab835d0a5ebef69e4cb189002316904b57794c171c787ff6559"),
	"jd-l4-switch-edges-fitment": ("jd_l4", "b0d87073fb3974c5127da41943ab6643a5964c812e41383e20c48332723721a0"),
	"jd-l5-switch-edges-fitment": ("jd_l5", "2070b484fe8b8473460bbe51535b548559a7e501d9f586232653c3abdfc607bd"),
	"jd-l6-switch-edges-fitment": ("jd_l6", "fdaec55e238acab7417637f2a134bbb60b526dc7c49fa61abb2165c13c72dc3a"),
	"jd-l7-switch-edges-fitment": ("jd_l7", "0e741f87fef677685fc9698293ad5cf40a61c059ae914879fdfe83e37205dcc1"),
	"jd-gi-test": ("jd_l7", "fff9d3c010cc7e0e152b30a81aa3fa2926508f83d1a6b39cb6f6f3bcf6649831"),
	"jd-solenoid-test": ("jd_l7", "074df1f151fd055520cb14e62f447f6a1f1b7367632e67875f1a8263da095949"),
}
IDLE = "start T.1"
NOT_USED = "NOT USED"
_CONTROLS = {43: "OUTSIDE R. RET.", 72: "TOP RGHT OPTO"}
_COMMON_NAMES = {
	**_CONTROLS, 65: NOT_USED, 45: NOT_USED, 46: NOT_USED, 47: NOT_USED, 48: NOT_USED, 78: NOT_USED, 88: NOT_USED,
	61: "GLOBE POS. 1", 62: "GLOBE EXIT", 71: "ARM FAR RIGHT", 75: "TOP R. RMP EXIT", 76: "RIGHT RAMP EXIT", 77: "GLOBE POS. 2",
	81: "TROUGH 6", 82: "TROUGH 5", 83: "TROUGH 4", 84: "TROUGH 3", 85: "TROUGH 2", 86: "TROUGH 1", 87: "TOP TROUGH",
}
# ROM -> public switch -> the name on the top line while the ROM reads the switch as made.
EDGE_NAMES = {
	"jd_l1": {**_COMMON_NAMES, 28: "BALL ON MAGNET", 32: "LEFT RMP ENTER", 67: NOT_USED},
	"jd_l4": {**_CONTROLS, 28: "BALL ON MAGNET", 32: "LEFT RMP ENTER", 65: NOT_USED, 67: "LEFT RMP ENTER"},
	"jd_l5": {**_CONTROLS, 28: "BALL ON MAGNET", 32: "LEFT RMP ENTER", 65: NOT_USED, 67: "LEFT RMP ENTER"},
	"jd_l6": {**_CONTROLS, 28: NOT_USED, 32: "LEFT RMP ENTER", 65: NOT_USED, 67: "LEFT RMP ENTER"},
	"jd_l7": {**_COMMON_NAMES, 28: NOT_USED, 32: NOT_USED, 67: "LEFT RMP ENTER"},
}
# The first ROM reads 67 as an ordinary open contact, while PinMAME inverts it, so its name shows at public 0.
NAMED_AT_ZERO = {("jd_l1", 67)}
# T.6: public string -> (step at brightness 8, wire colours the ROM prints).
STRINGS = {0: ("T.6 Up 15", "WHT-BRN BRN"), 1: ("T.6 Up 23", "WHT-ORN ORN"), 2: ("T.6 Up 31", "WHT-YEL YEL"), 3: ("T.6 Up 39", "WHT-GRN GRN"), 4: ("T.6 Up 47", "WHT-VIO VIO")}
# T.4: the step of each unfitted driver, with its fitted neighbours as controls, and the drive wire that the ROM prints.
DRIVERS = {11: ("T.4 Up 10", "BRN-ORN"), 12: ("T.4 Up 11", "BRN-YEL"), 13: ("T.4 Up 12", "BRN-GRN"), 14: ("T.4 Up 13", "BRN-BLU")}


def _load(review_root: Path, name: str) -> dict[str, Any]:
	game, manifest = RUNS[name]
	directory = review_root / HARNESS_DIRECTORY / name
	if check_manifest(directory, game) != manifest:
		raise ValueError(f"retained run manifest drift: {directory}")
	run = load_json(directory / "run.json")
	scenario = file_sha256(ROOT / SCENARIO_DIRECTORY / f"{name}.json")
	if run["failure"] is not None or run["game"] != game or run["library_sha256"] != LIBRARY_SHA256 or run["handle_mechanics"] != 0:
		raise ValueError(f"not a successful {game} run of the pinned emulator with mechanics disabled: {directory}")
	if run["scenario"]["sha256"] != scenario or file_sha256(directory / "scenario.json") != scenario:
		raise ValueError(f"scenario identity drift: {directory}")
	run["_directory"] = directory
	return run


def _document(name: str, run: dict[str, Any], snapshots: list[dict[str, Any]], named: list[dict[str, Any]], detail: str) -> dict[str, Any]:
	game, manifest = RUNS[name]
	run_sha = file_sha256(run["_directory"] / "run.json")
	return {
		"driver_ids": [game],
		"extractor": {"id": "tools/judge_dredd_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_IDS.get(game, PRODUCTION_ID)],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				f"python tools/run_pinmame_harness.py --library <libpinmame> --game {game} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> "
				f"--handle-mechanics 0 --scenario {SCENARIO_DIRECTORY}/{name}.json --dmd-dir <external-dmd-dir> --output <external-run.json>. {detail}"
			),
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"game": game,
			"observations": {"diagnostic_snapshots": snapshots, "named_action_observations": named},
			"raw_runs": [
				{
					"action_count": run["scenario"]["action_count"],
					"initial_switches": run["initial_switches"],
					"name": name,
					"nvram_initialization": "empty; the run created its own isolated PinMAME state directory, and the scenario left the ROM's message loop with Escape",
					"retained_from": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{name}/run.json",
					"scenario_path": f"{SCENARIO_DIRECTORY}/{name}.json",
					"scenario_sha256": run["scenario"]["sha256"],
					"self_test_pulses": 0,
					"sha256": run_sha,
					"snapshot_count": len(run["snapshots"]),
					"watch_switches": run["watch_switches"],
				}
			],
			"rom_archive_sha256": ROM_ARCHIVES[game],
		},
		"source": {
			"attribution": (
				"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are host stimuli, "
				f"never ROM observations. Exact external directory manifest {name}/manifest.json SHA-256 {manifest}."
			),
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"path": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{name}",
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": REVISION,
			"sha256": run_sha,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def build_edges(review_root: Path, name: str) -> dict[str, Any]:
	run = _load(review_root, name)
	game = RUNS[name][0]
	snapshots, named = [_diagnostic(run, IDLE, "SWITCH EDGES / T.1")], []
	for address, text in EDGE_NAMES[game].items():
		level = 0 if (game, address) in NAMED_AT_ZERO else 1
		if _same_top_line(run, f"{address} -> {level}", IDLE) or not _same_top_line(run, f"{address} -> {1 - level}", IDLE):
			raise ValueError(f"{game} must name public {address} at {level} only")
		snapshots.append(_diagnostic(run, f"{address} -> {level}", f"{text} / T.1 LAST SW {address}"))
		named.append(_observation(f"T.1 names {text!r} while host public {address} is {level} and clears it at {1 - level}", [address], address, []))
	return _document(name, run, snapshots, named, "Each set_switch holds one public level for 2 s; the snapshot after it records the ROM's T.1 display. The ROM names a switch on its top line while it reads the switch as made.")


def build_gi(review_root: Path) -> dict[str, Any]:
	name = "jd-gi-test"
	run = _load(review_root, name)
	snapshots, named = [], []
	for address, (label, wires) in STRINGS.items():
		if _snapshot(run, label)["active_gis"] != [address]:
			raise ValueError(f"T.6 must light public string {address} alone at {label}")
		snapshots.append(_diagnostic(run, label, f"ILLUM. STRING {address + 1} / T.6 BRIGHT=8 STOP / {wires}"))
		named.append(_observation(f"T.6 lights public G.I. string {address} alone while it prints ILLUM. STRING {address + 1} and the wires {wires}", [7], 7, []))
	return _document(name, run, snapshots, named, "Up steps T.6 through all strings together and then through strings 1 to 5, each at brightness 1 to 8.")


def build_solenoids(review_root: Path) -> dict[str, Any]:
	name = "jd-solenoid-test"
	run = _load(review_root, name)
	snapshots, named = [], []
	times = {snapshot["label"]: snapshot["time_s"] for snapshot in run["snapshots"]}
	labels = [snapshot["label"] for snapshot in run["snapshots"]]
	for address, (label, wire) in DRIVERS.items():
		start, end = times[labels[labels.index(label) - 1]], times[label]
		pulsed = {event["number"] for event in run["events"] if event.get("event") == "solenoid" and event["state"] and start < event["time_s"] <= end}
		if pulsed != {address}:
			raise ValueError(f"T.4 must pulse public solenoid {address} alone at {label}, not {sorted(pulsed)}")
		snapshots.append(_diagnostic(run, label, f"T.4 REPEAT / {wire} VIO-ORN"))
		named.append(_observation(f"T.4 pulses public solenoid {address} alone while it prints the wires {wire} and VIO-ORN", [7], 7, [address]))
	return _document(name, run, snapshots, named, "Up steps T.4 from one driver to the next; the ROM pulses each about once a second.")


BUILDERS = {
	**{f"judge-dredd-{name}.json": functools.partial(build_edges, name=name) for name in RUNS if name.endswith("-switch-edges-fitment")},
	"judge-dredd-jd-l7-gi-test.json": build_gi,
	"judge-dredd-jd-l7-solenoid-test.json": build_solenoids,
}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="refuse drift instead of writing")
	args = parser.parse_args()
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is required")
	for filename, builder in BUILDERS.items():
		document, path = builder(Path(value)), ROOT / EVIDENCE_DIRECTORY / filename
		if not args.check:
			write_json(path, document)
		elif not path.is_file() or path.read_bytes() != canonical_bytes(document):
			raise SystemExit(f"runtime evidence drift: {path}")
	print("checked" if args.check else "written", len(BUILDERS))


if __name__ == "__main__":
	main()

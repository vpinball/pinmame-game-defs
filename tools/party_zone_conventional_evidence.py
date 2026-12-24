"""Derive the runtime evidence for The Party Zone's conventional-flipper ROMs from the retained runs.

pz_l1, pz_l2 and pz_l3 ran the service tests that ``party_zone_runtime_evidence.py`` documents for pz_f4. Their test frames
carry the same text, so this module compares them with the pz_f4 frames whose readings are pinned, and pins a reading of its
own only for the frames that differ: the ROM's name and the flipper buttons. Every ROM, pz_f4 included, also ran one game with
the flipper buttons pressed. One document is written per ROM, and one for pz_f4's game.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, write_json

import party_zone_runtime_evidence as fliptronic

ROOT = fliptronic.ROOT
MACHINE_ID = "bally.the-party-zone-conventional-flippers.1991"
HARNESS_DIRECTORY = "the-party-zone-1991/harness-conventional"
SEED_PATH = ROOT / "tools/seeds/bally/the-party-zone-conventional-flippers-1991-runs.json"
ROM_ARCHIVES = {
	"pz_f4": fliptronic.ROM_ARCHIVE_SHA256,
	"pz_l1": "302c2fc167000f314c254e8328bc49fbf5bd6bd484b10f5f704be75d305042b4",
	"pz_l2": "584b4e3235cffa59fa841a1bb01004371599ff0e9887bf437fbd45c4fed17db6",
	"pz_l3": "3d91fc2cd4627439f83b34f536fe426753c4c66cf515269a706be27dee2614e7",
}
CONVENTIONAL = ("pz_l1", "pz_l2", "pz_l3")
SERVICE_TESTS = ("switch-edges", "solenoid-test", "flasher-test", "gi-test", "single-lamps")
GAME_RUN = "flippers-in-play"
WIDTH, HEIGHT = 128, 32
# The switch test draws its matrix in the first 32 columns: pz_f4 adds a flipper column there, the older ROMs have none.
GRID_WIDTH = 32
FLIPPER_NAMES = {112: ("RIGHT FLIPPER", 11), 114: ("LEFT FLIPPER", 12)}
FLIPPER_OUTPUTS = {45, 46, 47, 48}
GAME_ON = 31
BALL_RELEASE = 10


def _scenario(test: str, game: str) -> str:
	if test == GAME_RUN:
		return "pz-flippers-in-play"
	if game == "pz_l1":
		return f"pz-l1-{test}"
	return "pz-conventional-switch-edges" if test == "switch-edges" else f"pz-{test}"


def _load(review_root: Path, test: str, game: str) -> dict[str, Any]:
	directory = review_root / HARNESS_DIRECTORY / test / game
	run = json.loads((directory / "run.json").read_bytes())
	scenario = ROOT / fliptronic.SCENARIO_DIRECTORY / f"{_scenario(test, game)}.json"
	if run.get("failure") is not None or run.get("game") != game or run.get("handle_mechanics") != 0:
		raise ValueError(f"not a successful {game} run without mechanisms: {directory}")
	if run.get("library_sha256") != fliptronic.LIBRARY_SHA256:
		raise ValueError(f"wrong pinned emulator binary: {directory}")
	digest = fliptronic._sha256(scenario)
	if run["scenario"]["sha256"] != digest or fliptronic._sha256(directory / "scenario.json") != digest:
		raise ValueError(f"scenario identity drift: {directory}")
	run["_directory"] = directory
	return run


def _pixels(run: dict[str, Any], snapshot: dict[str, Any]) -> bytes | None:
	displays = [item for item in snapshot["displays"] if item["index"] == 0]
	if not displays:
		return None
	data = (run["_directory"] / "dmd" / Path(displays[0]["artifact"].replace("\\", "/")).name).read_bytes()
	pixels = data[-WIDTH * HEIGHT:]
	if not data.startswith(b"P5\n128 32\n") or hashlib.sha256(pixels).hexdigest() != displays[0]["pixel_sha256"]:
		raise ValueError(f"{snapshot['label']}: the retained frame does not carry the snapshot's pixels")
	return pixels


def _lit(pixels: bytes, first_column: int = 0) -> bytes:
	return bytes(value > 0 for index, value in enumerate(pixels) if index % WIDTH >= first_column)


def _step_name(label: str) -> str:
	return re.sub(r", frame \d+$", "", label)


def _matching_frames(run: dict[str, Any], reference: dict[str, Any], *, first_column: int = 0, exact: bool = False) -> int:
	"""Count the pinned pz_f4 frames that this ROM shows at the same step; refuse the run when one is missing."""
	mine: dict[str, list[bytes]] = {}
	for snapshot in run["snapshots"]:
		pixels = _pixels(run, snapshot)
		if pixels is not None:
			mine.setdefault(_step_name(snapshot["label"]), []).append(pixels)
	matched = 0
	for label, pin in reference["_pins"].items():
		if "game identification" in label or label in {f"{address} -> 1" for address in (*FLIPPER_NAMES, *fliptronic.UNFITTED_FLIPPERS)}:
			continue
		wanted = _pixels(reference, fliptronic._snapshot(reference, label))
		if wanted is None or hashlib.sha256(wanted).hexdigest() != pin["pixel_sha256"]:
			raise ValueError(f"pz_f4 {label!r} is not the pinned frame")
		candidates = mine.get(_step_name(label), [])
		if not any(frame == wanted if exact else _lit(frame, first_column) == _lit(wanted, first_column) for frame in candidates):
			raise ValueError(f"{run['game']} does not show {pin['reading']!r} at {label!r}")
		matched += 1
	return matched


def _coils_per_step(run: dict[str, Any], prefix: str, order: tuple[int, ...], start: str) -> None:
	for index, address in enumerate(order):
		neighbours = {order[index - 1], address, order[(index + 1) % len(order)]}
		window = fliptronic._window(run, f"{prefix} step {index}") | (set() if index else fliptronic._risen(fliptronic._step(run, start)))
		if address not in window or not window <= neighbours:
			raise ValueError(f"{run['game']} {prefix} step {index} pulsed {sorted(window)}, not {address}")


def _diagnostic(run: dict[str, Any], pins: dict[str, Any], test: str, label: str) -> dict[str, Any]:
	snapshot = fliptronic._snapshot(run, label)
	pixels = _pixels(run, snapshot)
	pin = pins[test][label]
	if pixels is None or not any(pixels) or hashlib.sha256(pixels).hexdigest() != pin["pixel_sha256"]:
		raise ValueError(f"{run['game']} {test} {label!r} does not carry the frame read as {pin['reading']!r}")
	return {
		"active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
		"display_index": 0,
		"interpreted_text": pin["reading"],
		"label": f"{test}: {label}",
		"nonzero_pixels": sum(value > 0 for value in pixels),
		"pixel_sha256": pin["pixel_sha256"],
	}


def _raw_run(run: dict[str, Any], test: str, game: str) -> dict[str, Any]:
	return {
		"action_count": run["scenario"]["action_count"],
		"initial_switches": run["initial_switches"],
		"name": f"{game.replace('_', '-')}-{test}",
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory",
		"retained_from": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{test}/{game}/run.json",
		"scenario_path": f"{fliptronic.SCENARIO_DIRECTORY}/{_scenario(test, game)}.json",
		"scenario_sha256": run["scenario"]["sha256"],
		"self_test_pulses": 0,
		"sha256": fliptronic._sha256(run["_directory"] / "run.json"),
		"snapshot_count": len(run["snapshots"]),
		"watch_switches": run["watch_switches"],
	}


def _document(game: str, machine_id: str, runs: dict[str, dict[str, Any]], snapshots: list[dict[str, Any]], named: list[dict[str, Any]]) -> dict[str, Any]:
	first = next(iter(runs))
	manifests = ", ".join(f"{test}/{game}/manifest.json {fliptronic._sha256(run['_directory'] / 'manifest.json')}" for test, run in runs.items())
	observations: dict[str, Any] = {
		"named_action_observations": named,
		"solenoid_addresses_seen": sorted(set().union(*(fliptronic._seen(run) for run in runs.values()))),
	}
	if snapshots:
		observations["diagnostic_snapshots"] = snapshots
	return {
		"driver_ids": [game],
		"extractor": {"id": "tools/party_zone_conventional_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [machine_id],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				f"python tools/run_pinmame_harness.py --library <libpinmame> --game {game} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> "
				"--handle-mechanics 0 --scenario <raw_runs.scenario_path> --dmd-dir <external-dmd-dir> --output <external-run.json>"
			),
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": fliptronic.REVISION, "sha256": fliptronic.LIBRARY_SHA256},
			"game": game,
			"observations": observations,
			"raw_runs": [_raw_run(run, test, game) for test, run in runs.items()],
			"rom_archive_sha256": ROM_ARCHIVES[game],
		},
		"source": {
			"attribution": (
				"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are host "
				f"stimuli, never ROM observations. Exact external directory manifests under {HARNESS_DIRECTORY}, SHA-256: {manifests}."
			),
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"path": f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{first}/{game}",
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": fliptronic.REVISION,
			"sha256": fliptronic._sha256(runs[first]["_directory"] / "run.json"),
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def _game_observations(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Read the flipper outputs and the game-on output out of one played ball."""
	outputs = fliptronic.FLIPPER_EDGES if run["game"] == "pz_f4" else {112: ("", "", "", set()), 114: ("", "", "", set())}

	def changes(label: str) -> dict[int, list[int]]:
		return {item["number"]: item["states"] for item in fliptronic._step(run, label)["transitions"]["solenoids"]}

	named = []
	release = changes("ball release fires")
	if not {BALL_RELEASE, GAME_ON} <= {address for address, states in release.items() if any(states)}:
		raise ValueError(f"{run['game']}: the ball release and the game-on output do not rise together")
	named.append(fliptronic._observation(
		"The start button serves the ball: the ball release (10) fires and public 31, the game-on state, rises", [13], [BALL_RELEASE, GAME_ON],
	))
	for side, address in (("right", 112), ("left", 114)):
		for moment, live in (("in attract mode", False), ("in play", True), ("after the tilt", False)):
			seen = {number for number, states in changes(f"{side} flipper button {moment}").items() if any(states)} & FLIPPER_OUTPUTS
			wanted = outputs[address][3] if live else set()
			if seen != wanted:
				raise ValueError(f"{run['game']}: {address} {moment} moved {sorted(seen)}, not {sorted(wanted)}")
			result = f"moves {' and '.join(map(str, sorted(seen)))}" if seen else "moves none of the flipper outputs 45-48"
			named.append(fliptronic._observation(f"Public {address} ({side} flipper button) {moment} {result}", [address], sorted(seen)))
	drop = changes("plumb-bob tilt 3")
	if GAME_ON not in drop or drop[GAME_ON][-1] != 0:
		raise ValueError(f"{run['game']}: the third plumb-bob tilt does not drop public 31")
	named.append(fliptronic._observation("The third plumb-bob tilt ends the ball and public 31 falls", [14], [GAME_ON]))
	return named


def build_conventional(review_root: Path, game: str, pins: dict[str, Any]) -> dict[str, Any]:
	runs = {test: _load(review_root, test, game) for test in (*SERVICE_TESTS, GAME_RUN)}
	reference = {test: fliptronic._load_run(review_root, test, f"pz-{test}") for test in SERVICE_TESTS}
	named = []
	snapshots = [_diagnostic(runs[test], pins, test, label) for test in SERVICE_TESTS for label in pins[test]]

	edges = runs["switch-edges"]
	count = _matching_frames(edges, reference["switch-edges"], first_column=GRID_WIDTH)
	for address in fliptronic.EDGE_NAMES:
		rising = fliptronic._risen(fliptronic._step(edges, f"{address} -> 1"))
		if rising != ({fliptronic.EDGE_COILS[address]} if address in fliptronic.EDGE_COILS else set()):
			raise ValueError(f"{game}: public {address} fired {sorted(rising)}")
	coils = sorted(fliptronic.EDGE_COILS.values())
	named.append(fliptronic._observation(
		f"T.1 SWITCH EDGES: {count} matrix switches give the same name, number and wire colours as on pz_f4, and the same five switches fire the coils {coils}",
		sorted(fliptronic.EDGE_NAMES), coils,
	))
	for address, (name, copy) in FLIPPER_NAMES.items():
		if fliptronic._risen(fliptronic._step(edges, f"{address} -> 1")):
			raise ValueError(f"{game}: public {address} fired an output in T.1")
		named.append(fliptronic._observation(
			f"T.1 with host public {address} set to 1: the ROM names matrix switch {copy} {name}, and no output moves", [address], observed_switch_addresses=[copy],
		))
	for address in fliptronic.UNFITTED_FLIPPERS:
		named.append(fliptronic._observation(f"T.1 with host public {address} set to 1: the ROM names no switch and fires no coil", [address]))
		if fliptronic._risen(fliptronic._step(edges, f"{address} -> 1")):
			raise ValueError(f"{game}: public {address} fired an output in T.1")

	for test, prefix, title, order, start in (
		("solenoid-test", "T.4", "SOLENOID TEST", fliptronic.T4_ORDER, "Enter (start T.4 SOLENOID TEST)"),
		("flasher-test", "T.5", "FLASHER TEST", fliptronic.T5_ORDER, "Enter (start T.5 FLASHER TEST)"),
	):
		_coils_per_step(runs[test], prefix, order, start)
		count = _matching_frames(runs[test], reference[test])
		named.append(fliptronic._observation(
			f"{prefix} {title}: {count} steps give the same name, number and wire colours as on pz_f4 and pulse the same output", [8, 7], sorted(order),
		))
	count = _matching_frames(runs["gi-test"], reference["gi-test"], exact=True)
	named.append(fliptronic._observation(f"T.6 GENERAL ILLUMINATION: {count} screens are pixel for pixel those of pz_f4", [8, 7]))
	count = _matching_frames(runs["single-lamps"], reference["single-lamps"], exact=True)
	named.append(fliptronic._observation(f"T.8 SINGLE LAMPS: {count} screens are pixel for pixel those of pz_f4", [8, 7]))
	named += _game_observations(runs[GAME_RUN])
	return _document(game, MACHINE_ID, runs, snapshots, named)


def build(review_root: Path) -> dict[str, dict[str, Any]]:
	pins = json.loads(SEED_PATH.read_bytes())["readings"]
	if set(pins) != set(CONVENTIONAL):
		raise ValueError("the frame readings must cover exactly the conventional ROMs")
	documents = {f"party-zone-{game}-conventional.json": build_conventional(review_root, game, pins[game]) for game in CONVENTIONAL}
	played = _load(review_root, GAME_RUN, "pz_f4")
	documents["party-zone-pz_f4-flippers-in-play.json"] = _document("pz_f4", fliptronic.MACHINE_ID, {GAME_RUN: played}, [], _game_observations(played))
	return documents


def write(review_root: Path) -> None:
	for filename, document in build(review_root).items():
		write_json(fliptronic.EVIDENCE_DIRECTORY / filename, document)


def check(review_root: Path) -> None:
	for filename, document in build(review_root).items():
		path = fliptronic.EVIDENCE_DIRECTORY / filename
		if not path.is_file() or path.read_bytes() != canonical_bytes(document):
			raise ValueError(f"Party Zone conventional-flipper evidence drift: {path}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--review-root", type=Path, default=os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"))
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--write", action="store_true")
	args = parser.parse_args()
	if args.review_root is None:
		raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT or --review-root is required")
	if args.write:
		write(Path(args.review_root))
	else:
		check(Path(args.review_root))
		print("Party Zone conventional-flipper evidence matches the retained runs.")


if __name__ == "__main__":
	main()

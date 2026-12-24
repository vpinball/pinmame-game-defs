"""Derive the compact Party Zone runtime evidence from the retained raw harness runs.

Each document reads one successful run of the pinned LibPinMAME build (a ``run.json`` under the
external review-artifacts root), checks that it ran the committed scenario, the pinned binary and
the pz_f4 ROM with built-in mechanisms disabled, and writes the derived observations beside the
other runtime evidence. A diagnostic snapshot's ``interpreted_text`` is the curator's visual reading
of that snapshot's retained DMD frame; its ``pixel_sha256`` pins the frame.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, write_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "bally.the-party-zone.1991"
GAME = "pz_f4"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "c31acf29a61c1980003f5b44f4ca3ba061ddf691df09aa4243f5253abcf22e94"
HARNESS_DIRECTORY = "the-party-zone-1991/harness-lf-scenarios"
HEAD_HARNESS_DIRECTORY = "the-party-zone-1991/harness"
LEVELS_HARNESS_DIRECTORY = "the-party-zone-1991/harness-switch-levels"
EVIDENCE_DIRECTORY = ROOT / "evidence/runtime/wpc-fliptronic"
SCENARIO_DIRECTORY = "tools/harness-scenarios/wpc-fliptronic"
FRAME_READINGS_PATH = ROOT / "tools/seeds/bally/the-party-zone-1991-frame-readings.json"
ATTRIBUTION = (
	"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are "
	"host stimuli, never ROM observations. The runner can checkpoint only segment-display text, so the DMD service-menu navigation "
	"is counted pulses; every diagnostic snapshot's interpreted_text is the curator's visual reading of its retained DMD frame, "
	"identified by its pixel SHA-256. The exact external directory manifest (built by tools/build_external_evidence_manifest.py) "
	"lists the raw trace, the copied scenario, the DMD frames and the isolated mutable state, with no ROM bytes."
)
NVRAM_NOTE = (
	"empty; the run created its own isolated PinMAME state directory, so the ROM performed its own factory reset, timed out the "
	"Captain B. Zarr head power-up test with built-in mechanisms disabled, and entered the test menu after clearing the test report"
)
IDENTIFICATION = "PARTY ZONE / 20004 REV. F-4"
IDENTIFICATION_LABEL = "Enter 2 (game identification)"


def _harness_directory(directory: str) -> str:
	return {"head-test": HEAD_HARNESS_DIRECTORY, "switch-levels": LEVELS_HARNESS_DIRECTORY}.get(directory, HARNESS_DIRECTORY)


def _command(scenario: str, extra: str) -> str:
	return (
		"python tools/run_pinmame_harness.py --library <libpinmame> --game pz_f4 --rom-path <vpinmame-roms> --work-dir <new-isolated-state> "
		f"--handle-mechanics 0 --scenario {SCENARIO_DIRECTORY}/{scenario}.json --dmd-dir <external-dmd-dir> --output <external-run.json>. "
		+ extra
	)


ROW_WIRES = {1: "BRN", 2: "RED", 3: "ORN", 4: "YEL", 5: "GRN", 6: "BLU", 7: "VIO", 8: "GRY"}
COLUMN_WIRES = {1: "BRN", 2: "RED", 3: "ORN", 4: "YEL", 5: "BLK", 6: "BLU", 7: "VIO", 8: "GRY"}

EDGE_NAMES = {
	13: "START BUTTON", 14: "PLUMB BOB TILT", 16: "HA - 1", 17: "HA - 2", 18: "HA - 3",
	21: "SLAM TILT", 23: "TICKET OPTO.", 26: "BOP - B", 27: "BOP - O", 28: "BOP - P",
	31: "BACK RAMP SWITCH", 34: "EDM QUAL. - 1", 35: "EDM QUAL. - 2", 36: "EDM QUAL. - 3", 37: "EDM QUAL. - 4", 38: "EDM QUAL. - 5",
	41: "BACK BALL POPPER", 42: "RT. BALL POPPER", 43: "LEFT JET BUMPER", 44: "RIGHT JET BUMPER", 45: "BOTTOM JET BUMP",
	51: "HEAD OPTO. - 1", 52: "HEAD OPTO. - 2", 53: "HEAD OPTO. - 3",
	54: "LEFT RETURN LANE", 55: "LEFT DRAIN", 56: "END ZONE TARGET", 57: "RT. RETURN LANE", 58: "RIGHT DRAIN",
	61: "SHOOTER LANE", 62: "LANE TO TOP", 63: "OUT OF CONTROL", 64: "TOP REBOUND", 65: "SKILL SHOT",
	66: "REQUEST", 67: "D.J. EJECT", 68: "TIME",
	71: "COTTAGE ENTRANCE", 72: "ENTER LEFT RAMP", 73: "LEFT SLING", 74: "RIGHT SLING",
	75: "OUTHOLE", 76: "TROUGH 1", 77: "TROUGH 2", 78: "TROUGH 3",
	81: "WAY", 82: "OUT", 83: "OF", 84: "CONTROL", 85: "2ND COTTAGE SW.",
}
MASKED_OPTOS = {51, 52, 53}
EDGE_COILS = {43: 11, 44: 12, 45: 13, 73: 15, 74: 16}
FLIPPER_EDGES = {
	112: ("R. FLIPPER EOS", "F1", "BLK-GRN BLK", {45, 46}),
	114: ("L. FLIPPER EOS", "F3", "BLK-BLU BLK", {47, 48}),
}
UNFITTED_FLIPPERS = (116, 118)
# T.2 names the active switches in turn: the frames cited for each held button, and what they name.
LEVEL_FRAMES = {
	None: (("no button, frame 10", "R. FLIPPER EOS / T.2 SWITCH F1 / BLK-GRN BLK"), ("no button, frame 12", "L. FLIPPER EOS / T.2 SWITCH F3 / BLK-BLU BLK")),
	112: (
		("right flipper button held, frame 1", "RIGHT FLIPPER / T.2 SWITCH 11 / WHT-BRN GRN-BRN"),
		("right flipper button held, frame 11", "HEAD OPTO. - 3 / T.2 SWITCH 53 / WHT-ORN GRN-BLK"),
		("right flipper button held, frame 14", "R. FLIPPER BUTTON / T.2 SWITCH F2 / BLU-VIO BLU"),
		("right flipper button held, frame 16", "L. FLIPPER EOS / T.2 SWITCH F3 / BLK-BLU BLK"),
	),
	114: (
		("left flipper button held, frame 1", "L. FLIPPER BUTTON / T.2 SWITCH F4 / BLU-GRY BLU"),
		("left flipper button held, frame 3", "LEFT FLIPPER / T.2 SWITCH 12 / WHT-RED GRN-BRN"),
		("left flipper button held, frame 15", "R. FLIPPER EOS / T.2 SWITCH F1 / BLK-GRN BLK"),
	),
}

T4_ORDER = tuple(range(1, 17))
T4_NAMES = {
	1: "BACK BALL POPPER", 2: "RT. BALL POPPER", 3: "D.J. MOUTH", 4: "D.J. EJECT",
	5: "DANCIN' DUMMY", 6: "COMIC MOUTH", 7: "KNOCKER", 8: "NOT USED",
	9: "OUTHOLE", 10: "BALL RELEASE", 11: "LEFT JET BUMPER", 12: "RIGHT JET BUMPER",
	13: "BOTTOM JET BUMP.", 14: "NOT USED", 15: "LEFT SLING", 16: "RIGHT SLING",
}
T4_WIRES = {
	1: "VIO-BRN VIO-YEL", 2: "VIO-RED VIO-YEL", 3: "VIO-ORN VIO-YEL", 4: "VIO-YEL VIO-YEL",
	5: "VIO-GRN VIO-YEL", 6: "VIO-BLU VIO-YEL", 7: "VIO-BLK VIO-YEL", 8: "VIO-GRY VIO-YEL",
	9: "BRN-BLK VIO-GRN", 10: "BRN-RED VIO-GRN", 11: "BRN-ORN VIO-GRN", 12: "BRN-YEL VIO-GRN",
	13: "BRN-GRN VIO-GRN", 14: "BRN-BLU VIO-GRN", 15: "BRN-VIO VIO-GRN", 16: "BRN-GRY VIO-GRN",
}

T5_ORDER = (17, 18, 19, 20, 21, 22, 25, 26, 27, 28)
T5_NAMES = {
	17: "COTTAGE FLSH. - 2", 18: "ROCKET FLSH. - 2", 19: "W.O.O.C. FLSH. - 2",
	20: "COMIC FLSH. - 2", 21: "OZONE FLSH. - 2", 22: "RT. SIDE FLSH. - 3",
	25: "BOPPERS FLASHER", 26: "LT. SIDE FLSH. - 3", 27: "TOP LT. FLSH. - 3",
	28: "D.J. FLSH. - 2",
}
T5_WIRES = {
	17: "BLK-BRN", 18: "BLK-RED", 19: "BLK-ORN", 20: "BLK-YEL", 21: "BLU-GRN",
	22: "BLU-BLK", 25: "BLU-BRN", 26: "BLU-RED", 27: "BLU-ORN", 28: "BLU-YEL",
}

GI_NAMES = {
	0: "RED ILLUM.",
	1: "LEFT PFLD ILLUM.",
	2: "RT. PFLD ILLUM.",
	3: "LOWER BACK. ILLUM.",
	4: "UPPER BACK. ILLUM.",
}
GI_WIRES = {
	0: "WHT-BRN BRN",
	1: "WHT-ORN ORN",
	2: "WHT-YEL YEL",
	3: "WHT-GRN GRN",
	4: "WHT-VIO VIO",
}
GI_SAMPLE_STEPS = {0: 4, 1: 8, 2: 12, 3: 16, 4: 20}

LAMP_ORDER = tuple(column * 10 + row for column in range(1, 9) for row in range(1, 9))
T8_NAMES = {
	11: "END ZONE", 12: "EXTRA BALL", 13: "SHOOT AGAIN", 14: "RAMP - EAT",
	15: "2X PLAYFIELD", 16: "HA - 1", 17: "HA - 2", 18: "HA - 3",
	21: "5 MILLION", 22: "BOPPERS 1 MILL.", 23: "10X PLAYFIELD", 24: "SPECIAL",
	25: "JETS = MILLION", 26: "BOP - B", 27: "BOP - O", 28: "BOP - P",
	31: "PARTY ANIMALS", 32: "PARTY MONSTERS", 33: "PARTY DUDES", 34: "EDM QUAL. - 1",
	35: "EDM QUAL. - 2", 36: "EDM QUAL. - 3", 37: "EDM QUAL. - 4", 38: "EDM QUAL. - 5",
	41: "BIG BANG", 42: "FUEL - 1", 43: "FUEL - 2", 44: "FUEL - 3",
	45: "FUEL - 4", 46: "FUEL - 5", 47: "FUEL - 6", 48: "FUEL - 7",
	51: "DANCE CONTEST", 52: "LEFT FUEL - 1", 53: "LEFT FUEL - 2", 54: "LEFT FUEL - 3",
	55: "WAY", 56: "OUT", 57: "OF", 58: "CONTROL",
	61: "REQUEST", 62: "TIME", 63: "MAKE A REQUEST", 64: "BE MERRY",
	65: "BONUS - 2X", 66: "BONUS - 4X", 67: "BONUS - 6X", 68: "BONUS - 8X",
	71: "RIGHT FUEL - 1", 72: "RIGHT FUEL - 2", 73: "RIGHT FUEL - 3", 74: "DRINK",
	75: "LEFT BOPPER", 76: "RIGHT BOPPER", 77: "BOTTOM BOPPER", 78: "CREDIT BUTTON",
	81: "LEFT END ZONE", 82: "RIGHT END ZONE", 83: "COMIC - 1", 84: "COMIC - 2",
	85: "COMIC - 3", 86: "D.J. EJECT", 87: "NOT USED", 88: "NOT USED",
}
LAMP_ROW_WIRES = {1: "BRN", 2: "BLK", 3: "ORN", 4: "YEL", 5: "GRN", 6: "BLU", 7: "VIO", 8: "GRY"}
LAMP_COLUMN_WIRES = {1: "BRN", 2: "RED", 3: "ORN", 4: "BLK", 5: "GRN", 6: "BLU", 7: "VIO", 8: "GRY"}


def _wires(address: int) -> str:
	column, row = divmod(address, 10)
	return f"WHT-{ROW_WIRES[row]} GRN-{COLUMN_WIRES[column]}"


def _sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		for chunk in iter(lambda: stream.read(1024 * 1024), b""):
			digest.update(chunk)
	return digest.hexdigest()


def _load_run(review_root: Path, directory: str, scenario: str, *, expected_mechanics: int = 0) -> dict[str, Any]:
	run_directory = review_root / _harness_directory(directory) / directory / GAME
	run_path = run_directory / "run.json"
	run = json.loads(run_path.read_bytes())
	scenario_path = ROOT / SCENARIO_DIRECTORY / f"{scenario}.json"
	if run.get("failure") is not None or run.get("game") != GAME:
		raise ValueError(f"not a successful Party Zone {GAME} run: {run_path}")
	if run.get("library_sha256") != LIBRARY_SHA256:
		raise ValueError(f"wrong pinned emulator binary: {run_path}")
	if run["scenario"]["sha256"] != _sha256(scenario_path) or _sha256(run_directory / "scenario.json") != _sha256(scenario_path):
		raise ValueError(f"scenario identity drift: {run_path}")
	if run.get("handle_mechanics") != expected_mechanics:
		raise ValueError(f"expected handle_mechanics={expected_mechanics}: {run_path}")
	run["_directory"] = run_directory
	run["_pins"] = json.loads(FRAME_READINGS_PATH.read_bytes())["runs"][directory]
	return run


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


def _risen(step: dict[str, Any], channel: str = "solenoids") -> set[int]:
	return {item["number"] for item in step["transitions"][channel] if any(item["states"])} - ({31} if channel == "solenoids" else set())


def _window(run: dict[str, Any], prefix: str, channel: str = "solenoids") -> set[int]:
	return set().union(*(_risen(step, channel) for step in run["steps"] if step["label"] == prefix or step["label"].startswith(prefix + ", frame")))


def _diagnostic(run: dict[str, Any], label: str, text: str) -> dict[str, Any]:
	snapshot = _snapshot(run, label)
	displays = [item for item in snapshot["displays"] if item["index"] == 0]
	if len(displays) != 1:
		raise ValueError(f"snapshot {label!r} must carry display 0 exactly once")
	frame = run["_directory"] / "dmd" / Path(displays[0]["artifact"].replace("\\", "/")).name
	data = frame.read_bytes()
	pixels = data[len(data) - 128 * 32:]
	if not data.startswith(b"P5\n128 32\n") or hashlib.sha256(pixels).hexdigest() != displays[0]["pixel_sha256"]:
		raise ValueError(f"retained frame for {label!r} does not carry the snapshot's pixels: {frame}")
	if displays[0]["nonzero_pixels"] == 0 or not any(pixels):
		raise ValueError(f"a reading cannot cite a blank frame: {label!r}")
	pin = run["_pins"].get(label)
	if pin is None or pin["pixel_sha256"] != displays[0]["pixel_sha256"] or pin["reading"] != text:
		raise ValueError(f"snapshot {label!r} does not carry the frame the curator read as {text!r}")
	return {
		"active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
		"display_index": 0,
		"interpreted_text": text,
		"label": label,
		"nonzero_pixels": displays[0]["nonzero_pixels"],
		"pixel_sha256": displays[0]["pixel_sha256"],
	}


def _seen(run: dict[str, Any]) -> list[int]:
	return sorted({event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"]})


def _observation(label: str, stimulus: list[int], solenoids: list[int] | None = None, **extra: Any) -> dict[str, Any]:
	record = {
		"active_solenoid_addresses": [],
		"host_stimulus_switch_addresses": stimulus,
		"input_address": stimulus[-1],
		"input_kind": "switch",
		"label": label,
		"observed_switch_addresses": [],
		"result": "observed",
		"transitioned_solenoid_addresses": solenoids or [],
	}
	record.update(extra)
	return record


def _document(directory: str, scenario: str, run: dict[str, Any], observations: dict[str, Any], command: str, *, nvram_note: str = NVRAM_NOTE) -> dict[str, Any]:
	return {
		"driver_ids": [GAME],
		"extractor": {"id": "tools/party_zone_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": command,
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
			"game": GAME,
			"observations": observations,
			"raw_runs": [
				{
					"action_count": run["scenario"]["action_count"],
					"initial_switches": run["initial_switches"],
					"name": f"pz-f4-{directory}",
					"nvram_initialization": nvram_note,
					"retained_from": f"external:pinmame-review-artifacts/{_harness_directory(directory)}/{directory}/{GAME}/run.json",
					"scenario_path": f"{SCENARIO_DIRECTORY}/{scenario}.json",
					"scenario_sha256": run["scenario"]["sha256"],
					"self_test_pulses": 0,
					"snapshot_count": len(run["snapshots"]),
					"watch_switches": run["watch_switches"],
				}
			],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": ATTRIBUTION,
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"path": f"external:pinmame-review-artifacts/{_harness_directory(directory)}/{directory}/{GAME}",
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": REVISION,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def build_edges(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "switch-edges", "pz-switch-edges")
	snapshots = [_diagnostic(run, IDENTIFICATION_LABEL, IDENTIFICATION)]
	named = []
	for address in sorted(EDGE_NAMES):
		active_level = 0 if address in MASKED_OPTOS else 1
		label = f"{address} -> {active_level}"
		text = f"{EDGE_NAMES[address]} / T.1 LAST SW {address} / {_wires(address)}"
		snapshots.append(_diagnostic(run, label, text))
		rising = _risen(_step(run, f"{address} -> 1"))
		expected = {EDGE_COILS[address]} if address in EDGE_COILS else set()
		if rising != expected:
			raise ValueError(f"public {address} fired {sorted(rising)}, expected {sorted(expected)}")
		if address in MASKED_OPTOS:
			obs = f"T.1 names {EDGE_NAMES[address]!r} on public {address} -> 0 (masked in invSw, so public 0 is raw closed) and leaves it inactive at 1"
		else:
			obs = f"T.1 names {EDGE_NAMES[address]!r} while host public {address} is 1"
			if expected:
				obs += f"; the ROM fires solenoid {EDGE_COILS[address]} on the closure"
		named.append(_observation(obs, [address], sorted(rising)))
	for address, (name, last, wires, coils) in sorted(FLIPPER_EDGES.items()):
		snapshots.append(_diagnostic(run, f"{address} -> 1", f"{name} / T.1 LAST SW {last} / {wires}"))
		rising = _risen(_step(run, f"{address} -> 1"))
		if rising != coils:
			raise ValueError(f"public {address} fired {sorted(rising)}, not {sorted(coils)}")
		named.append(_observation(
			f"T.1 with host public {address} set to 1: the ROM fires the flipper ({'/'.join(map(str, sorted(coils)))}) and names {last} ({name})",
			[address], sorted(rising),
		))
	for address in UNFITTED_FLIPPERS:
		snapshots.append(_diagnostic(run, f"{address} -> 1", "SWITCH EDGES / T.1 LAST SW F3 / BLK-BLU BLK"))
		if _risen(_step(run, f"{address} -> 1")):
			raise ValueError(f"unfitted upper flipper {address} fired a coil")
		named.append(_observation(
			f"T.1 with host public {address} set to 1: the ROM names no switch and fires no coil",
			[address],
		))
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = _command(
		"pz-switch-edges",
		"Built-in mechanisms stay disabled. Each fitted matrix switch (plus Fliptronic buttons 112/114/116/118) is driven to 1 and back to 0 "
		"in T.1 SWITCH EDGES. Unmasked matrix switches are named at public 1; masked Head Optos 51-53 (invSw[5] = 0x07) are named on the 1 -> 0 edge.",
	)
	return _document("switch-edges", "pz-switch-edges", run, observations, command)


def build_levels(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "switch-levels", "pz-switch-levels")
	snapshots = [_diagnostic(run, IDENTIFICATION_LABEL, IDENTIFICATION)]
	for frames in LEVEL_FRAMES.values():
		snapshots += [_diagnostic(run, label, text) for label, text in frames]
	named = [
		_observation("T.2 SWITCH LEVELS with no button held names both end-of-stroke switches, F1 and F3, as closed", [8]),
		_observation(
			"T.2 with host public 112 set to 1 names matrix switch 11 RIGHT FLIPPER and F2 R. FLIPPER BUTTON (BLU-VIO BLU), and passes from switch 53 to F2 without naming F1",
			[112], observed_switch_addresses=[11],
		),
		_observation("T.2 with host public 114 set to 1 names matrix switch 12 LEFT FLIPPER and F4 L. FLIPPER BUTTON (BLU-GRY BLU)", [114], observed_switch_addresses=[12]),
	]
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = _command("pz-switch-levels", "T.2 SWITCH LEVELS steps through the active switches by itself, first with no flipper button held, then with 112 and with 114 held.")
	return _document("switch-levels", "pz-switch-levels", run, observations, command)


def build_solenoids(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "solenoid-test", "pz-solenoid-test")
	snapshots = [_diagnostic(run, IDENTIFICATION_LABEL, IDENTIFICATION)]
	named = []
	for index, address in enumerate(T4_ORDER):
		neighbours = {T4_ORDER[index - 1] if index else T4_ORDER[-1], address, T4_ORDER[(index + 1) % len(T4_ORDER)]}
		window = _window(run, f"T.4 step {index}") | (set() if index else _risen(_step(run, "Enter (start T.4 SOLENOID TEST)")))
		if address not in window or not window <= neighbours:
			raise ValueError(f"T.4 step {index} pulsed {sorted(window)}, not {address}")
		# The coil name blinks, so cite the frame that shows the most of it.
		frames = [item for item in run["snapshots"] if item["label"].startswith(f"T.4 step {index}, frame ")]
		frame = max(frames, key=lambda item: item["displays"][0]["nonzero_pixels"])["label"]
		snapshots.append(_diagnostic(run, frame, f"{T4_NAMES[address]} / T.4 {address:02d} REPEAT / {T4_WIRES[address]}"))
		named.append(_observation(
			f"T.4 SOLENOID TEST selects public {address} ({T4_NAMES[address]}, {T4_WIRES[address]}): the ROM pulses it repeatedly",
			[7] if index else [8], [address],
		))
	if 1 not in _window(run, "T.4 step 16"):
		raise ValueError("T.4 must wrap to 1 after solenoid 16")
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = _command(
		"pz-solenoid-test",
		"Each Up press selects the next solenoid in T.4 SOLENOID TEST. The test sweeps 1-16 (naming 8 and 14 NOT USED) and wraps to 1.",
	)
	return _document("solenoid-test", "pz-solenoid-test", run, observations, command)


def build_flashers(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "flasher-test", "pz-flasher-test")
	snapshots = [_diagnostic(run, IDENTIFICATION_LABEL, IDENTIFICATION)]
	named = []
	for index, address in enumerate(T5_ORDER):
		neighbours = {T5_ORDER[index - 1] if index else T5_ORDER[-1], address, T5_ORDER[(index + 1) % len(T5_ORDER)]}
		window = _window(run, f"T.5 step {index}") | (set() if index else _risen(_step(run, "Enter (start T.5 FLASHER TEST)")))
		if address not in window or not window <= neighbours:
			raise ValueError(f"T.5 step {index} pulsed {sorted(window)}, not {address}")
		frame = f"T.5 step {index}, frame 1"
		snapshots.append(_diagnostic(run, frame, f"{T5_NAMES[address]} / T.5 {address} REPEAT / {T5_WIRES[address]} RED-WHT"))
		named.append(_observation(
			f"T.5 FLASHER TEST selects public {address} ({T5_NAMES[address]}, {T5_WIRES[address]} RED-WHT): the ROM pulses it repeatedly",
			[7] if index else [8], [address],
		))
	if 17 not in _window(run, "T.5 step 10"):
		raise ValueError("T.5 must wrap to 17")
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = _command(
		"pz-flasher-test",
		"Each Up press selects the next flasher in T.5 FLASHER TEST. The test sweeps 17-22 and 25-28 (skipping head-motor lines 23 and 24) and wraps to 17.",
	)
	return _document("flasher-test", "pz-flasher-test", run, observations, command)


def build_gi(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "gi-test", "pz-gi-test")
	snapshots = [_diagnostic(run, IDENTIFICATION_LABEL, IDENTIFICATION)]
	if set(_snapshot(run, "T.6 step 0, frame 2")["active_gis"]) != {0, 1, 2, 3, 4}:
		raise ValueError("T.6 must light every string during ALL ILLUMINATION")
	snapshots.append(_diagnostic(run, "T.6 step 0, frame 2", "ALL ILLUMINATION / T.6 BRIGHT=3 RUN"))
	named = []
	for string, step_idx in sorted(GI_SAMPLE_STEPS.items()):
		label = f"T.6 step {step_idx}, frame 2"
		active = set(_snapshot(run, label)["active_gis"])
		if active != {string}:
			raise ValueError(f"T.6 step {step_idx} lit {sorted(active)}, not string {string}")
		snapshots.append(_diagnostic(run, label, f"{GI_NAMES[string]} / T.6 BRIGHT=3 RUN / {GI_WIRES[string]}"))
		named.append(_observation(
			f"T.6 GENERAL ILLUMINATION lights public GI {string} alone and names it {GI_NAMES[string]} ({GI_WIRES[string]})",
			[7],
		))
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = _command(
		"pz-gi-test",
		"T.6 GENERAL ILLUMINATION cycles ALL ILLUMINATION and each individual GI circuit 0-4 in turn, proving that public GI 0 is RED ILLUM. (WHT-BRN/BRN) and GI 1 is LEFT PFLD ILLUM. (WHT-ORN/ORN).",
	)
	return _document("gi-test", "pz-gi-test", run, observations, command)


def build_lamps(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "single-lamps", "pz-single-lamps")
	snapshots = [_diagnostic(run, IDENTIFICATION_LABEL, IDENTIFICATION)]
	named = []
	for index, address in enumerate(LAMP_ORDER):
		first = "Enter (start T.8 SINGLE LAMPS)" if index == 0 else f"T.8 step {index}"
		labels = [first, f"T.8 step {index}, frame 1", f"T.8 step {index}, frame 2"]
		shown = set().union(*(set(_snapshot(run, label)["active_lamps"]) for label in labels))
		frames = set().union(*(_risen(_step(run, label), "lamps") for label in labels[1:]))
		lit = shown | frames
		if lit != {address}:
			raise ValueError(f"T.8 step {index} lit {sorted(lit)}, not {address}")
		best = max(labels, key=lambda label: _snapshot(run, label)["displays"][0]["nonzero_pixels"])
		column, row = divmod(address, 10)
		text = f"{T8_NAMES[address]} / T.8 {address} LAMP {address} / RED-{LAMP_ROW_WIRES[row]} YEL-{LAMP_COLUMN_WIRES[column]}"
		snapshots.append(_diagnostic(run, best, text))
		named.append(_observation(f"T.8 SINGLE LAMPS lights public lamp {address} alone and names it {T8_NAMES[address]}", [7] if index else [8]))
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = _command(
		"pz-single-lamps",
		"Each Up press selects the next lamp in matrix order 11-88. Every step lights exactly that public lamp and names it (including BONUS - 2X..8X at 65-68 and NOT USED at 87-88).",
	)
	return _document("single-lamps", "pz-single-lamps", run, observations, command)


T12_STEPS = (
	(1, 1, "000", "CLOSED", (1, 1, 1)),
	(2, 2, "110", "CLOSED", (1, 0, 0)),
	(3, 3, "111", "CLOSED", (0, 0, 0)),
	(4, 4, "011", "OPEN", (0, 0, 1)),
	(5, 5, "001", "CLOSED", (0, 1, 1)),
	(6, 6, "101", "CLOSED", (0, 1, 0)),
	(7, 0, "100", "CLOSED", (1, 1, 0)),
)


def build_head(review_root: Path) -> dict[str, Any]:
	run = _load_run(review_root, "head-test", "pz-head-test", expected_mechanics=1)
	snapshots = [
		_diagnostic(run, "Enter 1 (game identification)", IDENTIFICATION),
		_diagnostic(run, "Down (T.12 HEAD TEST)", "TEST MENU / T.12 HEAD TEST"),
	]
	named = []
	for step_num, pos, optos, mouth, pub in T12_STEPS:
		label = f"T.12 step {step_num}"
		snap = _snapshot(run, label)
		sw = {x["number"]: x["state"] for x in snap["watched_switches"] if x["number"] in (51, 52, 53)}
		if (sw.get(51), sw.get(52), sw.get(53)) != pub:
			raise ValueError(f"{label} public (51,52,53) = {(sw.get(51), sw.get(52), sw.get(53))}, expected {pub}")
		snapshots.append(_diagnostic(run, label, f"POSITION {pos} / OPTOS {optos} {optos} / MOUTH {mouth} STOPPED"))
		named.append(_observation(
			f"T.12 HEAD TEST position {pos}: ROM expects and reads OPTOS {optos} (raw Opto3,Opto2,Opto1), public (51,52,53)={pub}, mouth {mouth}",
			[7],
		))
	observations = {"diagnostic_snapshots": snapshots, "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	command = (
		"python tools/run_pinmame_harness.py --library <libpinmame> --game pz_f4 --rom-path <vpinmame-roms> --work-dir <new-isolated-state> "
		f"--handle-mechanics 1 --scenario {SCENARIO_DIRECTORY}/pz-head-test.json --dmd-dir <external-dmd-dir> --output <external-run.json>. "
		"Built-in head mechanics enabled (--handle-mechanics 1) so pz_handleMech answers Sol 23/24 and T.12 HEAD TEST steps through all 7 positions (0-6) with zero errors."
	)
	head_nvram_note = (
		"empty; the run created its own isolated PinMAME state directory with built-in head mechanics enabled (--handle-mechanics 1), "
		"so the ROM performed its factory reset, passed the head power-up test with no test report, and entered T.12 HEAD TEST"
	)
	return _document("head-test", "pz-head-test", run, observations, command, nvram_note=head_nvram_note)


BUILDERS = {
	"party-zone-pz_f4-switch-edges.json": ("switch-edges", build_edges),
	"party-zone-pz_f4-switch-levels.json": ("switch-levels", build_levels),
	"party-zone-pz_f4-solenoid-test.json": ("solenoid-test", build_solenoids),
	"party-zone-pz_f4-flasher-test.json": ("flasher-test", build_flashers),
	"party-zone-pz_f4-gi-test.json": ("gi-test", build_gi),
	"party-zone-pz_f4-single-lamps.json": ("single-lamps", build_lamps),
	"party-zone-pz_f4-head-test.json": ("head-test", build_head),
}


def build(review_root: Path) -> dict[str, dict[str, Any]]:
	documents: dict[str, dict[str, Any]] = {}
	pins = json.loads(FRAME_READINGS_PATH.read_bytes())["runs"]
	if set(pins) != {directory for directory, _ in BUILDERS.values()}:
		raise ValueError("the frame readings must cover exactly the documented runs")
	for filename, (directory, builder) in BUILDERS.items():
		document = builder(review_root)
		cited = {item["label"] for item in document["runtime"]["observations"]["diagnostic_snapshots"]}
		if cited != set(pins[directory]):
			raise ValueError(f"{directory}: the cited frames differ from the pinned readings: {sorted(set(pins[directory]) ^ cited)}")
		run_directory = review_root / _harness_directory(directory) / directory / GAME
		run_sha = _sha256(run_directory / "run.json")
		manifest_sha = _sha256(run_directory / "manifest.json")
		document["runtime"]["raw_runs"][0]["sha256"] = run_sha
		document["source"]["sha256"] = run_sha
		document["source"]["attribution"] += f" Exact external directory manifest {GAME}/manifest.json SHA-256 {manifest_sha}."
		documents[filename] = document
	return documents


def write(review_root: Path) -> None:
	for filename, document in build(review_root).items():
		write_json(EVIDENCE_DIRECTORY / filename, document)


def check(review_root: Path) -> None:
	for filename, document in build(review_root).items():
		path = EVIDENCE_DIRECTORY / filename
		if not path.is_file() or path.read_bytes() != canonical_bytes(document):
			raise ValueError(f"Party Zone compact runtime evidence drift: {path}")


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
	if args.write:
		write(root)
	else:
		check(root)
		print("Party Zone compact runtime evidence matches the retained runs.")


if __name__ == "__main__":
	main()

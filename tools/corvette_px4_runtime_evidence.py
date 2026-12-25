"""Derive the compact runtime evidence of Corvette's PX-4 prototype firmware from the retained raw harness runs.

The runs drive the prototype ROM through the service tests that ``corvette_runtime_evidence`` reads for the parent driver. Six of them
use the same scenarios. The two that open T.16 and T.17 have their own, because this firmware's test menu has no T.15. The tool checks
that every test names the same devices and drives the same public addresses as the parent does, writes the wires the firmware prints,
and pins each reading to its frame.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import canonical_bytes, write_json
from build_external_evidence_manifest import check_manifest
import corvette_runtime_evidence as parent
from corvette_runtime_evidence import _changed, _diagnostics, _named_coils, _observation, _risen, _seen, _sha256, _snapshot, _step

ROOT = Path(__file__).resolve().parents[1]
GAME = "corv_px4"
HARNESS_DIRECTORY = "corvette-1994/harness-px4"
FRAME_SEED_PATH = ROOT / "tools/seeds/bally/corvette-1994-px4-frames.json"
IDENTIFICATION = "CORVETTE / 50036 REV. PX-4"
# The set the runs loaded: the archive's own program and speech ROMs, and the L-1 sound ROM that pinned corv.c names for this driver.
ROM_FILES = {
	"u6-px4.rom": "95acd51ce3721b43cbdf3a83d4b509b10c979eca8bfdc137c2fc7ee01293363d",
	"su2-sl1.rom": "dfcc945cb4cf7544a17d5f9e01a65833d4c8cc451a43b845d2fdfd6468842f6e",
}
ROM_ARCHIVE_SHA256 = "fb84a80283395777f5d197a5faaa0e26f97a292eb8dcd250dec3e86c0d6692a7"
ROM_NOTE = (
	" The library's corv_px4 archive lacks su2-sl1.rom, the L-1 sound ROM that pinned corv.c names for this driver, so the runs loaded a set of the "
	"archive's own files and that ROM from the library's corv_la1 archive. SHA-256: "
	+ ", ".join(f"{name} {digest}" for name, digest in ROM_FILES.items()) + "."
)
COMMAND = (
	"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game corv_px4 --rom-path <completed-corv_px4-set> "
	"--work-dir <new-isolated-state> --handle-mechanics {mech} --scenario {scenario} --dmd-dir <external-dmd-dir> --output <external-run.json>. "
)

# T.1 prints this second wire colour for the Fliptronic column, where the parent prints ORN.
FLIPPER_SECOND_WIRE = "BLK"
# T.4: the parent prints RED-BRN as the power wire of the Route 66 kickout.
T4_NAMES = {**parent.T4_NAMES, 8: ("ROUTE 66 KICKOUT", "VIO-GRY RED-BLK")}
# The clear frame of four items whose later frame the display had already dimmed.
T4_LABELS = {3: "T.4 Up 2", 13: "T.4 Up 11", 14: "T.4 Up 12", 15: "T.4 Up 13"}
T12_WIRES = {
	1: "BLU-VIO BLU-YEL", 2: "ORN-GRN BLU-YEL", 3: "BLU-GRY GRY-YEL", 4: "ORN-BLU GRY-YEL", 7: "BLK-BLU GRY-YEL", 8: "ORN-GRY GRY-YEL",
}
ENGINE_READINGS = {
	"Up (T.14)": "TEST MENU / T.14 LAMP ROW/COL.",
	"Up (T.16)": "TEST MENU / T.16 ZR1-LT5 TEST",
	"Enter (start T.16, SELF TEST)": "ZR1-LT5 TEST / POSITION 230 / LEFT --- [ ] [x] --- RIGHT / SELF TEST",
	"SELF TEST 4": "ZR1-LT5 TEST / POSITION 80 / LEFT --- [ ] [ ] --- RIGHT / SELF TEST",
	"SELF TEST 5": "ZR1-LT5 TEST / POSITION 74 / LEFT 63 [ ] [ ] --- RIGHT / SELF TEST",
	"SELF TEST 10": "ZR1-LT5 TEST / POSITION 136 / LEFT 63 [ ] [ ] 192 RIGHT / SELF TEST",
	"SELF TEST 11": "ZR1-LT5 TEST / POSITION 127 / LEFT 63 [ ] [ ] 192 RIGHT / SELF TEST (finished)",
	"ENGINE CENTER 3": "ZR1-LT5 TEST / POSITION 63 / LEFT 63 [x] [ ] 192 RIGHT / ENGINE LEFT",
}
RACE_READINGS = {
	"SELF TEST 5": "RACE TEST / LEFT: START [ ] POS [x] 112 / RIGHT: START [x] POS [ ] 1 / SELF TEST",
	"SELF TEST 12": "RACE TEST / LEFT: START [ ] POS [ ] 670 / RIGHT: START [ ] POS [x] 503 / SELF TEST",
	"SELF TEST 18": "RACE TEST / LEFT: START [x] POS [ ] 0 / RIGHT: START [x] POS [ ] 0 / SELF TEST (finished)",
	"Enter held (LEFT FORWARD)": "RACE TEST / LEFT: START [ ] POS [x] 266 / RIGHT: START [x] POS [ ] 0 / LEFT FORWARD",
	"LEFT FORWARD 2": "RACE TEST / LEFT: START [ ] POS [ ] 417 / RIGHT: START [x] POS [ ] 0 / LEFT FORWARD",
}


def _load_run(directory: Path, scenario: str, mechanics: int) -> dict[str, Any]:
	run_path = directory / "run.json"
	run = json.loads(run_path.read_bytes())
	scenario_path = ROOT / parent.SCENARIO_DIRECTORY / f"{scenario}.json"
	if run.get("failure") is not None or run.get("game") != GAME:
		raise ValueError(f"not a successful Corvette {GAME} run: {run_path}")
	if run.get("library_sha256") != parent.LIBRARY_SHA256 or run.get("handle_mechanics") != mechanics:
		raise ValueError(f"wrong pinned emulator binary or mechanism mask: {run_path}")
	if run["scenario"]["sha256"] != _sha256(scenario_path) or _sha256(directory / "scenario.json") != _sha256(scenario_path):
		raise ValueError(f"scenario identity drift: {run_path}")
	run["_directory"] = directory
	return run


def _base() -> dict[str, str]:
	return {parent.IDENTIFICATION_LABEL: IDENTIFICATION}


def _edge_reading(address: int, level: int) -> str:
	reading = parent._edge_reading(address, level)
	return reading.removesuffix("ORN") + FLIPPER_SECOND_WIRE if " LAST SW F" in reading else reading


# --- Builders ------------------------------------------------------------------------------------------
def build_edges(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = _base()
	for address in parent.SWEPT:
		for level in (1, 0):
			readings[f"{address} -> {level}"] = _edge_reading(address, level)
		risen = _named_coils(_step(run, f"{address} -> 1"))
		expected = parent.FLIPPER_FIRES.get(address) or ({parent.SWITCH_FIRES[address][0]} if address in parent.SWITCH_FIRES else set())
		if risen != expected:
			raise ValueError(f"T.1 at public {address} published {sorted(risen)}, expected {sorted(expected)}")
	named = [
		_observation(
			"T.1 names every matrix address with the parent firmware's name and wires, 25-28 as the four optional gears and 53, 54, 73, 74 and 85 as NOT USED",
			[address for address in parent.SWEPT if address < 111], set(),
		),
		_observation("T.1 fires the sling and jet coils 9-13 for 61-65, as the parent firmware does", sorted(parent.SWITCH_FIRES), {coil for coil, _ in parent.SWITCH_FIRES.values()}),
		_observation(
			"T.1 names the flipper opto positions F1, F3 and F7 as the parent firmware does and fires the same flippers for 112, 114, 116 and 118; it prints BLK as the second "
			"wire colour of all of them, where the parent prints ORN", sorted(parent.FLIPPER_FIRES), set().union(*parent.FLIPPER_FIRES.values()),
		),
	]
	observations = {
		"diagnostic_snapshots": _diagnostics(run, readings, frozenset(f"{address} -> 1" for address in parent.SWEPT)),
		"named_action_observations": named, "solenoid_addresses_seen": _seen(run),
	}
	return observations, "Built-in mechanisms stay disabled. Each set_switch holds one public level for 1.5 s; the snapshot after it records the ROM's T.1 display."


def _walk(run: dict[str, Any], order: tuple[int, ...], steps: Callable[[int], list[str]], test: str) -> None:
	"""Each item pulses its own address, and nothing but its neighbours' pulses reaches the steps around it."""
	for index, address in enumerate(order, start=1):
		risen = set().union(*(_named_coils(_step(run, label)) for label in steps(index)))
		around = {order[index - 2] if index > 1 else address, address, order[index % len(order)]}
		if address not in risen or not risen <= around:
			raise ValueError(f"{test} item {index} ({address}) published {sorted(risen)}")


def build_solenoids(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = _base()
	named = []
	last = len(parent.T4_ORDER)
	_walk(run, parent.T4_ORDER, lambda index: (["Enter (start T.4)"] if index == 1 else [f"T.4 Up {index - 1}", f"T.4 after Up {index - 1}"]) + [f"T.4 Up {index}"], "T.4")
	for index, address in enumerate(parent.T4_ORDER, start=1):
		name, wires = T4_NAMES[address]
		label = T4_LABELS.get(address) or ("Enter (start T.4)" if index == 1 else f"T.4 after Up {index - 1}")
		readings[label] = f"{name} / T.4 {address:02d} REPEAT / {wires}"
		named.append(_observation(f"T.4 SOLENOID TEST item {index} selects {address:02d} ({name}, {wires}): the ROM pulses public {address} repeatedly", [8 if index == 1 else 7], {address}))
	if 1 not in _named_coils(_step(run, f"T.4 Up {last}")):
		raise ValueError("T.4 must wrap to solenoid 1 after 34")
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "The test walks 1-5, 7-19, 33 and 34 and wraps to 1, as the parent firmware does. A press's transition can fall into the step after it."


def build_flashers(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = _base()
	named = []
	_walk(run, parent.T5_ORDER, lambda index: ["Enter (start T.5)" if index == 1 else f"T.5 Up {index - 1}"] + [f"T.5 item {index} frame {frame}" for frame in range(6)], "T.5")
	for index, address in enumerate(parent.T5_ORDER, start=1):
		name, wires = parent.T5_NAMES[address]
		readings[f"T.5 item {index} frame {parent.T5_FRAME.get(index, 1)}"] = f"{name} / T.5 {address} REPEAT / {wires}"
		named.append(_observation(f"T.5 FLASHER TEST item {index} selects {address} ({name}, {wires}): the ROM pulses it repeatedly", [8 if index == 1 else 7], {address}))
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "The test walks 20-28 with the parent firmware's names and wires."


def build_flippers(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = _base()
	named = []
	for position, (number, name, _, published) in enumerate(parent.T12_ORDER, start=1):
		wires = T12_WIRES[number]
		readings[parent.T12_LABELS[number]] = f"{name} / T.12 {number:02d} REPEAT / {wires}"
		risen = set().union(*(_named_coils(_step(run, label)) for label in (["Enter (start T.12)"] if position == 1 else [f"T.12 Up {position - 1}", f"T.12 after Up {position - 1}"])))
		if risen != published:
			raise ValueError(f"T.12 item {number} published {sorted(risen)}, not {sorted(published)}")
		named.append(_observation(f"T.12 FLIPPER COIL TEST item {number:02d} {name} ({wires}) drives public {', '.join(map(str, sorted(published)))}", [8 if position == 1 else 7], risen))
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "The test walks the parent firmware's six items and drives the same public addresses; it prints other wire colours for all six."


def build_gi(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = _base()
	named = []
	for channel, label, text, presses in parent.GI_STRINGS:
		readings[label] = text
		changed = [_changed(_step(run, f"T.6 Up {press}"), "gis") for press in presses]
		if set().union(*changed) != {channel}:
			raise ValueError(f"T.6 {text} must dim public GI {channel} alone, saw {changed}")
		named.append(_observation(f"T.6 {text.split(' / ')[0]} ({text.split(' / ')[-1]}): Up steps the brightness of public GI {channel} alone", [7], set()))
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "T.6 stop mode steps each string in turn with the parent firmware's names and wires."


def build_lamps(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = _base()
	for step, address in enumerate(parent.MATRIX_LAMPS, start=1):
		readings["T.8 Up 64 (held)" if step == 1 else f"T.8 Up {step - 1} (held)"] = parent._lamp_reading(step, address)
		labels = ["Enter (start T.8)" if step == 1 else f"T.8 Up {step - 1}"] + ([f"T.8 Up {step}"] if step < 64 else [])
		risen = set().union(*(_risen(_step(run, label), "lamps") for label in labels))
		index = step - 1
		if address not in risen or not risen <= {parent.MATRIX_LAMPS[position % 64] for position in (index - 1, index, index + 1)}:
			raise ValueError(f"T.8 step {step} must light public lamp {address}, saw {sorted(risen)}")
	named = [_observation("T.8 SINGLE LAMPS TEST lights public lamps 11-88 one at a time in matrix order with the parent firmware's names and wires, and wraps to lamp 11", [7], set())]
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "Each Up press, held 0.4 s, selects the next lamp; the frame taken while it is held is read (lamp 11 from the wrap-around press)."


def build_engine(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = {**_base(), **ENGINE_READINGS}
	started = _named_coils(_step(run, "Enter (start T.16, SELF TEST)"))
	moving = set().union(*(_changed(_step(run, f"SELF TEST {index}"), "solenoids") for index in range(1, 11)))
	if 51 not in started or not started <= {51, 52, 53} or moving != {52, 53}:
		raise ValueError(f"T.16 must raise 51 and toggle 52 and 53, saw {sorted(started)} and {sorted(moving)}")
	if any(51 not in _snapshot(run, label)["active_solenoids"] for label in [f"SELF TEST {index}" for index in range(1, 13)] + ["ENGINE CENTER 3"]):
		raise ValueError("public 51 must stay on through the engine tests")
	named = [
		_observation("The test menu steps from T.14 to T.16: this firmware has no T.15, and T.16 is ZR1-LT5 TEST as in the parent", [7], set()),
		_observation("T.16 ZR1-LT5 TEST raises public 51 and keeps it on; the SELF TEST finds FULL LEFT (71) at 63 and FULL RIGHT (72) at 192 and parks the engine at 127, toggling public 52 and 53 while it moves", [8], {51, 52, 53}),
	]
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "PinMAME's built-in engine model (mechanism bit 2) closes 71 below register value 64 and 72 above 191."


def build_race(run: dict[str, Any]) -> tuple[dict[str, Any], str]:
	readings = {**_base(), **RACE_READINGS}
	moved = set().union(*(_changed(_step(run, label), "solenoids") for label in ["Enter (start T.17, SELF TEST)"] + [f"SELF TEST {index}" for index in range(1, 25)])) - parent.BACKGROUND
	forward = _named_coils(_step(run, "Enter held (LEFT FORWARD)"))
	if moved != {17, 18, 19} or forward != {17, 18}:
		raise ValueError(f"the race test must drive 17, 18 and 19, and LEFT FORWARD 17 and 18, saw {sorted(moved)} and {sorted(forward)}")
	named = [
		_observation("T.17 RACE TEST SELF TEST drives the left car with 17 and 18 and the right car with 17 and 19, counts their encoders (55, 56) and returns both to their start optos (51, 52)", [8], {17, 18, 19}),
		_observation("Holding Enter on LEFT FORWARD raises 17 and 18 together", [8], forward),
	]
	observations = {"diagnostic_snapshots": _diagnostics(run, readings), "named_action_observations": named, "solenoid_addresses_seen": _seen(run)}
	return observations, "PinMAME's built-in race-car models (mechanism bits 0 and 1) hold each car's start switch at home and pulse its encoder while its enable is on."


Builder = Callable[[dict[str, Any]], tuple[dict[str, Any], str]]
RUNS: dict[str, tuple[str, int, Builder]] = {
	"corvette-corv_px4-switch-edges.json": ("cv-switch-edges", 0, build_edges),
	"corvette-corv_px4-solenoid-test.json": ("cv-solenoid-test", 7, build_solenoids),
	"corvette-corv_px4-flasher-test.json": ("cv-flasher-test", 7, build_flashers),
	"corvette-corv_px4-flipper-coil-test.json": ("cv-flipper-coil-test", 7, build_flippers),
	"corvette-corv_px4-gi-test.json": ("cv-gi-test", 7, build_gi),
	"corvette-corv_px4-single-lamps.json": ("cv-single-lamps", 7, build_lamps),
	"corvette-corv_px4-engine-test.json": ("cv-px4-engine-test", 7, build_engine),
	"corvette-corv_px4-race-test.json": ("cv-px4-race-test", 7, build_race),
}


def _readings(observations: dict[str, Any]) -> dict[str, dict[str, str]]:
	return {item["label"]: {"pixel_sha256": item["pixel_sha256"], "reading": item["interpreted_text"]} for item in observations["diagnostic_snapshots"]}


def _check_pinned_frames(filename: str, observations: dict[str, Any]) -> None:
	pinned, read = json.loads(FRAME_SEED_PATH.read_bytes())[filename], _readings(observations)
	if read != pinned:
		changed = sorted(label for label in set(read) | set(pinned) if read.get(label) != pinned.get(label))
		raise ValueError(f"{filename}: readings or frames differ from the pinned seed at {changed[:5]}")


def observe(review_root: Path, filename: str) -> tuple[dict[str, Any], dict[str, Any], str]:
	scenario, mechanics, builder = RUNS[filename]
	run = _load_run(review_root / HARNESS_DIRECTORY / scenario, scenario, mechanics)
	return run, *builder(run)


def build(review_root: Path) -> dict[str, dict[str, Any]]:
	documents: dict[str, dict[str, Any]] = {}
	for filename, (scenario, mechanics, _) in RUNS.items():
		path = review_root / HARNESS_DIRECTORY / scenario
		check_manifest(path, GAME)
		run, observations, command = observe(review_root, filename)
		_check_pinned_frames(filename, observations)
		document = parent._document(filename.removeprefix("corvette-").removesuffix(".json"), scenario, scenario, mechanics, run, observations, "")
		run_sha, manifest_sha = _sha256(path / "run.json"), _sha256(path / "manifest.json")
		external = f"external:pinmame-review-artifacts/{HARNESS_DIRECTORY}/{scenario}"
		document["driver_ids"] = [GAME]
		document["extractor"]["id"] = "tools/corvette_px4_runtime_evidence.py"
		document["runtime"] |= {
			"command_template": COMMAND.format(mech=mechanics, scenario=f"{parent.SCENARIO_DIRECTORY}/{scenario}.json") + command,
			"game": GAME, "rom_archive_sha256": ROM_ARCHIVE_SHA256,
		}
		document["runtime"]["raw_runs"][0] |= {"retained_from": f"{external}/run.json", "sha256": run_sha}
		document["source"] |= {
			"path": external, "sha256": run_sha,
			"attribution": parent.ATTRIBUTION + ROM_NOTE + f" Exact external directory manifest {scenario}/manifest.json SHA-256 {manifest_sha}.",
		}
		documents[filename] = document
	return documents


def write(review_root: Path) -> None:
	for filename, document in build(review_root).items():
		write_json(parent.EVIDENCE_DIRECTORY / filename, document)


def check(review_root: Path) -> None:
	for filename, document in build(review_root).items():
		path = parent.EVIDENCE_DIRECTORY / filename
		if not path.is_file() or path.read_bytes() != canonical_bytes(document):
			raise ValueError(f"Corvette compact runtime evidence drift: {path}")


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
		print("Corvette PX-4 compact runtime evidence matches the retained runs.")


if __name__ == "__main__":
	main()

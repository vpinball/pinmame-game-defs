"""Derive the ROM evidence of The Simpsons (Data East 1990) from the retained service walks and game runs of both ROMs.

Names come from the raw segments that a display shows for most of a probe, never from a switch value read back
after a host write. Every reading has to be the same in all four walks, or nothing is written. Of a step of the
game run, the coils are kept that came on in that step of all four runs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from typing import Any
import zipfile

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "data-east.the-simpsons.1990"
FOLDER = f"{MACHINE_ID}/runs-20270101"
FOLDER_MANIFEST = "056dd187d6973975e1ff0d0b592c1891edea36717956a593a6a3faf58d95f2f9"
SCENARIOS = {
	"walk": ("tools/harness-scenarios/data-east/simp-service-walk.json", "cfbec7d26025f22b2bfc8555a0908c4fe37fc067975589d3168ab5af42a93458"),
	"game": ("tools/harness-scenarios/data-east/simp-game.json", "5be53e468f35d89cdce9494769c7f7d4955b3de48b11dccefbf4c0521c4f8fc4"),
}
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
RUNS = {
	"simp_a27": {
		"a27-walk-1": "fb034ad1150c3bdc2abd3285099ef72e8780b00183c9436769aa216f0993b66d", "a27-walk-2": "0dcbb60514958ddc740c1a3b6cecf5bfd919ac486d8c120daef2c51ca67c038d",
		"a27-game-1": "a94e3f60b230df91bdf04efc0a5c89836a6fc464c201f394c4d0003d758c7a6b", "a27-game-2": "12e0adf75495fcf201c542a4e2d5a31f25645084f20308ea87778d316f3d09c6",
	},
	"simp_a20": {
		"a20-walk-1": "fbac7a10a07e8a7d256abc13f468987aee092bb5bd471090eb9276cc93e228fd", "a20-walk-2": "a711bffc8722312bd5f21448838404a17f934f2f985f46a87e5db6d3333158a8",
		"a20-game-1": "b3fdebbcc2bbe02a027033ff674501c9917bd66f625d4144cf483280ef70cb9d", "a20-game-2": "33093a9cb3a4e3383464ff3a361bfdbd6f6a78482b9c5c6b4dfe1d1e8f1985b7",
	},
}
_SOUND = {"simpf5.rom": (131072, "b116a23db956a3dd9fc138ec25af250885ba4ef5"), "simpf6.rom": (131072, "e7bc3291cb88bf70010865f64496a3ca393257e7"), "simpf7.rom": (32768, "3b96e05f797dd0dc0d4d52544ed995d477991a9f")}
ROMS = {
	"simp_a27": ("97f04f10e9fff96abf6aafa16ef7b14230ff5d1e8ed3ccd76a43c739e34e80a1", {"simpb5.2-7": (16384, "2a19e2340d119e8813df27a9455aefb599c20a61"), "simpc5.2-7": (32768, "8d11063712dd718ff8badc29586c700208e7442c"), **_SOUND}),
	"simp_a20": ("6aa57120b693ac0b2f6332c2ac16dd47dcc76df77a4401354b62a72a5c516a75", {"simpa2-0.b5": (16384, "f3eae2ed45caca97a1eb53d847366c52ea68bbee"), "simpa2-0.c5": (32768, "d8171a5c083eb8bffa61353b74db6b3ebab96923"), **_SOUND}),
}
OUTPUTS = {"simp_a27": Path("evidence/runtime/data-east/the-simpsons-1990-simp-a27.json"), "simp_a20": Path("evidence/runtime/data-east/the-simpsons-1990-simp-a20.json")}
# The Select Coil test's own order; each A drive is followed by the B drive behind the same transistor, and 5B has no load.
COILS = {"1A": 1, "1B": 25, "2A": 2, "2B": 26, "3A": 3, "3B": 27, "4A": 4, "4B": 28, "5A": 5, "6A": 6, "6B": 30, "7A": 7, "7B": 31, "8A": 8, "8B": 32, **{str(n): n for n in (9, *range(11, 23))}}
# The test light shows blink outputs 1-9 and 12-15 and switch relays 10 and 11, so that only these tell what a step fires.
ACTUATORS = frozenset({16, *range(17, 24), *range(25, 33), *range(45, 49)})
FLIPPERS = {15: 84, 16: 82}


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def decoded(text: str, segments: list[int]) -> str:
	"""The harness text with the two digits that its font lacks."""
	if len(text) != len(segments):
		raise ValueError("display text and segments differ in length")
	return "".join({0x0006: "1", 0x0867: "9"}.get(segment, char) if char == "?" else char for char, segment in zip(text, segments))


def digits(text: str) -> str:
	return text.strip().replace("O", "0").replace("S", "5")


def shown(run: dict[str, Any], start: float, end: float) -> dict[str, Any]:
	"""The two rows that stand longest between two times, which have to stand for half a second."""
	rows: dict[int, tuple[str, tuple[int, ...]] | None] = {0: None, 1: None}
	stood: Counter[Any] = Counter()
	since = start
	for event in run["events"]:
		if event["event"] != "display" or event["index"] not in rows:
			continue
		if event["time_s"] > end:
			break
		if event["time_s"] > start:
			stood[rows[0], rows[1]] += event["time_s"] - since
			since = event["time_s"]
		rows[event["index"]] = (decoded(event["text"], event["segments"]), tuple(event["segments"]))
	stood[rows[0], rows[1]] += end - since
	(name, code), dwell = stood.most_common(1)[0]
	if dwell < 0.5 or name is None or code is None:
		raise ValueError(f"no steady display between {start} and {end}")
	return {"name": name[0], "name_segments": list(name[1]), "code": code[0], "code_segments": list(code[1])}


def walk(run: dict[str, Any]) -> dict[str, dict[int, dict[str, Any]]]:
	"""The names and wire codes of the three tests, by public address."""
	steps, windows, previous = {step["label"]: step for step in run["steps"]}, {}, 0.0
	shots = {}
	for shot in run["snapshots"]:
		windows[shot["label"]], shots[shot["label"]] = (previous, shot["time_s"]), shot
		previous = shot["time_s"]
	out: dict[str, dict[int, dict[str, Any]]] = {"switch_test": {}, "lamp_test": {}, "coil_test": {}}
	side = {15: "left", 16: "right"}
	first = None
	for number in range(1, 65):
		label = f"hold the {side[number]} flipper key in Switch Test" if number in FLIPPERS else f"close matrix switch {number} in Switch Test"
		reference = next(text for text in windows if text.startswith("reference switch") and text.endswith(f"before probe {number} (held)"))
		if steps[label]["switch"] != FLIPPERS.get(number, number):
			raise ValueError(f"another switch was pulsed: {label}")
		item, before = shown(run, *windows[label + " (held)"]), shown(run, *windows[reference])
		if int(digits(item["code"][14:])) != number or int(digits(before["code"][14:])) != (3 if number == 1 else 1):
			raise ValueError(f"switch {number}: the display names another switch")
		first = first or before
		out["switch_test"][number] = item
	if first != out["switch_test"][3]:
		raise ValueError("the reference reading of switch 3 differs from its probe")
	for label, shot in shots.items():
		if not (label.startswith("Start step") and label.endswith("Single Lamp test")):
			continue
		item = shown(run, *windows[label])
		number = int(digits(item["code"][14:]))
		if shot["active_lamps"] != [number]:
			raise ValueError(f"lamp {number}: the test does not light it alone")
		if out["lamp_test"].setdefault(number, item) != item:
			raise ValueError(f"lamp {number}: two readings differ")
	for label in shots:
		if "Select Coil" not in label or not label.endswith("(held)"):
			continue
		select = next((text for text in windows if text.startswith("right flipper key step " + label.split(" step ")[1].split(" ")[0] + " ")), None)
		item = shown(run, *windows[select]) if select else None
		if item is None:
			continue
		number = COILS[digits(item["code"][13:]) if item["code"][15] not in "AB" else digits(item["code"][14]) + item["code"][15]]
		step = steps[label.removesuffix(" (held)")]
		on = {entry["number"] for entry in step["transitions"]["solenoids"] if 1 in entry["states"]}
		if on - {10} != {number} or (number > 24) != (10 in on):
			raise ValueError(f"coil {number}: the test switched {sorted(on)} on")
		if out["coil_test"].setdefault(number, item) != item:
			raise ValueError(f"coil {number}: two readings differ")
	if sorted(out["lamp_test"]) != list(range(1, 65)) or sorted(out["coil_test"]) != sorted(COILS.values()):
		raise ValueError("a test was not stepped through completely")
	return {test: dict(sorted(items.items())) for test, items in out.items()}


def game(run: dict[str, Any]) -> list[tuple[str, int | None, list[int]]]:
	"""Each step of a game run: its label, the switch the host moved, and the coils that came on."""
	out = []
	for step in run["steps"]:
		out.append((step["label"], step.get("switch"), sorted({entry["number"] for entry in (step.get("transitions") or {}).get("solenoids", []) if 1 in entry["states"]} & ACTUATORS)))
	return out


def load(review_root: Path, driver: str, name: str) -> dict[str, Any]:
	path = review_root / FOLDER / name / "run.json"
	scenario = SCENARIOS[name.split("-")[1]]
	if digest(path) != RUNS[driver][name]:
		raise ValueError(f"run changed: {name}")
	run = json.loads(path.read_bytes())
	if (run["failure"], run["game"], run["library_sha256"], run["scenario"]["sha256"], run["handle_mechanics"], run["switch_converter"]) != (None, driver, LIBRARY, scenario[1], 0, "sequential"):
		raise ValueError(f"run of another kind: {name}")
	if run["initial_switches"] or run["pulses"] or any(event["event"] == "key" for event in run["events"]):
		raise ValueError(f"run with other inputs: {name}")
	return run


def check_roms(driver: str, library: Path) -> None:
	archive, members = ROMS[driver]
	path = library / f"{driver}.zip"
	if digest(path) != archive:
		raise ValueError(f"another ROM archive: {path.name}")
	with zipfile.ZipFile(path) as package:
		if {item.filename: (item.file_size, hashlib.sha1(package.read(item)).hexdigest()) for item in package.infolist()} != members:
			raise ValueError(f"other ROM files: {path.name}")


def frames(test: str, readings: dict[int, dict[str, Any]], name: str) -> list[dict[str, Any]]:
	return [{"snapshot_label": f"{name}, {test.replace('_', ' ')}, address {number}", "display_index": index, "segments": item[key + "_segments"], "decoded_segment_positions": [i for i, v in enumerate(item[key + "_segments"]) if v],
		"interpreted_text": item[key], "diagnostic_address": number} for number, item in readings.items() for index, key in enumerate(("name", "code"))]


def document(driver: str, runs: dict[str, dict[str, Any]], readings: dict[str, dict[int, dict[str, Any]]], steps: list[tuple[str, int | None, list[int]]]) -> dict[str, Any]:
	scenarios = {name: SCENARIOS[name.split("-")[1]] for name in runs}
	walk_name, second_walk, game_name, second_game = runs
	tests = [
		("switch_test", "Switch Test: every switch held closed once, each after a reference closure of another switch", sorted({*range(1, 15), *range(17, 65), 82, 84})),
		("lamp_test", "Single Lamp test: every lamp lit alone while the display names it", [3]),
		("coil_test", "Select Coil test: every drive fired with the Start button while the display names it", [3, 82]),
	]
	named = [{"label": label, "input_kind": "switch", "input_address": inputs[0], "host_stimulus_switch_addresses": inputs, "observed_switch_addresses": [], "display_responses": frames(test, readings[test], walk_name), "result": "observed"} for test, label, inputs in tests]
	played = [{"label": label, "input_kind": "switch", "input_address": switch, "host_stimulus_switch_addresses": [switch], "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} if switch is not None else
		{"label": label, "input_kind": "key", "input_name": "none, the run waits", "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} for label, switch, on in steps]
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_the_simpsons_1990_runtime_evidence.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"external:pinmame-review-artifacts/{FOLDER}", "sha256": FOLDER_MANIFEST,
			"manifest_algorithm": "tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; exclude only manifest.json/manifest.sha256",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Recorded with the pinned PinMAME and the ROM archives of the project's ROM library. ROM bytes are not included."},
		"driver_ids": [driver], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": driver, "rom_archive_sha256": ROMS[driver][0], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY, "built_from_revision": REVISION},
			"raw_runs": [{"name": name, "sha256": RUNS[driver][name], "scenario_path": scenarios[name][0], "scenario_sha256": scenarios[name][1], "action_count": run["scenario"]["action_count"], "watch_switches": run["watch_switches"],
				"self_test_pulses": sum(step["pulses"] for step in run["steps"] if step["type"] == "pulse_until_display"), "nvram_initialization": "a new, empty state directory", "boot_wait_s": 6.0, "snapshot_count": len(run["snapshots"]),
				"retained_from": f"{FOLDER}/{name}/run.json"} for name, run in runs.items()],
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned pinmame64.dll> --game " + driver + " --rom-path <ROM library> --work-dir <new state directory> --scenario <scenario_path> --boot-wait 6 --output <run.json>",
			"observations": {"service_language": "English", "runs": {
				walk_name: {
					"diagnostic_checkpoints": [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]} for step in runs[walk_name]["steps"] if step["type"] == "pulse_until_display"],
					"named_action_observations": named,
					"limitation": "A switch value that the host writes is stimulus, not an observation. Each reading is the pair of rows that stands longest during its probe. The ROM's font shares the glyphs of O and 0 and of S and 5. An output that a test switches is named by the ROM, which says nothing about quantity, place or polarity.",
				},
				second_walk: {"note": f"Every name, wire code and segment is the same as in {walk_name}, and in the walks of the other ROM."},
				game_name: {"named_action_observations": played, "limitation": "Listed are the coils, the game-on signal 23 and the flipper states 45-48 that came on in this step of all four game runs, two of each ROM. The light shows use the flash drives and both relays all the time; the raw runs hold every transition. The host plays the balls by moving the ball switches, so that the order of the closures is the scenario's, and only the ROM's answers are observed."},
				second_game: {"note": f"The same steps as {game_name}, whose list names the coils that came on in both and in the two runs of the other ROM."},
			}},
		},
	}


def build(review_root: Path, rom_library: Path | None) -> dict[str, dict[str, Any]]:
	if check_manifest(review_root / FOLDER, "simp_a27") != FOLDER_MANIFEST:
		raise ValueError("the folder of the runs changed")
	for path, value in SCENARIOS.values():
		if digest(ROOT / path) != value:
			raise ValueError(f"scenario changed: {path}")
	runs = {driver: {name: load(review_root, driver, name) for name in names} for driver, names in RUNS.items()}
	if rom_library is not None:
		for driver in ROMS:
			check_roms(driver, rom_library)
	walks = [walk(run) for group in runs.values() for name, run in group.items() if "-walk-" in name]
	games = [game(run) for group in runs.values() for name, run in group.items() if "-game-" in name]
	if any(item != walks[0] for item in walks[1:]) or any([step[:2] for step in item] != [step[:2] for step in games[0]] for item in games[1:]):
		raise ValueError("the runs disagree")
	played = [(steps[0][0], steps[0][1], sorted(set.intersection(*(set(step[2]) for step in steps)))) for steps in zip(*games)]
	return {driver: document(driver, group, walks[0], played) for driver, group in runs.items()}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("review_root", type=Path)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	library = os.environ.get("PINMAME_ROM_LIBRARY_ROOT")
	for driver, data in build(args.review_root, Path(library) if library else None).items():
		path, content = ROOT / OUTPUTS[driver], canonical_bytes(data)
		if not args.check:
			path.write_bytes(content)
		elif path.read_bytes() != content:
			raise SystemExit(f"{OUTPUTS[driver]} differs from the retained runs")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

"""Derive the ROM evidence of Teenage Mutant Ninja Turtles (Data East 1991) from the retained runs of three ROM sets.

Names come from the held frames of the 128x16 display, read with the font of ``data_east_dmd16_harness``, never from a
switch value read back after a host write. Every reading has to be the same in both walks of a ROM set, and the sets may
differ only where ``PATCHED`` says so. Of a step of the game run, the coils are kept that came on in that step of all six runs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from typing import Any
import zipfile

from build_external_evidence_manifest import check_manifest
from data_east_dmd16_harness import HEIGHT, WIDTH, read_rows
from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "data-east.teenage-mutant-ninja-turtles.1991"
FOLDER = f"{MACHINE_ID}/runs-20270101"
FOLDER_MANIFEST = "612d7d22d4c21d34116f5fcebcee0713198c86f801d1b70d975b5cf2a286e5c4"
SCENARIOS = {
	"walk": ("tools/harness-scenarios/data-east/tmnt-service-walk.json", "150d1054c62900435dfd75f9ce26b4b5b6c2b8aa8627ce5ae814e8c865c2c4d7"),
	"game": ("tools/harness-scenarios/data-east/tmnt-game.json", "a490e5d8a1ee0d918d8f073b29fbe6476fded662941518fb757fd63109e564ee"),
}
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
RUNS = {
	"tmnt_104": {
		"104-walk-1": "b979190d8f9c3e18478850daa8ef345cd149bb2fd35e2d44a8cfdebf370f618b", "104-walk-2": "7d9f5bc0bae3ab50985fd0076a1cbe7db01ff05dbb17d1211e8649295cabcabe",
		"104-game-2": "382a7b1f581da599192acdda7fa363736f6ed0d62c9f45c54e9f79a792a7a0f8", "104-game-3": "6ce01f40f5095dea2694e7e7f1e8d0f47ef31c82c1c87fff04796670d496136f",
	},
	"tmnt_103": {
		"103-walk-1": "1f8772664e5bd947bb14fdd465e8c0fc447c9cedb9341745afdc564c1a90dbaf", "103-walk-2": "31af0071adaf22863032729de913b4a05c6eb70618bcd610796d27cf284c6e78",
		"103-game-1": "c1a603d3daee51a31a6dd9ba376ed7840a961c0a4879a8d1aa224b3511e044c6", "103-game-2": "dbe14ff4896e1fb9016e26032dbfdab45bc75883e7fbd625cfdcd7130dba954e",
	},
	"tmnt_200": {
		"200-walk-1": "7a39d24ebe5d8e192037bc322424ff15f8a519ce2d8f9a5b713b555ba49e2349", "200-walk-2": "f1716f651a25b936edbef9f3441b831e747c6a432514d1e42280c3d2122a5623",
		"200-game-1": "0533ced8092988a1d14fc2a0f6691f802a6217c85a2bfb9816cef29eebc0d5bd", "200-game-2": "131e6ea89086516fe11704f15241222de1801b41b430d4ef3d1e47474c678c15",
	},
}
# The first game run of 1.04 stopped: the ball that the ROM was to serve came later than the 20 seconds that the scenario waits.
STOPPED = {"104-game-1": "c710a12851e916746916dfce28bf130ca6aea75d5e437b02da5f9bf71bd6b058"}
ROMS = {
	"tmnt_104": ("bd2e8fe13cffd2bb1928d89a0dd6ce4a6260aafeb0bbae0ad518067ed7240d3b", {"tmntb5a.104": (16384, "5e67fde49f6e7d5d563645df9036d5691be076cf"), "tmntc5a.104": (32768, "41cf815c1f3d117efe0ddd14ad84076dcb80318a"), "tmntdsp.104": (65536, "713df7820d024db3406f5e171f62a53e34474f70"), "tmntf4.rom": (131072, "bbe8797fe1622cb8f0842c4d7159760fed080880"), "tmntf6.rom": (131072, "65766cb47791ec0a2243015d487f1156a2819fe6"), "tmntf7.rom": (32768, "e7b02a656c67a0d866020a60ee90e30bef77f67f")}),
	"tmnt_103": ("f50211de6a14733d8df40545fac3a508372e1d881ce7858aeb710c443cd7a789", {"tmntb5.103": (16384, "062bbc93de0f8bb1921da4d756a13923f23cf5d9"), "tmntc5.103": (32768, "cb94041017c0856f1e15de05c70369cb4f8756cd"), "tmntdsp.104": (65536, "713df7820d024db3406f5e171f62a53e34474f70"), "tmntf4.rom": (131072, "bbe8797fe1622cb8f0842c4d7159760fed080880"), "tmntf6.rom": (131072, "65766cb47791ec0a2243015d487f1156a2819fe6"), "tmntf7.rom": (32768, "e7b02a656c67a0d866020a60ee90e30bef77f67f")}),
	"tmnt_200": ("d50f95e37c480fd0c96084d8823394afa56a56b65108b91d873b3bde20d0fab9", {"tmntb5a.200": (16384, "31eb194c919425ea643207fc59bf6101b235e507"), "tmntc5a.200": (32768, "8c2cfac72442ac3e6ae3c8584c96c461a2b19210"), "tmntdsp.200": (65536, "0d95527c2848662b48044a6dc2f68e6e4ce52056"), "ReadMe-TMNT200.txt": (5318, "ed6a9a8c1e8b5b32db68a55e662801eb11d25522")}),
}
OUTPUTS = {driver: Path(f"evidence/runtime/data-east/teenage-mutant-ninja-turtles-1991-{driver.replace('_', '-')}.json") for driver in RUNS}
# The Coil Test's own order; each A drive is followed by the B drive behind the same transistor, and it wraps after the last.
COILS = {**{f"{n}{side}": n + 24 * (side == "B") for n in range(1, 9) for side in "AB"}, **{str(n): n for n in (9, *range(11, 23))}}
# The ticket dispenser's step switches nothing on.
SILENT = {15}
# What the unofficial set 200 names otherwise.
PATCHED = {("lamp_test", 42), ("lamp_test", 53), ("lamp_test", 54), ("lamp_test", 62), ("coil_test", 5), ("coil_test", 12), ("coil_test", 22)}
# The light shows use the flash drives and both relays all the time, so that only these tell what a step fires.
ACTUATORS = frozenset({*range(1, 9), *range(16, 24), *range(45, 49)})
FLIPPERS = {15: 84, 16: 82}


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def digits(text: str) -> str:
	return text.replace("O", "0")


def frame(run: dict[str, Any], folder: Path, label: str) -> dict[str, Any]:
	"""The two rows of text of a snapshot, whose picture has to be the one that the run recorded."""
	[shot] = [item for item in run["snapshots"] if item["label"] == label]
	[shown] = shot["displays"]
	content = (folder / "dmd" / re.split(r"[\\/]", shown["artifact"])[-1]).read_bytes()
	head = b"P5\n%d %d\n255\n" % (WIDTH, HEIGHT)
	if not content.startswith(head) or len(content) != len(head) + WIDTH * HEIGHT:
		raise ValueError(f"{label}: not a 128x16 picture")
	name, code = read_rows(content[len(head):], 255)
	return {"name": name, "code": code, "pixel_sha256": hashlib.sha256(content[len(head):]).hexdigest(), "active_lamps": shot["active_lamps"], "on": shot["active_solenoids"]}


def walk(run: dict[str, Any], folder: Path) -> dict[str, dict[int, dict[str, Any]]]:
	"""The names and wire codes of the three tests, by public address."""
	steps = {step["label"]: step for step in run["steps"]}
	out: dict[str, dict[int, dict[str, Any]]] = {"switch_test": {}, "lamp_test": {}, "coil_test": {}}

	def keep(test: str, number: int, item: dict[str, Any], heading: str) -> None:
		if not item["name"].startswith(heading):
			raise ValueError(f"{test} {number}: another screen")
		item = {"name": item["name"].removeprefix(heading).strip(), "code": item["code"], "pixel_sha256": item["pixel_sha256"], "on": item["on"]}
		if out[test].setdefault(number, item) != item:
			raise ValueError(f"{test} {number}: two readings differ")

	for number in range(1, 65):
		label = f"hold the {'left' if number == 15 else 'right'} flipper key in Switch Test" if number in FLIPPERS else f"close matrix switch {number} in Switch Test"
		item = frame(run, folder, label + " (held)")
		if steps[label]["switch"] != FLIPPERS.get(number, number):
			raise ValueError(f"another switch was pulsed: {label}")
		if number == 9:
			# The screen was caught while it changed; only the words USED and the wires can be read.
			item["name"] = "SW:"
		elif int(digits(item["code"][-2:])) != number:
			raise ValueError(f"switch {number}: the display names another switch")
		keep("switch_test", number, item, "SW:")
	for step in range(1, 66):
		item = frame(run, folder, f"Start step {step} in the Lamp Test")
		number = int(digits(item["code"][-2:]))
		if item["active_lamps"] != [number]:
			raise ValueError(f"lamp {number}: the test does not light it alone")
		keep("lamp_test", number, item, "LAMP:")
	for step in range(1, 32):
		label = f"hold Start on Coil Test step {step}"
		item = frame(run, folder, label + " (held)")
		number = COILS[digits(item["code"].rsplit(" ", 1)[1])]
		on = {entry["number"] for entry in steps[label]["transitions"]["solenoids"] if 1 in entry["states"]}
		if on - {10} != (set() if number in SILENT else {number}) or (number > 24 or number in (9, 12, 13, 14)) != (10 in on):
			raise ValueError(f"coil {number}: the test switched {sorted(on)} on")
		keep("coil_test", number, item, "COIL:")
	if sorted(out["lamp_test"]) != list(range(1, 65)) or sorted(out["coil_test"]) != sorted(COILS.values()):
		raise ValueError("a test was not stepped through completely")
	return {test: dict(sorted(items.items())) for test, items in out.items()}


def game(run: dict[str, Any]) -> list[tuple[str, int | None, list[int]]]:
	"""Each step of a game run: its label, the switch the host moved, and the coils that came on."""
	return [(step["label"], step.get("switch"), sorted({entry["number"] for entry in (step.get("transitions") or {}).get("solenoids", []) if 1 in entry["states"]} & ACTUATORS)) for step in run["steps"]]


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


def snapshots(readings: dict[str, dict[int, dict[str, Any]]]) -> list[dict[str, Any]]:
	return [{"label": f"{test.replace('_', ' ')}, address {number}", "display_index": 0, "pixel_sha256": item["pixel_sha256"], "interpreted_text": f"{item['name']} | {item['code']}", "active_solenoid_addresses": item["on"]} for test, items in readings.items() for number, item in items.items()]


def document(driver: str, runs: dict[str, dict[str, Any]], readings: dict[str, dict[int, dict[str, Any]]], steps: list[tuple[str, int | None, list[int]]]) -> dict[str, Any]:
	scenarios = {name: SCENARIOS[name.split("-")[1]] for name in runs}
	walk_name, second_walk, game_name, second_game = runs
	tests = [
		("Switch Test: every switch held closed once; with none closed the test shows NONE", sorted({*range(1, 15), *range(17, 65), 82, 84})),
		("Lamp Test: every lamp lit alone while the display names it", [3]),
		("Coil Test: every drive fired with the Start button while the display names it", [3, 82]),
	]
	named = [{"label": label, "input_kind": "switch", "input_address": inputs[0], "host_stimulus_switch_addresses": inputs, "observed_switch_addresses": [], "result": "observed"} for label, inputs in tests]
	played = [{"label": label, "input_kind": "switch", "input_address": switch, "host_stimulus_switch_addresses": [switch], "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} if switch is not None else
		{"label": label, "input_kind": "key", "input_name": "none, the run waits", "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} for label, switch, on in steps]
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_teenage_mutant_ninja_turtles_1991_runtime_evidence.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"external:pinmame-review-artifacts/{FOLDER}", "sha256": FOLDER_MANIFEST,
			"manifest_algorithm": "tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; exclude only manifest.json/manifest.sha256",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Recorded with the pinned PinMAME and the ROM archives of the project's ROM library. ROM bytes are not included."},
		"driver_ids": [driver], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": driver, "rom_archive_sha256": ROMS[driver][0], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY, "built_from_revision": REVISION},
			"raw_runs": [{"name": name, "sha256": RUNS[driver][name], "scenario_path": scenarios[name][0], "scenario_sha256": scenarios[name][1], "action_count": run["scenario"]["action_count"], "watch_switches": run["watch_switches"],
				"self_test_pulses": sum(step["pulses"] for step in run["steps"] if step["type"] == "pulse_until_display"), "nvram_initialization": "a new, empty state directory", "boot_wait_s": 6.0, "snapshot_count": len(run["snapshots"]),
				"retained_from": f"{FOLDER}/{name}/run.json"} for name, run in runs.items()],
			"command_template": "python -B tools/data_east_dmd16_harness.py --library <pinned pinmame64.dll> --game " + driver + " --rom-path <ROM library> --work-dir <new state directory> --scenario <scenario_path> --boot-wait 6 --output <run.json>",
			"observations": {"service_language": "English", "diagnostic_snapshots": snapshots(readings), "runs": {
				walk_name: {
					"diagnostic_checkpoints": [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]} for step in runs[walk_name]["steps"] if step["type"] == "pulse_until_display"],
					"named_action_observations": named,
					"limitation": "A switch value that the host writes is stimulus, not an observation. The readings are the diagnostic snapshots, each the retained frame of the held probe, the upper row before the bar and the lower row after it. The ROM's font has one glyph for O and 0, read as O. A name that the display cuts off ends with ? where a letter is not whole. The screen of switch 9 was caught while it changed, so that its name is left out. An output that a test switches is named by the ROM, which says nothing about quantity, place or polarity.",
				},
				second_walk: {"note": f"Every name and wire code is the same as in {walk_name}."},
				game_name: {"named_action_observations": played, "limitation": "Listed are the coils, the game-on signal 23 and the flipper states 45-48 that came on in this step of all six game runs, two of each ROM set. The light shows use the flash drives and both relays all the time; the raw runs hold every transition. The host plays the balls by moving the ball switches, so that the order of the closures is the scenario's, and only the ROM's answers are observed."
					+ (" An earlier run, 104-game-1, stopped because a ball was served later than the scenario waited; it is retained and not used." if driver == "tmnt_104" else "")},
				second_game: {"note": f"The same steps as {game_name}, whose list names the coils that came on in both and in the four runs of the other ROM sets."},
			}},
		},
	}


def build(review_root: Path, rom_library: Path | None) -> dict[str, dict[str, Any]]:
	if check_manifest(review_root / FOLDER, "tmnt_104") != FOLDER_MANIFEST:
		raise ValueError("the folder of the runs changed")
	for path, value in SCENARIOS.values():
		if digest(ROOT / path) != value:
			raise ValueError(f"scenario changed: {path}")
	for name, value in STOPPED.items():
		if digest(review_root / FOLDER / name / "run.json") != value or not json.loads((review_root / FOLDER / name / "run.json").read_bytes())["failure"]:
			raise ValueError(f"the stopped run changed: {name}")
	runs = {driver: {name: load(review_root, driver, name) for name in names} for driver, names in RUNS.items()}
	if rom_library is not None:
		for driver in ROMS:
			check_roms(driver, rom_library)
	walks = {}
	for driver, group in runs.items():
		first, second = (walk(run, review_root / FOLDER / name) for name, run in group.items() if "-walk-" in name)
		if any(first[test][number][key] != item[key] for test in second for number, item in second[test].items() for key in ("name", "code")):
			raise ValueError(f"the walks of {driver} disagree")
		walks[driver] = first
	base = walks["tmnt_104"]
	for driver, item in walks.items():
		other = {(test, number) for test in base for number in base[test] if (base[test][number]["name"], base[test][number]["code"]) != (item[test][number]["name"], item[test][number]["code"])}
		if other != (PATCHED if driver == "tmnt_200" else set()):
			raise ValueError(f"{driver} names other addresses in its own way: {sorted(other)}")
	games = [game(run) for group in runs.values() for name, run in group.items() if "-game-" in name]
	if any([step[:2] for step in item] != [step[:2] for step in games[0]] for item in games[1:]):
		raise ValueError("the runs disagree")
	played = [(steps[0][0], steps[0][1], sorted(set.intersection(*(set(step[2]) for step in steps)))) for steps in zip(*games)]
	return {driver: document(driver, group, walks[driver], played) for driver, group in runs.items()}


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

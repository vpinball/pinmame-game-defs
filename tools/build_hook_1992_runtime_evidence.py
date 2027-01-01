"""Derive the ROM evidence of Hook (Data East 1992) from the retained runs of three ROM sets.

Names come from the held frames of the 128x16 display, read with the font of ``data_east_dmd16_harness``, never from a
switch value read back after a host write. Every reading has to be the same in both walks of a ROM set, and the three
sets have to agree. Of a step of the game run, of the run with
the kickers and of the run into multiball, the coils are kept that came on in that step of all six runs. How long after a
switch a coil follows, and which holes of the skill shot were lit, is measured in every run. Of port B of the PIA at 11B,
outputs 37 to 44, every run has to show the same picture: the chase lights on 37 to 39, nothing on 40 to 43, coins on 44.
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
MACHINE_ID = "data-east.hook.1992"
FOLDER = f"{MACHINE_ID}/runs-20270101"
FOLDER_MANIFEST = "8bd60102976825f963b2f97412a90c4506f759deb1336ab082fa92b8e45995e8"
SCENARIOS = {
	"walk": ("tools/harness-scenarios/data-east/hook-service-walk.json", "9d0832fa96f9aa55b2a41ee03cbbb5e2e45d262626e77067c529a63709c971bd"),
	"game": ("tools/harness-scenarios/data-east/hook-game.json", "a646f3009144b8939379e6f1f2fccb38735d7ed835d6b64a2173c1f0d899aa41"),
	"multiball": ("tools/harness-scenarios/data-east/hook-multiball.json", "f3992c6ee13042a3447c2dbd422cc9b22e3fb7533a91877633122d61d883ef17"),
	"kickers": ("tools/harness-scenarios/data-east/hook-kickers.json", "2c8afe9c5c7cb28593fa66331f8a76e169e870ae3413a6ecfc7535d64bbd9fd8"),
}
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
RUNS = {
	"hook_408": {
		"408-walk-1": "9d2ad2ae450d38284a2d164fea7892634ec13359dd5c6d46e480bf5ec2f47bcb", "408-walk-2": "c2f0a73a78052728eacfdad17c070b39d756b0663bbde93705c142ef160912cc",
		"408-game-1": "8f208b31ca72c9167b3207192f625eaebbfe9124e66c74595239fb7563f43ae1", "408-game-2": "99fa7a525715df7a98615e5311a6e3d6556ffea5e13f547d7c4c0733ed288c1f",
		"408-kickers-1": "7865906574f9dc810f50e287efa3570333f4de7c3ba4527ffb8958d7e54f3cf3", "408-kickers-2": "b705fee43f3df816f16302b67cbe4db25c47d7e1648a7797f84cfa4c3673df4b",
		"408-multiball-1": "6f02a183d4a9a37c331cb774d0ac3927dbbda357841c46e4da62988cf254e315", "408-multiball-2": "e4be4fccaeac7ad5a47047aedab480551f853fa9bcd4b25e7fed655c5207a537",
	},
	"hook_404": {
		"404-walk-1": "59859e7107f84c2e3ed9bac60308a0e95ac4edf44b15b3f25d61dac8c795617e", "404-walk-2": "375f791c76f4359ea61ebe587aff78face354e60efc7b899e08d70d350bf22aa",
		"404-game-1": "7076bbfc5e7f7b0d291b0b1c73e156bcd4891da837e3baddb402da1f41c6f97f", "404-game-2": "3982c1967e6e499fb289616ba29f2bae67e23babd1cc4f84347200b386499896",
		"404-kickers-1": "7f5099f43006665e822eb88cf514f49045174bcaa0e844871056e4a6198e1cd4", "404-kickers-2": "00f1fc770ab46900352d0991c6073e74f2f24eba905f414f805edc749e6e79c0",
		"404-multiball-1": "09ce15cf0029a63d6fb3b3e421d2febce4f7f1fa4fd8dd40cd0b21a804f4f149", "404-multiball-2": "60be79e3cd34ba6e9c3a66ff8cfd03787dd6cb9264cd298c0d845dce30cb29b2",
	},
	"hook_401": {
		"401-walk-1": "2d68d2d5c1bfde9636c8684e201b67b7211254fb92cf98e38d05906e506ac8a3", "401-walk-2": "fd655c4c085289d1e8f237563542594c019ddc8533c4faa26bb1975f5a278f0f",
		"401-game-1": "b7bfb5debf9927d5e6d18895b9492e8d57001c41c22ca3724bc9838ac9ccbcc1", "401-game-2": "77606112b71e243ea353239f6d4a2bbd6f69d190a7beb7ee236cc728b50a79b6",
		"401-kickers-1": "7fad7cf48a6e811c987cd8268094af67287f0fd1775ab9d965c47800dd813733", "401-kickers-2": "576d55811257224174b7a967a257c3536d906dbc2b8301c0953b632f24babd7d",
		"401-multiball-1": "056cf29b3cd48448981fb9d184f8813f57662c060f8a9e9050aa85531a84f08d", "401-multiball-2": "ff5783c98c7e1df4022157ebcdcef5dc32c2e517217a183f4a941941392865c9",
	},
}
ROMS = {
	"hook_408": ("4b308a86f9c753319ba6e6494d3f228a3f254f0d2f1e59711bbb430dda71f581", {"hokcpua.408": (65536, "ce6228fd9ab4b6c774e128d291f50695746da358"), "hokdspa.401": (131072, "d1ca41ce417f1772fe4da1eb37077f924b66ad36"), "hook-voi.u17": (262144, "bffc66df542e06dedddaa403b5513446d9d6fc8c"), "hook-voi.u21": (262144, "ff51c2007132a1310ac53b5ab2a4af7d0ab15948"), "hooksnd.u7": (32768, "a4b2084f32e52a596547384906281d04424332fc")}),
	"hook_404": ("66c6a69a57ac14bbf4dccf3abe33056711e667f53da2fc953738799c6416ac84", {"hokcpua.404": (65536, "4e8f5f4376418fbac782065c602da82acab06ef3"), "hokdspa.401": (131072, "d1ca41ce417f1772fe4da1eb37077f924b66ad36"), "hook-voi.u17": (262144, "bffc66df542e06dedddaa403b5513446d9d6fc8c"), "hook-voi.u21": (262144, "ff51c2007132a1310ac53b5ab2a4af7d0ab15948"), "hooksnd.u7": (32768, "a4b2084f32e52a596547384906281d04424332fc")}),
	"hook_401": ("2f7672be333c4cf8c8133a0cbdc05807bc2b05d08368537847cad99f4be3802b", {"hokcpua.401": (65536, "a8063765db947b059eadaad6654ed0c5cad9198d"), "hokdspa.401": (131072, "d1ca41ce417f1772fe4da1eb37077f924b66ad36"), "hook-voi.u17": (262144, "bffc66df542e06dedddaa403b5513446d9d6fc8c"), "hook-voi.u21": (262144, "ff51c2007132a1310ac53b5ab2a4af7d0ab15948"), "hooksnd.u7": (32768, "a4b2084f32e52a596547384906281d04424332fc")}),
}
OUTPUTS = {driver: Path(f"evidence/runtime/data-east/hook-1992-{driver.replace('_', '-')}.json") for driver in RUNS}
# The Coil Test's own order; each A drive is followed by the B drive behind the same transistor, and it wraps after the last.
COILS = {**{f"{n}{side}": n + 24 * (side == "B") for n in range(1, 9) for side in "AB"}, **{str(n): n for n in (9, *range(11, 23))}}
# The ticket dispenser's step switches nothing on.
SILENT = {7}
# The light shows use the flash drives and both relays all the time, so that only these tell what a step fires.
ACTUATORS = frozenset({*range(1, 9), *range(15, 24), *range(45, 49)})
FLIPPERS = {15: 84, 16: 82}
# Port B: the lines of the chase lights with the outputs that copy them, the lines that only the reset sets, and the coin line.
CHASE, RESET_ONLY, COIN = {37: 51, 38: 52, 39: 53}, range(40, 44), 44
RUNNING_LIGHTS = "hold Start on the running lights"
COIN_SWITCHES = {4, 5, 6}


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
		# A picture is caught at any moment of the pulse, so that only what the display shows has to repeat.
		if any(out[test].setdefault(number, item)[key] != item[key] for key in ("name", "code", "pixel_sha256")):
			raise ValueError(f"{test} {number}: two readings differ")

	for number in range(1, 65):
		label = f"hold the {'left' if number == 15 else 'right'} flipper key in Switch Test" if number in FLIPPERS else f"close matrix switch {number} in Switch Test"
		item = frame(run, folder, label + " (held)")
		if steps[label]["switch"] != FLIPPERS.get(number, number):
			raise ValueError(f"another switch was pulsed: {label}")
		if int(digits(item["code"][-2:])) != number:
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
		number = COILS[digits(item["code"].rsplit(" ", 1)[1]).removeprefix("#").lstrip("0")]
		on = {entry["number"] for entry in steps[label]["transitions"]["solenoids"] if 1 in entry["states"]}
		if on - {10} != (set() if number in SILENT else {number}) or (number > 24 or number in (9, 12, 13, 14)) != (10 in on):
			raise ValueError(f"coil {number}: the test switched {sorted(on)} on")
		keep("coil_test", number, item, "")
	if sorted(out["lamp_test"]) != list(range(1, 65)) or sorted(out["coil_test"]) != sorted(COILS.values()):
		raise ValueError("a test was not stepped through completely")
	return {test: dict(sorted(items.items())) for test, items in out.items()}


# The ROM chooses the lit hole for the third ball, and it was not the rear one in every run.
RELABELLED = {"the third ball falls through the rear hole, which is lit, onto switch 29": "the third ball falls through the rear hole onto switch 29"}
HOLES = range(25, 31)


def game(run: dict[str, Any]) -> list[tuple[str, int | None, list[int]]]:
	"""Each step of a game run: its label, the switch the host moved, and the coils that came on."""
	return [(RELABELLED.get(step["label"], step["label"]), step.get("switch"), sorted({entry["number"] for entry in (step.get("transitions") or {}).get("solenoids", []) if 1 in entry["states"]} & ACTUATORS)) for step in run["steps"]]


def timings(runs: dict[str, dict[str, Any]]) -> list[tuple[str, int | None, list[int]]]:
	"""What the ROM answers to a switch and after how many seconds, over every run of the kind: label, switch, outputs."""
	found: dict[tuple[str, int, tuple[int, ...]], list[float]] = {}
	out: list[tuple[str, int | None, list[int]]] = []
	lit: dict[tuple[str, tuple[int, ...]], int] = {}

	def closed(run: dict[str, Any], number: int) -> list[float]:
		return [event["time_s"] for event in run["events"] if event["event"] == "switch" and event["number"] == number and event["state"] == 1]

	def answer(run: dict[str, Any], what: str, switch: int, start: float, *outputs: int) -> float:
		times = [next(event["time_s"] for event in run["events"] if event["event"] == "solenoid" and event["number"] == output and event["state"] == 1 and event["time_s"] > start) - start for output in outputs]
		found.setdefault((what, switch, outputs), []).extend(times)
		return times[0]

	def holes(run: dict[str, Any], ball: str, start: float) -> tuple[int, ...]:
		blinking = tuple(lamp for lamp in HOLES if sum(event["event"] == "lamp" and event["number"] == lamp and start - 1 < event["time_s"] < start for event in run["events"]) >= 4)
		lit[ball, blinking] = lit.get((ball, blinking), 0) + 1
		return blinking

	for name, run in sorted(runs.items()):
		answer(run, "the start button", 3, closed(run, 3)[0], 23, 2)
		if "-kickers-" in name:
			for what, switch, output in (("single-ball play: the upper switch of the front hole", 31, 4), ("single-ball play: the lower switch of the front hole", 32, 4), ("single-ball play: the upper left hole without a lock", 51, 3), ("single-ball play: the left outlane", 23, 15)):
				answer(run, what, switch, closed(run, switch)[0], output)
			continue
		answer(run, "the first ball is locked in the upper left hole", 51, closed(run, 51)[0], 2)
		holes(run, "first ball", closed(run, 30)[0])
		if "-game-" in name:
			start = closed(run, 29)[0]
			if 29 in holes(run, "second ball", start):
				raise ValueError(f"{name}: the rear hole was lit")
			answer(run, "the second ball falls through a hole that is not lit", 29, start, 3)
			ramp = closed(run, 37)[-1]
			answer(run, "two-ball play, a ball locked again: another ball crosses the left ramp", 37, ramp, 22)
			if holes(run, "two-ball play with a ball locked again, after the left ramp", closed(run, 39)[-1]) != (25, 27, 29):
				raise ValueError(f"{name}: the holes are not lit after the left ramp")
			answer(run, "after that a ball crosses the right ramp", 40, closed(run, 40)[-1], 3)
			front, skull = closed(run, 48)
			answer(run, "a ball rolls into the scoop from the front", 48, front, 6)
			answer(run, "a ball reaches the scoop through the skull", 48, skull, 6)
			answer(run, "the fourth drop target falls", 28, closed(run, 28)[0], 5)
			continue
		if 27 not in holes(run, "second ball", closed(run, 30)[1]):
			raise ValueError(f"{name}: the middle hole was not lit")
		second, third = closed(run, 31)
		answer(run, "the second ball has fallen through a lit hole and reaches the front end", 31, second, 2)
		hit = 29 in holes(run, "third ball", closed(run, 29)[0])
		answer(run, f"the third ball has fallen through {'the lit hole, three-ball multiball starts' if hit else 'a hole that is not lit'}", 31, third, 3)
		answer(run, "three balls in play: a ball in the upper left hole", 51, closed(run, 51)[-1], 3)
	for (what, switch, outputs), times in found.items():
		low, high, count = f"{min(times):.1f}", f"{max(times):.1f}", len(times) // len(outputs)
		out.append((f"timing: {what}, switch {switch}: {' and '.join(map(str, outputs))} after {low if low == high else f'{low} to {high}'} seconds ({count} runs)", switch, sorted(outputs)))
	for (ball, lamps), count in sorted(lit.items()):
		out.append((f"lit holes, {ball}: {', '.join(f'lamp {lamp}' for lamp in lamps)} ({count} runs)", None, []))
	return out


def port_b(name: str, run: dict[str, Any]) -> int:
	"""Check the lines of port B in a run and return how often the coin line came on after the reset."""
	events = [event for event in run["events"] if event["event"] == "solenoid"]
	first = min(event["time_s"] for event in run["events"] if event["event"] == "switch")
	on = {line: [event["time_s"] for event in events if event["number"] == line and event["state"] == 1] for line in range(37, 45)}
	if any([event["state"] for event in events if event["number"] == line] != [event["state"] for event in events if event["number"] == copy] for line, copy in CHASE.items()):
		raise ValueError(f"{name}: 51 to 53 are not copies of 37 to 39")
	if any(len(times) == 0 or times[0] >= first for times in on.values()) or any(len(on[line]) != 1 for line in RESET_ONLY):
		raise ValueError(f"{name}: a line of port B has another picture")
	coins = [step for step in run["steps"] if any(entry["number"] == COIN for entry in (step.get("transitions") or {}).get("solenoids", []))]
	if any(step.get("switch") not in COIN_SWITCHES and step["label"] != "Start button 3" for step in coins):
		raise ValueError(f"{name}: the coin line moves without a coin")
	if "-walk-" in name:
		[step] = [step for step in run["steps"] if step["label"] == RUNNING_LIGHTS]
		lit = [line for line in CHASE for entry in step["transitions"]["solenoids"] if entry["number"] == line and entry["states"] == [1, 0]]
		if lit != list(CHASE) or any(len(on[line]) != 2 for line in CHASE) or not on[37][1] < on[38][1] < on[39][1] or coins:
			raise ValueError(f"{name}: the running lights differ")
	return len(on[COIN]) - 1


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


def document(driver: str, coin_pulses: int, runs: dict[str, dict[str, Any]], readings: dict[str, dict[int, dict[str, Any]]], played: dict[str, list[tuple[str, int | None, list[int]]]]) -> dict[str, Any]:
	scenarios = {name: SCENARIOS[name.split("-")[1]] for name in runs}
	walk_name, second_walk, game_name, second_game, kick_name, second_kick, multi_name, second_multi = runs
	tests = [
		("Switch Test: every switch held closed once; with none closed the test shows NONE", sorted({*range(1, 15), *range(17, 65), 82, 84})),
		("Lamp Test: every lamp lit alone while the display names it", [3]),
		("Coil Test: every drive fired with the Start button while the display names it", [3, 82]),
	]
	waiting = {"input_kind": "key", "input_name": "none, the run waits", "observed_switch_addresses": [], "result": "observed"}
	lines = {
		"walk": [
			{"label": "Running Lights test: Start lights the three chase circuits once, 37, 38 and 39 in this order, about 0.2 seconds each", "input_kind": "switch", "input_address": 3, "host_stimulus_switch_addresses": [3], "observed_switch_addresses": [], "transitioned_solenoid_addresses": [*CHASE, *CHASE.values()], "result": "observed"},
		],
		"game": [
			{"label": "reset, 0.7 seconds after power-up: all eight lines of port B once, for about 15 ms", **waiting, "transitioned_solenoid_addresses": [*range(37, 45), *CHASE.values()]},
			{"label": f"the four coins: the line of output 44 comes on {coin_pulses} times, and in no later step; 40 to 43 never come on again", "input_kind": "switch", "input_address": 6, "host_stimulus_switch_addresses": [4, 5, 6], "observed_switch_addresses": [], "transitioned_solenoid_addresses": [COIN], "result": "observed"},
		],
	}
	named = [{"label": label, "input_kind": "switch", "input_address": inputs[0], "host_stimulus_switch_addresses": inputs, "observed_switch_addresses": [], "result": "observed"} for label, inputs in tests]
	observed = {kind: [{"label": label, "input_kind": "switch", "input_address": switch, "host_stimulus_switch_addresses": [switch], "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} if switch is not None else
		{"label": label, "input_kind": "key", "input_name": "none, the run waits", "observed_switch_addresses": [], "transitioned_solenoid_addresses": on, "result": "observed"} for label, switch, on in steps] for kind, steps in played.items()}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_hook_1992_runtime_evidence.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"external:pinmame-review-artifacts/{FOLDER}", "sha256": FOLDER_MANIFEST,
			"manifest_algorithm": "tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; exclude only manifest.json/manifest.sha256",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Recorded with the pinned PinMAME and the ROM archives of the project's ROM library. ROM bytes are not included."},
		"driver_ids": [driver], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": driver, "rom_archive_sha256": ROMS[driver][0], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY, "built_from_revision": REVISION},
			"raw_runs": [{"name": name, "sha256": RUNS[driver][name], "scenario_path": scenarios[name][0], "scenario_sha256": scenarios[name][1], "action_count": run["scenario"]["action_count"], "watch_switches": run["watch_switches"],
				"self_test_pulses": sum(step["pulses"] for step in run["steps"] if step["type"] == "pulse_until_display"), "nvram_initialization": "a new, empty state directory", "boot_wait_s": 12.0, "snapshot_count": len(run["snapshots"]),
				"retained_from": f"{FOLDER}/{name}/run.json"} for name, run in runs.items()],
			"command_template": "python -B tools/data_east_dmd16_harness.py --library <pinned pinmame64.dll> --game " + driver + " --rom-path <ROM library> --work-dir <new state directory> --scenario <scenario_path> --boot-wait 12 --output <run.json>",
			"observations": {"service_language": "English", "diagnostic_snapshots": snapshots(readings), "runs": {
				walk_name: {
					"diagnostic_checkpoints": [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]} for step in runs[walk_name]["steps"] if step["type"] == "pulse_until_display"],
					"named_action_observations": named + lines["walk"],
					"limitation": "A switch value that the host writes is stimulus, not an observation. The readings are the diagnostic snapshots, each the retained frame of the held probe, the upper row before the bar and the lower row after it. The ROM's font has one glyph for O and 0, read as O. A name that the display cuts off ends with ? where a letter is not whole. An output that a test switches is named by the ROM, which says nothing about quantity, place or polarity.",
				},
				second_walk: {"note": f"Every name and wire code is the same as in {walk_name}."},
				game_name: {"named_action_observations": lines["game"] + observed["game"], "limitation": "Listed are the coils, the game-on signal 23 and the flipper states 45-48 that came on in this step of all six game runs, two of each ROM set. The light shows use the flash drives and both relays all the time; the raw runs hold every transition. The first two entries are about port B of the PIA at 11B; 51 to 53 copy 37 to 39 in every run. The host plays the balls by moving the ball switches, so that the order of the closures is the scenario's, and only the ROM's answers are observed."},
				second_game: {"note": f"The same steps as {game_name}, whose list names the coils that came on in both and in the four runs of the other ROM sets."},
				kick_name: {"named_action_observations": observed["kickers"], "limitation": f"Listed as in {game_name}. Only the first ball is in play and no lock is lit."},
				second_kick: {"note": f"The same steps as {kick_name}, whose list names the coils that came on in all six runs."},
				multi_name: {"named_action_observations": [{**item, "label": f"multiball: {item['label']}"} for item in observed["multiball"]] + observed["timing"], "limitation": f"Listed as in {game_name}. The second ball falls through a lit hole of the skill shot. The third one falls through the rear hole, which the scenario's own label calls lit; the ROM chose the middle one in some runs. The entries about timing and lit holes cover all runs of the three ROM sets of their kind."},
				second_multi: {"note": f"The same steps as {multi_name}, whose list names the coils that came on in all six runs."},
			}},
		},
	}


def build(review_root: Path, rom_library: Path | None) -> dict[str, dict[str, Any]]:
	if check_manifest(review_root / FOLDER, "hook_408") != FOLDER_MANIFEST:
		raise ValueError("the folder of the runs changed")
	for path, value in SCENARIOS.values():
		if digest(ROOT / path) != value:
			raise ValueError(f"scenario changed: {path}")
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
	base = walks["hook_408"]
	for driver, item in walks.items():
		other = {(test, number) for test in base for number in base[test] if (base[test][number]["name"], base[test][number]["code"]) != (item[test][number]["name"], item[test][number]["code"])}
		if other:
			raise ValueError(f"{driver} names other addresses in its own way: {sorted(other)}")
	coin_pulses = {}
	for driver, group in runs.items():
		counted = {name: port_b(name, run) for name, run in group.items()}
		if len(values := {count for name, count in counted.items() if "-walk-" not in name}) != 1 or any(count for name, count in counted.items() if "-walk-" in name):
			raise ValueError(f"the coin line of {driver} differs from run to run")
		coin_pulses[driver] = values.pop()
	played = {}
	for kind in ("game", "kickers", "multiball"):
		games = [game(run) for group in runs.values() for name, run in group.items() if f"-{kind}-" in name]
		if any([step[:2] for step in item] != [step[:2] for step in games[0]] for item in games[1:]):
			raise ValueError("the runs disagree")
		played[kind] = [(steps[0][0], steps[0][1], sorted(set.intersection(*(set(step[2]) for step in steps)))) for steps in zip(*games)]
	played["timing"] = timings({name: run for group in runs.values() for name, run in group.items() if "-walk-" not in name})
	return {driver: document(driver, coin_pulses[driver], group, walks[driver], played) for driver, group in runs.items()}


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

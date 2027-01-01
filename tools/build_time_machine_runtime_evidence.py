"""Derive the compact Time Machine runtime evidence from five retained runs.

Three runs walk the program's own Switch Test, Lamp Test and Coil Test with one scenario: tmac_a24, tmac_a18 and the
German tmac_g18. For every address the reading in tools/seeds/data-east/time-machine-1988-service-readings.json has to
stand on the first two displays while the Player 4 display ends in the address's number, in the time in which the
address was closed, lit or fired. An empty reading stands for an address that has a number and no name. The fourth run
plays tmac_a24 through its three locks and multiball, and the fifth completes the top lanes six times. The compact
evidence keeps the display frames of tmac_a24, and the outputs of the actions of the two games.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
SCENARIOS = Path("tools/harness-scenarios/data-east")
WALK_SCENARIO, GAME_SCENARIO, LANES_SCENARIO = (SCENARIOS / f"tmac-{name}.json" for name in ("service-walk", "gameplay", "top-lanes"))
READINGS_PATH = Path("tools/seeds/data-east/time-machine-1988-service-readings.json")
EVIDENCE_PATH = Path("evidence/runtime/data-east/time-machine-service-walk.json")
MACHINE_ID = "data-east.time-machine.1988"
RUN_ROOT = f"{MACHINE_ID}/final-20270101"
GAME_RUN, LANES_RUN = "tmac_a24-gameplay", "tmac_a24-top-lanes"
# run -> (driver, scenario, language, digest of the run folder's manifest)
RUNS = {
	"tmac_a24": ("tmac_a24", WALK_SCENARIO, "english", "39e5be7cff34cf9e717a6b39a60d98b71180c35696922c8695311b3fec3e8972"),
	"tmac_a18": ("tmac_a18", WALK_SCENARIO, "english", "c755d5449a63f0c84935465d4fbee7b4798ea98ad78b263990c18a521f295d0c"),
	"tmac_g18": ("tmac_g18", WALK_SCENARIO, "german", "6db7b8e99464d6d32650e062c6d8109b9d3a7f0663ae49ca4108a913a247dd09"),
	GAME_RUN: ("tmac_a24", GAME_SCENARIO, None, "6d072f960ee5a517f4ee734a2cfb49febeccf342a87fe1b1042e4621bd8ad406"),
	LANES_RUN: ("tmac_a24", LANES_SCENARIO, None, "63c724fdfbcb056b6918f333bebd0f7b2b5b2b4bbf35abd880f852292d5a3353"),
}
ROM_ARCHIVES = {
	"tmac_a24": "051502cafb6471c238a56a5fc4ef956883b4609e5e5156b03a0f24705f465975",
	"tmac_a18": "2158d33a012543ce4e7b99f7f865ef91392cf2ad17e4613cd561d225e61438d4",
	"tmac_g18": "d40b75f8c536bb2c555d9774dfe89f80f0db7a65caa35581c72133f3144e12a4",
}
TITLES = {"english": ("LAMP TEST", "COIL TEST"), "german": ("LAMPE TEST", "SPULE TEST")}
# The displays with the name, and the Player 4 display, which ends in the number.
NAME_ROWS, NUMBER_ROW = (0, 1), 3
KEY_NUMBERS = {"left_flipper": 15, "right_flipper": 16}
# PinMAME's decoder has no character for the font's 1 (0x0006) and 9 (0x0867). The font draws 5 like S and 0 like O.
GLYPHS = {0x0006: "1", 0x0867: "9"}
DIGITS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x67: "9", 0x7C: "6"}
# A text has to stand at least this long. The name rows follow the number about 0.03 s later, so a shorter time would pair a number with the name before it.
SETTLED_S = 0.04


def folded(text: str) -> str:
	return " ".join(text.split()).replace("5", "S").replace("0", "O")


def display_text(event: dict) -> str:
	return "".join(GLYPHS.get(segment, char) if char == "?" else char for char, segment in zip(event["text"], event["segments"]))


def load_run(review_root: Path, name: str) -> tuple[dict, str]:
	driver, scenario, _, manifest_sha256 = RUNS[name]
	path = review_root / RUN_ROOT / name / "run.json"
	raw = path.read_bytes()
	run = json.loads(raw)
	if run.get("failure") is not None or run.get("game") != driver:
		raise ValueError(f"not a successful {driver} run: {path}")
	if run.get("library_sha256") != LIBRARY_SHA256:
		raise ValueError(f"wrong pinned emulator binary: {path}")
	if run.get("scenario", {}).get("sha256") != hashlib.sha256((ROOT / scenario).read_bytes()).hexdigest():
		raise ValueError(f"scenario identity drift: {path}")
	if hashlib.sha256((path.parent / "manifest.json").read_bytes()).hexdigest() != manifest_sha256:
		raise ValueError(f"external manifest drift: {path.parent}")
	return run, hashlib.sha256(raw).hexdigest()


def frames(events: list[dict]) -> list[tuple[float, str, str, dict]]:
	"""Every state of the name rows and the number: time, name, number and the two name events."""
	shown: dict[int, dict] = {}
	result: list[tuple[float, str, str, dict]] = []
	for event in events:
		if event["event"] != "display" or event["index"] not in NAME_ROWS + (NUMBER_ROW,):
			continue
		shown[event["index"]] = event
		if len(shown) < 3:
			continue
		if result and result[-1][0] == event["time_s"]:
			result.pop()
		number = "".join(DIGITS.get(segment, "") for segment in shown[NUMBER_ROW]["segments"])
		result.append((event["time_s"], folded(display_text(shown[0]) + " " + display_text(shown[1])), number, {index: shown[index] for index in NAME_ROWS}))
	return result


def title_time(states: list[tuple[float, str, str, dict]], title: str) -> float:
	for time, name, _, _ in states:
		if name == folded(title):
			return time
	raise ValueError(f"display title {title!r} never appeared")


def find(states: list[tuple[float, str, str, dict]], windows: list[tuple[float, float]], number: int, reading: str, context: str) -> dict:
	"""The name events of the first settled state in the windows that shows the reading and the number."""
	for start, end in windows:
		for index, (time, name, shown, events) in enumerate(states):
			until = states[index + 1][0] if index + 1 < len(states) else end
			if min(until, end) - max(time, start) >= SETTLED_S and name == folded(reading) and shown == f"{number:02d}":
				return events
	raise ValueError(f"{context}: {reading!r} with number {number:02d} not displayed")


def responses(events: dict, reading: str, address: int) -> list[dict]:
	return [{
		"snapshot_label": f"display {index} event at {events[index]['time_s']:.3f}s", "display_index": index, "segments": list(events[index]["segments"]),
		"decoded_segment_positions": [position for position, segment in enumerate(events[index]["segments"]) if segment], "interpreted_text": reading, "diagnostic_address": address,
	} for index in NAME_ROWS if any(events[index]["segments"])]


def windows_of(starts: list[tuple[float, object]], end: float) -> dict[object, list[tuple[float, float]]]:
	result: dict[object, list[tuple[float, float]]] = {}
	for index, (start, address) in enumerate(starts):
		result.setdefault(address, []).append((start, starts[index + 1][0] if index + 1 < len(starts) else end))
	return result


def coil_number(output: int) -> int:
	"""The Coil Test numbers both banks of the shared drivers 1 to 8."""
	return output - 24 if output > 24 else output


def walk(run: dict, readings: dict, titles: tuple[str, str]) -> dict[str, list]:
	events, states = run["events"], frames(run["events"])
	lamp_title, coil_title = (title_time(states, title) for title in titles)
	closed = [(e["time_s"], e["number"]) for e in events if e["event"] == "switch" and e["state"] == 1 and 1 <= e["number"] <= 64 and e["time_s"] < lamp_title]
	closed += [(e["time_s"], e["key"]) for e in events if e["event"] == "key" and e["state"] == 1 and e["key"] in KEY_NUMBERS and e["time_s"] < lamp_title]
	switches = windows_of(sorted(closed, key=lambda item: item[0]), lamp_title)
	if {key for key in switches if isinstance(key, int)} != {int(key) for key in readings["switch_test"]} or set(switches) & set(KEY_NUMBERS) != set(KEY_NUMBERS):
		raise ValueError("the Switch Test did not close every scheduled address")
	lamps = windows_of([(e["time_s"], e["number"]) for e in events if e["event"] == "lamp" and e["state"] == 1 and lamp_title < e["time_s"] < coil_title], coil_title)
	if sorted(lamps) != list(range(1, 65)):
		raise ValueError(f"the Lamp Test did not step through 1-64: {sorted(lamps)}")
	fired = [(e["time_s"], e["number"]) for e in events if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] > coil_title]
	coils = {output: [(start, start + 1.0) for start, number in fired if number == output] for output in {number for _, number in fired}}
	if sorted(coils) != sorted(int(key) for key in readings["coil_test"]):
		raise ValueError(f"the Coil Test did not fire every scheduled output: {sorted(coils)}")
	found = []
	for key in sorted(switches, key=lambda item: (isinstance(item, str), str(item).zfill(3))):
		number = KEY_NUMBERS.get(key, key)
		reading = readings["switch_test_keys"][key] if key in KEY_NUMBERS else readings["switch_test"][str(key)]
		found.append((number, reading, find(states, switches[key], number, reading, f"switch {key}")))
	return {
		"switches": [item for number, reading, event in found for item in responses(event, reading, number)],
		"lamps": [item for number in sorted(lamps) for item in responses(find(states, lamps[number], number, readings["lamp_test"][str(number)], f"lamp {number}"), readings["lamp_test"][str(number)], number)],
		"coils": [item for number in sorted(coils) for item in responses(find(states, coils[number], coil_number(number), readings["coil_test"][str(number)], f"coil {number}"), readings["coil_test"][str(number)], number)],
		"coil_sequence": [number for _, number in fired],
	}


def checkpoints(run: dict) -> list[dict]:
	return [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]} for step in run["steps"] if step["type"] == "pulse_until_display"]


def first_cycle(sequence: list[int]) -> list[int]:
	"""The order of the Coil Test up to the first repeat of output 1."""
	if sequence[:1] != [1] or 1 not in sequence[1:]:
		raise ValueError(f"the Coil Test did not complete a cycle from output 1: {sequence[:4]}")
	return sequence[:sequence.index(1, 1)]


# Steps of the game -> (switch that the host worked, the output that the program answers with, and what the action shows).
GAME_STEPS = {
	5: (3, 26, "Start pressed with balls on 11, 12 and 13: output 26 serves ball 1"),
	13: (17, 16, "Ball 1 crosses the left outlane with lamp 37 lit: output 16 fires the kickback"),
	16: (49, 8, "The third Triangle target completes the set: outputs 8, 9 and 12 to 15 flash, and lamps 12 and 61 (1970) come on"),
	21: (36, 26, "Ball 1 rests in the lock on switch 36: output 26 serves ball 2"),
	30: (50, 8, "The third Circle target completes the set: lamps 13 and 60 (1960) come on"),
	35: (37, 26, "Ball 2 rests in the lock on switch 37: output 26 serves ball 3"),
	41: (51, 8, "The third Square target completes the set: lamps 14 and 59 (1950) come on"),
	45: (38, 28, "Ball 3 rests in the lock on switch 38: output 28 opens the lock"),
	53: (45, 27, "A ball rests in the Super VUK on switch 45: output 27 lifts it"),
	56: (10, 25, "The first ball rests in the outhole on switch 10: output 25 kicks it into the trough"),
	68: (10, 26, "After the last ball has reached the trough, output 26 serves the next one"),
}
SETS = {16: (12, 61), 30: (13, 60), 41: (14, 59)}
# Rounds of the top lanes -> (lamp of the back panel that flashes, lamp of the playfield that it lights).
LANE_VALUES = {1: (26, 39), 4: (25, 32), 6: (27, 40)}
PANEL_LAMPS = range(25, 31)


def lit_during(events: list[dict], number: int, start: float, end: float) -> bool:
	"""Whether a lamp is on at any time in the interval."""
	state = 0
	for event in events:
		if event["event"] != "lamp" or event["number"] != number:
			continue
		if event["time_s"] >= end:
			break
		if event["time_s"] >= start and (state or event["state"]):
			return True
		state = event["state"]
	return bool(state)


def turned(run: dict, kind: str) -> dict[int, dict[int, list[int]]]:
	return {step["step"]: {item["number"]: item["states"] for item in step["transitions"][kind]} for step in run["steps"]}


def solenoids_seen(run: dict) -> list[int]:
	seen = sorted({e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1})
	if set(seen) & {*range(17, 23), *range(29, 33)}:
		raise ValueError("a switched solenoid or an unfitted branch appeared among the public outputs")
	return seen


def observation(label: str, switch: int, outputs: dict[int, list[int]]) -> dict:
	return {"label": label, "input_kind": "switch", "input_address": switch, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [switch],
		"active_solenoid_addresses": sorted(number for number, values in outputs.items() if 1 in values), "transitioned_solenoid_addresses": sorted(outputs), "result": "observed"}


def game(run: dict) -> dict:
	outputs, lamps = turned(run, "solenoids"), turned(run, "lamps")
	for step, (_, output, label) in GAME_STEPS.items():
		if 1 not in outputs[step].get(output, []) or any(1 not in lamps[step].get(lamp, []) for lamp in SETS.get(step, ())):
			raise ValueError(f"step {step} did not show: {label}")
	if not {1, 2, 3, 4} <= {number for number, values in outputs[49].items() if 1 in values}:
		raise ValueError("the klacker and the chimes did not sound in multiball")
	return {
		"solenoid_addresses_seen": solenoids_seen(run), "named_action_observations": [observation(label, switch, outputs[step]) for step, (switch, _, label) in GAME_STEPS.items()],
		"note": "When multiball begins, outputs 1 to 4 sound the klacker and the three chimes. Outputs 17 to 22 and 29 to 32 never appear.",
	}


def top_lanes(run: dict) -> dict:
	"""Which back-panel lamp flashes before the third lane of a round, and which playfield lamp is newly on after it."""
	events, marks = run["events"], {}
	for event in events:
		if event["event"] == "switch" and event["number"] in (25, 26, 27) and event["state"] == 1:
			marks.setdefault(event["number"], []).append(event["time_s"])
	found = []
	for number, (panel, lamp) in LANE_VALUES.items():
		first, third = marks[25][number - 1], marks[27][number - 1]
		flashing = [lamp_ for lamp_ in PANEL_LAMPS if lit_during(events, lamp_, first, third)]
		after = third + 4.0
		if flashing != [panel] or lit_during(events, lamp, first, third) or not lit_during(events, lamp, after - 0.5, after):
			raise ValueError(f"round {number} of the top lanes does not show lamp {panel} lighting lamp {lamp}: {flashing}")
		found.append({"label": f"Round {number}: lamp {panel} flashes on the back panel, and the third lane lights lamp {lamp} on the playfield", "input_kind": "switch", "input_address": 27, "observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [25, 26, 27], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"})
	return {"solenoid_addresses_seen": solenoids_seen(run), "named_action_observations": found,
		"note": "The top lanes score the value whose lamp of the group 25 to 30 flashes. So lamp 25 belongs to that row on the back panel, and lamp 32 is the one on the playfield."}


def build(review_root: Path) -> dict:
	readings = json.loads((ROOT / READINGS_PATH).read_bytes())
	raw_runs, runs, walks = [], {}, {}
	for name, (driver, scenario_path, language, _) in RUNS.items():
		run, run_sha256 = load_run(review_root, name)
		scenario = json.loads((ROOT / scenario_path).read_bytes())
		raw_runs.append({
			"name": name, "sha256": run_sha256, "scenario_path": scenario_path.as_posix(), "scenario_sha256": run["scenario"]["sha256"], "action_count": len(scenario["actions"]),
			"watch_switches": run["watch_switches"], "self_test_pulses": sum(item["after_service_pulses"] for item in checkpoints(run)),
			"nvram_initialization": "new empty isolated state directory; no NVRAM inherited", "boot_wait_s": 2.0, "snapshot_count": len(run["snapshots"]), "retained_from": f"{RUN_ROOT}/{name}/run.json",
		})
		key = name.replace("_", "-")
		if language is None:
			runs[key] = game(run) if name == GAME_RUN else top_lanes(run)
			continue
		walks[name] = walk(run, readings[language], TITLES[language])
		runs[key] = {"diagnostic_checkpoints": checkpoints(run), "ordered_solenoid_on_sequence": first_cycle(walks[name]["coil_sequence"]), "solenoid_addresses_seen": sorted(set(walks[name]["coil_sequence"]))}
	if len({tuple(runs[name.replace("_", "-")]["ordered_solenoid_on_sequence"]) for name in walks}) != 1:
		raise ValueError("the Coil Test order differs between the drivers")
	root = walks["tmac_a24"]
	runs["tmac-a24"]["named_action_observations"] = [
		{"label": "Switch Test: the host closes each matrix address and holds each flipper key, and the program names it", "input_kind": "switch", "input_address": 1, "observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [number for number in range(1, 65) if number not in (15, 16)], "display_responses": root["switches"], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"},
		{"label": "Lamp Test: each press of Start steps one lamp, and the program names it", "input_kind": "switch", "input_address": 3, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [3],
			"display_responses": root["lamps"], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"},
		{"label": "Coil Test: the program fires each output in turn and names it", "input_kind": "switch", "input_address": -7, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7],
			"display_responses": root["coils"], "active_solenoid_addresses": runs["tmac-a24"]["solenoid_addresses_seen"], "transitioned_solenoid_addresses": runs["tmac-a24"]["solenoid_addresses_seen"], "result": "observed"},
	]
	runs["tmac-a24"]["limitation"] = "A name tells which feature the program assigns to an address. It does not prove that the feature is fitted, its polarity or its place."
	runs["tmac-a18"]["note"] = "Every name of tmac_a24 appeared with the same number in this run."
	runs["tmac-g18"]["note"] = "This program prints German names. Every one in the readings seed appeared with its number."
	manifests = {name: data[3] for name, data in RUNS.items()}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_time_machine_runtime_evidence.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "path": f"external:pinmame-review-artifacts/{RUN_ROOT}", "sha256": manifests["tmac_a24"],
			"manifest_algorithm": "source.sha256 is the SHA-256 of tmac_a24/manifest.json. The manifests of the other runs have " + ", ".join(f"{name} {digest}" for name, digest in manifests.items() if name != "tmac_a24")
				+ ". Each is compact canonical JSON with sorted keys and one LF that lists every other file below its run directory as {path, sha256, size}.",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
		},
		"driver_ids": ["tmac_a24", "tmac_a18", "tmac_g18"], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": "tmac_a24", "rom_archive_sha256": ROM_ARCHIVES["tmac_a24"], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION}, "raw_runs": raw_runs,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game <driver> --rom-path <legal-ROM-root> --work-dir <fresh-state> --scenario <scenario> --boot-wait 2 --output <external-run>; ROM archives: "
				+ ", ".join(f"{driver} {digest}" for driver, digest in ROM_ARCHIVES.items()) + ".",
			"observations": {"service_language": "English on tmac_a24 and tmac_a18, German on tmac_g18", "display_indices_seen": [0, 1, 3], "runs": runs},
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("review_root", type=Path)
	parser.add_argument("--check", action="store_true", help="refuse drift instead of writing")
	args = parser.parse_args()
	data = canonical_bytes(build(args.review_root))
	if args.check:
		if (ROOT / EVIDENCE_PATH).read_bytes() != data:
			raise SystemExit("Time Machine runtime evidence drift")
		print("Time Machine runtime evidence matches the retained runs.")
	else:
		(ROOT / EVIDENCE_PATH).parent.mkdir(parents=True, exist_ok=True)
		(ROOT / EVIDENCE_PATH).write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

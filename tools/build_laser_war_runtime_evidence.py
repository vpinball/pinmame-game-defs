"""Derive the compact Laser War runtime evidence from four retained runs.

Three runs walk the program's own Switch Test, Lamp Test and Coil Test with one scenario: lwar_a83, lwar_a81 and the
German lwar_e90. For every address the reading in tools/seeds/data-east/laser-war-1987-service-readings.json has to stand
on the first two displays while the two ball-in-play digits show the address's number, in the time in which the address
was closed, lit or fired. The fourth run plays a game of three balls on lwar_a83. The compact evidence keeps the
display frames of lwar_a83, and the outputs of the actions of the game.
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
WALK_SCENARIO, GAME_SCENARIO = SCENARIOS / "lwar-service-walk.json", SCENARIOS / "lwar-gameplay.json"
READINGS_PATH = Path("tools/seeds/data-east/laser-war-1987-service-readings.json")
EVIDENCE_PATH = Path("evidence/runtime/data-east/laser-war-service-walk.json")
MACHINE_ID = "data-east.laser-war.1987"
RUN_ROOT = f"{MACHINE_ID}/final-20270101"
GAME_RUN = "lwar_a83-gameplay"
# run -> (driver, scenario, language, digest of the run folder's manifest)
RUNS = {
	"lwar_a83": ("lwar_a83", WALK_SCENARIO, "english", "25f3d7fad70dad3cec0bbff6c04791ea161822dc2960b2de404729f0e23d831e"),
	"lwar_a81": ("lwar_a81", WALK_SCENARIO, "english", "b238a833f79892f3253456b8a49e1cc63d3b5cd20db0bc6ffefde83c297727af"),
	"lwar_e90": ("lwar_e90", WALK_SCENARIO, "german", "ed7ba906df91cef5876358bf0b3a0b79dae6a3f6c38bee8c4e208989cf1decef"),
	GAME_RUN: ("lwar_a83", GAME_SCENARIO, None, "9ea3a27556fb1b4627f28fa8a18b8f5d31344ff649ed08c65ca7dd8e0174f0ce"),
}
ROM_ARCHIVES = {
	"lwar_a83": "05a8823b54f42fadcc0efe801d727e58e2345a0b5ad205fcc49eda0456b87da1",
	"lwar_a81": "91aa86d6662a56601e49e0dc0bd003c0250be43c3f24815d14bec2435c1304d6",
	"lwar_e90": "7795a2f53239ec1b6b83f1f6df76a81d79c8f6c053a4bcb04fea9a7ac73e6b61",
}
TITLES = {"english": ("LAMP TEST", "COIL TEST"), "german": ("LAMPE TEST", "SPULE TEST")}
KEY_NUMBERS = {"left_flipper": 47, "right_flipper": 46}
# PinMAME's decoder has no character for the font's 1 (0x0006) and 9 (0x0867). The font draws 5 like S.
GLYPHS = {0x0006: "1", 0x0867: "9"}
DIGITS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x67: "9", 0x7C: "6"}
# A text has to stand at least this long; the Lamp Test shows some names for a twentieth of a second only.
SETTLED_S = 0.03


def folded(text: str) -> str:
	return " ".join(text.split()).replace("5", "S")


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
		if event["event"] != "display" or event["index"] not in (0, 1, 6, 7):
			continue
		shown[event["index"]] = event
		if len(shown) < 4:
			continue
		if result and result[-1][0] == event["time_s"]:
			result.pop()
		number = "".join(DIGITS.get(shown[index]["segments"][0], "") for index in (6, 7))
		result.append((event["time_s"], folded(display_text(shown[0]) + " " + display_text(shown[1])), number, {index: shown[index] for index in (0, 1)}))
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
	} for index in (0, 1) if any(events[index]["segments"])]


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


# Steps of the game -> (switch that the host worked, or 0, and what the action shows).
GAME_STEPS = {
	6: (3, "Start pressed: output 9 serves ball 1 while lamp 2 is lit"),
	12: (17, "Ball 1 crosses the left outlane with lamp 47 lit: output 15 fires the kickback"),
	15: (13, "Ball 1 rests on the outhole switch: output 16 fires"),
	22: (43, "Ball 2 strikes the red pop bumper: no output of the addresses 17-22 appears"),
}


def game(run: dict) -> dict:
	events, steps = run["events"], {step["step"]: step for step in run["steps"]}
	seen = sorted({e["number"] for e in events if e["event"] == "solenoid" and e["state"] == 1})
	if set(seen) & set(range(17, 23)):
		raise ValueError("a switched solenoid appeared among the public outputs")
	turned = {step: {item["number"]: item["states"] for item in data["transitions"]["solenoids"]} for step, data in steps.items()}
	if 1 not in turned[6].get(9, []) or 1 not in turned[12].get(15, []) or 1 not in turned[15].get(16, []):
		raise ValueError("the game did not fire the expected outputs")
	ended = [e["time_s"] for e in events if e["event"] == "solenoid" and e["number"] == 23 and e["state"] == 0][-1]
	started = [e["time_s"] for e in events if e["event"] == "solenoid" and e["number"] == 23 and e["state"] == 1][-1]
	lamps = {number: [e["time_s"] for e in events if e["event"] == "lamp" and e["number"] == number and e["state"] == 1 and started + 1 < e["time_s"] < ended] for number in (1, 2)}
	if lamps[1] or not lamps[2]:
		raise ValueError("lamps 1 and 2 do not behave as Match and Ball in Play")
	return {
		"solenoid_addresses_seen": seen,
		"named_action_observations": [{
			"label": label, "input_kind": "switch", "input_address": switch, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [switch],
			"active_solenoid_addresses": sorted(number for number, values in turned[step].items() if 1 in values), "transitioned_solenoid_addresses": sorted(turned[step]), "result": "observed",
		} for step, (switch, label) in GAME_STEPS.items()],
		"note": "Lamp 1 stays dark from one second after Game On (23) rises until it falls at the end of ball 3, and flashes with the match digits after that; lamp 2 is lit in that time. So 1 is Match and 2 is Ball in Play, as the Lamp Test names them.",
	}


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
			runs[key] = game(run)
			continue
		walks[name] = walk(run, readings[language], TITLES[language])
		runs[key] = {"diagnostic_checkpoints": checkpoints(run), "ordered_solenoid_on_sequence": first_cycle(walks[name]["coil_sequence"]), "solenoid_addresses_seen": sorted(set(walks[name]["coil_sequence"]))}
	if len({tuple(runs[name.replace("_", "-")]["ordered_solenoid_on_sequence"]) for name in walks}) != 1:
		raise ValueError("the Coil Test order differs between the drivers")
	root = walks["lwar_a83"]
	runs["lwar-a83"]["named_action_observations"] = [
		{"label": "Switch Test: the host closes each matrix address and holds each flipper key, and the program names it", "input_kind": "switch", "input_address": 1, "observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [number for number in range(1, 65) if number not in (46, 47)], "display_responses": root["switches"], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"},
		{"label": "Lamp Test: each press of Start steps one lamp, and the program names it", "input_kind": "switch", "input_address": 3, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [3],
			"display_responses": root["lamps"], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"},
		{"label": "Coil Test: the program fires each output in turn and names it", "input_kind": "switch", "input_address": -7, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7],
			"display_responses": root["coils"], "active_solenoid_addresses": runs["lwar-a83"]["solenoid_addresses_seen"], "transitioned_solenoid_addresses": runs["lwar-a83"]["solenoid_addresses_seen"], "result": "observed"},
	]
	runs["lwar-a83"]["limitation"] = "A name tells which feature the program assigns to an address. It does not prove that the feature is fitted, its polarity or its place."
	runs["lwar-a81"]["note"] = "Every name of lwar_a83 appeared with the same number in this run."
	runs["lwar-e90"]["note"] = "This program prints German names. Every one in the readings seed appeared with its number."
	manifests = {name: data[3] for name, data in RUNS.items()}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_laser_war_runtime_evidence.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "path": f"external:pinmame-review-artifacts/{RUN_ROOT}", "sha256": manifests["lwar_a83"],
			"manifest_algorithm": "source.sha256 is the SHA-256 of lwar_a83/manifest.json. The manifests of the other runs have " + ", ".join(f"{name} {digest}" for name, digest in manifests.items() if name != "lwar_a83")
				+ ". Each is compact canonical JSON with sorted keys and one LF that lists every other file below its run directory as {path, sha256, size}.",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
		},
		"driver_ids": ["lwar_a83", "lwar_a81", "lwar_e90"], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": "lwar_a83", "rom_archive_sha256": ROM_ARCHIVES["lwar_a83"], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION}, "raw_runs": raw_runs,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game <driver> --rom-path <legal-ROM-root> --work-dir <fresh-state> --scenario <scenario> --boot-wait 2 --output <external-run>; ROM archives: "
				+ ", ".join(f"{driver} {digest}" for driver, digest in ROM_ARCHIVES.items()) + ".",
			"observations": {"service_language": "English on lwar_a83 and lwar_a81, German on lwar_e90", "display_indices_seen": [0, 1, 6, 7], "runs": runs},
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
			raise SystemExit("Laser War runtime evidence drift")
		print("Laser War runtime evidence matches the retained runs.")
	else:
		(ROOT / EVIDENCE_PATH).parent.mkdir(parents=True, exist_ok=True)
		(ROOT / EVIDENCE_PATH).write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

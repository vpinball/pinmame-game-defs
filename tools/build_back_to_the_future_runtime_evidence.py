"""Derive the compact Back to the Future runtime evidence from six retained runs.

Five runs walk the program's own Switch Test, Single Lamps test and All Coil test with one scenario, one for each
program: bttf_a28, bttf_a27, bttf_a21, bttf_a20 and the German bttf_g27. For every address the reading in
tools/seeds/data-east/back-to-the-future-1990-service-readings.json has to stand in the upper row, and the wires with
the number of the address in the lower row, when the address was closed, lit or fired. The sixth run plays bttf_a28
through the two target banks, three locks and multiball. The compact evidence keeps the display frames of bttf_a28 and
the outputs of the actions of the game.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
SCENARIOS = Path("tools/harness-scenarios/data-east")
WALK_SCENARIO, GAME_SCENARIO = (SCENARIOS / f"bttf-{name}.json" for name in ("service-walk", "gameplay"))
READINGS_PATH = Path("tools/seeds/data-east/back-to-the-future-1990-service-readings.json")
EVIDENCE_PATH = Path("evidence/runtime/data-east/back-to-the-future-service-walk.json")
MACHINE_ID = "data-east.back-to-the-future.1990"
RUN_ROOT = f"{MACHINE_ID}/final-20270101"
ROOT_DRIVER, GAME_RUN = "bttf_a28", "bttf_a28-gameplay"
ENGLISH, GERMAN = ("ACTIVE SWITCH", "SINGLE LAMPS", "ALL COIL"), ("AKTIV SCHALTER", "EINZEL LAMPEN", "ALLE SPULE")
# run -> (driver, scenario, titles of the tests, digest of the run folder's manifest)
RUNS = {
	"bttf_a28": ("bttf_a28", WALK_SCENARIO, ENGLISH, "0c52078989646cdfab08b755c6096ee420dd9d66fffaf2c534051097f34a966f"),
	"bttf_a27": ("bttf_a27", WALK_SCENARIO, ENGLISH, "e72636f77cb35925449befb345ac058c6c9f181f01a850b0d77d4b023c523f7c"),
	"bttf_a21": ("bttf_a21", WALK_SCENARIO, ENGLISH, "974bd7faee1431bd2f9dcf6d6e691af37b950e0dce560a15270af5ca065cfb0c"),
	"bttf_a20": ("bttf_a20", WALK_SCENARIO, ENGLISH, "efb72266a3aaae0819b8af3e6932bac9fa86f385fadfd42f7472ec8c0753054e"),
	"bttf_g27": ("bttf_g27", WALK_SCENARIO, GERMAN, "f552410656a1086ede05f1ced95a2c4caecd49a5828bf4cebacadf4bb3059c59"),
	GAME_RUN: ("bttf_a28", GAME_SCENARIO, None, "061a2240395dd8a424d18e288bd08944a0cb6af68851e9a713ab95612b7c6389"),
}
ROM_ARCHIVES = {
	"bttf_a28": "3346bc097f732b9da585ead0ea54c394846981db58a2fa47c51a8cff45a8b03b",
	"bttf_a27": "0dd4297a095e8fda5ce013b24b67eac552a3a58fa5b86ae635121852326172e7",
	"bttf_a21": "4410311186eebf4844d865723146e60b29452d3efa1ad357fda529f08a20b1b0",
	"bttf_a20": "352affa509a0dcbca76850497c85bb7a99e4a2f5858feeba0ff6a5ddcdf85d2f",
	"bttf_g27": "52ab21a09e3021b96f813ec687da3766cc9ec72fccc527eed026f2eb3e9475f0",
}
NAME_ROW, WIRE_ROW = 0, 1
KEY_NUMBERS = {"left_flipper": 15, "right_flipper": 16}
SHARED_RELAY = 10
# Characters that PinMAME's decoder does not know or reads otherwise. The font draws 5 like S and 0 like O.
GLYPHS = {0x0006: "1", 0x0867: "9", 0x000F: "D", 0x0858: "c", 0x80BF: "0,", 0x88ED: "5,", 0x8086: "1,", 0xD500: "X."}
# A text has to stand at least this long. The rows are written one after the other, and the name before may stay for a moment, so the last settled text of a window counts.
SETTLED_S = 0.25
SWITCH_WINDOW_S, COIL_WINDOW_S = 1.4, 0.95


def folded(text: str) -> str:
	return " ".join(text.split()).replace("5", "S").replace("0", "O")


def display_text(event: dict) -> str:
	return " ".join("".join(GLYPHS.get(segment, char) for char, segment in zip(event["text"], event["segments"])).split())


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


def frames(events: list[dict]) -> list[tuple[float, dict[int, dict]]]:
	"""Every state of the two rows: the time and the two display events."""
	shown: dict[int, dict] = {}
	result: list[tuple[float, dict[int, dict]]] = []
	for event in events:
		if event["event"] != "display" or event["index"] not in (NAME_ROW, WIRE_ROW):
			continue
		shown[event["index"]] = event
		if len(shown) < 2:
			continue
		if result and result[-1][0] == event["time_s"]:
			result.pop()
		result.append((event["time_s"], dict(shown)))
	return result


def title_time(states: list[tuple[float, dict[int, dict]]], title: str) -> float:
	for time, rows in states:
		if folded(display_text(rows[NAME_ROW])) == folded(title):
			return time
	raise ValueError(f"display title {title!r} never appeared")


def settled(states: list[tuple[float, dict[int, dict]]], start: float, end: float, context: str) -> dict[int, dict]:
	"""The last state that stands long enough inside the window."""
	found = None
	for index, (time, rows) in enumerate(states):
		until = states[index + 1][0] if index + 1 < len(states) else end
		if min(until, end) - max(time, start) >= SETTLED_S:
			found = rows
	if found is None:
		raise ValueError(f"{context}: no settled display")
	return found


def check(rows: dict[int, dict], name: str, context: str, number: int | None = None, wires: str | None = None) -> dict[int, dict]:
	"""Compare the upper row with the name, and the lower one with the number or the wires."""
	shown, lower = folded(display_text(rows[NAME_ROW])), display_text(rows[WIRE_ROW])
	if number is not None:
		match = re.search(r"([0-9SO]{1,2})$", lower)
		if match is None or int(match.group(1).replace("S", "5").replace("O", "0")) != number:
			raise ValueError(f"{context}: the lower row reads {lower!r}, not number {number}")
	if wires is not None and folded(lower) != folded(wires):
		raise ValueError(f"{context}: the lower row reads {lower!r}, not {wires!r}")
	if shown != folded(name):
		raise ValueError(f"{context}: the upper row reads {shown!r}, not {name!r}")
	return rows


def unnamed(rows: dict[int, dict], context: str) -> dict[int, dict]:
	"""bttf_a20 has no text for some switches: its title stays, and no wires appear."""
	if folded(display_text(rows[NAME_ROW])) != folded("SWITCH TEST") or display_text(rows[WIRE_ROW]):
		raise ValueError(f"{context}: the program shows a text for an address without a name")
	return rows


def responses(rows: dict[int, dict], address: int) -> list[dict]:
	return [{
		"snapshot_label": f"display {index} event at {event['time_s']:.3f}s", "display_index": index, "segments": list(event["segments"]),
		"decoded_segment_positions": [position for position, segment in enumerate(event["segments"]) if segment], "interpreted_text": display_text(event), "diagnostic_address": address,
	} for index, event in rows.items() if any(event["segments"])]


def windows_of(starts: list[tuple[float, object]], end: float) -> dict[object, list[tuple[float, float]]]:
	result: dict[object, list[tuple[float, float]]] = {}
	for index, (start, address) in enumerate(starts):
		result.setdefault(address, []).append((start, starts[index + 1][0] if index + 1 < len(starts) else end))
	return result


def checkpoints(run: dict) -> list[dict]:
	return [{"matched_text": step["matched_text"], "after_service_pulses": step["pulses"]} for step in run["steps"] if step["type"] == "pulse_until_display"]


def first_cycle(sequence: list[int]) -> list[int]:
	"""The order of the Coil Test up to the first repeat of output 1."""
	if sequence[:1] != [1] or 1 not in sequence[1:]:
		raise ValueError(f"the Coil Test did not complete a cycle from output 1: {sequence[:4]}")
	return sequence[:sequence.index(1, 1)]


def complete(readings: dict, driver: str) -> dict:
	"""The readings of a program: those of bttf_a28 with the differences laid over them."""
	return {test: {**names, **(readings[driver][test] if driver != ROOT_DRIVER else {})} for test, names in readings[ROOT_DRIVER].items()}


def walk(run: dict, readings: dict, titles: tuple[str, str, str]) -> dict[str, list]:
	events, states = run["events"], frames(run["events"])
	active, lamp_title, coil_title = (title_time(states, title) for title in titles)
	found = {"switches": [], "lamps": [], "coils": []}
	closed = {e["number"]: e["time_s"] for e in events if e["event"] == "switch" and e["state"] == 1 and 1 <= e["number"] <= 64 and e["time_s"] < active}
	held = {e["key"]: e["time_s"] for e in events if e["event"] == "key" and e["state"] == 1 and e["key"] in KEY_NUMBERS and e["time_s"] < active}
	if set(closed) != {int(key) for key in readings["switch_test"]} or set(held) != set(KEY_NUMBERS):
		raise ValueError("the Switch Test did not close every scheduled address")
	for number, start, name in sorted([(n, t, readings["switch_test"][str(n)]) for n, t in closed.items()] + [(KEY_NUMBERS[k], t, readings["switch_test_keys"][k]) for k, t in held.items()]):
		context = f"switch {number}"
		rows = settled(states, start, start + SWITCH_WINDOW_S, context)
		found["switches"] += responses(check(rows, name, context, number=number) if name else unnamed(rows, context), number)
	lamps = windows_of([(e["time_s"], e["number"]) for e in events if e["event"] == "lamp" and e["state"] == 1 and lamp_title < e["time_s"] < coil_title], coil_title)
	if sorted(lamps) != list(range(1, 65)):
		raise ValueError(f"Single Lamps did not step through 1-64: {sorted(lamps)}")
	for number in sorted(lamps):
		found["lamps"] += responses(check(settled(states, *lamps[number][0], f"lamp {number}"), readings["lamp_test"][str(number)], f"lamp {number}", number=number), number)
	fired = [(e["time_s"], e["number"]) for e in events if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] > coil_title]
	first = {}
	for start, number in fired:
		first.setdefault(number, start)
	if first.pop(SHARED_RELAY, None) is None or set(first) != {int(key) for key in readings["coil_test"]}:
		raise ValueError(f"All Coil did not fire every scheduled output: {sorted(first)}")
	for number in sorted(first):
		name, wires = readings["coil_test"][str(number)]
		found["coils"] += responses(check(settled(states, first[number], first[number] + COIL_WINDOW_S, f"coil {number}"), name, f"coil {number}", wires=wires), number)
	return {**found, "coil_sequence": [number for _, number in fired]}


# Steps of the game -> (switch that the host worked, outputs that the program answers with, lamps that come on, and what the action shows).
GAME_STEPS = {
	6: (3, (23, 26), (), "Start pressed with balls on 11, 12 and 13: the game relay 23 comes on and output 26 serves ball 1"),
	14: (25, (15, 16), (), "The D target of DOC is hit: outputs 15 and 16 flash"),
	20: (35, (4, 14), (), "The F target of McFLY is hit: outputs 4 and 14 flash"),
	25: (46, (17,), (), "The left bumper's switch closes: output 17 kicks"),
	26: (47, (18,), (), "The center bumper's switch closes: output 18 kicks"),
	27: (48, (19,), (), "The right bumper's switch closes: output 19 kicks"),
	28: (21, (20,), (), "The left slingshot's switch closes: output 20 kicks"),
	29: (22, (21,), (), "The right slingshot's switch closes: output 21 kicks"),
	31: (45, (28,), (), "A ball rests in the clock eject on switch 45: output 28 kicks it out"),
	35: (43, (30,), (24,), "The third DMC target falls: output 30 lifts the bank, and lamp 24 (Back) comes on"),
	42: (29, (29,), (), "Ball 1 rests in the up-kicker on switch 29: output 29 lifts it to the lock"),
	47: (38, (26,), (), "Ball 1 rests in the lock on switch 38: output 26 serves ball 2"),
	55: (43, (30,), (23,), "The bank falls a second time: lamp 23 (In) comes on"),
	62: (29, (29,), (), "Output 29 lifts ball 2 to the lock"),
	66: (39, (26,), (), "Ball 2 rests in the lock on switch 39: output 26 serves ball 3"),
	72: (43, (30,), (22,), "The bank falls a third time: lamp 22 (Time) comes on"),
	79: (29, (29,), (), "Output 29 lifts ball 3 to the lock"),
	82: (40, (27,), (), "Ball 3 rests in the lock on switch 40: output 27 opens the lock for multiball"),
	89: (43, (30,), (47, 56), "The bank falls in multiball: the two jackpot lamps 47 and 56 come on"),
	99: (10, (25,), (), "The first ball rests in the outhole on switch 10: output 25 kicks it into the trough"),
	120: (10, (26,), (), "After the last ball has reached the trough, output 26 serves the next one"),
}
# Outputs 31 and 32 have no cause in this game, and no program fires 22 or 24.
GAME_OUTPUTS = [*range(1, 22), 23, *range(25, 31)]


def turned(run: dict, kind: str) -> dict[int, dict[int, list[int]]]:
	return {step["step"]: {item["number"]: item["states"] for item in step["transitions"][kind]} for step in run["steps"]}


def observation(label: str, switch: int, outputs: dict[int, list[int]]) -> dict:
	return {"label": label, "input_kind": "switch", "input_address": switch, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [switch],
		"active_solenoid_addresses": sorted(number for number, values in outputs.items() if 1 in values), "transitioned_solenoid_addresses": sorted(outputs), "result": "observed"}


def game(run: dict) -> dict:
	outputs, lamps = turned(run, "solenoids"), turned(run, "lamps")
	for step, (_, fired, lit, label) in GAME_STEPS.items():
		if any(1 not in outputs[step].get(number, []) for number in fired) or any(1 not in lamps[step].get(number, []) for number in lit):
			raise ValueError(f"step {step} did not show: {label}")
		if any(1 in lamps[earlier].get(number, []) for number in lit for earlier in range(step - 3, step)):
			raise ValueError(f"step {step}: a lamp was lit before: {label}")
	seen = sorted({e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1})
	if seen != GAME_OUTPUTS:
		raise ValueError(f"unexpected outputs in the game: {seen}")
	return {
		"solenoid_addresses_seen": seen, "named_action_observations": [observation(label, switch, outputs[step]) for step, (switch, _, _, label) in GAME_STEPS.items()],
		"note": "The program itself fires 17 to 21 for the bumpers and slingshots, and PinMAME publishes them. Output 10 is on whenever 25 to 32 fire. Outputs 22, 24, 31 and 32 never appear.",
	}


def build(review_root: Path) -> dict:
	readings = json.loads((ROOT / READINGS_PATH).read_bytes())
	raw_runs, runs, walks = [], {}, {}
	for name, (driver, scenario_path, titles, _) in RUNS.items():
		run, run_sha256 = load_run(review_root, name)
		scenario = json.loads((ROOT / scenario_path).read_bytes())
		raw_runs.append({
			"name": name, "sha256": run_sha256, "scenario_path": scenario_path.as_posix(), "scenario_sha256": run["scenario"]["sha256"], "action_count": len(scenario["actions"]),
			"watch_switches": run["watch_switches"], "self_test_pulses": sum(item["after_service_pulses"] for item in checkpoints(run)),
			"nvram_initialization": "new empty isolated state directory; no NVRAM inherited", "boot_wait_s": 2.0, "snapshot_count": len(run["snapshots"]), "retained_from": f"{RUN_ROOT}/{name}/run.json",
		})
		key = name.replace("_", "-")
		if titles is None:
			runs[key] = game(run)
			continue
		walks[name] = walk(run, complete(readings, driver), titles)
		runs[key] = {"diagnostic_checkpoints": checkpoints(run), "ordered_solenoid_on_sequence": first_cycle(walks[name]["coil_sequence"]), "solenoid_addresses_seen": sorted(set(walks[name]["coil_sequence"]))}
	if len({tuple(runs[name.replace("_", "-")]["ordered_solenoid_on_sequence"]) for name in walks}) != 1:
		raise ValueError("the All Coil order differs between the drivers")
	root, root_run = walks[ROOT_DRIVER], runs["bttf-a28"]
	root_run["named_action_observations"] = [
		{"label": "Switch Test: the host closes each matrix address and holds each flipper key, and the program names it", "input_kind": "switch", "input_address": 1, "observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [number for number in range(1, 65) if number not in (15, 16)], "display_responses": root["switches"], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"},
		{"label": "Single Lamps: each press of Start steps one lamp, and the program names it", "input_kind": "switch", "input_address": 3, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [3],
			"display_responses": root["lamps"], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed"},
		{"label": "All Coil: the program fires each output in turn and names it", "input_kind": "switch", "input_address": -7, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7],
			"display_responses": root["coils"], "active_solenoid_addresses": root_run["solenoid_addresses_seen"], "transitioned_solenoid_addresses": root_run["solenoid_addresses_seen"], "result": "observed"},
	]
	root_run["limitation"] = "A name tells which feature the program assigns to an address. It does not prove that the feature is fitted, its polarity or its place."
	runs["bttf-a27"]["note"] = "Every text of bttf_a28 appeared at the same address in this run."
	runs["bttf-a21"]["note"] = "Every text appeared as the readings seed has it: 14 switches and the two flipper buttons have their words in another order."
	runs["bttf-a20"]["note"] = "Every text appeared as the readings seed has it. This program has other words for some switches and none for the unused ones."
	runs["bttf-g27"]["note"] = "This program prints German names. Every one in the readings seed appeared at its address, with the same wires."
	manifests = {name: data[3] for name, data in RUNS.items()}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_back_to_the_future_runtime_evidence.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "path": f"external:pinmame-review-artifacts/{RUN_ROOT}", "sha256": manifests[ROOT_DRIVER],
			"manifest_algorithm": "source.sha256 is the SHA-256 of bttf_a28/manifest.json. The manifests of the other runs have " + ", ".join(f"{name} {digest}" for name, digest in manifests.items() if name != ROOT_DRIVER)
				+ ". Each is compact canonical JSON with sorted keys and one LF that lists every other file below its run directory as {path, sha256, size}.",
			"license": "NOASSERTION", "quality": "observed", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
		},
		"driver_ids": list(ROM_ARCHIVES), "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": ROOT_DRIVER, "rom_archive_sha256": ROM_ARCHIVES[ROOT_DRIVER], "emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION}, "raw_runs": raw_runs,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game <driver> --rom-path <legal-ROM-root> --work-dir <fresh-state> --scenario <scenario> --boot-wait 2 --output <external-run>; ROM archives: "
				+ ", ".join(f"{driver} {digest}" for driver, digest in ROM_ARCHIVES.items()) + ".",
			"observations": {"service_language": "English on bttf_a28, bttf_a27, bttf_a21 and bttf_a20, German on bttf_g27", "display_indices_seen": [0, 1], "runs": runs},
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
			raise SystemExit("Back to the Future runtime evidence drift")
		print("Back to the Future runtime evidence matches the retained runs.")
	else:
		(ROOT / EVIDENCE_PATH).parent.mkdir(parents=True, exist_ok=True)
		(ROOT / EVIDENCE_PATH).write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

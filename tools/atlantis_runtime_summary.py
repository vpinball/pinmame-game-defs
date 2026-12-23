#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Atlantis from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, pairs every
name the ROM's coil, single-lamp and switch tests display with the public address that moved while
it was displayed, checks those pairs against the curator's tables, checks the coils that scripted
play produced, refuses runs that do not show them, and writes
``evidence/runtime/by6803/atlantis-1989-harness.json``. A test recomputes it when the runs are present.

    python tools/atlantis_runtime_summary.py --runs <review-artifacts/atlantis-1989/harness> [--check]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import build_manifest, check_manifest  # noqa: E402
from curate_atlantis import COIL_TEST, LAMPS  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

OUTPUT = ROOT / "evidence" / "runtime" / "by6803" / "atlantis-1989-harness.json"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "171be03a281e175255119dd384058fb07bbc70ab06b1f303410d474bc2856f06"
CLONE_ARCHIVE_SHA256 = "1b1657e03e23ba4e91d6d201838ab9f57b5b6853116b679ba1eb0a3f909ba1cc"
SCENARIO_DIR = "tools/harness-scenarios/by6803"
RETAINED_ROOT = "external:pinmame-review-artifacts/atlantis-1989/harness"

# run name -> driver
RUNS = {
	"coil-test": "atlantis", "single-lamps-forward": "atlantis", "single-lamps-backward": "atlantis", "single-lamps-recheck": "atlantis",
	"switch-test-low": "atlantis", "switch-test-high": "atlantis", "plug-open-boot": "atlantis", "playfield": "atlantis",
	"multiball": "atlantis", "popper-plug-tilt": "atlantis", "tournament-coil-test": "atlantist", "tournament-switch-test": "atlantist",
}
PLAY_RUNS = ("plug-open-boot", "playfield", "multiball", "popper-plug-tilt")
# Printed relay number -> public state while the ROM's lamp test lights that relay's lights and nothing else.
RELAY_LIT_STATE = {1: 0, 2: 1, 3: 0}
RELAY_PUBLICS = {LAMPS[number][0] + half for number in RELAY_LIT_STATE for half in (0, 48)}
# What the switch test shows while each public address is held.
OPEN, EXIT = "ALL SWITCH OPEN", "PRESS TEST SWITCH TO EXIT"
SWITCH_NAMES = {
	1: "DT 1 LEFT", 2: "DT 2", 3: "DT 3", 4: "DT 4 RIGHT", 6: "CREDIT", 8: "OUTHOLE",
	9: "RIGHT COINS", 10: "LEFT COINS", 11: "MIDDLE COINS", 12: "TOP LANE A", 13: "TOP LANE B", 14: "SLAM", 15: "TILT", 16: "SHOOTER LANE",
	17: "BUMPER LEFT", 18: "BUMPER MIDDLE", 19: "BUMPER RIGHT", 20: "SLING LEFT", 21: "SLING RIGHT", 22: "PLUG SENSOR", 23: "OUTLANE LEFT", 24: "OUTLANE RIGHT",
	25: "LFT TGT ORANGE", 26: "LFT TGT WHITE", 27: "LFT TGT YELLOW", 28: "RIT TGT ORANGE", 29: "RIT TGT WHITE", 30: "RIT TGT YELLOW", 31: "REBOUND", 32: "JACKPOT LOOP",
	33: "MID TGT ORANGE", 34: "MID TGT WHITE", 35: "MID TGT YELLOW", 36: "SPINNER", 37: "RAMP SENSOR", 38: "RETURN LANES", 39: "BONUS X SAUCER", 40: "POPPER DISH",
	41: "SWITCH 41", 42: "RAMP SW LOWER", 43: "RAMP SW UPPER", 44: "MARINE LOAD", 45: "HOLD BONUS", 46: "LEFT TROUGH", 47: "MIDDLE TROUGH", 48: "RIGHT TROUGH",
	82: "BUTTON RIGHT", 84: "BUTTON LEFT",
}
# (run, step label) -> coils that must fire during the step.
EXPECTED_STEPS = {
	("plug-open-boot", "boot"): {9},
	("playfield", "coin 1"): {13},
	("playfield", "checkpoint: ball eject serves a ball"): {12},
	("playfield", "ball in the shooter lane"): {19},
	("playfield", "left bumper"): {4}, ("playfield", "middle bumper"): {5}, ("playfield", "right bumper"): {6},
	("playfield", "left slingshot"): {7}, ("playfield", "right slingshot"): {8},
	("playfield", "ball in the bonus X saucer"): {11},
	("playfield", "jackpot loop"): {9},
	("playfield", "drop target 4 completes the bank"): {2, 9},
	("playfield", "ball in the outhole"): {14},
	**{("multiball", f"lock {n}: middle target {32 + n} completes the row"): {10} for n in (1, 2, 3)},
	**{("multiball", f"lock {n}: lower ramp switch"): {3} for n in (1, 2, 3)},
	**{("multiball", f"lock {n}: next ball in the shooter lane"): {12} for n in (1, 2)},
	("multiball", "checkpoint: drain plug fires at the launch"): {9},
	**{("multiball", f"checkpoint: submarine eject {n}"): {18} for n in (1, 2, 3)},
	("popper-plug-tilt", "checkpoint: popper kicks"): {1},
	("popper-plug-tilt", "checkpoint: drain plug fires"): {9},
	("popper-plug-tilt", "checkpoint: drain plug fires again"): {9},
	("popper-plug-tilt", "right flipper button"): {45, 46},
	("popper-plug-tilt", "left flipper button"): {47, 48},
	("popper-plug-tilt", "left flipper button after the tilt"): set(),
}
NOTES = {
	"coil-test": "The coil test stepped with the right flipper button. The display names each coil with its number, transistor and connector pin while the ROM pulses one public address.",
	"single-lamps-forward": "The single lamps test stepped forward with the right flipper button. The display names each lamp with its number, transistor and connector pin while the ROM flashes it.",
	"single-lamps-backward": "The single lamps test stepped backward with the left flipper button.",
	"single-lamps-recheck": "The single lamps test stepped forward and back again, which reads the lamps the one-way runs skipped.",
	"switch-test-low": "The switch test with public 1-28 held in turn. PinMAME rewrites 5 and 7 from its flipper column, so a direct write leaves the test at ALL SWITCH OPEN.",
	"switch-test-high": "The switch test with public 29-48 and the flipper column 81-88 held in turn. 84 and 82 show the left and right buttons; 81, 83 and 85-88 show no switch.",
	"plug-open-boot": "Power-up with the plug sensor open: the ROM pulses the drain plug and gives up after three tries.",
	"playfield": "A credited game, then one closure at a time on the playfield devices. The plug sensor stays closed throughout, so the ROM retries the drain plug.",
	"multiball": "Three rows of targets, three locks, the multiball launch and a jackpot loop.",
	"popper-plug-tilt": "The popper shot, the drain plug up and down with the sensor following it, both flippers and a tilt.",
	"tournament-coil-test": "The coil test of the tournament firmware.",
	"tournament-switch-test": "The switch test of the tournament firmware with public 25-48 held in turn.",
}


def load(runs: Path, name: str) -> dict:
	return json.loads((runs / f"{name}.json").read_text(encoding="utf-8"))


def events(run: dict, kind: str) -> list[dict]:
	return [event for event in run["events"] if event["event"] == kind]


def digits(text: str) -> str:
	"""The nine-segment display draws 0 as O and 5 as S; the lamp test also shows a stray glyph for 3."""
	return text.replace("O", "0").replace("S", "5")


def readings(run: dict) -> list[dict]:
	"""Every settled screen of the coil or lamp test: its name, number, transistor and pin, and its time span."""
	screen: dict[int, str] = {}
	frames = []
	for event in events(run, "display"):
		if "text" in event:
			screen[event["index"]] = event["text"]
			frames.append((event["time_s"], dict(screen)))
	end = run["events"][-1]["time_s"]
	result = []
	for index, (start, shown) in enumerate(frames):
		stop = frames[index + 1][0] if index + 1 < len(frames) else end
		match = re.match(r"^([0-9OSI]{2})\s+Q(\S\S)\s*$", shown.get(2, ""))
		if stop - start < 0.12 or not match or shown.get(3) != "J":
			continue
		connector, _, pin = digits(shown.get(4, "").strip()).partition("-")
		result.append({
			"start": start, "stop": stop, "number": int(digits(match[1])), "transistor": "Q" + digits(match[2]).lstrip("0"),
			"pin": f"CJ{int(connector)}-{int(pin)}", "name": " ".join((shown[0] + " " + shown[1]).split()),
		})
	return result


def coil_pairs(run: dict) -> dict[int, dict]:
	"""The ROM pulses each coil just before it draws the coil's name, so a pulse belongs to the next screen."""
	expected = {row[0]: (public, row[1], row[2]) for public, row in COIL_TEST.items()}
	pairs: dict[int, dict] = {}
	for reading in readings(run):
		public, transistor, pin = expected[reading["number"]]
		if (reading["transistor"], reading["pin"]) != (transistor, pin):
			raise SystemExit(f"coil test disagrees with the coil table: {reading}")
		fired = {event["number"] for event in events(run, "solenoid") if event["state"] and reading["start"] - 0.2 <= event["time_s"] <= reading["start"]} - {17, 45, 46, 47, 48}
		if fired != {public}:
			raise SystemExit(f"coil test number {reading['number']} fired {sorted(fired)}, expected {public}")
		pairs[reading["number"]] = {"name": reading["name"], "pin": reading["pin"], "public": public}
	if set(pairs) != set(expected):
		raise SystemExit(f"coil test never showed {sorted(set(expected) - set(pairs))}")
	return pairs


def lamp_pairs(runs: list[dict]) -> dict[int, dict]:
	"""The lamp that flashes while its name is shown; the previous lamp may finish one more flash."""
	pairs: dict[int, dict] = {}
	for run in runs:
		for reading in readings(run):
			number = reading["number"]
			public, _, pin, scr, *_ = LAMPS[number]
			if reading["pin"] != pin or ("?" not in reading["transistor"] and reading["transistor"] != scr):
				raise SystemExit(f"lamp test disagrees with the lamp table: {reading}")
			if number in RELAY_LIT_STATE or reading["stop"] - reading["start"] < 0.5:
				continue
			flashes = Counter(event["number"] for event in events(run, "lamp")
				if event["state"] and reading["start"] + 0.02 <= event["time_s"] <= reading["stop"] - 0.005).most_common(2)
			if not flashes or flashes[0][0] != public or (len(flashes) > 1 and flashes[1][1] * 2 > flashes[0][1]):
				raise SystemExit(f"lamp {number} flashed {flashes}, expected {public}")
			pairs[number] = {"name": reading["name"], "pin": reading["pin"], "public": public}
	expected = {number for number, row in LAMPS.items() if row[5] not in ("unfitted", "relay")}
	if set(pairs) != expected:
		raise SystemExit(f"lamp test coverage differs: {sorted(expected ^ set(pairs))}")
	return pairs


def relay_states(run: dict) -> dict[int, dict]:
	"""The state the ROM gives each relay pair while its lamp test lights that relay's lights alone."""
	result = {}
	for reading in readings(run):
		if reading["number"] not in RELAY_LIT_STATE:
			continue
		first = LAMPS[reading["number"]][0]
		middle = (reading["start"] + reading["stop"]) / 2
		# Every lamp output starts at 0, and the run records changes only.
		during, after = (dict.fromkeys(RELAY_PUBLICS, 0) for _ in range(2))
		for event in events(run, "lamp"):
			if event["number"] in RELAY_PUBLICS:
				if event["time_s"] <= middle:
					during[event["number"]] = event["state"]
				if event["time_s"] <= reading["stop"] + 0.05:
					after[event["number"]] = event["state"]
		lit = RELAY_LIT_STATE[reading["number"]]
		dark = {LAMPS[number][0] + half: 1 - state for number, state in RELAY_LIT_STATE.items() for half in (0, 48)}
		if during != {**dark, first: lit, first + 48: lit} or {n: after[n] for n in (first, first + 48)} != {first: 1 - lit, first + 48: 1 - lit}:
			raise SystemExit(f"relay {reading['number']}: {during} while shown, {after} after")
		result[reading["number"]] = {"name": reading["name"], "publics": [first, first + 48], "lit": lit}
	if set(result) != set(RELAY_LIT_STATE):
		raise SystemExit(f"lamp test showed relays {sorted(result)}")
	return result


def switch_names(run: dict) -> dict[int, str]:
	result = {}
	for snapshot in run["snapshots"]:
		match = re.match(r"^hold public (\d+) \(held\)$", snapshot["label"])
		if match:
			texts = [item["text"] for item in sorted(snapshot["displays"], key=lambda item: item["index"]) if "text" in item]
			# Displays 3 and 4 are neighbouring characters of the right module, so a word can cross them.
			result[int(match[1])] = " ".join(" ".join([*texts[:3], "".join(texts[3:])]).split())
	return result


def step_coils(step: dict) -> set[int]:
	return {item["number"] for item in step["transitions"]["solenoids"] if 1 in item["states"]} - {17}


def verify_steps(loaded: dict) -> None:
	for (name, label), coils in EXPECTED_STEPS.items():
		steps = [step for step in loaded[name]["steps"] if step["label"] == label]
		if not steps:
			raise SystemExit(f"{name}: no step labelled {label!r}")
		fired = step_coils(steps[0])
		if not coils <= fired or (not coils and fired):
			raise SystemExit(f"{name}: {label!r} fired {sorted(fired)}, expected {sorted(coils)}")


def verify_plug_retries(run: dict) -> None:
	pulses = [event for event in events(run, "solenoid") if event["number"] == 9 and event["state"] == 1]
	if len(pulses) != 3:
		raise SystemExit(f"plug-open-boot pulsed the drain plug {len(pulses)} times")


def addresses(loaded: dict, kind: str, names=None) -> list[int]:
	return sorted({event["number"] for name, run in loaded.items() if names is None or name in names for event in events(run, kind) if event.get("state")})


def raw_run_entry(runs: Path, name: str, run: dict) -> dict:
	scenario = f"{SCENARIO_DIR}/atlantis-{name}.json"
	entry = {
		"name": name,
		"sha256": file_sha256(runs / f"{name}.json"),
		"self_test_pulses": len([step for step in run["steps"] if step.get("switch") == -7]),
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
		"snapshot_count": len(run["snapshots"]),
		"retained_from": f"{RETAINED_ROOT}/{name}.json",
		"scenario_path": scenario,
		"scenario_sha256": file_sha256(ROOT / scenario),
		"action_count": run["scenario"]["action_count"],
		"watch_switches": sorted(run["watch_switches"]),
	}
	if run["scenario"]["sha256"] != entry["scenario_sha256"]:
		raise SystemExit(f"run {name} was made from a different scenario than {scenario}")
	if run["library_sha256"] != LIBRARY_SHA256:
		raise SystemExit(f"run {name} used another emulator build")
	if run["game"] != RUNS[name] or run["failure"] is not None:
		raise SystemExit(f"run {name} booted {run['game']} or failed: {run['failure']}")
	if run["initial_switches"]:
		entry["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
	return entry


def named_actions(loaded: dict) -> list[dict]:
	items = []
	for name in PLAY_RUNS:
		run = loaded[name]
		snapshots = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
		for step in run["steps"]:
			if step["type"] not in ("pulse", "set_switch"):
				continue
			fired = sorted(step_coils(step))
			items.append({
				"label": f"{name}: {step['label']}", "input_kind": "switch", "input_address": step["switch"],
				"observed_switch_addresses": [], "host_stimulus_switch_addresses": [step["switch"]],
				"active_solenoid_addresses": sorted(set(snapshots[step["label"]]["active_solenoids"])),
				"transitioned_solenoid_addresses": fired,
				"result": "observed" if fired else "no_matching_transition",
			})
	return items


def described(pairs: dict[int, dict]) -> str:
	return "; ".join(f"{number} {item['name']} {item['pin']} = public {item['public']}" for number, item in sorted(pairs.items()))


def build(runs: Path) -> dict:
	loaded = {name: load(runs, name) for name in RUNS}
	coils = coil_pairs(loaded["coil-test"])
	clone_coils = coil_pairs(loaded["tournament-coil-test"])
	if {n: item["name"] for n, item in coils.items()} != {n: item["name"] for n, item in clone_coils.items()}:
		raise SystemExit("the two firmwares name the coils differently")
	lamps = lamp_pairs([loaded[name] for name in ("single-lamps-forward", "single-lamps-backward", "single-lamps-recheck")])
	relays = relay_states(loaded["single-lamps-backward"])
	switches = {**switch_names(loaded["switch-test-low"]), **switch_names(loaded["switch-test-high"])}
	clone_switches = switch_names(loaded["tournament-switch-test"])
	if any(switches[n] != text for n, text in clone_switches.items()) or set(clone_switches) != set(range(25, 49)):
		raise SystemExit("the two firmwares name the switches differently")
	verify_switches(switches)
	verify_steps(loaded)
	verify_plug_retries(loaded["plug-open-boot"])
	digest = check_manifest(runs, "atlantis")
	files = build_manifest(runs, "atlantis")["files"]
	observations = {
		"display_indices_seen": sorted({event["index"] for run in loaded.values() for event in events(run, "display") if "text" in event}),
		"lamp_addresses_seen": addresses(loaded, "lamp"),
		"lamp_addresses_driven_outside_self_test": addresses(loaded, "lamp", PLAY_RUNS),
		"named_action_observations": named_actions(loaded),
		"physical_service_solenoid_to_public": {"%02d" % number: item["public"] for number, item in sorted(coils.items())},
		"runs": {},
		"solenoid_addresses_seen": addresses(loaded, "solenoid"),
	}
	for name, run in loaded.items():
		note = NOTES[name]
		if name == "coil-test":
			note += " Shown: " + described(coils) + "."
		elif name == "single-lamps-forward":
			note += " All three lamp runs together show: " + described(lamps) + "."
		elif name == "single-lamps-backward":
			note += " The test lights one relay's circuit and keeps the other two dark, which gives the sense of the three relays: " + "; ".join(
				f"{number} {item['name']} are on with public {item['publics'][0]} and {item['publics'][1]} at {item['lit']}" for number, item in sorted(relays.items())) + "; the other two pairs hold their dark state at the middle of each screen, once the previous lamp has finished its last flash."
		elif name.startswith("switch-test"):
			note += " Shown: " + "; ".join(f"{n} {text}" for n, text in sorted(switch_names(run).items())) + "."
		observations["runs"][name] = {"note": note, "solenoid_addresses_seen": addresses({name: run}, "solenoid")}
	return {
		"driver_ids": ["atlantis", "atlantist"],
		"extractor": {"id": "tools/atlantis_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": ["bally.atlantis.1989"],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": "python tools/run_pinmame_harness.py --library <pinned-libpinmame> --game <driver> --rom-path <read-only-user-rom-root> --work-dir <new-isolated-state> --scenario tools/harness-scenarios/by6803/<scenario>.json --output <external-run.json>; handle-mechanics 0 and keyboard handling off. Each set_switch or pulse is a host stimulus, never a ROM observation. Outputs 18, 19 and 20 read asserted for a moment while the ROM initialises its PIAs at power-up; that is not a coil pulse. "
				f"The tournament-* runs boot atlantist, whose ROM archive has SHA-256 {CLONE_ARCHIVE_SHA256}; every other run boots atlantis.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "atlantis",
			"observations": observations,
			"raw_runs": [raw_run_entry(runs, name, loaded[name]) for name in RUNS],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "source.sha256 is a directory manifest digest, not a file hash: the SHA-256 recorded in manifest.sha256 beside manifest.json, built by tools/build_external_evidence_manifest.py, which lists every file below source.path as {path, size, sha256} with path relative and POSIX-separated, sorted by path, serialised as compact canonical JSON (separators=(',',':'), sort_keys=True, ensure_ascii=False) plus a newline, encoded UTF-8. "
				f"At capture time the tree held {len(files)} files totalling {sum(item['size'] for item in files)} bytes. Individual run hashes are in runtime.raw_runs[].sha256.",
			"path": RETAINED_ROOT,
			"quality": "observed",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"sha256": digest,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def verify_switches(shown: dict[int, str]) -> None:
	if set(shown) != set(range(1, 49)) | set(range(81, 89)):
		raise SystemExit(f"switch test held {sorted(shown)}")
	for number, text in shown.items():
		if number in SWITCH_NAMES:
			if text != SWITCH_NAMES[number] + " CLOSED":
				raise SystemExit(f"switch test: public {number} showed {text!r}")
		elif text not in (OPEN, EXIT):
			raise SystemExit(f"switch test: public {number} showed {text!r}")


def render(document: dict) -> str:
	return json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = render(build(args.runs))
	if args.check:
		if OUTPUT.read_bytes() != text.encode("utf-8"):
			print(f"{OUTPUT.relative_to(ROOT).as_posix()} differs from the retained runs", file=sys.stderr)
			return 1
		print("Atlantis runtime summary matches the retained runs.")
		return 0
	OUTPUT.parent.mkdir(parents=True, exist_ok=True)
	OUTPUT.write_bytes(text.encode("utf-8"))
	print(f"wrote {OUTPUT.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

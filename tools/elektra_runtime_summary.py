#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Elektra from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, derives every
observation the definition cites (the printed-number to public-address pairing of the ROM's
solenoid test, the switch test's displayed numbers, the coils and lamps that gameplay closures,
the lower level and the tilt produce), refuses runs that do not show them, and writes
``evidence/runtime/by35/elektra-1981-harness.json``. With ``--set lower-tilt`` it does the same for the
two later runs that tilt the machine during the lower level, whose summary is
``evidence/runtime/by35/elektra-1981-lower-tilt.json``. A test recomputes both when the runs are present.

    python tools/elektra_runtime_summary.py --runs <review-artifacts/elektra-1981/harness> [--check]
    python tools/elektra_runtime_summary.py --set lower-tilt --runs <review-artifacts/elektra-1981/harness-lower-tilt> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import file_sha256  # noqa: E402
from build_external_evidence_manifest import build_manifest, check_manifest  # noqa: E402

OUTPUTS = {
	"harness": ROOT / "evidence" / "runtime" / "by35" / "elektra-1981-harness.json",
	"lower-tilt": ROOT / "evidence" / "runtime" / "by35" / "elektra-1981-lower-tilt.json",
}
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_ARCHIVE_SHA256 = "1e299cf00055aae3794e3543491ad5506cda1928dd5a294ea8c8f2a7262d5a5b"
SCENARIO_DIR = "tools/harness-scenarios/by35"
RETAINED_ROOTS = {
	"harness": "external:pinmame-review-artifacts/elektra-1981/harness",
	"lower-tilt": "external:pinmame-review-artifacts/elektra-1981/harness-lower-tilt",
}
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x7C: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x67: "9", 0x00: " "}

# run name -> scenario file
RUNS = {
	"solenoid-test": "elektra-solenoid-test.json",
	"switch-test": "elektra-switch-test.json",
	"gameplay": "elektra-gameplay.json",
	"lower-level": "elektra-lower-level.json",
	"lower-order-tilt": "elektra-lower-order-tilt.json",
}
# Printed solenoid test number -> public address the ROM fires while it displays that number.
EXPECTED_PAIRS = {1: 6, 2: 10, 3: 11, 4: 8, 5: 9, 6: 12, 7: 7, 8: 13, 9: 17, 10: 18, 11: 19}
# (run, first step with this label) -> (coils that must fire, lamps that must end on, lamps that must end off).
# The coin lockout (18) is re-energised by the ROM on its own schedule, so it is only required
# where it is listed.
EXPECTED_STEPS = {
	("gameplay", "public 39 right slingshot"): ({9}, set(), set()),
	("gameplay", "public 40 left slingshot"): ({8}, set(), set()),
	("gameplay", "public 31 middle #3 target / lower level #6"): ({17}, set(), set()),
	("gameplay", "public 4 top saucer: ball enters"): ({10}, set(), set()),
	("gameplay", "public 3 right saucer: ball enters"): ({11}, set(), set()),
	("gameplay", "public 84 generic left flipper button held"): ({47, 48}, set(), set()),
	("gameplay", "public 82 generic right flipper button held"): ({45, 46}, set(), set()),
	("gameplay", "public 6 credit button"): ({7, 19}, set(), set()),
	("lower-level", "public 1 ball in play drains into the outhole slot"): (set(), {102, 118}, {63}),
	("lower-level", "lower level start"): ({13}, set(), set()),
	("lower-level", "public 84 generic left flipper button held"): ({47, 48}, set(), set()),
	("lower-level", "public 82 generic right flipper button held"): ({45, 46}, set(), set()),
	("lower-level", "public 21 lower level #1 target"): (set(), {68}, set()),
	("lower-level", "public 22 lower level #2 target"): (set(), {84}, set()),
	("lower-level", "public 23 lower level #3 target"): (set(), {86, 116, 117}, {68, 84}),
	("lower-level", "public 29 lower level #4 target"): (set(), {69}, set()),
	("lower-level", "public 30 lower level #5 target"): (set(), {85}, set()),
	("lower-level", "public 31 lower level #6 target"): (set(), {70, 101}, set()),
	("lower-level", "public 8 lower ball returns to the lower level saucer"): ({7, 12}, {63}, {102, 115, 116, 117, 118}),
	("lower-order-tilt", "public 23 lower level #3 target first"): (set(), {100}, set()),
	("lower-order-tilt", "public 22 lower level #2 target"): (set(), {84, 116}, set()),
	("lower-order-tilt", "public 31 lower level #6 target first"): (set(), {101}, set()),
	("lower-order-tilt", "public 30 lower level #5 target"): (set(), {85, 117}, set()),
	("lower-order-tilt", "public 15 tilt"): (set(), {61}, set()),
}
# Lamps a tilt of the main game must not light: it lights 61. A tilt during the lower level lights 117,
# TILT (BACKBOX) on the A9 sheet, instead; the second set of runs shows that.
NOT_LIT_BY_TILT = {116, 117}
TILT_RUNS = {"lower-tilt": "elektra-lower-tilt.json", "lower-tilt-repeat": "elektra-lower-tilt.json"}
TILT_NOTE = (
	"As the lower-level run up to the lower ball leaving its saucer, then the first left target, three seconds without a stimulus and the tilt (15), "
	"with the lower ball still in play. The tilt drops the flipper relay (19) and lights 117 within a tenth of a second; no other lamp ends that step changed, and 61 stays off. "
	"When the ball returns to the lower saucer (8), 117 goes off with the lower level's lamps, 61 lights for two seconds and 19 comes back."
)
NOTES = {
	"solenoid-test": "Fresh NVRAM; the self-test button (-7) is pressed three times to reach the solenoid test, which fires one public address at a time while all four player displays show its printed identification number. The pairing repeated identically on every cycle recorded.",
	"switch-test": "Fresh NVRAM; five self-test presses reach the switch test, then every public matrix address 1-48 is held and released in turn. Each of 1-40 makes the player displays show its own number; 41-48 produce no number.",
	"gameplay": "Coin on public 10, credit on public 6 with the known-working table's trough model (outhole slot 1, kicker position 2 and lower saucer 8 closed at power-up), then one closure at a time. The default option switches are the driver's input-port defaults; the harness never sets them.",
	"lower-level": "As gameplay, then the units needed for the lower level at the default option switches: the top targets 21-23 twice and two rounds of both in-line drop targets (18, 19) plus the captive-ball back target (20). The drain starts the lower level, the lower targets and rollovers are struck, and the lower ball's return to the lower saucer (8) ends it.",
	"lower-order-tilt": "The lower-level prefix, then the lower targets struck right to left on each side (23, 22, 21, then 31, 30, 29), the ball's return, the next ball and a tilt (15).",
}


def decode(segments: list[int]) -> str:
	return "".join(SEGMENTS.get(value & 0x7F, "?") for value in segments)


def load(runs: Path, name: str) -> dict:
	return json.loads((runs / f"{name}.json").read_text(encoding="utf-8"))


def events(run: dict, kind: str) -> list[dict]:
	return sorted((event for event in run["events"] if event["event"] == kind), key=lambda event: event["time_s"])


def solenoid_test_pairs(run: dict) -> dict[int, int]:
	displays = [event for event in events(run, "display") if event["index"] == 0]
	pairs: dict[int, set[int]] = {}
	for event in events(run, "solenoid"):
		if event["state"] != 1 or event["number"] in (45, 46, 47, 48):
			continue
		readings = {decode(item["segments"]).strip() for item in displays
			if event["time_s"] - 0.45 <= item["time_s"] <= event["time_s"] + 0.45}
		readings.discard("")
		numbers = {int(text) for text in readings if len(text) == 2 and text.isdigit() and text != "00"}
		if len(numbers) == 1:
			pairs.setdefault(numbers.pop(), set()).add(event["number"])
	result = {}
	for printed, addresses in sorted(pairs.items()):
		if len(addresses) != 1:
			raise SystemExit(f"solenoid test number {printed} fired more than one address: {sorted(addresses)}")
		result[printed] = addresses.pop()
	if result != EXPECTED_PAIRS:
		raise SystemExit(f"solenoid test pairs differ: {result}")
	return result


def switch_test_numbers(run: dict) -> dict[int, list[str]]:
	displays = [event for event in events(run, "display") if event["index"] == 0]
	holds = [event for event in events(run, "switch") if event.get("number", 0) > 0]
	shown: dict[int, list[str]] = {}
	for index, hold in enumerate(holds):
		if hold["state"] != 1:
			continue
		release = next(item for item in holds[index + 1:] if item["number"] == hold["number"])
		readings = sorted({decode(item["segments"]).strip() for item in displays
			if hold["time_s"] < item["time_s"] <= release["time_s"] + 0.2} - {""})
		shown[hold["number"]] = readings
	for number in range(1, 49):
		readings = shown.get(number)
		if readings is None:
			raise SystemExit(f"switch test never held public {number}")
		if number <= 40 and "%02d" % number not in readings:
			raise SystemExit(f"switch test: public {number} did not show its own number: {readings}")
		if number > 40 and readings:
			raise SystemExit(f"switch test: public {number} showed {readings}")
	return shown


def paired_steps(run: dict) -> list[tuple[dict, dict, dict]]:
	"""Each step with the snapshots taken before and after it (the first snapshot is the booted state)."""
	steps, snapshots = run["steps"], run["snapshots"]
	if len(snapshots) != len(steps) + 1 or any(step["label"] != after["label"] for step, after in zip(steps, snapshots[1:])):
		raise SystemExit("snapshots do not pair with the steps")
	return [(step, snapshots[index], snapshots[index + 1]) for index, step in enumerate(steps)]


def step_summary(step: dict, before: dict, after: dict) -> tuple[list[int], list[int], list[int]]:
	"""Coils fired during the step and lamps whose state differs across it; lamps that flashed are omitted."""
	fired = sorted({item["number"] for item in step["transitions"]["solenoids"] if 1 in item["states"]})
	was, now = set(before["active_lamps"]), set(after["active_lamps"])
	on, off = [], []
	for item in step["transitions"]["lamps"]:
		number = item["number"]
		if len(item["states"]) > 3 or (number in was) == (number in now):
			continue
		(on if number in now else off).append(number)
	return fired, sorted(on), sorted(off)


def verify_steps(loaded: dict) -> None:
	for (name, label), (coils, lamps_on, lamps_off) in EXPECTED_STEPS.items():
		matches = [triple for triple in paired_steps(loaded[name]) if triple[0]["label"] == label]
		if not matches:
			raise SystemExit(f"{name}: no step labelled {label!r}")
		fired, on, off = step_summary(*matches[0])
		if not coils <= set(fired) or not lamps_on <= set(on) or not lamps_off <= set(off):
			raise SystemExit(f"{name}: {label!r} fired {fired}, lamps on {on}, off {off}")
	tilt = next(step for step in loaded["lower-order-tilt"]["steps"] if step["label"] == "public 15 tilt")
	lit = {item["number"] for item in tilt["transitions"]["lamps"] if 1 in item["states"]}
	if lit & NOT_LIT_BY_TILT:
		raise SystemExit(f"tilt lit {sorted(lit & NOT_LIT_BY_TILT)}")


def verify_lower_tilt(name: str, run: dict) -> None:
	"""Only a tilt lights 117 here: not the target, not the wait before it, and 61 stays off until the ball is back."""
	labels = [step["label"] for step in run["steps"]]
	at = labels.index("public 15 tilt on the lower level")
	target, tilt, back = run["steps"][at - 1], run["steps"][at], run["steps"][at + 1]
	if target["label"] != "public 21 lower level #1 target" or back["label"] != "public 8 lower ball returns to the lower level saucer":
		raise SystemExit(f"{name}: the tilt does not stand between the first lower target and the ball's return")
	triples = paired_steps(run)
	before, after, end = triples[at][1], triples[at][2], triples[at + 1][2]
	if 118 not in before["active_lamps"] or {61, 117} & set(before["active_lamps"]):
		raise SystemExit(f"{name}: lamps before the tilt: {before['active_lamps']}")
	pressed = next(event["time_s"] for event in events(run, "switch") if event["number"] == 15 and event["state"] == 1)
	lit = next(event["time_s"] for event in events(run, "lamp") if event["number"] == 117 and event["state"] == 1 and event["time_s"] > pressed)
	if lit - pressed > 0.1 or step_summary(tilt, before, after) != ([], [117], []) or 61 in after["active_lamps"]:
		raise SystemExit(f"{name}: the tilt does not light 117 alone")
	changed = {item["number"]: item["states"] for item in tilt["transitions"]["solenoids"]}
	if changed.get(19) != [0]:
		raise SystemExit(f"{name}: the tilt does not drop the flipper relay: {changed}")
	if {61, 117, 118} & set(end["active_lamps"]) or {item["number"]: item["states"] for item in back["transitions"]["lamps"]}.get(61) != [1, 0]:
		raise SystemExit(f"{name}: the ball's return does not end the lower level and its tilt")


def described_steps(run: dict) -> str:
	parts = []
	for step, before, after in paired_steps(run):
		if step["type"] not in ("pulse", "set_switch", "wait"):
			continue
		fired, on, off = step_summary(step, before, after)
		if not (fired or on or off):
			continue
		parts.append(f"{step['label']}: fired {fired or 'nothing'}, lamps on {on or 'none'}, off {off or 'none'}")
	return "; ".join(parts)


def addresses(loaded: dict, kind: str, names=None) -> list[int]:
	seen = set()
	for name, run in loaded.items():
		if names is not None and name not in names:
			continue
		seen |= {event["number"] for event in run["events"] if event["event"] == kind and event.get("state")}
	return sorted(seen)


def raw_run_entry(runs: Path, name: str, run: dict, group: str) -> dict:
	scenario = {**RUNS, **TILT_RUNS}[name]
	entry = {
		"name": name,
		"sha256": file_sha256(runs / f"{name}.json"),
		"self_test_pulses": len([step for step in run["steps"] if step.get("switch") == -7]),
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
		"snapshot_count": len(run["snapshots"]),
		"retained_from": f"{RETAINED_ROOTS[group]}/{name}.json",
		"scenario_path": f"{SCENARIO_DIR}/{scenario}",
		"scenario_sha256": file_sha256(ROOT / SCENARIO_DIR / scenario),
		"action_count": run["scenario"]["action_count"],
		"watch_switches": sorted(run["watch_switches"]),
	}
	if run["scenario"]["sha256"] != entry["scenario_sha256"]:
		raise SystemExit(f"run {name} was made from a different scenario than {entry['scenario_path']}")
	if run["library_sha256"] != LIBRARY_SHA256:
		raise SystemExit(f"run {name} used another emulator build")
	if run["game"] != "elektra":
		raise SystemExit(f"run {name} booted {run['game']}")
	if run["initial_switches"]:
		entry["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
	return entry


def named_actions(run: dict, name: str) -> list[dict]:
	items = []
	snapshots = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
	for step in run["steps"]:
		if step["type"] not in ("pulse", "set_switch") or step["switch"] < 1:
			continue
		transitioned = sorted({item["number"] for item in step["transitions"]["solenoids"]})
		snapshot = snapshots.get(step["label"], {"active_solenoids": []})
		items.append({
			"label": f"{name}: {step['label']}",
			"input_kind": "switch",
			"input_address": step["switch"],
			"observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [step["switch"]],
			"active_solenoid_addresses": sorted(set(snapshot["active_solenoids"])),
			"transitioned_solenoid_addresses": transitioned,
			"result": "observed" if transitioned else "no_matching_transition",
		})
	return items


def build(runs: Path) -> dict:
	"""The summary of the five runs of the service tests, the main game and the lower level."""
	loaded = {name: load(runs, name) for name in RUNS}
	pairs = solenoid_test_pairs(loaded["solenoid-test"])
	switch_test_numbers(loaded["switch-test"])
	verify_steps(loaded)
	observations = {
		"display_indices_seen": sorted({event["index"] for run in loaded.values() for event in run["events"] if event["event"] == "display"}),
		"lamp_addresses_seen": addresses(loaded, "lamp"),
		"lamp_addresses_driven_outside_self_test": addresses(loaded, "lamp", {"gameplay", "lower-level", "lower-order-tilt"}),
		"named_action_observations": named_actions(loaded["gameplay"], "gameplay"),
		"physical_service_solenoid_to_public": {str(printed): public for printed, public in pairs.items()},
		"runs": {},
		"solenoid_addresses_seen": addresses(loaded, "solenoid"),
	}
	for name, run in loaded.items():
		note = NOTES[name]
		if name in ("gameplay", "lower-level", "lower-order-tilt"):
			note += " Steps (coils fired, lamps whose final state changed, lamps that kept flashing omitted): " + described_steps(run) + "."
		observations["runs"][name] = {"note": note, "solenoid_addresses_seen": addresses({name: run}, "solenoid")}
	return document("harness", runs, loaded, observations)


def build_lower_tilt(runs: Path) -> dict:
	"""The summary of the two runs that tilt the machine during the lower level."""
	loaded = {name: load(runs, name) for name in TILT_RUNS}
	observations = {
		"display_indices_seen": sorted({event["index"] for run in loaded.values() for event in run["events"] if event["event"] == "display"}),
		"lamp_addresses_seen": addresses(loaded, "lamp"),
		"named_action_observations": named_actions(loaded["lower-tilt"], "lower-tilt"),
		"runs": {},
		"solenoid_addresses_seen": addresses(loaded, "solenoid"),
	}
	for name, run in loaded.items():
		verify_lower_tilt(name, run)
		observations["runs"][name] = {"note": TILT_NOTE + " Steps (coils fired, lamps whose final state changed, lamps that kept flashing omitted): " + described_steps(run) + ".",
			"solenoid_addresses_seen": addresses({name: run}, "solenoid")}
	return document("lower-tilt", runs, loaded, observations)


BUILDERS = {"harness": build, "lower-tilt": build_lower_tilt}


def document(group: str, runs: Path, loaded: dict, observations: dict) -> dict:
	digest = check_manifest(runs, "elektra")
	files = build_manifest(runs, "elektra")["files"]
	return {
		"driver_ids": ["elektra"],
		"extractor": {"id": "tools/elektra_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": ["bally.elektra.1981"],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": "python tools/run_pinmame_harness.py --library <pinned-libpinmame> --game elektra --rom-path <read-only-user-rom-root> --work-dir <new-isolated-state> --scenario tools/harness-scenarios/by35/<scenario>.json --output <external-run.json>; handle-mechanics 0 and keyboard handling off. The harness never calls PinmameSetDIP, so every run used the driver's input-port option-switch defaults from src/wpc/by35.h BY35_COMPORTS. Each set_switch or pulse is a host stimulus, never a ROM observation.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": "elektra",
			"observations": observations,
			"raw_runs": [raw_run_entry(runs, name, run, group) for name, run in loaded.items()],
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "source.sha256 is a directory manifest digest, not a file hash: the SHA-256 recorded in manifest.sha256 beside manifest.json, built by tools/build_external_evidence_manifest.py, which lists every file below source.path as {path, size, sha256} with path relative and POSIX-separated, sorted by path, serialised as compact canonical JSON (separators=(',',':'), sort_keys=True, ensure_ascii=False) plus a newline, encoded UTF-8. "
				f"At capture time the tree held {len(files)} files totalling {sum(item['size'] for item in files)} bytes. Individual run hashes are in runtime.raw_runs[].sha256.",
			"path": RETAINED_ROOTS[group],
			"quality": "observed",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"sha256": digest,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def render(document: dict) -> str:
	return json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--set", choices=sorted(BUILDERS), default="harness")
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	output = OUTPUTS[args.set]
	text = render(BUILDERS[args.set](args.runs))
	if args.check:
		if output.read_bytes() != text.encode("utf-8"):
			print(f"{output.relative_to(ROOT).as_posix()} differs from the retained runs", file=sys.stderr)
			return 1
		print("Elektra runtime summary matches the retained runs.")
		return 0
	output.write_bytes(text.encode("utf-8"))
	print(f"wrote {output.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Build a Bally 6803 alphanumeric game's compact runtime evidence from its retained raw harness runs.

The raw traces stay outside the repository.  A claims seed names every run with its driver, its
scenario and its SHA-256, and states what the run must show: the name, transistor and pin that the
solenoid and single-lamp tests display with the public address that moved, the name the switch test
displays for every held switch, and, step by step, the coils a closure fired and the texts it led
to.  `manual_numbers` lists the solenoids that the manual's self-test table numbers otherwise than
the public address.  Two more claims read the clock: how often the ROM repeats a coil by itself, and in which order
a flasher chase runs.  A run that differs from its digest or does not show a claim stops the build.

    python tools/by6803_runtime_summary.py --seed tools/seeds/bally/<game>-runtime.json --runs <runs> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import build_manifest, canonical_bytes as manifest_bytes  # noqa: E402
from by35_runtime_summary import SELF_TEST, ClaimError, _observations, _require, step_windows  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json  # noqa: E402

SCENARIO_DIR = "tools/harness-scenarios/by6803"
# Public 17 follows a switch strobe that the CPU drives all the time, and 45-48 follow the flipper buttons.
NOT_COILS = {17, 45, 46, 47, 48}
SETTLED_S = 0.12


def digits(text: str) -> str:
    """The display draws 0 as O and 5 as S."""
    return text.replace("O", "0").replace("S", "5")


def screens(run: dict[str, Any]) -> list[tuple[float, float, dict[int, str]]]:
    """Every settled screen with its time span: the text of each display row by index."""
    shown: dict[int, str] = {}
    frames = []
    for event in run["events"]:
        if event["event"] == "display" and "text" in event:
            shown[event["index"]] = event["text"]
            frames.append((event["time_s"], dict(shown)))
    ends = [time for time, _ in frames[1:]] + [run["events"][-1]["time_s"]]
    return [(start, end, rows) for (start, rows), end in zip(frames, ends) if end - start >= SETTLED_S]


def line(rows: dict[int, str]) -> str:
    return " ".join(" ".join(rows[index] for index in sorted(rows)).split())


def named_screens(run: dict[str, Any]) -> list[dict[str, Any]]:
    """The screens of the solenoid and lamp tests: a name, a transistor and a connector pin."""
    result = []
    for start, end, rows in screens(run):
        transistor = re.match(r"^Q([0-9OS]{2})\s*$", rows.get(2, ""))
        pin = re.match(r"^([0-9OS]{2})-([0-9OS]{2})\s*$", rows.get(4, ""))
        if transistor and pin and rows.get(3) == "J":
            result.append({"start": start, "end": end, "shown": [" ".join((rows[0] + " " + rows[1]).split()), "Q" + digits(transistor[1]),
                                                                    f"J{int(digits(pin[1]))}-{int(digits(pin[2]))}"]})
    return result


def solenoid_test(run: dict[str, Any]) -> dict[int, list[str]]:
    """The ROM pulses each coil just before it draws the coil's name, so a pulse belongs to the next screen."""
    pairs: dict[int, list[str]] = {}
    for screen in named_screens(run):
        fired = {e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] and screen["start"] - 0.25 <= e["time_s"] <= screen["start"]} - NOT_COILS
        _require(len(fired) == 1, f"solenoid test screen {screen['shown']} follows the pulses {sorted(fired)}")
        number = fired.pop()
        _require(pairs.setdefault(number, screen["shown"]) == screen["shown"], f"solenoid {number} is shown under two names")
    return pairs


def lamp_test(run: dict[str, Any]) -> dict[int, list[str]]:
    """The lamp that flashes while its name is shown; the previous lamp may finish one more flash."""
    pairs: dict[int, list[str]] = {}
    for screen in named_screens(run):
        if screen["end"] - screen["start"] < 0.7:
            continue
        flashes = Counter(e["number"] for e in run["events"] if e["event"] == "lamp" and e["state"] and screen["start"] + 0.02 <= e["time_s"] <= screen["end"] - 0.005).most_common(2)
        _require(bool(flashes) and flashes[0][1] >= 5 and (len(flashes) < 2 or flashes[1][1] * 2 <= flashes[0][1]), f"lamp test screen {screen['shown']} shows no single flashing lamp: {flashes}")
        _require(pairs.setdefault(flashes[0][0], screen["shown"]) == screen["shown"], f"lamp {flashes[0][0]} is shown under two names")
    return pairs


def switch_test(run: dict[str, Any]) -> dict[int, str]:
    """The name the switch test shows while exactly one switch is held."""
    shown: dict[int, str] = {}
    held: dict[int, float] = {}
    spans = []
    for event in run["events"]:
        if event["event"] != "switch" or event["number"] <= 0:
            continue
        if event["state"]:
            held[event["number"]] = event["time_s"]
        elif event["number"] in held:
            spans.append((event["number"], held.pop(event["number"]), event["time_s"]))
    for number, start, end in spans:
        texts = {line(rows)[:-len(" CLOSED")] for time, _, rows in screens(run) if start <= time < end and line(rows).endswith(" CLOSED")}
        if texts:
            _require(len(texts) == 1 and shown.setdefault(number, min(texts)) in texts, f"the switch test shows {sorted(texts)} for {number}")
    return shown


def coils(run: dict[str, Any], start: float, end: float, ignored: set[int]) -> list[int]:
    return [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] and start <= e["time_s"] < end and e["number"] not in ignored]


def check_step(name: str, run: dict[str, Any], claim: dict[str, Any], background: set[int]) -> None:
    label = claim["step"]
    windows = step_windows(run)
    _require(label in windows, f"{name}: no single step {label!r}")
    start, end = windows[label]
    if "coils" in claim:
        found = coils(run, start, end, {17} | (background - set(claim["coils"])))
        _require(found == claim["coils"], f"{name}: {label!r} fired {found}, not {claim['coils']}")
    if "dropped" in claim:
        dropped = {e["number"] for e in run["events"] if e["event"] == "solenoid" and not e["state"] and start <= e["time_s"] < end}
        _require(set(claim["dropped"]) <= dropped, f"{name}: {label!r} did not drop {claim['dropped']}")
    shown = [line(rows) for time, _, rows in screens(run) if start <= time < end]
    for text in claim.get("texts", []):
        _require(text in shown, f"{name}: {label!r} did not show {text!r}, but {shown[-4:]}")
    flashes = Counter(e["number"] for e in run["events"] if e["event"] == "lamp" and start <= e["time_s"] < end)
    _require(all(flashes[number] >= 3 for number in claim.get("flashing", [])), f"{name}: {label!r} did not flash {claim.get('flashing')}")


def check_repeat(name: str, run: dict[str, Any], claim: dict[str, Any]) -> None:
    """The ROM repeats the coil by itself: every gap between two pulses after the named step lies within the limits."""
    start = step_windows(run)[claim["after"]][1]
    times = [e["time_s"] for e in run["events"] if e["event"] == "solenoid" and e["state"] and e["number"] == claim["coil"] and e["time_s"] >= start]
    gaps = [later - earlier for earlier, later in zip(times, times[1:])]
    low, high = claim["every_s"]
    _require(len(gaps) >= claim["gaps"] and all(low <= gap <= high for gap in gaps), f"{name}: coil {claim['coil']} repeats after {[round(gap, 2) for gap in gaps]} seconds")


def check_chase(name: str, run: dict[str, Any], claim: dict[str, Any]) -> None:
    """The listed lamps light one after the other in this order, round after round, with this period."""
    start, end = step_windows(run)[claim["step"]]
    order = claim["order"]
    lit = [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "lamp" and e["state"] and start <= e["time_s"] < end and e["number"] in order]
    sequence = [entry for entry, before in zip(lit, [(0.0, 0)] + lit) if entry[1] != before[1]]
    first = next((index for index, (_, number) in enumerate(sequence) if number == order[0]), None)
    _require(first is not None, f"{name}: {claim['step']!r} never lights {order[0]}")
    sequence = sequence[first:]
    rounds = len(sequence) // len(order)
    _require(rounds >= claim["rounds"], f"{name}: {claim['step']!r} shows {rounds} rounds")
    _require([number for _, number in sequence[:rounds * len(order)]] == order * rounds, f"{name}: {claim['step']!r} lights {[number for _, number in sequence[:3 * len(order)]]}")
    starts = [sequence[index * len(order)][0] for index in range(rounds)]
    low, high = claim["period_s"]
    _require(all(low <= later - earlier <= high for earlier, later in zip(starts, starts[1:])), f"{name}: {claim['step']!r} has the round starts {starts}")


def load_runs(seed: dict[str, Any], runs: Path) -> dict[str, dict[str, Any]]:
    loaded = {}
    for name, entry in seed["runs"].items():
        path = runs / entry["file"]
        _require(path.is_file(), f"run {name} is missing: {path}")
        _require(file_sha256(path) == entry["sha256"], f"run {name} differs from its pinned digest")
        run = load_json(path)
        _require(run["failure"] is None and run["library_sha256"] == seed["library_sha256"] and run["game"] == entry["driver"] and run["handle_mechanics"] == 0,
                 f"run {name} is not a clean run of {entry['driver']} on the pinned library")
        _require(run["scenario"]["sha256"] == file_sha256(ROOT / SCENARIO_DIR / entry["scenario"]), f"run {name} used another scenario than {entry['scenario']}")
        loaded[name] = run
    return loaded


def check_claims(seed: dict[str, Any], loaded: dict[str, dict[str, Any]]) -> None:
    for key, read in (("solenoid_test", solenoid_test), ("lamp_test", lamp_test)):
        claim = {int(number): shown for number, shown in seed[key]["shown"].items()}
        seen: set[int] = set()
        for name in seed[key]["runs"]:
            found = read(loaded[name])
            seen |= set(found)
            wrong = {number: shown for number, shown in found.items() if claim.get(number) != shown}
            _require(not wrong, f"{name}: the {key.replace('_', ' ')} shows {wrong}")
        _require(seen == set(claim), f"the {key.replace('_', ' ')} never shows {sorted(set(claim) - seen)}")
    found_switches: dict[int, str] = {}
    for name in seed["switch_test"]["runs"]:
        for number, text in switch_test(loaded[name]).items():
            _require(found_switches.setdefault(number, text) == text, f"{name}: the switch test shows {text!r} for {number}")
    _require({str(number): text for number, text in found_switches.items()} == seed["switch_test"]["shown"], f"the switch test shows {found_switches}")
    background = set(seed["background_coils"])
    for claim in seed["steps"]:
        for name in claim["runs"]:
            check_step(name, loaded[name], claim, background)
    for claim in seed["repeats"]:
        check_repeat(claim["run"], loaded[claim["run"]], claim)
    for claim in seed["chases"]:
        check_chase(claim["run"], loaded[claim["run"]], claim)
    silent = set(seed["never_driven"])
    for name, run in loaded.items():
        _require(not silent & set(coils(run, 0.0, float("inf"), set())), f"{name}: drove one of {sorted(silent)}")


def _raw_run(seed: dict[str, Any], name: str, run: dict[str, Any]) -> dict[str, Any]:
    entry = seed["runs"][name]
    result = {
        "name": name,
        "sha256": entry["sha256"],
        "nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
        "snapshot_count": len(run["snapshots"]),
        "retained_from": f"{seed['retained_root']}/{entry['file']}",
        "scenario_path": f"{SCENARIO_DIR}/{entry['scenario']}",
        "scenario_sha256": run["scenario"]["sha256"],
        "action_count": run["scenario"]["action_count"],
        "self_test_pulses": sum(1 for step in run["steps"] if step.get("switch") == SELF_TEST),
    }
    if run["watch_switches"]:
        result["watch_switches"] = sorted(run["watch_switches"])
    if run["initial_switches"]:
        result["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
    return result


def build(seed_path: Path, runs: Path) -> dict[str, Any]:
    seed = load_json(seed_path)
    loaded = load_runs(seed, runs)
    check_claims(seed, loaded)
    manifest = build_manifest(runs, seed["game"])
    others = ", ".join(f"{driver} {entry['rom_archive_sha256']}" for driver, entry in sorted(seed["drivers"].items()) if driver != seed["game"])

    return {
        "driver_ids": sorted(seed["drivers"]),
        "extractor": {"id": "tools/by6803_runtime_summary.py", "version": 1},
        "format": "pinmame-machine-evidence",
        "machine_ids": [seed["machine_id"]],
        "mechanisms": [],
        "outputs": [],
        "recreation_notes": [],
        "runtime": {
            "command_template": (
                "python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
                f"--scenario {SCENARIO_DIR}/<scenario>.json --output <external-run.json>. ROM archives of the other drivers, SHA-256: {others}. "
                f"Every closure is a host stimulus. The claims each run is checked against are in {seed_path.resolve().relative_to(ROOT).as_posix()} (SHA-256 {file_sha256(seed_path)})."
            ),
            "emulator": {"binary": "pinmame64.dll", "built_from_revision": seed["pinmame_revision"], "sha256": seed["library_sha256"]},
            "game": seed["game"],
            "observations": {
                "lamp_addresses_seen": sorted({e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "lamp"}),
                "named_action_observations": [item for name in seed["observed_runs"] for item in _observations(name, loaded[name])],
                "physical_service_solenoid_to_public": {str(seed["solenoid_test"]["manual_numbers"].get(number, number)): int(number) for number in seed["solenoid_test"]["shown"]},
                "runs": {name: {"note": entry["note"]} for name, entry in seed["runs"].items()},
                "solenoid_addresses_seen": sorted({e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "solenoid"}),
            },
            "raw_runs": [_raw_run(seed, name, run) for name, run in loaded.items()],
            "rom_archive_sha256": seed["drivers"][seed["game"]]["rom_archive_sha256"],
        },
        "source": {
            "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
            "kind": "runtime_scenario",
            "license": "NOASSERTION",
            "manifest_algorithm": (
                "source.sha256 is the SHA-256 of the directory's manifest.json, built by tools/build_external_evidence_manifest.py over every other file below source.path. "
                "Individual run hashes are in runtime.raw_runs."
            ),
            "path": seed["retained_root"],
            "quality": "validated",
            "repository": "https://github.com/vpinball/pinmame",
            "revision": seed["pinmame_revision"],
            "sha256": hashlib.sha256(manifest_bytes(manifest) + b"\n").hexdigest(),
        },
        "states": [],
        "switches": [],
        "version": 1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seed", type=Path, required=True)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--check", action="store_true", help="compare with the committed summary and never write")
    args = parser.parse_args()
    output = ROOT / load_json(args.seed)["output"]
    try:
        content = canonical_bytes(build(args.seed, args.runs))
    except ClaimError as error:
        print(str(error), file=sys.stderr)
        return 1
    if args.check:
        if not output.is_file() or output.read_bytes() != content:
            print(f"runtime summary drift: {output.name}", file=sys.stderr)
            return 1
        print(f"{output.name} matches the retained runs")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(content)
    print(f"wrote {output.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

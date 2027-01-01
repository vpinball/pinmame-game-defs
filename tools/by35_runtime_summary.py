#!/usr/bin/env python3
"""Build a Bally AS-2518 game's compact runtime evidence from its retained raw harness runs.

The raw traces stay outside the repository.  A claims seed names every run with its driver, its
scenario and its SHA-256, and states what the run must show: the solenoid test's pairing of printed
and public numbers, the switch test's displayed numbers, and, step by step, the coils a closure
fired, the lamps it lit or put out, the score it led to and what the other displays showed after
it.  A run that differs from its digest or does not show a claim stops the build.  The seed's notes
are the prose for those claims.

    python tools/by35_runtime_summary.py --seed tools/seeds/bally/<game>-runtime.json --runs <runs> [--check]
"""

from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import build_manifest, canonical_bytes as manifest_bytes  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json  # noqa: E402

SCENARIO_DIR = "tools/harness-scenarios/by35"
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x7C: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x67: "9", 0x00: " "}
PLAYER_1 = 0
SELF_TEST = -7


class ClaimError(RuntimeError):
    """A run that is not the retained one, or that does not show what the seed claims."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ClaimError(message)


def decode(segments: list[int]) -> str:
    return "".join(SEGMENTS.get(value & 0x7F, "?") for value in segments)


def readings(run: dict[str, Any], index: int = PLAYER_1) -> list[tuple[float, str]]:
    return [(e["time_s"], decode(e["segments"]).strip()) for e in run["events"] if e["event"] == "display" and e["index"] == index and "segments" in e]


def coils_on(run: dict[str, Any], start: float = 0.0, end: float = float("inf")) -> list[int]:
    return [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and start <= e["time_s"] < end]


def solenoid_test_start(run: dict[str, Any], shown: list[tuple[float, str]]) -> float | None:
    """When 01 first shows after the last press of the self-test button; a score display can show 01 before the test."""
    pressed = max((e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == SELF_TEST and e["state"] == 1), default=0.0)
    return next((time for time, text in shown if text == "01" and time >= pressed), None)


def solenoid_test(run: dict[str, Any]) -> list[tuple[int, int]]:
    """(displayed number, public number) for the first full cycle; every later cycle must repeat it."""
    shown = readings(run)
    times = [time for time, _ in shown]
    first = solenoid_test_start(run, shown)
    _require(first is not None, "the solenoid test never showed 01")
    pulses = [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] >= first - 0.25]
    pairs: list[tuple[int, int]] = []
    for time, public in pulses:
        text = shown[bisect.bisect_right(times, time + 0.25) - 1][1]
        if not text.isdigit() or (pairs and int(text) <= pairs[-1][0]):
            break
        pairs.append((int(text), public))
    cycle = [public for _, public in pairs]
    sequence = [public for _, public in pulses]
    _require(len(sequence) >= 2 * len(cycle), "the solenoid test did not finish two cycles")
    _require(sequence == (cycle * (len(sequence) // len(cycle) + 1))[: len(sequence)], "the solenoid test does not repeat its first cycle")
    return pairs


def relay_numbers(run: dict[str, Any], lamp: int) -> list[int]:
    """Displayed numbers of the solenoid test that fired while the lamp output held the solenoid expander's relay."""
    shown = readings(run)
    times = [time for time, _ in shown]
    first = solenoid_test_start(run, shown)
    texts = {shown[bisect.bisect_right(times, e["time_s"] + 0.25) - 1][1] for e in run["events"]
             if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] >= first - 0.25 and lamp in lit_at(run, e["time_s"])}
    return sorted(int(text) for text in texts)


def switch_test(run: dict[str, Any]) -> tuple[dict[int, set[str]], dict[int, list[int]]]:
    """What player 1's display showed and which coils fired while each switch was held closed."""
    shown, fired = {}, {}
    events = [e for e in run["events"] if e["event"] == "switch" and e["number"] > 0]
    for position, event in enumerate(events):
        if event["state"] != 1:
            continue
        end = next(e["time_s"] for e in events[position + 1:] if e["number"] == event["number"] and e["state"] == 0)
        shown[event["number"]] = {text for time, text in readings(run) if event["time_s"] <= time <= end + 0.05}
        fired[event["number"]] = coils_on(run, event["time_s"], end)
    return shown, fired


def step_windows(run: dict[str, Any]) -> dict[str, tuple[float, float]]:
    """Each step from the snapshot before it to its own snapshot, by label; a repeated label names no step."""
    marks = [(item["time_s"], item["label"]) for item in run["snapshots"]]
    labels = [label for _, label in marks]
    return {label: (start, end) for (start, _), (end, label) in zip(marks, marks[1:]) if labels.count(label) == 1}


def lit_at(run: dict[str, Any], time: float) -> set[int]:
    lit: set[int] = set()
    for event in run["events"]:
        if event["time_s"] >= time:
            break
        if event["event"] == "lamp":
            (lit.add if event["state"] else lit.discard)(event["number"])
    return lit


def check_step(name: str, run: dict[str, Any], claim: dict[str, Any]) -> None:
    label = claim["step"]
    windows = step_windows(run)
    _require(label in windows, f"{name}: no single step {label!r}")
    start, end = windows[label]
    if "coils" in claim:
        _require(coils_on(run, start, end) == claim["coils"], f"{name}: {label!r} fired {coils_on(run, start, end)}, not {claim['coils']}")
    if "relay_coils" in claim:
        held = [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and start <= e["time_s"] < end
                and claim["relay_lamp"] in lit_at(run, e["time_s"])]
        _require(held == claim["relay_coils"], f"{name}: {label!r} fired {held} with the relay energized, not {claim['relay_coils']}")
    if "dropped" in claim:
        dropped = {e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 0 and start <= e["time_s"] < end}
        _require(set(claim["dropped"]) <= dropped, f"{name}: {label!r} did not drop {claim['dropped']}")
    before, after = lit_at(run, start), lit_at(run, end)
    _require(set(claim.get("on", [])) <= after - before, f"{name}: {label!r} did not light {claim.get('on')}")
    _require(set(claim.get("off", [])) <= before - after, f"{name}: {label!r} did not put out {claim.get('off')}")
    _require(not set(claim.get("off_after", [])) & after, f"{name}: {label!r} left one of {claim.get('off_after')} lit")
    changes = [e["number"] for e in run["events"] if e["event"] == "lamp" and start <= e["time_s"] < end]
    _require(all(changes.count(number) >= 3 for number in claim.get("flashing", [])), f"{name}: {label!r} did not flash {claim.get('flashing')}")
    _require(not set(claim.get("unchanged", [])) & set(changes), f"{name}: {label!r} changed one of {claim.get('unchanged')}")
    for index, text in claim.get("displays", {}).items():
        shown = [reading for time, reading in readings(run, int(index)) if time < end]
        _require(bool(shown) and shown[-1] == text, f"{name}: {label!r} left display {index} at {shown[-1:]}, not {text}")
    for time_from, time_to, key in ((0.0, start, "score_before"), (start, end, "score")):
        if key in claim:
            shown = [text for time, text in readings(run) if time_from <= time < time_to]
            _require(str(claim[key]) in shown, f"{name}: {label!r} did not show {key} {claim[key]}")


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


def check_claims(seed: dict[str, Any], loaded: dict[str, dict[str, Any]]) -> list[tuple[int, int]]:
    pairs = [(int(number), public) for number, public in seed["solenoid_test"]["pairs"].items()]
    pairs.sort()
    for name in seed["solenoid_test"]["runs"]:
        found = solenoid_test(loaded[name])
        _require(found == pairs, f"{name}: the solenoid test pairs {found}")
        if "relay" in seed["solenoid_test"]:
            relay = relay_numbers(loaded[name], seed["solenoid_test"]["relay"]["lamp"])
            _require(relay == seed["solenoid_test"]["relay"]["numbers"], f"{name}: the relay is energized for {relay}")
    claim = seed["switch_test"]
    for name in claim["runs"]:
        shown, fired = switch_test(loaded[name])
        for number in claim["shown"]:
            _require(f"{number:02d}" in shown.get(number, set()), f"{name}: the switch test did not show {number:02d}")
        for number in claim["silent"]:
            _require(number in shown and not shown[number] - {""}, f"{name}: the switch test showed {shown.get(number)} for {number}")
        coils = {str(number): values for number, values in fired.items() if values}
        _require(coils == claim["coils"], f"{name}: the switch test fired {coils}")
    for name, run in loaded.items():
        early = sorted(set(coils_on(run, 0.0, seed["power_on"]["until_s"])))
        _require(early == seed["power_on"]["coils"], f"{name}: the power-on pulse drove {early}")
        digits = {len(e["segments"]) for e in run["events"] if e["event"] == "display" and e["index"] == PLAYER_1 and "segments" in e}
        _require(digits == {seed["drivers"][run["game"]]["score_digits"]}, f"{name}: player 1's display has {digits} digits")
    for number in seed["idle_after_power_on"]:
        for name, run in loaded.items():
            if name in seed.get("reset_runs", []):
                continue
            _require(number not in coils_on(run, seed["power_on"]["until_s"]), f"{name}: drove {number}, which the definition calls idle")
    for claim in seed["steps"]:
        for name in claim["runs"]:
            check_step(name, loaded[name], claim)
    return pairs


def _observations(name: str, run: dict[str, Any]) -> list[dict[str, Any]]:
    snapshots: dict[str, list[dict[str, Any]]] = {}
    for item in run["snapshots"]:
        snapshots.setdefault(item["label"], []).append(item)
    result = []
    for step in run["steps"]:
        if step["type"] not in ("pulse", "set_switch"):
            continue
        moved = sorted({item["number"] for item in step["transitions"]["solenoids"]})
        snapshot = snapshots[step["label"]].pop(0)
        result.append({
            "active_solenoid_addresses": sorted(snapshot["active_solenoids"]),
            "host_stimulus_switch_addresses": [step["switch"]],
            "input_address": step["switch"],
            "input_kind": "switch",
            "label": f"{name}: {step['label']}",
            "observed_switch_addresses": [],
            "result": "observed" if moved else "no_matching_transition",
            "transitioned_solenoid_addresses": moved,
        })
    return result


def _raw_run(seed: dict[str, Any], name: str, run: dict[str, Any]) -> dict[str, Any]:
    entry = seed["runs"][name]
    result = {
        "name": name,
        "sha256": entry["sha256"],
        "self_test_pulses": sum(1 for step in run["steps"] if step.get("switch") == SELF_TEST),
        "nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
        "snapshot_count": len(run["snapshots"]),
        "retained_from": f"{seed['retained_root']}/{entry['file']}",
        "scenario_path": f"{SCENARIO_DIR}/{entry['scenario']}",
        "scenario_sha256": run["scenario"]["sha256"],
        "action_count": run["scenario"]["action_count"],
    }
    if run["watch_switches"]:
        result["watch_switches"] = sorted(run["watch_switches"])
    if run["initial_switches"]:
        result["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
    return result


def build(seed_path: Path, runs: Path) -> dict[str, Any]:
    seed = load_json(seed_path)
    loaded = load_runs(seed, runs)
    pairs = check_claims(seed, loaded)
    reference = loaded[seed["solenoid_test"]["runs"][0]]
    lamps = sorted({e["number"] for e in reference["events"] if e["event"] == "lamp"})
    manifest = build_manifest(runs, seed["game"])
    others = ", ".join(f"{driver} {entry['rom_archive_sha256']}" for driver, entry in sorted(seed["drivers"].items()) if driver != seed["game"])
    return {
        "driver_ids": sorted(seed["drivers"]),
        "extractor": {"id": "tools/by35_runtime_summary.py", "version": 1},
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
                "display_indices_seen": sorted({e["index"] for e in reference["events"] if e["event"] == "display"}),
                "lamp_addresses_seen": lamps,
                "lamp_decoder_holes_not_seen": sorted(set(range(1, 65)) - set(lamps)),
                "named_action_observations": [item for name in seed["observed_runs"] for item in _observations(name, loaded[name])],
                "physical_service_solenoid_to_public": {str(number): public for number, public in pairs},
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

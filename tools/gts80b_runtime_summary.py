#!/usr/bin/env python3
"""Build a Gottlieb System 80B game's compact runtime evidence from its retained raw harness runs.

The raw traces stay outside the repository.  A claims seed names every run with its scenario and its
SHA-256, and states what the run must show: the numbers that the ROM's own lamp, relay, solenoid and
switch tests print on the lower display row and the public outputs or contacts they stand for, and,
step by step, the coils a closure fired, the lamps it lit or put out and the score it led to.  A run
that differs from its digest or does not show a claim stops the build.

    python tools/gts80b_runtime_summary.py --seed tools/seeds/gottlieb/<game>-runtime.json --runs <runs> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import build_manifest, canonical_bytes as manifest_bytes  # noqa: E402
from by35_runtime_summary import ClaimError, _observations, _require, lit_at, step_windows  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json  # noqa: E402

FORMAT = "gts80b-runtime-claims"
# The CPU drives solenoids 1-9. 10 and 11 repeat the relays Q and T, 45-48 are PinMAME's flipper states.
COILS = range(1, 10)
SELF_TEST = 7
# A number that the display shows for a shorter time belongs to the change between two others.
SHOWN_S = 0.05
# The ROM switches an output up to this long before or after it has printed the output's number.
PAIRED_S = 0.45


def text(event: dict[str, Any]) -> str:
    """A display row in the letters the game means: the decoder writes a zero as O and a five as S."""
    return (event.get("text") or "").strip()


def number(shown: str) -> int:
    return int(shown.replace("O", "0").replace("S", "5"))


def rows(run: dict[str, Any], index: int) -> list[tuple[float, str]]:
    return [(e["time_s"], text(e)) for e in run["events"] if e["event"] == "display" and e["index"] == index]


def edges(run: dict[str, Any], kind: str, state: int, start: float = 0.0, end: float = float("inf")) -> list[tuple[float, int]]:
    return [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == kind and e["state"] == state and start <= e["time_s"] < end]


def coils_on(run: dict[str, Any], start: float, end: float) -> list[int]:
    return [n for _, n in edges(run, "solenoid", 1, start, end) if n in COILS]


def printed(run: dict[str, Any], word: str) -> list[tuple[float, int]]:
    """When the lower row showed ``word`` and a number for longer than a change takes."""
    shown = rows(run, 1)
    found = []
    for (time, row), (until, _) in zip(shown, shown[1:] + [(float("inf"), "")]):
        match = re.fullmatch(word + r"- ?([0-9OS]{1,2})", row)
        if match and until - time >= SHOWN_S:
            found.append((time, number(match[1])))
    return found


def output_test(run: dict[str, Any], word: str, kind: str, start: float, end: float) -> list[int]:
    """The numbers of one test in the order shown; every one must go with its own output's switch-on."""
    numbers = []
    for time, shown in printed(run, word):
        if not start <= time < end:
            continue
        near = {n for _, n in edges(run, kind, 1, time - PAIRED_S, time + PAIRED_S)}
        _require(shown in near, f"{word} {shown} shown at {time:.2f} s without {kind} {shown}")
        numbers.append(shown)
    return numbers


def lamp_test(run: dict[str, Any], claim: dict[str, Any]) -> None:
    window = claim["from_s"], claim["until_s"]
    numbers = output_test(run, "LAMP", "lamp", *window)
    size = len(claim["numbers"])
    turn = claim["numbers"].index(numbers[0])
    _require(len(numbers) >= 2 * size, "the lamp test did not finish two cycles")
    want = (claim["numbers"][turn:] + claim["numbers"] * (len(numbers) // size + 1))[:len(numbers)]
    _require(numbers == want, f"the lamp test shows {numbers}")
    opposite = {int(key): value for key, value in claim["opposites"].items()}
    for time, shown in printed(run, "LAMP"):
        if window[0] <= time < window[1]:
            settled = lit_at(run, time + 0.06)
            _require({low for low, high in opposite.items() if (low in settled) == (high in settled)} == set(), f"a pair of opposites agrees while the test shows {shown}")


def tested_switches(run: dict[str, Any]) -> set[int]:
    """Contacts that the switch test named while a stimulus held them closed, or right after a short closure."""
    closed: dict[int, list[list[float]]] = {}
    for event in run["events"]:
        if event["event"] != "switch" or event["number"] < 0:
            continue
        spans = closed.setdefault(event["number"], [])
        if event["state"]:
            spans.append([event["time_s"], float("inf")])
        elif spans:
            spans[-1][1] = event["time_s"]
    named = set()
    for time, row in rows(run, 1):
        match = re.fullmatch(r"SWITCH ([0-9OS]{2}) CLOSED", row)
        if match and any(start <= time <= end + PAIRED_S for start, end in closed.get(number(match[1]), [])):
            named.add(number(match[1]))
    return named


def check_step(name: str, run: dict[str, Any], claim: dict[str, Any]) -> None:
    label = claim["step"]
    windows = step_windows(run)
    _require(label in windows, f"{name}: no single step {label!r}")
    start, end = windows[label]
    if "coils" in claim:
        fired = coils_on(run, start, end)
        _require(fired == claim["coils"], f"{name}: {label!r} fired {fired}, not {claim['coils']}")
    if "coils_repeat" in claim:
        fired = coils_on(run, start, end)
        _require(len(fired) >= 3 and set(fired) == {claim["coils_repeat"]}, f"{name}: {label!r} fired {fired}, not {claim['coils_repeat']} again and again")
    before, after = lit_at(run, start), lit_at(run, end)
    _require(set(claim.get("on", [])) <= after - before, f"{name}: {label!r} did not light {claim.get('on')}")
    _require(set(claim.get("off", [])) <= before - after, f"{name}: {label!r} did not put out {claim.get('off')}")
    changes = [e["number"] for e in run["events"] if e["event"] == "lamp" and start <= e["time_s"] < end]
    went_on = [n for _, n in edges(run, "lamp", 1, start, end)]
    went_off = [n for _, n in edges(run, "lamp", 0, start, end)]
    _require(all(n in went_on and n in went_off for n in claim.get("pulsed", [])), f"{name}: {label!r} did not pulse {claim.get('pulsed')}")
    _require(all(changes.count(n) >= 4 for n in claim.get("flashing", [])), f"{name}: {label!r} did not flash {claim.get('flashing')}")
    _require(not set(claim.get("unchanged", [])) & set(changes), f"{name}: {label!r} changed one of {claim.get('unchanged')}")
    if "score" in claim:
        shown = {token for time, row in rows(run, 0) if start <= time < end for token in row.replace("O", "0").replace("S", "5").split()}
        _require(str(claim["score"]) in shown, f"{name}: {label!r} did not show the score {claim['score']}")
    if "shows" in claim:
        _require(any(claim["shows"] in row for index in (0, 1) for time, row in rows(run, index) if start <= time < end), f"{name}: {label!r} did not show {claim['shows']!r}")


def load_runs(seed: dict[str, Any], runs: Path) -> dict[str, dict[str, Any]]:
    loaded = {}
    for name, entry in seed["runs"].items():
        path = runs / entry["file"]
        _require(path.is_file(), f"run {name} is missing: {path}")
        _require(file_sha256(path) == entry["sha256"], f"run {name} differs from its pinned digest")
        run = load_json(path)
        _require(run["failure"] is None and run["library_sha256"] == seed["library_sha256"] and run["game"] == seed["game"] and run["handle_mechanics"] == 0,
                 f"run {name} is not a clean run of {seed['game']} on the pinned library")
        _require(run["scenario"]["sha256"] == file_sha256(ROOT / seed["scenario_dir"] / entry["scenario"]), f"run {name} used another scenario than {entry['scenario']}")
        loaded[name] = run
    return loaded


def check_claims(seed: dict[str, Any], loaded: dict[str, dict[str, Any]]) -> None:
    _require(seed.get("format") == FORMAT, "not a System 80B claims seed")
    for name, run in loaded.items():
        early = sorted(set(coils_on(run, 0.0, seed["power_on"]["until_s"])))
        _require(early == seed["power_on"]["coils"], f"{name}: the power-on pulse drove {early}")
    for number_, name in ((n, name) for n in seed["only_in_tests"] for name in loaded):
        driven = number_ in coils_on(loaded[name], 0.0, float("inf"))
        _require(driven == (name == seed["output_test"]["run"]), f"{name}: solenoid {number_} is driven outside the solenoid test")
    lamp_test(loaded[seed["lamp_test"]["run"]], seed["lamp_test"])
    claim = seed["output_test"]
    run = loaded[claim["run"]]
    for word, kind, numbers in (("LAMP", "lamp", claim["lamps"]), ("SOLENOID", "solenoid", claim["solenoids"])):
        found = output_test(run, word, kind, claim["from_s"], claim["until_s"])
        _require(found == numbers, f"the relay and solenoid test shows {word} {found}")
    named = tested_switches(loaded[seed["switch_test"]["run"]])
    _require(named == set(seed["switch_test"]["numbers"]), f"the switch test names {sorted(named)}")
    for claim in seed["steps"]:
        check_step(claim["run"], loaded[claim["run"]], claim)


def _raw_run(seed: dict[str, Any], name: str, run: dict[str, Any]) -> dict[str, Any]:
    entry = seed["runs"][name]
    result = {
        "name": name,
        "sha256": entry["sha256"],
        "nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
        "snapshot_count": len(run["snapshots"]),
        "retained_from": f"{seed['retained_root']}/{entry['file']}",
        "scenario_path": f"{seed['scenario_dir']}/{entry['scenario']}",
        "scenario_sha256": run["scenario"]["sha256"],
        "action_count": run["scenario"]["action_count"],
        "self_test_pulses": sum(step.get("switch") == SELF_TEST and step["type"] == "pulse" for step in run["steps"]),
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
    events = [event for run in loaded.values() for event in run["events"]]
    lamps = sorted({e["number"] for e in events if e["event"] == "lamp"})
    return {
        "driver_ids": [seed["game"]],
        "extractor": {"id": "tools/gts80b_runtime_summary.py", "version": 1},
        "format": "pinmame-machine-evidence",
        "machine_ids": [seed["machine_id"]],
        "mechanisms": [],
        "outputs": [],
        "recreation_notes": [],
        "runtime": {
            "command_template": (
                "python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
                f"--scenario {seed['scenario_dir']}/<scenario>.json --output <external-run.json>. Every closure is a host stimulus. "
                f"The claims each run is checked against are in {seed_path.resolve().relative_to(ROOT).as_posix()} (SHA-256 {file_sha256(seed_path)})."
            ),
            "emulator": {"binary": "pinmame64.dll", "built_from_revision": seed["pinmame_revision"], "sha256": seed["library_sha256"]},
            "game": seed["game"],
            "observations": {
                "display_indices_seen": sorted({e["index"] for e in events if e["event"] == "display" and "text" in e}),
                "lamp_addresses_seen": lamps,
                "named_action_observations": [item for name in seed["observed_runs"] for item in _observations(name, loaded[name])],
                "named_output_addresses": {f"lamp-{n}": n for n in sorted(seed["lamp_test"]["numbers"] + seed["output_test"]["lamps"])},
                "physical_service_solenoid_to_public": {str(n): n for n in seed["output_test"]["solenoids"]},
                "runs": {name: {"note": entry["note"]} for name, entry in seed["runs"].items()},
                "solenoid_addresses_seen": sorted({e["number"] for e in events if e["event"] == "solenoid"}),
            },
            "raw_runs": [_raw_run(seed, name, run) for name, run in loaded.items()],
            "rom_archive_sha256": seed["rom_archive_sha256"],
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
            "sha256": hashlib.sha256(manifest_bytes(build_manifest(runs, seed["game"])) + b"\n").hexdigest(),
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

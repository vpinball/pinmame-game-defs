#!/usr/bin/env python3
"""Summarize six whole-game runs of Embryon: what every playfield switch fires, and how the five retained ROM sets differ.

One scenario (``tools/harness-scenarios/by35/embryon-gameplay.json``) was played on ``embryon`` twice and once on each of the other four sets
the ROM library holds. It serves a ball, works every playfield switch, completes the drop banks, spells the letters, locks a ball, releases it
through the single drop target, runs Flipsave, drains both balls and tilts. The host moves every switch as a ball or a target would.

The summary lists the coils that each step energizes and refuses runs that disagree, except in the time the saucer waits before it
releases its ball, which is what sets the last two revisions apart. It also shows which lamps change together with the three
main and auxiliary outputs that have no lamp, over these runs and the four older ones.

    python tools/embryon_gameplay.py --review-artifacts <review-artifacts> [--check]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

OUTPUT = ROOT / "tools/seeds/bally/embryon-1981-gameplay.json"
SCENARIO = ROOT / "tools/harness-scenarios/by35/embryon-gameplay.json"
FOLDER = "embryon-1981-gameplay"
OLDER = "embryon-1981/harness"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
# run -> SHA-256 of the ROM archive it was made with
RUNS = {
    "embryon-run-1": "1233f76781048520e3b50ef15800c60841165de9bab594c4f489070958a5edda",
    "embryon-run-2": "1233f76781048520e3b50ef15800c60841165de9bab594c4f489070958a5edda",
    "embryona-run-1": "45ed727ac725fa07175c6860c0cf592521bec40f7613c9daa606404b7680924b",
    "embryonb-run-1": "dce3c764e48945084547f9313200b0e9c2ac9ec8ca0b525bd1258e4363e0740e",
    "embryonc-run-1": "3381f5566afdc10f21df51a5b62f1d0bdad30170b76452d3654c7f180dbeddf7",
    "embryond-run-1": "cd202a19838118b5d37f79f5cabd14a471f64e0516f61a1acddb4eeb08d71d22",
}
OLDER_RUNS = ("flipper-run-1", "single-drop-run-1", "single-drop-run-2", "solenoid-run-1")
RELEASE = "back target restores with a ball in the saucer"
# Outputs without a lamp -> the lamps the ROM writes together with them.
ROW = (49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 113, 114, 115, 116, 117)
LETTERS = (14, 15, 30, 31, 46, 47, 62, 63)
UNFITTED = {52: ROW, 117: ROW, 63: LETTERS}
TOGETHER_S = 0.004
# A frame of the attract light show lights lamp 52 for a moment with these neighbors.
FLICKER_S = 0.05
SHOW = {35, 43, 51}


def edges(run: dict, kind: str, number: int | None = None) -> list[dict]:
    return [e for e in run["events"] if e.get("event") == kind and (number is None or e["number"] == number)]


def coils(step: dict) -> list[int]:
    """The coils a step energizes, without the synthetic flipper outputs."""
    return sorted(row["number"] for row in step["transitions"]["solenoids"] if 1 in row["states"] and row["number"] < 45)


def release(run: dict) -> dict:
    """How long after the back target closes the circuit again each coil fires, with a ball in the saucer."""
    index = next(i for i, step in enumerate(run["steps"]) if step["label"] == RELEASE)
    closures = [e["time_s"] for e in edges(run, "switch", 17) if e["state"] == 1]
    done = sum(step.get("switch") == 17 and step.get("state") == 1 for step in run["steps"][:index + 1])
    start = closures[done - 1]
    found = {}
    for number in (1, 4):
        found[str(number)] = round(next(e["time_s"] for e in edges(run, "solenoid", number) if e["state"] == 1 and e["time_s"] > start) - start, 2)
    return found


def unfitted(run: dict, number: int) -> dict:
    """Count the changes of an output without a lamp that come with its whole row, and the frames of the attract light show that light it."""
    begin = next(e["time_s"] for e in edges(run, "switch", 6) if e["state"] == 1) if any(e["state"] == 1 for e in edges(run, "switch", 6)) else float("inf")
    lamps = edges(run, "lamp")
    own = [(e["time_s"], e["state"]) for e in lamps if e["number"] == number]
    # The service tests begin with the lamp test, which switches every output.
    service = min((e["time_s"] for e in edges(run, "switch", -7) if e["state"] == 1), default=float("inf"))
    with_row, alone = 0, []
    for when, state in own:
        if when > service:
            continue
        group = {e["number"] for e in lamps if e["state"] == state and abs(e["time_s"] - when) < TOGETHER_S}
        if set(UNFITTED[number]) <= group:
            with_row += 1
        else:
            alone.append(when)
    flickers = 0
    while alone:
        start = alone.pop(0)
        end = min((when for when, _ in own if when > start), default=None)
        if end is None or end - start > FLICKER_S:
            raise SystemExit(f"lamp {number} changes on its own at {start}")
        if start > begin or not SHOW <= {e["number"] for e in lamps if e["state"] == 1 and abs(e["time_s"] - start) < TOGETHER_S}:
            raise SystemExit(f"lamp {number} comes on outside the attract light show at {start}")
        if end in alone:
            alone.remove(end)
        flickers += 1
    return {"changes_outside_the_service_tests": sum(when <= service for when, _ in own), "with_the_whole_row": with_row, "flickers": flickers}


def build(root: Path) -> dict:
    digest = check_manifest(root / FOLDER, "embryon")
    steps, runs, waits = None, {}, {}
    for name, archive in RUNS.items():
        path = root / FOLDER / f"{name}.json"
        run = json.loads(path.read_text(encoding="utf-8"))
        if (run["game"], run["failure"], run["handle_mechanics"], run["library_sha256"]) != (name.split("-")[0], None, 0, LIBRARY_SHA256):
            raise SystemExit(f"{name}: not the run this summary was built from")
        if run["scenario"]["sha256"] != file_sha256(SCENARIO):
            raise SystemExit(f"{name}: played another scenario")
        table = [{"label": step["label"], **({"switch": step["switch"]} if "switch" in step else {}), "coils": coils(step)} for step in run["steps"]]
        if steps is None:
            steps = table
        elif table != steps:
            raise SystemExit(f"{name}: " + "; ".join(f"{a['label']}: {a['coils']} not {b['coils']}" for a, b in zip(table, steps) if a != b))
        waits[name] = release(run)
        runs[name] = {"game": run["game"], "raw_sha256": file_sha256(path), "rom_archive_sha256": archive,
                      "outputs_without_a_lamp": {str(n): unfitted(run, n) for n in UNFITTED}}
    older = {}
    for name in OLDER_RUNS:
        path = root / OLDER / f"{name}.json"
        run = json.loads(path.read_text(encoding="utf-8"))
        older[name] = {"raw_sha256": file_sha256(path), "outputs_without_a_lamp": {str(n): unfitted(run, n) for n in UNFITTED}}
    return {
        "format": "embryon-gameplay-summary", "version": 1, "machine_id": "bally.embryon.1981",
        "library_sha256": LIBRARY_SHA256, "scenario": SCENARIO.relative_to(ROOT).as_posix(), "scenario_sha256": file_sha256(SCENARIO),
        "retained_from": f"external:pinmame-review-artifacts/{FOLDER}", "manifest_sha256": digest,
        "note": "Every switch is a host stimulus. A step lists the coils that turn on between its switch change and the next step; the synthetic flipper outputs are left out. Times are host callback times.",
        "steps": steps, "seconds_from_the_back_target_to_each_coil": waits, "runs": runs, "older_runs": older,
        "lamps_written_together": {str(n): list(row) for n, row in UNFITTED.items()},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--review-artifacts", type=Path, required=True)
    parser.add_argument("--check", action="store_true", help="verify the committed summary and write nothing")
    args = parser.parse_args()
    payload = canonical_bytes(build(args.review_artifacts))
    if args.check:
        if OUTPUT.read_bytes() != payload:
            raise SystemExit(f"{OUTPUT.name} differs from the retained runs")
    else:
        OUTPUT.write_bytes(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

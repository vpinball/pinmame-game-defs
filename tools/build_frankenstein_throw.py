"""Recompute the runtime evidence of Mary Shelley's Frankenstein's trap doors, creature throw and servo words.

One run of the retained folder ``creature-throw`` supplies it. The runs of ``build_frankenstein_runtime.py``
stay as they are; the servo test is read from them. The builder refuses a changed trace, scenario, manifest,
library or frame, and checks the order of the outputs that every statement rests on.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath

from build_external_evidence_manifest import canonical_bytes, check_manifest
from build_frankenstein_runtime import KEY, PRINTER_LINES, REVISION, digest, read_json, snapshot, step, verified_runs

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "evidence/runtime/data-east/mary-shelley-s-frankenstein-frankst-creature-throw.json"
SCENARIO = "tools/harness-scenarios/data-east/frankst-creature-throw.json"
FOLDER = "creature-throw"
MANIFEST_SHA = "f7c373e8370bab06f9ced9f2f51eae922f6923015648df50b71bf15404381d81"
RUN_SHA = "fe1894a4f3946c144e9ce26950e1c04a1336e3682b2fd9d9b5b25d7741cd4b41"
# Snapshot -> pixel digest and what the frame shows.
FRAMES = {
    "ramp-1-exit": ("a5d970688dc6dd073b0ee8a344f917936cc719d303f965abde9333d6d4b69c17", "3 MORE RAMPS FOR CREATURE 2 BALL READY"),
    "ramp-4-exit": ("16f1b23ab332648a1f517da7da040a8f15f100aaa66cf0a2c705a35309444f00", "CREATURE 2 BALL READY"),
    "left-trap-door": ("90dc7425d83f52508d7668d49e913f698f4f0aff20df47b1bf6000b7997c5a9c", "CREATURE 2 BALL"),
    "two-ball-play": ("5269d16f0232bf27bddde890a7a851e2a84620df2b8d30a44a3653462782c3ff", "LOCK LIT SHOOT NORTH POLE"),
    "vuk-2-kick": ("766c24dd3d4344ea26321e70f26feecadc56ba7e4caec636ee51d05314bc39d2", "BALL LOCKED"),
    "ball-held": ("7ad23a2323d967eceff7821de22cc295bfccc5a52c59e32fbfca476522bf3960", "SHOOT NORTH POLE FOR CREATURE MULTIBALL; 5 BALL PLAY"),
    "upkick-3": ("2afa58206725a59131709ae93c056772adda584d7e8bfb40c78611424fe8b92f", "5 BALL"),
    "multiball": ("8320acb31b7706c9deef61c71af91fa105b8e7555505e2f43303b734edc17d33", "CREATURE MULTIBALL"),
}
SERVO = {37: "clock", 38: "data", 44: "enable"}


def on_times(run, *addresses):
    return [(e["time_s"], e["number"]) for e in run["events"] if e["event"] == "solenoid" and e["state"] and e["number"] in addresses]


def between(run, first, last, *addresses):
    """The outputs among ``addresses`` that switched on from the end of step ``first`` to the end of step ``last``."""
    start, end = snapshot(run, first)["time_s"], snapshot(run, last)["time_s"]
    return [n for t, n in on_times(run, *addresses) if start < t <= end + .05]


def servo_commands(run):
    """For every enable window: when it opened, and whether the data line rose with the first clock edge or after it."""
    out, window = [], None
    for event in run["events"]:
        if event["event"] != "solenoid" or event["number"] not in SERVO:
            continue
        number, state, at = event["number"], event["state"], event["time_s"]
        if number == 44 and state:
            window = {"at": at}
        elif number == 44:
            out.append((window["at"], "with the clock" if window[38] - window[37] < .012 else "after the clock"))
            window = None
        elif state and window is not None:
            window.setdefault(number, at)
    return out


def verified_run(review_root):
    base = review_root / KEY / FOLDER
    if check_manifest(base, "frankst") != MANIFEST_SHA or digest(base / FOLDER / "run.json") != RUN_SHA:
        raise ValueError("Frankenstein throw evidence changed")
    run = read_json(base / FOLDER / "run.json")
    seed, runs = verified_runs(review_root)
    if run["failure"] or run["game"] != "frankst" or run["handle_mechanics"] != 0 or run["library_sha256"] != seed["library_sha256"]:
        raise ValueError("not a successful, pinned Frankenstein run")
    if digest(base / FOLDER / Path(SCENARIO).name) != run["scenario"]["sha256"] or digest(ROOT / SCENARIO) != run["scenario"]["sha256"]:
        raise ValueError("Frankenstein throw scenario changed")
    return seed, runs, base / FOLDER, run


def readings(folder, run):
    from PIL import Image

    out = []
    for label, (pixels, text) in FRAMES.items():
        snap = snapshot(run, label)
        display = snap["displays"][0]
        with Image.open(folder / "dmd" / PureWindowsPath(display["artifact"]).name) as frame:
            if frame.size != (192, 64) or hashlib.sha256(frame.tobytes()).hexdigest() != pixels or display["pixel_sha256"] != pixels:
                raise ValueError(f"Frankenstein visually read DMD frame changed: {label}")
        out.append({"label": f"{FOLDER}: {label}", "display_index": 0, "pixel_sha256": pixels, "interpreted_text": text, "active_solenoid_addresses": snap["active_solenoids"]})
    return out


def checked_order(run):
    """The three visits to the North Pole up-kicker: (first step, last step, what fires in that order)."""
    devices = (1, 2, 3, 7, 9, 12, 13)
    visits = {
        "first ball: left trap door, kick, one more ball served and launched, throw": ("ramp-4-settled", "throw-1", [12, 7, 1, 2, 3, 13]),
        "second ball: right trap door, kick, no throw": ("two-ball-play", "ball-held", [9, 7]),
        "third ball: kick without a door, throw, three more balls served and launched": ("ball-held", "autolaunch-5", [7, 13, 1, 2, 3, 1, 2, 3, 1, 2, 3]),
    }
    out = []
    for label, (first, last, expected) in visits.items():
        if between(run, first, last, *devices) != expected:
            raise ValueError(f"the ROM no longer answers as recorded: {label}")
        closed = {"first": "vuk-1-closed", "secon": "vuk-2-closed", "third": "vuk-3-closed"}[label[:5]]
        out.append({"label": label, "input_kind": "switch", "input_address": step(run, closed)["switch"], "observed_switch_addresses": [],
                    "host_stimulus_switch_addresses": [53], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": sorted(set(expected)), "result": "observed"})
    return out


def build(review_root):
    seed, runs, folder, run = verified_run(review_root)
    observations = checked_order(run)
    if any(e["event"] == "solenoid" and e["number"] in set(PRINTER_LINES) - set(SERVO) for e in run["events"]):
        raise ValueError("a printer line other than the servo's changed")
    boot, start = servo_commands(run)[:2]
    if boot[1] != "with the clock" or start[1] != "after the clock" or not snapshot(run, "coin2")["time_s"] < start[0]:
        raise ValueError("the servo words at boot and at the start of the game changed")
    if [how for _, how in servo_commands(runs["servo-laser-kick"])] != ["with the clock"] * 2 + ["after the clock", "with the clock", "after the clock"]:
        raise ValueError("the servo test no longer alternates its two words")
    scenario = hashlib.sha256(canonical_bytes(read_json(ROOT / SCENARIO))).hexdigest()
    return {
        "format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/build_frankenstein_throw.py", "version": 1},
        "source": {
            "kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": REVISION, "path": f"review-artifacts/{KEY}/{FOLDER}",
            "sha256": MANIFEST_SHA, "quality": "observed", "license": "NOASSERTION", "attribution": "Primary curator; user-authorized existing frankst (USA CPU 1.03) ROM",
            "manifest_algorithm": "tools/build_external_evidence_manifest.py --game frankst; case-sensitive relative POSIX sort, path/size/SHA256 per file, canonical JSON plus LF; manifest.json/manifest.sha256 excluded.",
        },
        "driver_ids": ["frankst"], "machine_ids": [KEY], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
        "runtime": {
            "game": "frankst", "rom_archive_sha256": seed["rom_archive_sha256"], "emulator": {"binary": "pinmame64.dll", "sha256": seed["library_sha256"], "built_from_revision": REVISION},
            "raw_runs": [{"name": FOLDER, "sha256": RUN_SHA, "self_test_pulses": 0, "scenario_path": SCENARIO, "scenario_sha256": digest(ROOT / SCENARIO), "action_count": run["scenario"]["action_count"],
                          "snapshot_count": len(run["snapshots"]), "watch_switches": run["watch_switches"], "initial_switches": run["initial_switches"],
                          "nvram_initialization": "New empty run-specific state directory; no inherited NVRAM.", "boot_wait_s": 2}],
            "command_template": "python tools/frankenstein_harness.py --library <pinned-pinmame64.dll> --game frankst --rom-path <authorized-existing-rom-root> --work-dir <new-empty-state-directory> "
                                "--scenario <raw_run.scenario_path> --dmd-dir <external-run-dmd> --output <external-run.json>. Keyboard handling off, mechanisms off, binary solenoid mode, default 2 s boot wait.",
            "observations": {
                "service_language": "English, USA CPU 1.03 (FEB.01, 1995) / display A1.03 (JANUARY 30, 1995)",
                "lamp_addresses_seen": sorted({e["number"] for e in run["events"] if e["event"] == "lamp"}),
                "solenoid_addresses_seen": sorted({e["number"] for e in run["events"] if e["event"] == "solenoid"}),
                "diagnostic_snapshots": readings(folder, run),
                "runs": {FOLDER: {
                    "solenoid_addresses_seen": sorted({e["number"] for e in run["events"] if e["event"] == "solenoid"}),
                    "ordered_solenoid_on_sequence": [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"]],
                    "named_action_observations": observations,
                    "note": "Six balls in the trough, two coins and Start; the host moves balls only after the ROM's own outputs. Four ramp shots (45, then 46) light Creature 2 Ball. The first ball in the North Pole up-kicker (53) "
                            "fires 12 and then 7; the ROM serves and launches a second ball and then fires 13. With the lock lit the next ball fires 9 and then 7, and 13 stays off for the 12 s that follow. The third ball fires 7 without a door, "
                            "then 13, and three more balls are served. Whether a door had turned when the ball arrived cannot be read from the outputs. The word to the servo board sent at boot has its data line rise with the first clock edge, "
                            "the word sent when the game starts one step later; the servo test of the earlier runs alternates the same two. The coins move none of 37-44. After the last recorded step the ROM searches for balls. "
                            "Canonical parsed repository scenario SHA256 " + scenario + ".",
                }},
            },
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-root", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = (json.dumps(build(args.review_root), indent=2, sort_keys=True) + "\n").encode()
    if args.check:
        if OUTPUT.read_bytes() != payload:
            raise ValueError("Frankenstein throw evidence drifted")
    else:
        OUTPUT.write_bytes(payload)


if __name__ == "__main__":
    main()

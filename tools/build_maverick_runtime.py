"""Recompute schema-conformant Maverick runtime evidence from immutable external runs.

The reading seed binds visually read DMD frames to pixel digests. Raw traces, source PGMs, NVRAM and
ROMs stay external. The builder refuses changed traces, scenarios, manifests, frames, libraries, the
title adapter and its templates, and the harness implementation, and checks every step a claim rests
on. Exploratory runs live beside the final runs under explore/ and are never read here.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import zipfile

from build_external_evidence_manifest import canonical_bytes, check_manifest
from recorded_repository_source import verify_recorded_source

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/data-east/maverick-1994-runtime-readings.json"
OUTPUT = ROOT / "evidence/runtime/data-east/maverick-mav_402-service-tests.json"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
# Repository revision whose runner bytes were recorded in the runtime seed.
HARNESS_REVISION = "b70ecb22b76b021744720af969fc8031373be23b"
KEY = "data-east.maverick.1994"
MANIFEST_SHA = "d83a613fb806dde1280b1eaf7cffe5e8183a843d9d84408b01408bc82f945672"
# Same-run checkpoint label -> the public output the ROM fired in answer to the host write before it.
GAMEPLAY = {
    "trough-lockout": 1, "ball-release": 2, "skill-launch": 3, "vuk-kick": 14, "output-17": 17,
    "output-18": 18, "output-19": 19, "output-20": 20, "output-21": 21, "laser-kick": 22, "orbit-deflector": 15,
}
MULTIBALL = {"post-release": 12}
DROP_BANKS = {"center-bank-reset": 6}
# The host writes a checkpoint answers when they are not the step just before it.
STIMULUS = {"trough-lockout": [3, 4], "post-release": [44, 32, 56, 45, 46], "center-bank-reset": [22, 23, 24]}
MUXED = [1, 25, 2, 26, 3, 27, 4, 28, 5, 29, 6, 30, 7, 31, 8, 32]
# COIL TEST entry -> public address. Run a steps forward from 1L; run b steps backward from 22.
COIL_ENTRIES = {
    "coil-test-a": dict(enumerate([*MUXED, 9], 1)),
    "coil-test-b": dict(enumerate([*range(22, 10, -1), 9, 32, 8, 31, 7], 1)),
    "release-100-coil-test": dict(enumerate([*MUXED, 9], 1)),
}
# LASER KICK TEST: the two ball-holding positions that fire their own coil when the host closes them.
KICK_TEST = {"vuk-31-closed": 14, "skill-launch-52-closed": 3}
CONTROL_WIRE_FIRST = {14, 22}
KICK_TEST_SILENT = ("left-outlane-57-closed", "trough-5-15-closed", "shooter-lane-16-closed", "right-outlane-49-closed")
# Every pulsed coil of the ball search, in the order the ROM fires them.
BALL_SEARCH = [4, 6, 7, 5, 13, 12, 2, 14, 3, 9, 17, 18, 19, 22, 20, 21]
GAMES = {"release-100-coil-test": "mav_100"}
SWITCH_RUNS = ("switch-test-a", "switch-test-b", "switch-test-c", "switch-test-d")
PRINTER_LINES = range(37, 45)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify_rom(seed):
    """Only the explicitly supplied existing ROM root is read."""
    if not (rom_root := os.environ.get("PINMAME_ROM_LIBRARY_ROOT")):
        return
    for name, prefix in (("mav_402.zip", ""), ("mav_100.zip", "release_100_")):
        archive = Path(rom_root) / name
        if digest(archive) != seed[prefix + "rom_archive_sha256"]:
            raise ValueError(f"Maverick ROM archive changed: {name}")
        with zipfile.ZipFile(archive) as zipped:
            members = []
            for item in zipped.infolist():
                data = zipped.read(item)
                members.append({"name": item.filename, "size": item.file_size, "crc32": f"{item.CRC:08x}",
                                "sha1": hashlib.sha1(data).hexdigest(), "sha256": hashlib.sha256(data).hexdigest()})
        if sorted(members, key=lambda m: m["name"]) != seed[prefix + "rom_members"]:
            raise ValueError(f"Maverick ROM member inventory changed: {name}")


def verify_steps(name, run, actions):
    """The run must hold the scenario's actions in order, with every host level read back as written."""
    keys = ("label", "type", "channel", "switch", "state", "addresses")
    if [[item.get(k) for k in keys] for item in run["steps"]] != [[item.get(k) for k in keys] for item in actions]:
        raise ValueError(f"Maverick run steps differ from the scenario: {name}")


def verified_runs(review_root):
    seed = read_json(SEED)
    base = review_root / KEY / "final"
    verify_recorded_source(ROOT, HARNESS_REVISION, "tools/run_pinmame_harness.py", seed["base_harness_sha256"])
    if digest(ROOT / "tools/maverick_harness.py") != seed["adapter_sha256"]:
        raise ValueError("Maverick title adapter changed")
    if digest(ROOT / "tools/maverick_header_templates.json") != seed["templates_sha256"]:
        raise ValueError("Maverick title templates changed")
    if check_manifest(base, "mav_402") != MANIFEST_SHA:
        raise ValueError("Maverick raw evidence manifest changed")
    runs = {}
    for name, pin in seed["runs"].items():
        path = base / name / "run.json"
        if digest(path) != pin["sha256"]:
            raise ValueError(f"Maverick raw run changed: {name}")
        run = read_json(path)
        if (run["failure"] or run["game"] != GAMES.get(name, "mav_402") or run["handle_mechanics"] != 0
                or run["library_sha256"] != seed["library_sha256"]):
            raise ValueError(f"not a successful, pinned Maverick run: {name}")
        scenario = base / name / PureWindowsPath(run["scenario"]["path"]).name
        if digest(scenario) != run["scenario"]["sha256"] or read_json(ROOT / pin["scenario_path"]) != read_json(scenario):
            raise ValueError(f"Maverick scenario changed: {name}")
        verify_steps(name, run, read_json(scenario)["actions"])
        runs[name] = run
    if len({run["work_dir"] for run in runs.values()}) != len(runs):
        raise ValueError("Maverick runs must use distinct fresh state directories")
    verify_rom(seed)
    return seed, runs


def snapshot(run, label):
    matches = [s for s in run["snapshots"] if s["label"] == label]
    if len(matches) != 1:
        raise ValueError(f"expected one snapshot {label}")
    return matches[0]


def step(run, label):
    matches = [s for s in run["steps"] if s["label"] == label]
    if len(matches) != 1:
        raise ValueError(f"expected one step {label}")
    return matches[0]


def watched(snap):
    return {w["number"]: w["state"] for w in snap["watched_switches"]}


def transitions(run, label):
    return {t["number"]: t["states"] for t in step(run, label)["transitions"]["solenoids"]}


def diagnostic_readings(review_root, seed, runs):
    from PIL import Image

    readings = []
    for reading in seed["readings"]:
        run = runs[reading["run"]]
        snap = snapshot(run, reading["label"])
        display = snap["displays"][0]
        frame = review_root / KEY / "final" / reading["run"] / "dmd" / PureWindowsPath(display["artifact"]).name
        with Image.open(frame) as pixels:
            valid = (pixels.size == (192, 64)
                     and hashlib.sha256(pixels.tobytes()).hexdigest() == reading["pixel_sha256"]
                     and display["pixel_sha256"] == reading["pixel_sha256"])
        if not valid:
            raise ValueError(f"Maverick visually read DMD frame changed: {frame}")
        group, address = reading["group"], reading.get("address")
        levels = {n: s for n, s in watched(snap).items() if n != -6}
        if group == "switch":
            # The read address closed and every other address open; the cabinet buttons also raise
            # their flipper-column copy (82 -> 64, 84 -> 63), which the ROM reports as 64 and 63.
            expected = {82: {82: 1, 64: 1}, 84: {84: 1, 63: 1}}.get(address, {address: 1})
            others = {n: s for n, s in levels.items() if n not in expected}
            if any(levels.get(n) != s for n, s in expected.items()) or any(others.values()):
                raise ValueError(f"switch reading without its public level: {reading['label']}")
            if reading["number"] != f"#{ {82: 64, 84: 63}.get(address, address):02d}":
                raise ValueError(f"switch reading with a different printed number: {reading['label']}")
        elif group == "lamp" and snap["active_lamps"] != [address]:
            raise ValueError(f"lamp reading without its lamp: {reading['label']}")
        elif group == "solenoid":
            entry = int(reading["label"].split("-")[1])
            fired = transitions(run, f"entry-{entry}-fired")
            if COIL_ENTRIES[reading["run"]][entry] != address or {n for n, s in fired.items() if 1 in s} - {10} != {address}:
                raise ValueError(f"coil reading without its output: {reading['label']}")
        elif group == "screen":
            # A NONE screen in the switch test holds only the address the host wrote, which the ROM
            # does not report (63/64 are overwritten, 81, 83 and 85-88 are not wired).
            held = {int(reading["label"].split("-")[1])} if reading["run"] in SWITCH_RUNS and "-closed" in reading["label"] else set()
            if {n for n, s in levels.items() if s} - held or snap["active_lamps"] and reading["run"] != "printer":
                raise ValueError(f"rest screen with an active input or lamp: {reading['label']}")
        readings.append({
            "label": f"{reading['run']}: {reading['label']}", "display_index": 0,
            "pixel_sha256": reading["pixel_sha256"], "interpreted_text": interpreted(reading),
            "active_solenoid_addresses": snap["active_solenoids"],
        })
    return readings


def interpreted(reading):
    group = reading["group"]
    if group in ("switch", "lamp"):
        return f"{reading['name']}; DRIVE {reading['drive_wire']}; RETURN {reading['return_wire']}; {reading['number']}"
    if group == "solenoid":
        wires = [f"POWER {reading['power_wire']}", f"CONTROL {reading['control_wire']}"]
        # Entries 14 and 22 print the control wire first; the text keeps the display's order.
        return "; ".join([f"{reading['number']} {reading['name']}"] + (wires[::-1] if reading["address"] in CONTROL_WIRE_FIRST else wires))
    return reading["name"]


def on(states):
    return {n for n, s in states.items() if 1 in s}


def coil_test_observations(name, run):
    observations = []
    prefix = "e" if name == "release-100-coil-test" else "entry-"
    for entry, address in COIL_ENTRIES[name].items():
        label = f"{prefix}{entry}-fired"
        fired = transitions(run, label)
        if on(fired) - {10} != {address}:
            raise ValueError(f"COIL TEST {name} {label} no longer fires only {address}")
        if (10 in on(fired)) != (25 <= address <= 32):
            raise ValueError(f"COIL TEST {name} {label} no longer selects relay 10 for the R entries alone")
        observations.append({
            "label": label, "input_kind": "switch", "input_address": 3,
            "observed_switch_addresses": [], "host_stimulus_switch_addresses": [3],
            "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [address], "result": "observed",
        })
    return observations


def kick_test_observations(run):
    observations = []
    for label, address in KICK_TEST.items():
        if on(transitions(run, label)) != {address}:
            raise ValueError(f"LASER KICK TEST step {label} no longer fires only {address}")
        observations.append({
            "label": label, "input_kind": "switch", "input_address": step(run, label)["switch"],
            "observed_switch_addresses": [], "host_stimulus_switch_addresses": [step(run, label)["switch"]],
            "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [address], "result": "observed",
        })
    # 16 and 23 are the wheel motor and the enable the ROM turns on as the test opens.
    if any(on(transitions(run, label)) - {16, 23} for label in KICK_TEST_SILENT):
        raise ValueError("LASER KICK TEST now answers a formerly silent switch with an output")
    return observations


def checkpoint_observations(run, checkpoints):
    observations = []
    steps = run["steps"]
    for index, item in enumerate(steps):
        if item["label"] not in checkpoints:
            continue
        address = checkpoints[item["label"]]
        if address not in {m["number"] for m in item["matched_outputs"] if 1 in m["states"]}:
            raise ValueError(f"Maverick gameplay checkpoint did not fire: {item['label']}")
        stimulus = item if "switch" in item else steps[index - 1]
        observations.append({
            "label": item["label"], "input_kind": "switch", "input_address": stimulus["switch"],
            "observed_switch_addresses": [],
            "host_stimulus_switch_addresses": STIMULUS.get(item["label"], [stimulus["switch"]]),
            "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [address], "result": "observed",
        })
    if len(observations) != len(checkpoints):
        raise ValueError("a Maverick gameplay checkpoint is missing")
    return observations


def gameplay_observations(run):
    observations = checkpoint_observations(run, GAMEPLAY)
    for label, addresses in (("left-button", {47, 48}), ("right-button", {45, 46})):
        states = transitions(run, label)
        if {n for n, s in states.items() if s == [1, 0]} != addresses:
            raise ValueError(f"Maverick paired button states changed: {label}")
        observations.append({
            "label": label + ": paired states asserted and released together", "input_kind": "switch",
            "input_address": step(run, label)["switch"], "observed_switch_addresses": [],
            "host_stimulus_switch_addresses": [step(run, label)["switch"]], "active_solenoid_addresses": [],
            "held_synthetic_solenoid_addresses": sorted(addresses),
            "transitioned_solenoid_addresses": sorted(addresses), "result": "observed",
        })
    if transitions(run, "trough-lockout").get(16) != [1] or [e["state"] for e in run["events"] if e["event"] == "solenoid" and e["number"] == 16][-1] != 1:
        raise ValueError("the paddle wheel motor no longer starts with the game")
    return observations


def verify_mechanism_claims(runs):
    """Switch levels and output order behind the deflector, lock post and center bank descriptions."""
    for name in ("gameplay", "multiball", "drop-banks"):
        for item in runs[name]["steps"]:
            # The readback each action type records; a missing field fails like a wrong one.
            expected = {"set_switch": {"observed_state": item.get("state")},
                        "pulse": {"active_state": 1, "observed_while_held": 1, "observed_after_release": 0},
                        "pulse_until_output": {"active_state": 1}}.get(item["type"], {})
            if any(item.get(field) != level for field, level in expected.items()):
                raise ValueError(f"{name}: step {item['label']} did not hold the level the scenario writes")
            recorded = {t["number"]: t["states"] for t in item["transitions"]["solenoids"]}
            if any(recorded.get(m["number"]) != m["states"] for m in item.get("matched_outputs", []) if item["channel"] == "solenoid"):
                raise ValueError(f"{name}: step {item['label']} matched an output it did not record")
    events = runs["drop-banks"]["events"]
    down = next(e["time_s"] for e in events if e["event"] == "switch" and e["number"] == 24 and e["state"] == 1)
    reset = next(e["time_s"] for e in events if e["event"] == "solenoid" and e["number"] == 6 and e["state"] == 1 and e["time_s"] > down)
    if not 3 <= reset - down < 4:
        raise ValueError(f"the center bank reset no longer follows about three seconds after the last target: {reset - down:.3f}")
    if [states for label in ("orbit-deflector", "left-orbit") for states in [transitions(runs["gameplay"], label).get(15)]] != [[1], [0]]:
        raise ValueError("the deflector is no longer held from the right orbit 60 to the left orbit 61")
    for name, held, output, checkpoint in (("drop-banks", {"drop-22": 22, "drop-23": 23, "drop-24": 24}, 6, "center-bank-reset"),
                                           ("multiball", {"back-lock-closed": 46, "front-lock-closed": 45}, 12, "post-release")):
        run = runs[name]
        before = run["steps"][:run["steps"].index(step(run, checkpoint))]
        for label, switch in held.items():
            item = step(run, label)
            if item not in before or (item["switch"], item["state"], item["observed_state"]) != (switch, 1, 1):
                raise ValueError(f"{name}: switch {switch} is not held before output {output}")
        released = [s["label"] for s in before if s.get("switch") in held.values() and s.get("state") == 0]
        early = [s["label"] for s in before if 1 in {t["number"]: t["states"] for t in s["transitions"]["solenoids"]}.get(output, [])]
        if released or early:
            raise ValueError(f"{name}: output {output} no longer waits for its switches: {released + early}")


def ball_search_order(run):
    """First pulse of each coil after the last playfield switch, without lamps, relays or the motor."""
    start = snapshot(run, "right-return")["time_s"]
    fired = {n for n, s in transitions(run, "ball-search").items() if s == [1, 0] and n not in (10, 11) and not 25 <= n <= 32}
    order = []
    for event in run["events"]:
        if event["event"] == "solenoid" and event["state"] and event["number"] in fired and event["time_s"] >= start and event["number"] not in order:
            order.append(event["number"])
    if order != BALL_SEARCH:
        raise ValueError(f"the Maverick ball search order changed: {order}")
    return order


def build(review_root):
    seed, runs = verified_runs(review_root)
    readings = diagnostic_readings(review_root, seed, runs)
    def switch_snapshot(label):
        found = [snapshot(runs[name], label) for name in SWITCH_RUNS if any(s["label"] == label for s in runs[name]["snapshots"])]
        if len(found) != 1:
            raise ValueError(f"expected one switch-test snapshot {label}")
        return found[0]

    for button, matrix in {82: 64, 84: 63}.items():
        if watched(switch_snapshot(f"switch-{button}-closed")).get(matrix) != 1:
            raise ValueError(f"flipper column copy {button}->{matrix} not observed")
    if any(watched(switch_snapshot(f"switch-{n}-closed")).get(n) != 0 for n in (63, 64)):
        raise ValueError("a direct matrix write to 63/64 was not overwritten")
    cycle = [e["number"] for e in runs["cycling"]["events"] if e["event"] == "solenoid" and e["state"]]
    if not set(range(1, 23)) | set(range(25, 33)) <= set(cycle):
        raise ValueError("cycling tests no longer publish every driver 1-22 and 25-32")
    for name, run in runs.items():
        if any(e["event"] == "solenoid" and e["number"] in PRINTER_LINES for e in run["events"]):
            raise ValueError(f"a printer data line 37-44 changed in {name}")
    ball_search_order(runs["ball-search"])
    verify_mechanism_claims(runs)
    switch_note = ("ACTIVE SWITCH TEST: each public address held closed alone, then opened, with Green (-6) held so Black "
                   "steps forward. Each closed address appears with its name, drive and return wire colours and number. ")
    run_notes = {
        "switch-test-a": switch_note + "Addresses 1-18.", "switch-test-b": switch_note + "Addresses 19-36.",
        "switch-test-c": switch_note + "Addresses 37-54.",
        "switch-test-d": switch_note + "Addresses 55-64 and 81-88. Direct writes to 63 and 64 read back 0 and show "
                         "NONE (the flipper column overwrites them); 82 and 84 read back as 64 and 63 and are named "
                         "RIGHT and LEFT END OF STROKE; 81, 83 and 85-88 show NONE.",
        "lamp-test": "SINGLE LAMP TEST: step 1 shows NONE, each later Start press lit exactly lamp n-1 with its "
                     "name, drive and return wire colours, and step 66 wraps to lamp 1.",
        "coil-test-a": "COIL TEST stepped forward by the right flipper button from 1L to 09; Start fires the shown entry. "
                       "Each entry fired only its own public address, and the R entries select relay 10 first. "
                       "Relay 10 has no entry of its own.",
        "coil-test-b": "COIL TEST stepped backward by the left flipper button from 22 to 7L, with the same one-address result.",
        "cycling": "CYCLING FLASHERS pulses 25-32 behind relay 10; CYCLING COILS walks 1-9 with 25-32 interleaved, then 11-22.",
        "laser-kick": "LASER KICK TEST: a closed 31 pulses 14 repeatedly and a closed 52 pulses 3 repeatedly; 57, 15, 16 "
                      "and 49 closed alone fire nothing.",
        "gameplay": "Four balls in the trough; two coins and Start, then the host moves the ball only after the ROM's own "
                    "output. Same-run checkpoints: trough lockout, ball release, skill launch, up-kicker, three bumpers, two "
                    "slings, the left outlane Laser Kick and the right orbit rollover's ball deflector; both cabinet buttons "
                    "assert and release their paired synthetic states. The paddle wheel motor 16 turns on with the game.",
        "multiball": "Three times, a ball crosses the right ramp gates 44 and 32 three times and enters the wheel at 56. "
                     "The first two come to rest on the back (46) and front (45) lock optos and the ROM serves another "
                     "ball each time; on the third entry it fires the riverboat post 12.",
        "ball-search": "After the last playfield switch the ROM's ball search pulses 4, 6, 7, 5, 13, 12, 2, 14, 3, 9, 17, 18, "
                       "19, 22, 20 and 21, in that order.",
        "drop-banks": "Closing the three center bank targets 22-24 and leaving the playfield idle fires the bank reset 6.",
        "printer": "Adjustment 59 PRINTER INTERFACE: Start pressed twice with no printer attached changed no solenoid "
                   "address, 37-44 included.",
        "release-100-coil-test": "Driver mav_100 (CPU 1.00, display A1.00, OCTOBER 5, 1994): the same service path shows a "
                                 "192x64 display and the COIL TEST entries 1L-8R and 09 fire the same public addresses.",
    }
    raw_runs, attributed = [], {}
    for name, run in runs.items():
        pin = seed["runs"][name]
        raw_runs.append({
            "name": name, "sha256": pin["sha256"], "self_test_pulses": 0,
            "scenario_path": pin["scenario_path"], "scenario_sha256": digest(ROOT / pin["scenario_path"]),
            "action_count": run["scenario"]["action_count"], "snapshot_count": len(run["snapshots"]),
            "watch_switches": run["watch_switches"], "initial_switches": run["initial_switches"],
            "nvram_initialization": "New empty run-specific state directory; no inherited NVRAM.",
            "boot_wait_s": 2,
        })
        canonical_scenario = hashlib.sha256(canonical_bytes(read_json(ROOT / pin["scenario_path"]))).hexdigest()
        attributed[name] = {
            "solenoid_addresses_seen": sorted({e["number"] for e in run["events"] if e["event"] == "solenoid"}),
            "ordered_solenoid_on_sequence": [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"]],
            "note": run_notes[name] + " Raw scenario SHA256 " + run["scenario"]["sha256"]
                    + "; canonical parsed repository scenario SHA256 " + canonical_scenario + ".",
        }
    for name in COIL_ENTRIES:
        attributed[name]["named_action_observations"] = coil_test_observations(name, runs[name])
    attributed["laser-kick"]["named_action_observations"] = kick_test_observations(runs["laser-kick"])
    attributed["gameplay"]["named_action_observations"] = gameplay_observations(runs["gameplay"])
    attributed["multiball"]["named_action_observations"] = checkpoint_observations(runs["multiball"], MULTIBALL)
    attributed["drop-banks"]["named_action_observations"] = checkpoint_observations(runs["drop-banks"], DROP_BANKS)
    all_events = [e for run in runs.values() for e in run["events"]]
    return {
        "format": "pinmame-machine-evidence", "version": 1,
        "extractor": {"id": "tools/build_maverick_runtime.py", "version": 1},
        "source": {
            "kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame",
            "revision": REVISION, "path": "review-artifacts/" + KEY + "/final",
            "sha256": MANIFEST_SHA, "quality": "observed", "license": "NOASSERTION",
            "attribution": "Primary curator; user-authorized existing mav_402 and mav_100 ROMs",
            "manifest_algorithm": "tools/build_external_evidence_manifest.py --game mav_402; case-sensitive "
                                  "relative POSIX sort, path/size/SHA256 per file, canonical JSON plus LF; "
                                  "manifest.json/manifest.sha256 excluded.",
        },
        "driver_ids": ["mav_402", "mav_100"], "machine_ids": [KEY],
        "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
        "runtime": {
            "game": "mav_402", "rom_archive_sha256": seed["rom_archive_sha256"],
            "emulator": {"binary": "pinmame64.dll", "sha256": seed["library_sha256"], "built_from_revision": REVISION},
            "raw_runs": raw_runs,
            "command_template": "python tools/maverick_harness.py --library <pinned-pinmame64.dll> --game mav_402 "
                                "--rom-path <authorized-existing-rom-root> --work-dir <new-empty-state-directory> "
                                "--scenario <raw_run.scenario_path> --dmd-dir <external-run-dmd> --output "
                                "<external-run.json>. The release-100-coil-test run uses tools/run_pinmame_harness.py with --game mav_100. Keyboard handling off, mechanisms off, binary solenoid "
                                "mode, default 2 s boot wait. Service screens are reached by stepping Black until "
                                "the title band matches a verified template (tools/maverick_header_templates.json); "
                                "the frame readings are pinned to pixel digests in "
                                "tools/seeds/data-east/maverick-1994-runtime-readings.json (SHA256 "
                                + digest(SEED) + "), with the ROM members of both releases, the library, adapter, template and harness digests.",
            "observations": {
                "service_language": "English; mav_402 display A4.02-DL, mav_100 display A1.00 (OCTOBER 5, 1994)",
                "lamp_addresses_seen": sorted({e["number"] for e in all_events if e["event"] == "lamp"}),
                "solenoid_addresses_seen": sorted({e["number"] for e in all_events if e["event"] == "solenoid"}),
                "diagnostic_snapshots": readings, "runs": attributed,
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
        if OUTPUT.read_bytes().replace(b"\r\n", b"\n") != payload:
            raise ValueError("Maverick runtime evidence drifted")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_bytes(payload)


if __name__ == "__main__":
    main()

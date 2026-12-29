"""Summarize the retained service-test runs of WHO dunnit (Bally 1995) into compact committed evidence.

Eighteen runs put three ROMs through T.1 Switch Edges, T.4 Solenoid, T.5 Flasher, T.6 General Illumination, T.8 Single Lamps and
T.12 Flipper Coil: the production ROM ``wd_12`` and the two prototype ROMs ``wd_03r`` and ``wd_048r``. The raw runs stay under
``review-artifacts/bally.who-dunnit.1995/harness-2026-12-26/``, each directory sealed by its own manifest. Every
``interpreted_text`` is the visual reading of the frame whose pixel hash it carries, pinned in
``tools/seeds/bally/who-dunnit-1995-frame-readings.json``; the tables below must print the same text.

A production run gets one summary per test. A prototype ROM gets one summary for its six runs: which frames equal the production
ROM's, and whether every step drives the same outputs.

Usage (needs ``PINMAME_REVIEW_ARTIFACTS_ROOT``)::

    python tools/who_dunnit_runtime.py --write   # verify the sealed runs and write the summaries
    python tools/who_dunnit_runtime.py --check   # verify the sealed runs and refuse drift
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_external_evidence_manifest as manifest  # noqa: E402

ROOT = TOOLS.parent
MACHINE_ID = "bally.who-dunnit.1995"
RUNTIME_ROOT = ROOT / "evidence/runtime/wpc-security"
SCENARIO_DIRECTORY = "tools/harness-scenarios/wpc-security"
HARNESS_RELATIVE = f"{MACHINE_ID}/harness-2026-12-26"
FRAME_READINGS = ROOT / "tools/seeds/bally/who-dunnit-1995-frame-readings.json"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
PRODUCTION = "wd_12"
PROTOTYPES = ("wd_03r", "wd_048r")
ROM_ARCHIVES = {
    "wd_12": "b17b927170f59b6daf9664260a15aaa55d8cf88dff05413a625510c11b972197",
    "wd_03r": "da3daec89c3d5cb7d1da1c72f62154bde32e993ed2b96b42dcd73bf40e45594a",
    "wd_048r": "0eb6d2ed1cc7709bf72448cb492d5c482480138cb3db5e96d1b544b0362e4698",
}
TESTS = ("switch-edges-sweep", "solenoid-test", "flasher-test", "gi-test", "single-lamps", "flipper-coil-test")
# The digest of every retained run directory's manifest. Changed raw evidence belongs in a successor directory with a new pin.
RUN_MANIFESTS = {
    "wd_03r-flasher-test": "47782d303d8aa958cbd11da667866beb6540c7c86d37872ff581661c5520db86",
    "wd_03r-flipper-coil-test": "52cd20ecf78099c12e520bfb5fa72e48e0e7bf2505fb5d21855ab51e5f3696e3",
    "wd_03r-gi-test": "ecedbe21060dbce356cf98e94b1bd1b1d31ccb6ebde70603d0de315b623948fe",
    "wd_03r-single-lamps": "f7b70a3fb3ca0ff14fbb3a36b0263ab1e959aa3a1f62d880ef991cc294dd15cf",
    "wd_03r-solenoid-test": "a1ac409d5dad605da94e4262fd2ee82f6d0f296f74b8c22e60bd6c0d91f1413e",
    "wd_03r-switch-edges-sweep": "e8b3df49895330519531bafb2a7360ca8c01934191e247d1cd5b6cbe1cec3ad7",
    "wd_048r-flasher-test": "41e4a58de881ee251a3dbbe42807e5e738f8d296a3f94979e7d883186f263c20",
    "wd_048r-flipper-coil-test": "5f421efff54a0255ce7582c42e64168a421af0b15d4d4994fd08ab3974e71026",
    "wd_048r-gi-test": "73fab96ebfd43eaa9b1fefeab1a08293cf5be92a25dac6c8df9cf7df51e74ff5",
    "wd_048r-single-lamps": "b04114c10805165efc794789eed957304cdb71dac8451cdb8c33d1026830d50a",
    "wd_048r-solenoid-test": "38fb26328cdaed36b3af02a70d18804c4d2194916f704edab2c4e615506316ab",
    "wd_048r-switch-edges-sweep": "44a8002ce823e9ed739731b87304a9f1a1871093d3341f65919d9c8050cbfbbe",
    "wd_12-flasher-test": "fbf54e66c67a851ca51b6651d69ad6e62632095fff7b0a57f596f65d241e99d3",
    "wd_12-flipper-coil-test": "8a8bb82ba12682a27eb9a4c540df574d2e1c3f12816c8a4467466bbc38ca4e0c",
    "wd_12-gi-test": "863aeb07d3621959d48b9e16778daa06df1afd010fe6cec32bed1f35d6d85572",
    "wd_12-single-lamps": "a5434773e170a7d694be966bec849b1838507b87d1594ed0bed3434f339e5761",
    "wd_12-solenoid-test": "23d4189b2b034af935c9b3faeef878dd31c5e8638d62175b17dc2c7f478666c3",
    "wd_12-switch-edges-sweep": "c606207cf36304848f66d0f6dbdddeff9540dcba9bb2c2674490ceda09d952ca",
}
IDENTIFICATION = {
    "wd_12": ("Enter 1 (game identification)", "WHO DUNNIT / 50044 REV. 1.2"),
    "wd_03r": ("Enter 1 (game identification)", "WHO DUNNIT / 50044 REV. 0.3 R"),
    "wd_048r": ("Enter 2 (game revision)", "WHO DUNNIT / 50044 REV. 0.48R"),
}

# --- T.1 SWITCH EDGES: the name the ROM prints while it reads the public level 1 -----------------------------------------
COINS = {1: ("LEFT COIN SLOT", "ORN-BRN"), 2: ("CENTER COIN SLOT", "ORN-RED"), 3: ("RIGHT COIN SLOT", "ORN-BLK"), 4: ("4TH COIN OPTION", "ORN-YEL")}
SWITCH_NAMES = {
    11: "3 BANK POS. 2", 12: "SLOT INDEX LEFT", 13: "START BUTTON", 14: "PLUMB BOB TILT", 15: "SHOOTER LANE", 16: "RIGHT OUTLANE", 17: "RIGHT INLANE", 18: "RIGHT LOOP",
    21: "SLAM TILT", 22: "COIN DOOR CLOSED", 23: "BUY IN BUTTON", 25: "SLOT INDEX CNTR", 26: "LEFT INLANE", 27: "LEFT OUTLANE", 28: "LEFT LOOP",
    31: "TROUGH JAM", 32: "TROUGH 1", 33: "TROUGH 2", 34: "TROUGH 3", 35: "TROUGH 4", 36: "ENTER RAMP", 37: "MADE RAMP LEFT", 38: "UNUSED",
    41: "TOP LEFT HOLE", 42: "POST JETS", 43: "BCK RIGHT POPPER", 44: "LOW RIGHT POPPER", 45: "UNUSED", 46: "UNUSED", 47: "ENTER RIGHT HOLE", 48: "SLOT INDEX RIGHT",
    51: "LOCK UP 1", 52: "TOP 4 BANK", 53: "2ND 4 BANK", 54: "3RD 4 BANK", 55: "BOT 4 BANK", 56: "MYSTERY TARGET", 57: "LOW RT LOCK 2", 58: "RED",
    61: "LEFT SLING", 62: "RIGHT SLING", 63: "LEFT JET", 64: "BOTTOM JET", 65: "RIGHT JET", 66: "LEFT 3 BANK", 67: "CENTER 3 BANK", 68: "RIGHT 3 BANK",
    71: "TOP 2 BANK", 72: "BOT 2 BANK", 73: "3 BANK POS UP", 74: "UP DN RAMP", 75: "SCOOP CENTER", 76: "SCOOP RIGHT", 77: "SCOOP LEFT", 78: "BLACK",
}
ROW_WIRES = ("BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
COLUMN_WIRES = ("BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY")
# What the ROM prints for the flipper column: (text at 1, last switch and wires at 1, the same at 0).
FLIPPER_NAMES = {
    111: ("SWITCH EDGES", "F1 / BLK-GRN ORN", "F1 / BLK-GRN ORN"), 112: ("R. FLIPPER BUTTON", "F2 / BLU-VIO ORN", "F2 / BLU-VIO ORN"),
    113: ("SWITCH EDGES", "F3 / BLK-BLU ORN", "F3 / BLK-BLU ORN"), 114: ("L. FLIPPER EOS.", "F3 / BLK-BLU ORN", "F3 / BLK-BLU ORN"),
    115: ("SPINNER", "F5 / BLK-VIO ORN", "F5 / BLK-VIO ORN"), 116: ("R. FLIPPER EOS.", "F1 / BLK-GRN ORN", "F1 / BLK-GRN ORN"),
    117: ("SWITCH EDGES", "F1 / BLK-GRN ORN", "F1 / BLK-GRN ORN"), 118: ("L. FLIPPER EOS.", "F3 / BLK-BLU ORN", "F3 / BLK-BLU ORN"),
}
SWEPT = (*COINS, *(10 * column + row for column in range(1, 9) for row in range(1, 9)), *FLIPPER_NAMES)
FLIPPER_FIRES = {112: {45, 46}, 114: {47, 48}, 116: {45, 46}, 118: {47, 48}}
SWITCH_FIRES = {61: 9, 62: 10, 63: 11, 64: 12, 65: 13}

# --- T.4, T.5, T.12, T.6 and T.8: in the order in which the ROM offers them ------------------------------------------------
SOLENOIDS = {
    1: ("TROUGH", "VIO-BRN RED-BRN"), 2: ("PLUNGER", "VIO-RED RED-BRN"), 3: ("L. LOCKUP", "VIO-ORN RED-BRN"), 4: ("R. BACK POPPER", "VIO-YEL RED-BRN"), 5: ("RAMP DOWN", "VIO-GRN RED-BRN"),
    7: ("KNOCKER", "VIO-BLK RED-BRN"), 8: ("R. FRONT POPPER", "VIO-GRY RED-BRN"), 9: ("LEFT SLING", "BRN-BLK RED-BLK"), 10: ("RIGHT SLING", "BRN-RED RED-BLK"), 11: ("LEFT JET", "BRN-ORN RED-BLK"),
    12: ("BOTTOM JET", "BRN-YEL RED-BLK"), 13: ("RIGHT JET", "BRN-GRN RED-BLK"), 15: ("UNUSED", "BRN-VIO RED-BLK"), 16: ("RAMP UP", "BRN-GRY RED-BLK"), 22: ("MOTOR 3 BANK", "BLU-BLK RED-ORN"), 36: ("UP DOWN POST", "ORN-GRY RED-GRY"),
}
FLASHERS = {14: ("1FL PHONE", "BRN-BLU RED-WHT"), 17: ("2 FLS BACK", "BLK-BRN RED-WHT"), 18: ("1 FL AUTOFIRE", "BLK-RED RED-WHT"), 19: ("1 FL LOW LEFT", "BLK-ORN RED-WHT"), 20: ("1 FL SPINNER", "BLK-YEL RED-WHT"), 21: ("1 FL LOW RIGHT", "BLU-GRN RED-WHT")}
FLIPPER_COILS = (("R. FLIP. POWER", "YEL-GRN RED-GRN", {45, 46}), ("R. FLIP. HOLD", "ORN-GRN RED-GRN", {46}), ("L. FLIP. POWER", "YEL-BLU RED-BLU", {47, 48}), ("L. FLIP. HOLD", "ORN-BLU RED-BLU", {48}))
STRINGS = (("LEFT PLAYFIELD", "WHT-BRN BRN"), ("RIGHT PLAYFIELD", "WHT-ORN ORN"), ("BACK PLAYFIELD", "WHT-YEL YEL"), ("INSERT 1", "WHT-GRN GRN"), ("INSERT 2", "WHT-VIO VIO"))
LAMP_ROW_WIRES = ("BRN", "BLK", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
LAMP_COLUMN_WIRES = ("BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY")
LAMP_NAMES = (
    "TRIXIE", "BRUNO", "BUTLER", "VICTORIA", "TONY", "L. JET BUMPER", "R. JET BUMPER", "B. JET BUMPER",
    "MAP", "FLASHLIGHT", "MAGNIFYING GLASS", "REVOLVER", "LEFT SPIN", "EXTRA BALL", "WHO DUNNIT", "RED",
    "CASE 1", "CASE 2", "CASE 3", "CASE 4", "CASE 5", "LT HOLE MARK", "MYSTERY", "L. LITE TAXI",
    "BULLET", "MIRROR", "DAGGER", "PRINT", "MATCHES", "L. FREE SPIN", "SHOOT AGAIN", "RT LANE MARK",
    "SLOT RIGHT", "T A X (I)", "T A (X) I", "T (A) X I", "(T) A X I", "L. TAXI CHASE", "NUDGE SLOTS", "LEFT LOOP MARK",
    "RIGHT JACKPOT", "PENTHOUSE KEY", "RT HOLE MARK", "RIGHT SPIN", "ROULETE", "MIDDLE SPIN", "LEFT JACKPOT", "R. LITE TAXI",
    "RT LOOP MARK", "BLACK", "TRAIN COMBOS", "RT TAXI CHASE", "DOWN ELEVATOR", "EXIT ELEVATOR", "UP ELEVATOR", "R. FREE SPIN",
    "SLOT CENTER", "SLOT LEFT", "LEFT SPOT", "RIGHT SPOT", "UNUSED", "UNUSED", "BUY IN", "START",
)
PGM_HEADER = b"P5\n128 32\n255\n"


def edge_reading(address: int, level: int) -> str:
    """What the T.1 screen shows while the host holds the address at this level."""
    idle = "SWITCH EDGES"
    if address in COINS:
        name, wire = COINS[address]
        return f"{name if level else idle} / T.1 LAST SW D{address} / {wire} BLACK"
    if address in FLIPPER_NAMES:
        name, last, released = FLIPPER_NAMES[address]
        return f"{name} / T.1 LAST SW {last}" if level else f"{idle} / T.1 LAST SW {released}"
    if address == 24:  # It rests at 1, so the ROM sees an edge only when the host takes it to 0.
        name, address = (idle, 23) if level else ("ALWAYS CLOSED", 24)
    elif address > 78:
        name, address = idle, 78
    else:
        name = SWITCH_NAMES[address] if level else idle
    column, row = divmod(address, 10)
    return f"{name} / T.1 LAST SW {address} / WHT-{ROW_WIRES[row - 1]} GRN-{COLUMN_WIRES[column - 1]}"


def lamp_address(position: int) -> int:
    return 10 * (position // 8 + 1) + position % 8 + 1


def lamp_reading(position: int) -> str:
    address = lamp_address(position)
    return f"{LAMP_NAMES[position]} / T.8 {position + 1:02d} LAMP {address} / RED-{LAMP_ROW_WIRES[address % 10 - 1]} YEL-{LAMP_COLUMN_WIRES[address // 10 - 1]}"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifacts_root() -> Path:
    value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
    if not value:
        raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is not set")
    return Path(value)


def scenario_path(driver: str, test: str) -> str:
    return f"{SCENARIO_DIRECTORY}/wd-{'048r-' if driver == 'wd_048r' else ''}{test}.json"


@functools.lru_cache(maxsize=1)
def frame_readings() -> dict[str, dict[str, dict[str, str]]]:
    seed = json.loads(FRAME_READINGS.read_text(encoding="utf-8"))
    if seed.get("format") != "pinmame-frame-readings" or seed.get("machine_id") != MACHINE_ID:
        raise RuntimeError(f"{FRAME_READINGS.name} is not this machine's frame-readings seed")
    return seed["runs"]


class Run:
    """One sealed run: its trace, checked against the manifest pin, the library, the driver and the committed scenario."""

    def __init__(self, root: Path, driver: str, test: str) -> None:
        self.driver, self.test, self.name = driver, test, f"{driver}-{test}"
        self.directory = root / HARNESS_RELATIVE / self.name
        try:
            self.manifest = manifest.check_manifest(self.directory, driver)
        except (OSError, ValueError) as error:
            raise RuntimeError(f"{self.name}: {error}") from error
        if self.manifest != RUN_MANIFESTS[self.name]:
            raise RuntimeError(f"{self.name}: manifest digest {self.manifest} is not the pinned one")
        self.path = self.directory / "run.json"
        self.trace = json.loads(self.path.read_text(encoding="utf-8"))
        committed = sha256_file(ROOT / scenario_path(driver, test))
        if self.trace.get("failure") or self.trace["game"] != driver or self.trace["library_sha256"] != LIBRARY_SHA256 or self.trace["handle_mechanics"] != 0:
            raise RuntimeError(f"{self.name}: the run failed, or used another library, driver or mechanism mask")
        if self.trace["scenario"]["sha256"] != committed or sha256_file(self.directory / "scenario.json") != committed:
            raise RuntimeError(f"{self.name}: its scenario differs from the committed one")
        self.snapshots = {item["label"]: item for item in self.trace["snapshots"]}
        self.steps = {item["label"]: item for item in self.trace["steps"]}

    def frame(self, label: str) -> str:
        """The pixel hash of the frame at a snapshot, checked against the retained picture."""
        display = self.snapshots[label]["displays"][0]
        data = (self.directory / "dmd" / re.split(r"[\\/]", display["artifact"])[-1]).read_bytes()
        if not data.startswith(PGM_HEADER) or len(data) != len(PGM_HEADER) + 128 * 32:
            raise RuntimeError(f"{self.name} / {label}: not a 128x32 frame")
        body, top = data[len(PGM_HEADER):], (1 << display["layout"]["depth"]) - 1
        scaled = bytes(round(value * top / 255) for value in body)
        if display["pixel_sha256"] not in {hashlib.sha256(body).hexdigest(), hashlib.sha256(scaled).hexdigest()}:
            raise RuntimeError(f"{self.name} / {label}: the retained frame is not the recorded one")
        return display["pixel_sha256"]

    def frames(self, step: str) -> list[str]:
        """The snapshots of a test step: its own and the later frames taken while the step stays on."""
        test = step.split()[2] if step.startswith("Enter (start") else None
        return [label for label in self.snapshots if label == step or label.startswith(f"{step}, frame") or test and label.startswith((f"{test} started", f"{test} step 0, frame"))]

    def changed(self, labels: list[str], channel: str) -> set[int]:
        return {item["number"] for label in labels for item in self.steps[label]["transitions"][channel] if channel == "gis" or any(item["states"])}

    def record(self, label: str, text: str) -> dict[str, Any]:
        """The snapshot with its reading; the seed must pin that reading to this very frame."""
        pin = frame_readings()[self.name].get(label)
        if pin is None or pin["reading"] != text or pin["pixel_sha256"] != self.frame(label):
            raise RuntimeError(f"{self.name} / {label}: the seed does not pin {text!r} to this frame")
        display = self.snapshots[label]["displays"][0]
        return {"active_solenoid_addresses": sorted(self.snapshots[label]["active_solenoids"]), "display_index": 0, "interpreted_text": text, "label": label, "nonzero_pixels": display["nonzero_pixels"], "pixel_sha256": display["pixel_sha256"]}

    def read_step(self, step: str, text: str) -> dict[str, Any]:
        """The one frame of a step that the seed reads; the others show the name in the dark phase of its blinking."""
        pinned = [label for label in self.frames(step) if label in frame_readings()[self.name]]
        if len(pinned) != 1:
            raise RuntimeError(f"{self.name} / {step}: the seed reads {pinned}")
        return self.record(pinned[0], text)


def observation(label: str, address: int, solenoids: set[int] | None = None, stimulus: list[int] | None = None) -> dict[str, Any]:
    return {"active_solenoid_addresses": [], "host_stimulus_switch_addresses": stimulus or [], "input_address": address, "input_kind": "switch", "label": label, "observed_switch_addresses": [], "result": "observed", "transitioned_solenoid_addresses": sorted(solenoids or set())}


Observed = tuple[list[dict[str, Any]], list[dict[str, Any]], str]


def switch_edges(run: Run) -> Observed:
    records, actions = [], []
    for address in SWEPT:
        for level in (1, 0):
            records.append(run.record(f"{address} -> {level}", edge_reading(address, level)))
        fired = run.changed([f"{address} -> 1"], "solenoids")
        if fired != FLIPPER_FIRES.get(address, {SWITCH_FIRES[address]} if address in SWITCH_FIRES else set()):
            raise RuntimeError(f"{run.name}: public {address} at 1 fires {sorted(fired)}")
        name = edge_reading(address, 1).split(" / ")[0]
        if name == "SWITCH EDGES":
            continue
        text = f"public {address} held at 1: the ROM prints {name}" + (f" and fires public {' and '.join(map(str, sorted(fired)))}" if fired else "")
        actions.append(observation(text, address, fired, [address]))
    actions.append(observation("Public 24 rests at 1 from power-up; the ROM prints ALWAYS CLOSED when the host takes it to 0", 24, None, [24]))
    actions.append(observation("Public 81 to 88: the ROM names nothing at either level and keeps its last switch, 78", 81, None, [81]))
    actions.append(observation("Public 111, 113 and 117: the ROM names nothing. PinMAME rewrites the end-of-stroke bits 111 and 113 from the flipper coils on every update", 111, None, [111, 113, 117]))
    return records, actions, "Built-in mechanisms are off. Each public switch is held at 1 and then at 0 for about a second; the ROM names a switch while it reads it as active."


def solenoid_test(run: Run) -> Observed:
    records, actions = [], []
    order = [*SOLENOIDS, *list(SOLENOIDS)[:2]]
    for index, address in enumerate(order):
        step = f"T.4 step {index}" if index else "Enter (start T.4 SOLENOID TEST)"
        labels = run.frames(step)
        name, wires = SOLENOIDS[address]
        records.append(run.read_step(step, f"{name} / T.4 {address:02d} REPEAT / {wires}"))
        if run.changed(labels, "solenoids") != {address}:
            raise RuntimeError(f"{run.name}: {step} fires {sorted(run.changed(labels, 'solenoids'))}")
        actions.append(observation(f"T.4 position {index + 1} ({name}, {address:02d}): the ROM pulses public {address} and no other", 7 if index else 8, {address}))
    later = {number for label in list(run.steps)[4:] for number in run.changed([label], "solenoids")}
    if later != set(SOLENOIDS):
        raise RuntimeError(f"{run.name}: T.4 drives {sorted(later)}")
    actions.append(observation("After position 16 the test starts again at 01. Public 6 and 33 to 44 never change in the whole run: T.4 does not offer them", 7))
    return records, actions, "Up steps the test on; the ROM pulses the coil on display. The test's list ends at 36 and starts again."


def flasher_test(run: Run) -> Observed:
    records, actions = [], []
    order = [*FLASHERS, *list(FLASHERS)[:3]]
    for index, address in enumerate(order):
        step = f"T.5 step {index}" if index else "Enter (start T.5 FLASHER TEST)"
        labels = run.frames(step)
        name, wires = FLASHERS[address]
        records.append(run.read_step(step, f"{name} / T.5 {address} REPEAT / {wires}"))
        if run.changed(labels, "solenoids") != {address}:
            raise RuntimeError(f"{run.name}: {step} fires {sorted(run.changed(labels, 'solenoids'))}")
        actions.append(observation(f"T.5 position {index + 1} ({name}, {address}): the ROM pulses public {address} and no other", 7 if index else 8, {address}))
    return records, actions, "Up steps the test on; the ROM pulses the flashers on display."


def gi_test(run: Run) -> Observed:
    records, actions = [run.record("Enter (start T.6 GENERAL ILLUMINATION TEST)", "ALL ILLUMINATION / T.6 BRIGHT=1 STOP")], []
    for channel, (name, wires) in enumerate(STRINGS):
        step = f"T.6 step {8 * (channel + 1)}"
        records.append(run.record(step, f"{name} / T.6 BRIGHT=1 STOP / {wires}"))
        labels = [label for index in range(8 * (channel + 1), 8 * (channel + 1) + 8) for label in run.frames(f"T.6 step {index}") if label != step]
        if run.changed(labels, "gis") != {channel}:
            raise RuntimeError(f"{run.name}: while the ROM shows {name}, the strings {sorted(run.changed(labels, 'gis'))} change")
        actions.append(observation(f"While T.6 shows {name} ({wires}) and steps its brightness from 1 to 8, only public G.I. {channel} changes", 7))
    return records, actions, "Up steps through the brightness levels 1 to 8 of all strings and then of each string. PinMAME publishes a dimmed string as two alternating levels."


def single_lamps(run: Run) -> Observed:
    records, actions = [], []
    for position in range(64):
        step = f"T.8 step {position}" if position else "Enter (start T.8 SINGLE LAMP TEST)"
        labels = run.frames(step)
        records.append(run.read_step(step, lamp_reading(position)))
        lit = run.changed(labels, "lamps")
        address, before = lamp_address(position), lamp_address(position - 1) if position else None
        if address not in lit or lit - {address, before}:
            raise RuntimeError(f"{run.name}: {step} lights {sorted(lit)}")
        actions.append(observation(f"T.8 position {position + 1} ({LAMP_NAMES[position]}): public lamp {address} blinks", 7 if position else 8))
    return records, actions, "Up steps the test on. The lamp on display blinks; the previous one can still light once as the test moves on."


def flipper_coils(run: Run) -> Observed:
    records, actions = [], []
    for index, (name, wires, driven) in enumerate(FLIPPER_COILS):
        step = f"T.12 step {index}" if index else "Enter (start T.12 FLIPPER COIL TEST)"
        labels = run.frames(step)
        records.append(run.read_step(step, f"{name} / T.12 {index + 1:02d} REPEAT / {wires}"))
        if run.changed(labels, "solenoids") != driven:
            raise RuntimeError(f"{run.name}: {step} fires {sorted(run.changed(labels, 'solenoids'))}")
        actions.append(observation(f"T.12 position {index + 1} ({name}): the ROM pulses public {' and '.join(map(str, sorted(driven)))}", 7 if index else 8, driven))
    return records, actions, "Up steps the test on. PinMAME publishes the hold winding together with every power pulse, so a power position changes both addresses and a hold position its own alone."


BUILDERS: dict[str, Callable[[Run], Observed]] = {
    "switch-edges-sweep": switch_edges, "solenoid-test": solenoid_test, "flasher-test": flasher_test, "gi-test": gi_test, "single-lamps": single_lamps, "flipper-coil-test": flipper_coils,
}


def document(driver: str, runs: list[Run], records: list[dict[str, Any]], actions: list[dict[str, Any]], note: str) -> dict[str, Any]:
    one = runs[0] if len(runs) == 1 else None
    return {
        "driver_ids": [driver], "extractor": {"id": "tools/who_dunnit_runtime.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [MACHINE_ID],
        "mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [], "version": 1,
        "runtime": {
            "command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game {driver} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 --ready-timeout 60 --scenario {scenario_path(driver, one.test) if one else SCENARIO_DIRECTORY + '/<scenario>.json'} --dmd-dir <external-dmd-dir> --output <external-run.json>. {note}",
            "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA256},
            "game": driver,
            "observations": {"diagnostic_snapshots": records, "named_action_observations": actions},
            "raw_runs": [{
                "action_count": run.trace["scenario"]["action_count"], "initial_switches": run.trace["initial_switches"], "name": run.test,
                "nvram_initialization": "empty; the run created its own isolated PinMAME state directory, so the ROM restored its factory settings before the scenario left the message loop with Escape",
                "retained_from": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{run.name}/run.json", "scenario_path": scenario_path(driver, run.test), "scenario_sha256": run.trace["scenario"]["sha256"],
                "self_test_pulses": 0, "sha256": sha256_file(run.path), "snapshot_count": len(run.trace["snapshots"]), "watch_switches": run.trace["watch_switches"],
            } for run in runs],
            "rom_archive_sha256": ROM_ARCHIVES[driver],
        },
        "source": {
            "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM library; ROM bytes remain external. Public switch writes are host stimuli, never ROM observations. Every interpreted_text is the visual reading of the retained frame with that pixel SHA-256. Each run directory holds the trace, the scenario, the frames and the isolated state, sealed by its manifest: "
            + ", ".join(f"{run.name} {run.manifest}" for run in runs) + (". The source digest is that manifest's." if one else ". The source digest is the SHA-256 of these names and manifests, one pair per line."),
            "kind": "runtime_scenario", "license": "NOASSERTION", "path": f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}" + (f"/{one.name}" if one else ""), "quality": "validated",
            "sha256": one.manifest if one else hashlib.sha256("".join(f"{run.name} {run.manifest}\n" for run in runs).encode()).hexdigest(),
            "repository": "https://github.com/vpinball/pinmame", "revision": REVISION,
        },
    }


def step_of(label: str, starts: tuple[str, ...]) -> str:
    """The test step a snapshot belongs to; the frames after the test's start belong to the key press that starts it."""
    step = label.split(", frame")[0]
    if step.endswith((" started", " step 0")):
        return next(start for start in starts if start.split()[2] == step.split()[0])
    return step


def compare(run: Run, production: Run) -> str:
    """Hold a prototype run against the production run, step by step; refuse any difference that is not in the seed."""
    pins, reference = frame_readings()[run.name], frame_readings()[production.name]
    equal, read, dark = 0, [], []
    starts = tuple(label for label in production.steps if label.startswith("Enter (start"))
    for label, pin in reference.items():
        if label == IDENTIFICATION[PRODUCTION][0]:
            continue
        step = step_of(label, starts)
        if pin["pixel_sha256"] in {run.frame(item) for item in run.frames(step)}:
            equal += 1
            continue
        own = [item for item in run.frames(step) if item in pins]
        if own and run.frame(own[0]) == pins[own[0]]["pixel_sha256"]:
            read.append(f"at {own[0]!r} it reads {pins[own[0]]['reading']!r}")
        else:
            dark.append(label)
    if dark:
        raise RuntimeError(f"{run.name}: no frame shows what {production.name} shows at {dark}")
    begin = list(production.steps).index(starts[0])
    names = list(dict.fromkeys(step_of(label, starts) for label in list(production.steps)[begin:]))
    for index, step in enumerate(names):
        for channel in ("solenoids", "lamps", "gis"):
            here, there = run.changed([label for label in run.frames(step) if label in run.steps], channel), production.changed([label for label in production.frames(step) if label in production.steps], channel)
            # A pulse or a dimming step can fall on either side of the edge between two steps, so what a neighbouring step drives may show.
            around = {number for near in names[max(0, index - 1):index + 2] for number in production.changed([label for label in production.frames(near) if label in production.steps], channel)}
            if (here ^ there) - around:
                raise RuntimeError(f"{run.name}: {step} drives {sorted(here)} on {channel}, {production.name} drives {sorted(there)}")
    differ = f" The rest differ only in how far the blinking name has faded, or in which of two edges came last: " + "; ".join(read) + "." if read else ""
    return f"{run.test}: every step drives the same solenoids, lamps and G.I. strings as with {production.driver}, give or take a pulse that falls on the edge between two steps. {equal} of the {equal + len(read)} frames that the {production.driver} evidence reads are the same pixel for pixel.{differ}"


def build_all(root: Path) -> dict[str, dict[str, Any]]:
    """Every committed summary, keyed by file name, derived from the retained runs under ``root``."""
    documents, production = {}, {test: Run(root, PRODUCTION, test) for test in TESTS}
    for test, run in production.items():
        records, actions, note = BUILDERS[test](run)
        documents[f"who-dunnit-{PRODUCTION}-{test}.json"] = document(PRODUCTION, [run], [run.record(*IDENTIFICATION[PRODUCTION]), *records], actions, note)
    for driver in PROTOTYPES:
        runs = [Run(root, driver, test) for test in TESTS]
        actions = [observation(compare(run, production[run.test]), 8) for run in runs]
        documents[f"who-dunnit-{driver}-service-tests.json"] = document(driver, runs, [runs[0].record(*IDENTIFICATION[driver])], actions, f"The same six tests as with {PRODUCTION}. The prototype's menu may need more key presses to reach them.")
    return documents


def document_bytes(item: dict[str, Any]) -> bytes:
    return (json.dumps(item, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="rebuild every summary from the sealed runs and refuse drift")
    group.add_argument("--write", action="store_true", help="rebuild every summary from the sealed runs and write them")
    args = parser.parse_args()
    documents = build_all(artifacts_root())
    if args.write:
        for name, item in documents.items():
            (RUNTIME_ROOT / name).write_bytes(document_bytes(item))
        print(f"wrote {len(documents)} summaries")
        return
    drift = [name for name, item in documents.items() if not (RUNTIME_ROOT / name).is_file() or (RUNTIME_ROOT / name).read_bytes() != document_bytes(item)]
    if drift:
        raise SystemExit("drift in: " + ", ".join(drift))
    print(f"{len(documents)} runtime summaries of WHO dunnit are current")


if __name__ == "__main__":
    main()

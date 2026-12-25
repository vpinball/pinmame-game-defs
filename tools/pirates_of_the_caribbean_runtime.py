"""Summarize the retained Stern Pirates of the Caribbean (2006) service-test runs into compact committed evidence.

The raw runs (``run.json``, DMD frames, isolated state) stay under the working root's
``review-artifacts/stern/pirates-of-the-caribbean-2006/harness-2026-12-25/``. ``--seal-new`` copies the scenario beside each run that has
no manifest yet and seals its directory; it never reseals one. ``--write`` verifies every seal and writes one summary per run to
``evidence/runtime/sam/``; ``--check`` verifies the seals the same way and refuses drift. Every ``interpreted_text`` is the curator's
visual reading of the frame whose pixel hash it carries, pinned in ``tools/seeds/stern/pirates-of-the-caribbean-2006-frame-readings.json``.
The builder refuses a cited snapshot that carries another frame, a retained PGM that does not hash to the pinned pixels, and names, numbers
or wire colours that differ from the tables here and from the manual's tables in the curator. The ROM archive's digest is a pin, checked
against the library with ``PINMAME_ROM_LIBRARY_ROOT`` set.

Usage (needs ``PINMAME_REVIEW_ARTIFACTS_ROOT``)::

	python tools/pirates_of_the_caribbean_runtime.py --seal-new   # seal run directories that have no manifest yet
	python tools/pirates_of_the_caribbean_runtime.py --write      # rebuild from the sealed runs and write the summaries
	python tools/pirates_of_the_caribbean_runtime.py --check      # rebuild from the sealed runs and refuse drift
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import build_external_evidence_manifest as manifest  # noqa: E402
import curate_pirates_of_the_caribbean as chart  # noqa: E402
from shrek_runtime import action, artifacts_root, document_bytes, frame_file_sha256, sha256_file, snapshot_map, solenoid_changes, step_map  # noqa: E402

ROOT = TOOLS.parent
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"
MACHINE_ID = "stern.pirates-of-the-caribbean.2006"
DRIVER = "potc_600af"
PINNED_LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
HARNESS_RELATIVE = "stern/pirates-of-the-caribbean-2006/harness-2026-12-25"
RUNS = ("switch-test-sweep", "coil-sweep", "lamp-sweep", "ship-test", "gameplay-probe")
# The first three are game-agnostic S.A.M. sweeps written for another game.
SCENARIOS = {name: ROOT / f"tools/harness-scenarios/stern/{'nba-2009' if name.endswith('sweep') else 'potc'}-{name}.json" for name in RUNS}
FRAME_READINGS_PATH = ROOT / "tools/seeds/stern/pirates-of-the-caribbean-2006-frame-readings.json"
# The reviewed manifest digest of every retained run directory; changed raw evidence belongs in a successor directory with a new pin.
RUN_MANIFESTS: dict[str, str] = {
	"switch-test-sweep": "bafdedd8122cbc432e0fc8a2ca2f42ef2751ba0d79bf9d6ffa7a67589b2ad217",
	"coil-sweep": "2e576ec2f5e1317a7f7b8b7d21e5faecf90c68e302e4926abe10e5fb8fcb3c5c",
	"lamp-sweep": "b96e7d43fe7c03908c7cca0d5d33cd3e813b30415a337259f2468360ba2ed957",
	"ship-test": "0a6c147374dd6b40dd158ccf27a87dabedc6d456a659fb43364e7e33aa018615",
	"gameplay-probe": "768015211eeb19eec0d7829308635f238ccee52b3deb1ce4c8af2064a0cee888",
}
ROM_ARCHIVE: dict[str, Any] = {
	"name": "potc_600af.zip", "sha256": "21f522d4ba50185c035aaa28ac24f085e734cab30635e5e6552defdccff050b1", "member": "potc0600af.bin", "size": 28126016, "crc32": "39a51873",
	"sha1": "9597d356a3283c5a4e488a399196a51bf5ed16ca", "file_time": "2016-03-20T11:03:36Z", "hashed_on": "2026-12-25",
}
SWITCH_ADDRESSES = [*range(1, 73), *range(81, 89), -7, -6, -5, -4]
# The names the switch test prints; an address without one prints SWITCH #<number>.
SWITCH_NAMES = {
	1: "LEFT LANE", 2: "RIGHT LANE", 3: "HIT CHEST", 4: "PLUNDER EXIT", 6: "CHEST LOCK", 8: "LEFT ORBIT", 9: "TOP CENTER VUK", 10: "LEFT RAMP ENTER", 11: "PLUNDER ENTER", 12: "LEFT TOP LANE",
	13: "MIDDLE TOP LANE", 14: "RIGHT TOP LANE", 15: "TOURNAMENT START", 16: "START BUTTON", 18: "TROUGH #4 (L)", 19: "TROUGH #3", 20: "TROUGH #2", 21: "TROUGH #1 (R)", 22: "TROUGH JAM",
	23: "SHOOTER LANE", 24: "LEFT OUTLANE", 25: "LEFT INLANE", 26: "LEFT SLING", 27: "RIGHT SLING", 28: "RIGHT INLANE", 29: "RIGHT OUTLANE", 30: "LEFT BUMPER", 31: "RIGHT BUMPER", 32: "BOTTOM BUMPER",
	37: "LOWER LEFT TARGET", 39: "LOWER RIGHT TARGET", **{41 + n: f"PLUNDER TARGET #{n}" for n in range(1, 7)}, 49: "KRAKEN MADE", 50: "PIRATE 1 (LEFT)", 51: "PIRATE 2", 52: "PIRATE 3", 53: "PIRATE 4",
	54: "PIRATE 5", 55: "PIRATE 6 (RIGHT)", 56: "POP EJECT", 57: "JACK SCOOP EXIT", 58: "RIGHT ORBIT", 60: "SKILL HOLE MADE", 61: "SHIP MADE", 62: "SHIP SUNK", 63: "SHIP HOME",
}
# Dedicated switches: public address -> (name, printed number). Either switch of a flipper pair prints the end-of-stroke one, the odd address.
DEDICATED_NAMES = {
	65: "LEFT COIN SLOT", 66: "CENTER COIN SLOT", 67: "RIGHT COIN SLOT", 68: "FOURTH COIN SLOT", 69: "FIFTH COIN SLOT", 70: "DEDICATED SW. #6", 71: "L. POST SAVE", 72: "R. POST SAVE",
	81: "RIGHT FLIPPER E.O.S.", 83: "LEFT FLIPPER E.O.S.", 85: "DEDICATED SW. #16", 87: "DEDICATED SW. #14", -7: "TILT PENDULUM", -6: "SLAM TILT", -5: "TICKET NOTCH", -4: "DEDICATED SW. #20",
}
COIL_NAMES = {
	1: "TROUGH UP-KICKER", 2: "AUTO LAUNCH", 3: "TOP CENTER VUK", 4: "CHEST LID", 5: "RAISE SAILS", 6: "PLUNDER DISK MOTOR", 9: "LEFT BUMPER", 10: "RIGHT BUMPER", 11: "BOTTOM BUMPER", 15: "LEFT FLIPPER",
	16: "RIGHT FLIPPER", 18: "POP BUMPER EJECT", 19: "CHEST KICKER", 20: "FLASH: CHEST", 21: "SHIP MOTOR", 22: "FLASH: REAR CENTER (X2)", 23: "PLUNDER PIN", 25: "LEFT SLINGSHOT", 26: "RIGHT SLINGSHOT",
	27: "SHIP MOTOR RELAY", 28: "LOWER SAILS LATCH", 29: "SHIP PIN", 30: "FLASH: BACK RIGHT (X3)", 31: "FLASH: BACK LEFT", 32: "FLASH: SHIP",
}
AUX_COILS = {33: ("AUX 1: TICKET ADVANCE", "BRN / WHT"), 34: ("AUX 2: TICKET METER", "BRN / RED"), 35: ("AUX 3: TICKET ENABLE", "BRN / ORG")}
# The selector's 28 positions before it wraps. It leaves out the circuits the manual prints NOT USED and the optional coil 24.
COIL_SEQUENCE = [*COIL_NAMES, *AUX_COILS]
COIL_POSITIONS = 40
# The lamps whose name in the lamp test differs from the manual's printed cell, as the curator stores it.
LAMP_NAMES = {8: "FOUR WINDS (X2)", 27: "POP BUMPER (X3)", 64: "HEART 1", 72: "HEART 2"}
# The ROM prints another colour than the manual's chart for one control line.
ROM_WIRES = {20: "VIO-GRN"}
COLOURS = {"Brown": "BRN", "Red": "RED", "Orange": "ORG", "Yellow": "YEL", "Green": "GRN", "Blue": "BLU", "Violet": "VIO", "Gray": "GRY", "White": "WHT", "Black": "BLK", "Tan": "TAN", "Pink": "PNK", "Light Green": "LGN"}


def wire(printed: str) -> str:
	"""The ROM's abbreviation of a wire colour of the manual: ``Yellow-Violet`` is ``YEL-VIO``; a fused line prints its first colour pair."""
	return "-".join(COLOURS[colour] for colour in printed.removeprefix("Ground ").split(" to ")[0].split("-"))


def switch_text(address: int) -> str:
	if 1 <= address <= 64:
		drive, back = chart.SWITCH_DRIVES[(address - 1) // 16 + 1][1], chart.SWITCH_RETURNS[(address - 1) % 16 + 1][1]
		return f"SWITCH TEST / {SWITCH_NAMES.get(address, f'SWITCH #{address}')} / LAST SW. #{address} / {wire(drive)} / {wire(back)}"
	shown = address - 1 if address in (82, 84, 86, 88) else address
	number, colours = chart.DEDICATED_SWITCHES[shown][0], chart.DEDICATED_SWITCHES[shown][5]
	return f"SWITCH TEST / {DEDICATED_NAMES[shown]} / LAST SW. {number} / {wire(colours)} / BLK"


def coil_text(number: int) -> str:
	if number in AUX_COILS:
		return f"COIL TEST / {AUX_COILS[number][0]} / #{number} / {AUX_COILS[number][1]}"
	row = chart.SOLENOIDS[number]
	return f"COIL TEST / {COIL_NAMES[number]} / #{number} / {wire(row[2])} / {ROM_WIRES.get(number, wire(row[5]))}"


def lamp_text(number: int) -> str:
	name = LAMP_NAMES.get(number, chart.LAMPS[number][0].upper())
	return f"SINGLE LAMP TEST / {name} / LAMP #{number} / {wire(chart.LAMP_COLUMNS[(number - 1) % 8 + 1][1])} / {wire(chart.LAMP_ROWS[(number - 1) // 8 + 1][1])}"


# The ship test's frames: step label, the switch whose number is lit, and the move SELECT offers.
SHIP_FRAMES = [("Select 4: ship test", 63, "SINK")] + [
	(f"cycle {cycle}: {step}", closed, verb)
	for cycle in (1, 2)
	for step, closed, verb in (("sinking, both switches at 0", None, "RAISE"), ("sunk, public 62 at 1", 62, "RAISE"), ("raising, both switches at 0", None, "RAISE"), ("home, public 63 at 1", 63, "SINK"))
]
BOOT_TEXT = "PIRATES / U.S.A. V6.0 / ENGLISH, FRANCAIS"


def cited_frames(name: str) -> list[tuple[str, str, str]]:
	"""(step label of the run, label in the summary, text the tables print) for every frame a summary cites."""
	frames = [("booted", "power-up version screen", BOOT_TEXT)]
	if name == "gameplay-probe":
		return frames
	if name == "ship-test":
		return frames + [(step, step, f"SHIP TEST / 63 SHIP HOME{' (lit)' if closed == 63 else ''} / 62 SHIP SUNK{' (lit)' if closed == 62 else ''} / SELECT: {verb} SHIP") for step, closed, verb in SHIP_FRAMES]
	if name == "switch-test-sweep":
		frames.append(("Select 5: switch test", "switch test started with every public switch at 0; the grid marks no switch active", "SWITCH TEST / NONE"))
		return frames + [(f"hold {address} (held)", f"switch test while public {address} is held at 1", switch_text(address)) for address in SWITCH_ADDRESSES]
	kind, count, menu = ("coil", COIL_POSITIONS, ("Select 4: coil menu", "coil menu", "TEST CYC PREV QUIT HELP / SINGLE COIL TEST")) if name == "coil-sweep" else (
		"lamp", 82, ("Select 4: lamp menu, ONE highlighted", "lamp menu", "ONE ALL ROW COL ORD MORE / SINGLE LAMP TEST"))
	frames.append(menu)
	for position in range(1, count + 1):
		label = f"Select 5: single {kind} test, {kind} 1 shown" if position == 1 else f"advance {kind} test {position}"
		number = COIL_SEQUENCE[(position - 1) % len(COIL_SEQUENCE)] if kind == "coil" else (position - 1) % 80 + 1
		frames.append((label, f"selector position {position}", coil_text(number) if kind == "coil" else lamp_text(number)))
	return frames


def frame_readings() -> dict[str, dict[str, dict[str, str]]]:
	seed = json.loads(FRAME_READINGS_PATH.read_text(encoding="utf-8"))
	if seed.get("format") != "pinmame-frame-readings" or seed.get("machine_id") != MACHINE_ID:
		raise RuntimeError(f"{FRAME_READINGS_PATH.name} is not this machine's frame-readings seed")
	return seed["runs"]


def snapshot_records(directory: Path, run: dict[str, Any]) -> list[dict[str, Any]]:
	"""The cited snapshots; each frame's pinned reading has to be what the tables print."""
	pins, snapshots, records = frame_readings()[directory.name], snapshot_map(run), []
	frames = cited_frames(directory.name)
	if [label for label, _, _ in frames] != list(pins):
		raise RuntimeError(f"{FRAME_READINGS_PATH.name} does not pin the frames that the {directory.name} summary cites")
	for step, label, text in frames:
		display, pin = snapshots[step]["displays"][0], pins[step]
		frame = directory / "dmd" / re.split(r"[\\/]", display["artifact"])[-1]
		if display["pixel_sha256"] != pin["pixel_sha256"] or pin["pixel_sha256"] not in frame_file_sha256(frame, int(display["layout"]["depth"])):
			raise RuntimeError(f"{directory.name} / {step!r} is not the frame the curator read")
		if pin["reading"] != text:
			raise RuntimeError(f"{directory.name} / {step!r}: the pinned reading {pin['reading']!r} differs from the tables' {text!r}")
		records.append({"active_solenoid_addresses": sorted(snapshots[step].get("active_solenoids", [])), "display_index": display["index"], "interpreted_text": text, "label": label, "nonzero_pixels": display["nonzero_pixels"], "pixel_sha256": display["pixel_sha256"]})
	return records


def load_run(root: Path, name: str) -> tuple[Path, dict[str, Any], str]:
	directory = root / HARNESS_RELATIVE / name
	run = json.loads((directory / "run.json").read_text(encoding="utf-8"))
	if run.get("failure") or run["library_sha256"] != PINNED_LIBRARY_SHA256 or run["game"] != DRIVER or run["scenario"]["sha256"] != sha256_file(SCENARIOS[name]):
		raise RuntimeError(f"{directory}: the run failed or used another library, driver or scenario")
	digest = manifest.check_manifest(directory, DRIVER)
	if digest != RUN_MANIFESTS.get(name):
		raise RuntimeError(f"{name}: manifest digest {digest} is not the pinned {RUN_MANIFESTS.get(name)}; put changed evidence in a successor directory")
	return directory, run, digest


def switch_actions(run: dict[str, Any]) -> list[dict[str, Any]]:
	steps, actions = step_map(run), []
	for address in SWITCH_ADDRESSES:
		step = steps[f"hold {address}"]
		if step["observed_while_held"] != 1 or step["observed_after_release"] != 0:
			raise RuntimeError(f"public {address} did not read 1 while held and 0 after release")
		actions.append(action(f"public {address} held at 1 for 1.2 s: the ROM prints {switch_text(address).split(' / ')[1]}", "switch", [address], sorted(solenoid_changes(step)), address=address, observed=True))
	return actions


def coil_actions(run: dict[str, Any]) -> list[dict[str, Any]]:
	steps, actions = step_map(run), []
	for position in range(1, COIL_POSITIONS + 1):
		number = COIL_SEQUENCE[(position - 1) % len(COIL_SEQUENCE)]
		changed = sorted(solenoid_changes(steps[f"fire coil test {position}"]))
		if changed != ([] if number in AUX_COILS else [number]):
			raise RuntimeError(f"selector position {position} shows #{number} but fired {changed}")
		shown = f"selector position {position} ({coil_text(number).split(' / ')[1]}, #{number})"
		actions.append(action(f"{shown}: SELECT fires public solenoid {number}" if changed else f"{shown}: SELECT changes no public solenoid", "key", [], changed, name="service_select"))
	return actions


def lamp_actions(run: dict[str, Any]) -> list[dict[str, Any]]:
	steps, actions = step_map(run), []
	for position in range(1, 83):
		number, previous = (position - 1) % 80 + 1, (position - 2) % 80 + 1
		step = steps["Select 5: single lamp test, lamp 1 shown" if position == 1 else f"advance lamp test {position}"]
		lit = {item["number"] for item in step.get("transitions", {}).get("lamps", []) if any(item["states"])}
		if number not in lit or lit - {number, previous}:
			raise RuntimeError(f"lamp test position {position} shows lamp {number} but the lamps lit are {sorted(lit)}")
		text = f"lamp {number} turns on while the position is shown" + (f"; the only other lamp that turns on in the step is lamp {previous}, the previous position's, as the selector moves" if previous in lit else " and no other lamp does")
		actions.append(action(f"selector position {position} ({lamp_text(number).split(' / ')[1]}, lamp {number}): {text}", "key", [], [], name=step["key"], observed=True))
	return actions


FLASHERS = (20, 22, 30, 31, 32)


def coil_times(run: dict[str, Any], label: str, until: str | None = None) -> dict[int, list[tuple[float, float | None]]]:
	"""{coil: [(seconds from the step's switch write or key press to the rise, seconds from the rise to the fall)]} from ``label``'s step to the next stimulus."""
	steps = {step["label"]: step["step"] for step in run["steps"]}
	first, last = steps[label], steps[until] if until else steps[label]
	events = run["events"]
	start = next(event["time_s"] for event in events if event["event"] in ("switch", "key") and event.get("step") == first)
	end = next((event["time_s"] for event in events if event["event"] in ("switch", "key") and event.get("step", 0) > last), float("inf"))
	found: dict[int, list[tuple[float, float | None]]] = {}
	for index, event in enumerate(events):
		if event["event"] == "solenoid" and event["state"] and start <= event["time_s"] < end and event["number"] not in FLASHERS:
			fall = next((later["time_s"] for later in events[index + 1:] if later["event"] == "solenoid" and later["number"] == event["number"] and not later["state"]), None)
			found.setdefault(event["number"], []).append((event["time_s"] - start, None if fall is None else fall - event["time_s"]))
	return found


def timed(run: dict[str, Any], label: str, expected: set[int], until: str | None = None) -> str:
	"""What the coils do after one stimulus; raises unless exactly the ``expected`` ones come on."""
	found = coil_times(run, label, until)
	if set(found) != expected:
		raise RuntimeError(f"{label}: coils {sorted(found)} came on, not {sorted(expected)}")
	return ", ".join(f"coil {number} on " + " and ".join(f"after {rise:.1f} s for {hold:.1f} s" for rise, hold in pulses) for number, pulses in found.items()) or "no coil comes on"


def ship_actions(run: dict[str, Any]) -> list[dict[str, Any]]:
	steps, actions = step_map(run), []

	def expect(label: str, text: str, host: list[int], states: dict[int, list[int]], key: str | None = None) -> None:
		changed = {item["number"]: [int(state > 0) for state in item["states"]] for item in steps[label]["transitions"]["solenoids"]}
		if changed != states:
			raise RuntimeError(f"{label}: the coils changed as {changed}, not {states}")
		actions.append(action(text, "key" if key else "switch", host, sorted(changed), name=key, address=None if key else host[0]))

	expect("public 63 (Ship Home) set to 1 before the boot", "public 63 set to 1 during the power-up: the ship motor (21), which runs without its relay (27) since the start, stops, and coil 5 pulses", [63], {5: [1, 0], 21: [0]})
	for cycle in (1, 2):
		expect(f"cycle {cycle}: Select, sink the ship", f"cycle {cycle}, SELECT with the ship at home: coil 5 (raise sails) comes on together with the motor (21) and its relay (27), and coil 28 (lower sails latch) comes on while 5 is on and goes off after it", [], {5: [1, 0], 21: [1], 27: [1], 28: [1, 0]}, "service_select")
		expect(f"cycle {cycle}: public 62 (Ship Fully Sunk) set to 1", f"cycle {cycle}, public 62 set to 1: the motor (21) and the relay (27) go off", [62], {21: [0], 27: [0]})
		expect(f"cycle {cycle}: Select, raise the ship", f"cycle {cycle}, SELECT with the ship sunk: the motor (21) comes on alone, without the relay (27)", [], {21: [1]}, "service_select")
		expect(f"cycle {cycle}: public 63 set to 1", f"cycle {cycle}, public 63 set to 1: the motor (21) goes off and coil 5 (raise sails) pulses", [63], {5: [1, 0], 21: [0]})
		sink = coil_times(run, f"cycle {cycle}: Select, sink the ship")
		(raise_on, raise_for), (latch_on, latch_for), motor_on = sink[5][0], sink[28][0], sink[21][0][0]
		if abs(raise_on - motor_on) > 0.05 or not raise_on < latch_on < raise_on + raise_for < latch_on + latch_for:
			raise RuntimeError(f"cycle {cycle}: the sails' coils pulse in another order")
	return actions


# (step that writes the switch, the last step of the stimulus, coils that come on, what the host does).
GAMEPLAY: list[tuple[str, str | None, set[int], str]] = [
	*((f"coin {number}", None, {24}, f"coin {number} on public 65") for number in (1, 2, 3, 4)),
	("Start", None, {1}, "Start (public 16) with four balls in the trough"),
	("right orbit", None, set(), "right orbit gate (public 58)"),
	("left bumper", None, {9}, "left bumper switch (public 30)"), ("right bumper", None, {10}, "right bumper switch (public 31)"), ("bottom bumper", None, {11}, "bottom bumper switch (public 32)"),
	("left slingshot", None, {25}, "left slingshot switch (public 26)"), ("right slingshot", None, {26}, "right slingshot switch (public 27)"),
	("right flipper button pressed", "right flipper held", {16}, "right flipper button (public 82) held for 2 s"), ("left flipper button pressed", "left flipper held", {15}, "left flipper button (public 84) held for 2 s"),
	("ball in the bumper eject hole", "ball held in the eject hole", {18}, "public 56 held closed for 2.5 s"),
	("ball in the top center up-kicker", "ball held in the up-kicker", {3}, "public 9 held closed for 5 s"),
	("left ramp gate", None, {6}, "left ramp gate (public 10)"), ("ball enters the disc", None, {6, 23}, "disc entrance optos (public 11)"),
	*((f"chest hit {number}", None, set(), f"chest optos (public 3), hit {number}") for number in range(1, 6)),
	("ball rests at the chest lock", "ball held in the chest", {4}, "public 6 held closed for 5 s after the five hits"), ("ball leaves the chest", "after the chest", {19}, "public 6 opened"),
	("ship shot", "after the ship shot", {5, 21, 27, 29}, "ship lane optos (public 61); the host leaves public 63 closed, so only coil 29 counts here"),
]


def gameplay_actions(run: dict[str, Any]) -> list[dict[str, Any]]:
	steps = step_map(run)
	return [
		action(f"{what}: {timed(run, label, coils, until)}", "switch", [steps[label]["switch"]], sorted(coils), address=steps[label]["switch"], observed=True)
		for label, until, coils, what in GAMEPLAY
	]


NOTES = {
	"switch-test-sweep": "The scenario uses the named S.A.M. Back and Select keys only to reach the switch test; every held address is a direct public switch write. Public 81-88 are the flipper button and EOS pairs: pinned sam.c copies each button bit into its EOS bit as the CPU reads the dedicated word, so the test names the EOS of the pair whichever bit is held. Each held frame's text gives the title, the name, the LAST SW line and the wire colours.",
	"coil-sweep": "SELECT energizes the coil on display. The selector visits the 25 fitted circuits in order, then the auxiliary positions 33 to 35 of the ticket options, and wraps to 1 at position 29; it leaves out the circuits the manual prints NOT USED (7, 8, 12-14, 17) and the optional coil 24. SELECT at an auxiliary position changes no public solenoid.",
	"ship-test": "The host holds public 63 (Ship Home) at 1 from the power-up, enters the ROM's Ship Test with counted presses, and answers each move by writing 63 and 62 as the ship would leave one end and reach the other. In the frames the number of a closed switch is lit. The run shows the ROM's own coil sequence; how the ship moves meanwhile is the manual's account (PDF page 41).",
	"gameplay-probe": "The host moves one ball by direct switch writes; no key is used after the power-up. Times are on the host's clock, to a tenth of a second, and count from the switch write. The flash lamps (20, 22, 30, 31, 32), which run light shows during these steps, are left out. The host never answers the ship motor, so its moves after the ship shot are no evidence.",
	"lamp-sweep": "Positions 81 and 82 wrap to lamps 1 and 2. While a position is shown its lamp blinks.",
}
ACTIONS = {"switch-test-sweep": switch_actions, "coil-sweep": coil_actions, "lamp-sweep": lamp_actions, "ship-test": ship_actions, "gameplay-probe": gameplay_actions}


def summary(root: Path, name: str) -> dict[str, Any]:
	directory, run, digest = load_run(root, name)
	scenario, external, rom = SCENARIOS[name].relative_to(ROOT).as_posix(), f"external:pinmame-review-artifacts/{HARNESS_RELATIVE}/{name}", ROM_ARCHIVE
	raw = {
		"action_count": run["scenario"]["action_count"], "initial_switches": run["initial_switches"], "name": f"{name}-{DRIVER}",
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and the ROM reached attract mode without a factory-reset message to dismiss",
		"retained_from": f"{external}/run.json", "scenario_path": scenario, "scenario_sha256": run["scenario"]["sha256"], "self_test_pulses": 0,
		"sha256": sha256_file(directory / "run.json"), "snapshot_count": len(run["snapshots"]),
	}
	return {
		"driver_ids": [DRIVER], "extractor": {"id": "tools/run_pinmame_harness.py", "version": 1}, "format": "pinmame-machine-evidence", "machine_ids": [MACHINE_ID],
		"mechanisms": [], "outputs": [], "recreation_notes": [],
		"runtime": {
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game {DRIVER} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 --ready-timeout 90 --scenario {scenario} --dmd-dir <external-dmd-dir> --output <external-run.json>. {NOTES[name]}",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": run["library_sha256"]},
			"game": DRIVER, "observations": {"diagnostic_snapshots": snapshot_records(directory, run), "named_action_observations": ACTIONS[name](run)}, "raw_runs": [raw], "rom_archive_sha256": rom["sha256"],
		},
		"source": {
			"attribution": (
				"Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. Public switch writes are host stimuli, never ROM observations. The service menu is reached by counted key pulses; every retained DMD frame "
				f"cited here was read visually, and each diagnostic snapshot's interpreted_text is that reading of its pixel SHA-256. Exact external directory manifest {name}/manifest.json SHA-256 {digest} (built by tools/build_external_evidence_manifest.py); it lists the raw "
				f"trace, the copied scenario, the DMD frames and the isolated mutable state, with no ROM bytes. The raw trace records the ROM library directory it booted from, not an archive digest; rom_archive_sha256 is the digest of {rom['name']} in that read-only library "
				f"(member {rom['member']}, {rom['size']} bytes, CRC {rom['crc32']}, SHA-1 {rom['sha1']}, the image pinned sam.c lists), hashed on {rom['hashed_on']} after the run; the archive's file time is {rom['file_time']}."),
			"kind": "runtime_scenario", "license": "NOASSERTION", "path": external, "quality": "validated", "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": raw["sha256"],
		},
		"states": [], "switches": [], "version": 1,
	}


def output_name(name: str) -> str:
	return f"pirates-of-the-caribbean-{DRIVER}-{name if not name.endswith('-sweep') or name.startswith('switch') else name.replace('-sweep', '-test-sweep')}.json"


def build_all(root: Path) -> dict[str, dict[str, Any]]:
	"""Every committed summary, keyed by file name, derived from the retained runs under ``root``."""
	return {output_name(name): summary(root, name) for name in RUNS}


def verify_rom_library(roms: Path) -> None:
	"""Check a configured ROM library against the pinned archive."""
	path, pin = roms / ROM_ARCHIVE["name"], ROM_ARCHIVE
	if not path.is_file() or sha256_file(path) != pin["sha256"]:
		raise RuntimeError(f"{path} is missing or is not the archive the retained runs booted")
	with zipfile.ZipFile(path) as archive:
		data = archive.read(pin["member"])
	if len(data) != pin["size"] or hashlib.sha1(data).hexdigest() != pin["sha1"]:
		raise RuntimeError(f"{path} member {pin['member']} is not the pinned image")


def seal_new(root: Path) -> list[str]:
	"""Seal each retained run directory that has no manifest and no pin yet: copy its scenario beside it and write the manifest."""
	sealed = []
	for name in RUNS:
		directory = root / HARNESS_RELATIVE / name
		if (directory / "manifest.json").exists():
			continue
		if name in RUN_MANIFESTS:
			raise RuntimeError(f"{name} is pinned but has no manifest: restore it, or put changed evidence in a successor directory")
		shutil.copyfile(SCENARIOS[name], directory / "scenario.json")
		sealed.append(f"{name} {manifest.write_manifest(directory, DRIVER)}")
	return sealed


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	group = parser.add_mutually_exclusive_group(required=True)
	group.add_argument("--check", action="store_true", help="rebuild every summary from the sealed runs and refuse drift")
	group.add_argument("--write", action="store_true", help="rebuild every summary from the sealed runs and write them")
	group.add_argument("--seal-new", action="store_true", help="seal the retained run directories that have no manifest yet; never reseals one")
	args = parser.parse_args()
	root = artifacts_root()
	if roms := os.environ.get("PINMAME_ROM_LIBRARY_ROOT"):
		verify_rom_library(Path(roms))
		print("the ROM archive matches the pinned one")
	if args.seal_new:
		print("\n".join(seal_new(root)) or "nothing to seal")
		return
	for name, document in build_all(root).items():
		path = RUNTIME_ROOT / name
		if args.write:
			path.write_bytes(document_bytes(document))
		elif not path.is_file() or path.read_bytes() != document_bytes(document):
			raise SystemExit(f"drift in {name}")
	print("the Pirates of the Caribbean runtime summaries are " + ("written" if args.write else "current"))


if __name__ == "__main__":
	main()

"""Summarize the retained Surf 'n Safari harness runs into compact runtime evidence.

Reads the raw ``pinmame-harness-run`` records under the working root's
``review-artifacts/gottlieb.surf-n-safari.1991/runtime/`` (written by ``tools/run_pinmame_harness.py`` with the pinned
library: the ``nvram-init`` run from an empty state directory, every other run from a new state directory holding only that
run's initialized NVRAM), checks that every run succeeded on the pinned emulator binary with an unchanged committed
scenario, reads the two 20-character alphanumeric displays from each snapshot's recorded segments and writes
``evidence/runtime/gts3/surf-n-safari-surfnsaf-service-tests.json``: the Lamp Matrix, Relay & Solenoid and Switch Matrix
tests, each step paired with the public address it drove or the host held, the Front Door Test, one scripted game, two
lock-and-multiball sequences that differ only in where the second ball lands, and a tilt.

The display reading and the matrix, driver and switch pairings are those of ``class_of_1812_runtime_evidence.py``, the same
ROM font on the same board. The font draws 0 like O and 5 like S; ``GLYPH_NAMES`` spells out the few names of this ROM that
the shared folding leaves unread. Every rule the notes state is asserted here from the recorded steps, so a rerun that
behaves differently stops the build. ``--check`` re-derives everything and refuses any drift.

    python tools/surf_n_safari_runtime_evidence.py            # write
    python tools/surf_n_safari_runtime_evidence.py --check    # re-derive and compare, write nothing
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import class_of_1812_runtime_evidence as gts3
from pinmame_game_defs.jsonio import canonical_bytes

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.surf-n-safari.1991"
GAME = "surfnsaf"
ROM_ARCHIVE_SHA256 = "0f5ab42419756c07cae8b870f96527813ff0f4fca39af0ac0caee51fb0568ddd"
SCENARIO_DIRECTORY = "tools/harness-scenarios/gts3"
RUNS = (
	"nvram-init", "lamp-matrix", "solenoids", "switch-matrix-a", "switch-matrix-b", "switch-matrix-c", "front-door", "gameplay",
	"multiball-plunge-made", "multiball-plunge-missed", "tilt", "spare-switches",
)
RUNTIME_RELATIVE = Path("gottlieb.surf-n-safari.1991/runtime")
SOURCE_PATH = "external:pinmame-review-artifacts/gottlieb.surf-n-safari.1991/runtime"
EVIDENCE_PATH = ROOT / "evidence/runtime/gts3/surf-n-safari-surfnsaf-service-tests.json"
COMMAND_TEMPLATE = (
	"python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game surfnsaf --rom-path <vpinmame-roms> "
	"--work-dir <state-directory> --scenario tools/harness-scenarios/gts3/surf-n-safari-<name>.json "
	"--output <external-run.json>. The nvram-init run starts from an empty state directory (state-init-surfnsaf) and loads "
	"factory settings; every other run starts from a new state directory (states/surfnsaf-<name>) holding only that NVRAM. "
	"Every scenario sets switch_converter gts3, so the harness checks PINMAME_HARDWARE_GEN_GTS3 before touching a switch."
)
FLIPPERS = gts3.FLIPPER_SYNTHETIC
# Names whose 5 and 0 the ROM draws as S and O outside the patterns the shared folding covers.
GLYPH_NAMES = {
	"CENTER DT SOOK": "CENTER DT 500K", "SPINNER 67 2SOK": "SPINNER 67 250K", "SWITCH SO": "SWITCH 50", "SWITCH SS": "SWITCH 55",
	**{f"{column} S": f"{column} 5" for column in ("PIPELINE", "RAPIDS", "BOOMERANG", "SPLASH", "WHIRLPOOL")},
}
# The switches the Switch Matrix Test names only by number.
SPARES = {*range(40, 48), *range(53, 58), *range(60, 68), *range(70, 78)}
# The switch the player's ball closes, and the coil the ROM fires for it while a ball is in play.
COIL_RESPONSES = {10: 1, 11: 2, 12: 3, 13: 4, 14: 5, 15: 6}


def number_text(line: str) -> str:
	return line.replace("O", "0").replace("S", "5")


class Run(gts3.Run):
	"""One retained run, checked against this game's driver and committed scenario."""

	def __init__(self, runtime: Path, name: str) -> None:
		self.name = name
		self.path = runtime / "runs" / f"{GAME}-{name}.json"
		self.data = json.loads(self.path.read_text(encoding="utf-8"))
		self.scenario_path = f"{SCENARIO_DIRECTORY}/surf-n-safari-{name}.json"
		scenario = hashlib.sha256((ROOT / self.scenario_path).read_bytes()).hexdigest()
		for wrong, what in (
			(self.data.get("failure"), "the run failed"),
			(self.data.get("library_sha256") != gts3.LIBRARY_SHA256, "not recorded on the pinned library"),
			(self.data.get("game") != GAME, "recorded for another game"),
			(self.data["scenario"]["sha256"] != scenario, "the committed scenario changed since the run"),
			(self.data.get("switch_converter") != "gts3", "not run with the gts3 switch converter"),
		):
			if wrong:
				raise RuntimeError(f"{self.path.name}: {what}")
		snapshots = self.data["snapshots"]
		texts = []
		for index, snapshot in enumerate(snapshots):
			alpha = [display for display in snapshot.get("displays") or [] if "segments" in display]
			if [display["index"] for display in alpha] != [0, 1]:
				raise RuntimeError(f"{self.path.name}: snapshot {index} does not carry the two alphanumeric displays")
			texts.append([gts3.display_line(display) for display in alpha])
		self.boot_text = texts[0]
		self.step_text: dict[int, list[str]] = {}
		self.step_held_text: dict[int, list[str]] = {}
		cursor = 1
		for step in self.data["steps"]:
			if cursor < len(snapshots) and snapshots[cursor]["label"] == f"{step['label']} (held)":
				self.step_held_text[step["step"]] = texts[cursor]
				cursor += 1
			if cursor >= len(snapshots) or snapshots[cursor]["label"] != step["label"]:
				raise RuntimeError(f"{self.path.name}: no settle snapshot for step {step['step']} ({step['label']})")
			self.step_text[step["step"]] = texts[cursor]
			cursor += 1
		if cursor != len(snapshots):
			raise RuntimeError(f"{self.path.name}: {len(snapshots) - cursor} snapshots left unpaired")

	def step(self, label: str) -> dict[str, Any]:
		found = [step for step in self.data["steps"] if step["label"] == label]
		if len(found) != 1:
			raise RuntimeError(f"{self.path.name}: {len(found)} steps are labelled {label!r}")
		return found[0]

	def rising(self, label: str) -> set[int]:
		return set(gts3.solenoids_on(self.step(label)))

	def text(self, label: str) -> list[str]:
		return self.step_text[self.step(label)["step"]]


# The order of the ball switches (+ closes, - opens) and the coils that move a ball (c<n> rises) in each scripted game.
BALL_ORDER = {
	"gameplay": "+25 c28 -25 +30 -30 +21 c10 -21 +35 c7 -35 +5 c29 -5 +25 c28 -25 +5 c29 -5 +25 c28",
	"tilt": "+25 c28 -25 +30 -30 +5 c29 -5 +25 c28",
	"multiball-plunge-made": "+25 c28 -25 +30 -30 +35 c28 +30 -30 +21 c28 +30 -30 c10 c7 -35 c10 -21 +5 c29 -5 +5 c29 -5 +5 c29 -5 +25 c28",
	"multiball-plunge-missed": "+25 c28 -25 +30 -30 +35 c28 +30 -30 c7 c7 -35 +5 c29 -5 +5 c29 -5 +25 c28",
}
# The steps in which those coils rise, by step number.
BALL_STEPS = {
	"gameplay": {6: [28], 14: [10], 33: [7], 52: [29], 56: [28], 62: [29], 64: [28]},
	"tilt": {6: [28], 19: [29], 23: [28]},
	"multiball-plunge-made": {6: [28], 24: [28], 30: [28], 34: [7, 10], 35: [10], 39: [29], 43: [29], 47: [29], 50: [28]},
	"multiball-plunge-missed": {6: [28], 24: [28], 29: [7], 30: [7], 34: [29], 38: [29], 41: [28]},
}
BALL_SWITCHES = frozenset({5, 21, 25, 30, 35})
BALL_COILS = frozenset({7, 10, 28, 29})


def require(condition: bool, message: str) -> None:
	if not condition:
		raise RuntimeError(message)


def check_ball_order(run: Run, name: str) -> None:
	"""Every ball the ROM serves, releases or kicks comes where the note says, in the raw events and in the steps alike."""
	order: list[str] = []
	for event in run.data["events"]:
		if event["event"] == "switch" and event["number"] in BALL_SWITCHES:
			order.append(f"{'+' if event['state'] else '-'}{event['number']}")
		elif event["event"] == "solenoid" and event["number"] in BALL_COILS and event["state"]:
			order.append(f"c{event['number']}")
	require(" ".join(order) == BALL_ORDER[name], f"{run.path.name}: the balls moved in the order {' '.join(order)}")
	steps = {
		step["step"]: sorted(item["number"] for item in step["transitions"]["solenoids"] if item["number"] in BALL_COILS for state in item["states"] if state)
		for step in run.data["steps"]
	}
	require({step: coils for step, coils in steps.items() if coils} == BALL_STEPS[name], f"{run.path.name}: the steps and the note disagree on the ball coils")


def q_relay_in_the_coil_test(run: Run) -> str:
	"""The Q relay is on throughout the self-tests; firing its own driver drops it and raises it again."""
	steps = [(step["label"], item["states"]) for step in run.data["steps"] for item in step["transitions"]["solenoids"] if item["number"] == 32]
	require(steps == [("test button until GAME PROM CHECK-SUM", [1]), ("credit button: fire solenoid step 31", [0, 1])], f"{run.path.name}: the Q relay went {steps}")
	require([event[1] for event in run.solenoid_events({32})] == [1, 0, 1], f"{run.path.name}: the Q relay's events disagree with its steps")
	return " Public 32 is the exception: it rose on entry to the self-tests and stayed on, and firing its driver 31 dropped it and raised it again."


def reworded(note: str, shared: str, own: str) -> str:
	"""``note`` with the shared builder's Class of 1812 button wording replaced: this cabinet has no advance buttons."""
	require(note.count(shared) == 1, f"the shared note no longer says {shared!r}")
	return note.replace(shared, own)


def read_names(names: dict[int, str], note: str) -> tuple[dict[int, str], str]:
	"""``names`` and the note that lists them, with this ROM's drawn S and O read as digits."""
	for number, name in names.items():
		if name in GLYPH_NAMES:
			note = re.sub(rf"(?<!\S)({number}(?: = \d+:| =)) {re.escape(name)}(?=[;.])", rf"\1 {GLYPH_NAMES[name]}", note)
	return {number: GLYPH_NAMES.get(name, name) for number, name in names.items()}, note


def switch_names(run: Run) -> tuple[dict[int, str], dict[str, Any]]:
	names, observation = gts3.switch_matrix(run)
	names, note = read_names(names, observation["note"].replace("400 ms", "650 ms"))
	return names, {**observation, "note": note}


def front_door(run: Run) -> dict[str, Any]:
	"""Self-test 9: each coin switch advances its own counter, 0 to 3 the counters 1) to 4)."""
	counters = [0, 0, 0, 0]
	readings = []
	for step in run.data["steps"]:
		match = re.fullmatch(r"close coin switch (\d)", step["label"])
		if match:
			counters[int(match.group(1))] += 1
			expected = " ".join(f"{index}) {count or ' '}" for index, count in enumerate(counters, 1)).strip()
			for lines in (run.step_held_text[step["step"]], run.step_text[step["step"]]):
				require(lines[0] == "FRONT DOOR TEST" and lines[1].strip() == expected, f"{run.path.name}: {step['label']} shows {lines}, not {expected!r}")
			readings.append(f"{step['label']}: \"{expected}\"")
	require(counters == [2, 1, 1, 1], f"{run.path.name}: the coin switches were pressed {counters} times")
	require(run.text("credit button: reset the counters")[1] == "1)   2)   3)   4)", f"{run.path.name}: the credit button did not clear the counters")
	return {
		"limitation": gts3.STATIC_LIMITATION,
		"note": "Self-test 9 shows four counters; each coin switch advanced only its own. " + "; ".join(readings) + "; credit button: the counters clear.",
	}


def gameplay(run: Run) -> dict[str, Any]:
	check_ball_order(run, "gameplay")
	labels = [step["label"] for step in run.data["steps"]]
	rollover = labels.index("top right rollover 31")
	require(labels[rollover - 1] == "spinner 20", f"{run.path.name}: the first rollover 31 does not follow the spinner")
	before, after = (run.step_text[run.data["steps"][index]["step"]][0] for index in (rollover - 1, rollover))
	require(before == after, f"{run.path.name}: the rollover 31 took the score from {before} to {after}")
	for switch, coil in COIL_RESPONSES.items():
		label = next(label for label in labels if label.endswith(f" {switch}: 40 ms pulses until solenoid {coil}"))
		fired = run.rising(label) & set(range(1, 11))
		require(fired == {coil}, f"{run.path.name}: switch {switch} fired {fired}, not {coil}")
	for label, coil in (
		("wait for the top hole coil 10", 10), ("wait for the left hole coil 7", 7), ("wait for the center bank reset 8", 8),
		("wait for the right bank reset 9", 9),
	):
		require(run.rising(label) & set(range(1, 11)) == {coil}, f"{run.path.name}: {label}: {sorted(run.rising(label))}")
	require(run.rising("left flipper button") == {47, 48} and run.rising("right flipper button") == {45, 46}, f"{run.path.name}: flipper buttons")
	require({28, 32} <= run.rising("wait for ball release"), f"{run.path.name}: ball release and flipper relay")
	require({16, 21, 22} <= run.rising("left rapids opto 50"), f"{run.path.name}: left rapids flashers")
	require({16, 24, 25} <= run.rising("right rapids opto 51"), f"{run.path.name}: right rapids flashers")
	require({17, 18, 19, 20} <= run.rising("whirl loop opto 52") and run.text("whirl loop opto 52")[1].startswith("WHIRLPOOL -"), f"{run.path.name}: whirlpool flashers")
	require(run.text("wait for the top hole coil 10")[0] == "PLUNGE AWARD", f"{run.path.name}: no plunge award")
	require({26, 31} <= run.rising("right outlane 24") and run.text("right outlane 24")[0] == "EXIT AWARD", f"{run.path.name}: no exit award")
	return gts3.scripted(run, (
		"One game started with two coins on public 0 and the trough switch 25 closed. The ROM served ball 2 only after the host closed "
		"25 again, so 25 closed reads as all three balls home."
	))


def multiball(run: Run, made: bool) -> dict[str, Any]:
	check_ball_order(run, "multiball-plunge-made" if made else "multiball-plunge-missed")
	require(run.text("right rapids opto 51, pass 4")[1].startswith("LOCK BONUS"), f"{run.path.name}: the lock was not lit after four passes")
	second = run.rising("wait for the second ball")
	require(28 in second and 7 not in second, f"{run.path.name}: the locked ball did not draw a second ball")
	require(run.text("second ball in the shooter lane")[1] == "SHOOT THE BALL" and run.text("second ball launched")[1] == "FOR MULTIBALL PLAY", f"{run.path.name}: no plunge prompt")
	if made:
		require(run.rising("wait for the third ball") & {7, 10, 28} == {28}, f"{run.path.name}: the made plunge did not draw a third ball")
		require({7, 10} <= run.rising("wait for the hole coils") | run.rising("left hole empty"), f"{run.path.name}: the holes were not both kicked out")
		summary = (
			"The second ball lands in the top hole 21: the ROM serves a third ball (28) and, once it is launched, kicks the locked ball "
			"(7) and the top hole (10) out, so three balls are in play."
		)
	else:
		window = range(run.step("second ball launched")["step"], run.step("three balls home: 25 closed")["step"])
		served = [step["label"] for step in run.data["steps"] if step["step"] in window and 28 in gts3.solenoids_on(step)]
		require(not served, f"{run.path.name}: a third ball was served on {served}")
		require(7 in run.rising("wait for the left hole coil 7"), f"{run.path.name}: the locked ball was not released")
		summary = (
			"The second ball rolls over 31 and hits a pop bumper instead: the ROM kicks the locked ball out (7) without serving a third, "
			"so two balls are in play."
		)
	drains = [step for step in run.data["steps"] if step["label"] == "wait for the outhole coil 29"]
	require(len(drains) == (3 if made else 2) and all(29 in gts3.solenoids_on(step) for step in drains), f"{run.path.name}: a drained ball was not kicked")
	final = [step["label"] for step in run.data["steps"] if run.step_text[step["step"]][1] == "BALL - 2"]
	require(final[0] == "three balls home: 25 closed", f"{run.path.name}: ball 2 began at {final[0]!r}")
	return gts3.scripted(run, (
		"Passes over the left and right rapids optos 50 and 51 light the lock (LOCK BONUS counts down from the fourth), a ball held "
		"in the left hole 35 stays there and the ROM serves the second ball (28). " + summary
		+ " The outhole coil 29 fires for every drain, and ball 2 begins only after the last one with 25 closed."
	))


def tilt(run: Run) -> dict[str, Any]:
	check_ball_order(run, "tilt")
	pulses = [step["label"] for step in run.data["steps"] if step["label"].startswith("tilt switch -7") and run.step_text[step["step"]][0] == "TILT"]
	require(pulses[0] == "tilt switch -7 pulse 3" and 31 in run.rising(pulses[0]), f"{run.path.name}: the game tilted on {pulses[:1]}")
	for label in ("left pop bumper 10 after the tilt", "left kick rubber 13 after the tilt"):
		require(not run.rising(label), f"{run.path.name}: {label} fired {run.rising(label)}")
	relays = [event[:2] for event in run.solenoid_events({31, 32}) if event[0] in (31, 32)]
	require(relays == [(32, 1), (31, 1), (32, 0), (31, 0), (32, 1)], f"{run.path.name}: the relays went {relays}")
	require(29 in run.rising("wait for the outhole coil 29"), f"{run.path.name}: the outhole did not kick after the tilt")
	require(28 not in run.rising("one ball still missing from the trough") and {28, 32} <= run.rising("wait for ball 2"), f"{run.path.name}: ball 2 did not wait for 25")
	return gts3.scripted(run, (
		"The third pulse of the tilt switch -7 tilts the game: TILT shows, the T relay 31 rises, the Q relay 32 falls, and the pop bumper "
		"and kick rubber switches then fire nothing. 31 falls and 32 rises again as ball 2 is served. The outhole coil still kicks, and ball 2 waits for 25 to close."
	))


def spare_switches(run: Run) -> dict[str, Any]:
	"""Neither a coil nor a point answers a switch the Switch Matrix Test names only by number."""
	labels = [step["label"] for step in run.data["steps"] if step["label"].startswith("spare switch ")]
	pulsed = {int(label.rsplit(" ", 1)[1]) for label in labels}
	require(pulsed == SPARES and all(run.step(label)["observed_while_held"] == 1 for label in labels), f"{run.path.name}: the run pulsed {sorted(pulsed)}")
	partial = []
	for label in labels:
		address = int(label.rsplit(" ", 1)[1])
		require(run.step(label)["switch"] == address, f"{run.path.name}: {label} pulsed {run.step(label)['switch']}")
		require(not run.rising(label), f"{run.path.name}: {label} fired {run.rising(label)}")
		score = number_text(run.text(label)[0])
		require(score in ("20,000", "000"), f"{run.path.name}: the score reads {score!r} after {label}")
		if score != "20,000":
			partial.append(address)
	# One frame catches the display blinking and shows only the last three digits.
	require(partial == [45], f"{run.path.name}: the score is incomplete after {partial}")
	# The display redraws the score from the right, so every raw frame among the spares is an ending of the one score.
	events = run.data["events"]
	first = next(index for index, event in enumerate(events) if event["event"] == "switch" and event["number"] == 40)
	last = next(index for index, event in enumerate(events) if index > first and event["event"] == "switch" and event["number"] == 32)
	frames = {
		number_text(gts3.display_line(event)) for event in events[first:last] if event["event"] == "display" and event["index"] == 0 and "segments" in event
	}
	require("20,000" in frames and all("20,000".endswith(frame) for frame in frames), f"{run.path.name}: the display showed {sorted(frames)} among the spares")
	scores = [number_text(run.text(f"million target 32 {when} the spares")[0]) for when in ("before", "after")]
	require(scores == ["20,000", "40,000"], f"{run.path.name}: the target scored {scores}")
	return gts3.scripted(run, (
		"With a ball in play, a pulse of each switch the Switch Matrix Test names only SWITCH <n> fired no solenoid. The million target 32 "
		"scored 20,000 before them and brought the score to 40,000 after them, so none of them scored."
	))


def build(root: Path) -> dict[str, Any]:
	runtime = root / RUNTIME_RELATIVE
	manifest_sha = gts3.manifests.check_manifest(runtime, GAME)
	require(manifest_sha == gts3.sha256(runtime / "manifest.json"), "the retained manifest digest does not match manifest.json")
	runs = {name: Run(runtime, name) for name in RUNS}
	init_nv = runtime / f"state-init-{GAME}" / "nvram" / f"{GAME}.nv"
	init_note = f"Fresh state directory holding only nvram/{GAME}.nv (SHA-256 {gts3.sha256(init_nv)}) from the nvram-init run."
	raw = [runs["nvram-init"].raw_record(f"Empty state directory state-init-{GAME}; this run loads factory settings and its NVRAM is the only state any later run inherits.")]
	raw += [runs[name].raw_record(init_note) for name in RUNS[1:]]
	boot = " / ".join(runs["nvram-init"].boot_text)
	require(re.sub(r"\s+", " ", boot) == "SURF 'N SAFARI / 731 (3 BALLS) 69AC", f"unexpected power-up screen: {boot!r}")
	observations: dict[str, Any] = {
		"nvram-init": {
			"limitation": gts3.STATIC_LIMITATION,
			"note": (
				f"The power-up screen reads \"{re.sub(r' +', ' ', boot)}\": the game number 731, the three balls the game holds and the ROM "
				"checksum 69AC. Displays after each step: "
				+ "; ".join(f"\"{' / '.join(line for line in text if line)}\"" for text in runs["nvram-init"].step_text.values()) + "."
			),
		},
	}
	lamp_names, observations["lamp-matrix"] = gts3.lamp_matrix(runs["lamp-matrix"])
	lamp_names, note = read_names(lamp_names, observations["lamp-matrix"]["note"])
	observations["lamp-matrix"]["note"] = reworded(note, "stepped forward with public 5;", "stepped forward with the right flipper button, public 141;")
	coil_names, observations["solenoids"] = gts3.solenoid_test(runs["solenoids"])
	coil_names, note = read_names(coil_names, observations["solenoids"]["note"])
	observations["solenoids"]["note"] = reworded(
		note, "public 5 steps the displayed driver number and public 3 (the credit button) fires it;",
		"the right flipper button, public 141, steps the displayed driver number and public 4 (the credit button) fires it;",
	) + q_relay_in_the_coil_test(runs["solenoids"])
	switches: dict[int, str] = {}
	for part in "abc":
		names, observations[f"switch-matrix-{part}"] = switch_names(runs[f"switch-matrix-{part}"])
		switches.update(names)
	require(set(gts3.MATRIX) - set(switches) == {4}, f"the switch walk left {sorted(set(gts3.MATRIX) - set(switches))} unnamed")
	observations["front-door"] = front_door(runs["front-door"])
	observations["gameplay"] = gameplay(runs["gameplay"])
	observations["multiball-plunge-made"] = multiball(runs["multiball-plunge-made"], True)
	observations["multiball-plunge-missed"] = multiball(runs["multiball-plunge-missed"], False)
	observations["tilt"] = tilt(runs["tilt"])
	observations["spare-switches"] = spare_switches(runs["spare-switches"])
	require({number for number, name in switches.items() if name.startswith("SWITCH ")} == SPARES, "the switch walk names other spares")
	named = {f"lamp-{number:03d}-{gts3.slug(name)}": number for number, name in sorted(lamp_names.items())}
	named.update({f"solenoid-{number:02d}-{gts3.slug(name)}": number + 1 for number, name in sorted(coil_names.items())})
	return {
		"format": "pinmame-machine-evidence",
		"version": 1,
		"extractor": {"id": "surf-n-safari-harness-runs", "version": 1},
		"source": {
			"kind": "runtime_scenario",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": gts3.REVISION,
			"path": SOURCE_PATH,
			"sha256": manifest_sha,
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes, NVRAM and raw runs remain external.",
			"quality": "observed",
			"manifest_algorithm": gts3.MANIFEST_ALGORITHM,
		},
		"driver_ids": [GAME],
		"machine_ids": [MACHINE_ID],
		"switches": [],
		"outputs": [],
		"states": [],
		"mechanisms": [],
		"recreation_notes": [],
		"runtime": {
			"game": GAME,
			"rom_archive_sha256": ROM_ARCHIVE_SHA256,
			"emulator": {"binary": "pinmame64.dll", "sha256": gts3.LIBRARY_SHA256, "built_from_revision": gts3.REVISION},
			"raw_runs": raw,
			"command_template": COMMAND_TEMPLATE,
			"observations": {
				"service_language": "English",
				"named_output_addresses": named,
				"solenoid_addresses_seen": sorted({address for step in runs["solenoids"].data["steps"] for address in gts3.solenoids_on(step)}),
				"runs": observations,
			},
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="re-derive the bundle and refuse drift, writing nothing")
	args = parser.parse_args()
	expected = canonical_bytes(build(gts3.working_root()))
	if args.check:
		if not EVIDENCE_PATH.is_file() or EVIDENCE_PATH.read_bytes() != expected:
			print("drift: " + EVIDENCE_PATH.relative_to(ROOT).as_posix())
			return 1
		print("Surf 'n Safari runtime evidence matches the retained runs.")
		return 0
	EVIDENCE_PATH.write_bytes(expected)
	print(f"wrote {EVIDENCE_PATH.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

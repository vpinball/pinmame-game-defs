#!/usr/bin/env python3
"""Recompute compact Comet evidence from the retained fresh-state harness runs.

ROM bytes, NVRAM and raw traces stay outside Git. A diagnostic number is read
from the ROM's own seven-segment response, never from host switch readback.
Every claim the definition makes from these runs is checked here and the
summary refuses to build when a run does not support it.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json
from build_external_evidence_manifest import check_manifest
import comet_data as data

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = {
	"comet_l5": Path("evidence/runtime/williams/comet-l5-diagnostics-and-gameplay.json"),
	"comet_l4": Path("evidence/runtime/williams/comet-l4-solenoid-test.json"),
}
SCENARIOS = Path("tools/harness-scenarios/system-11")
# run folder: (game, scenario file)
RUNS = {
	"solenoid-test-l5": ("comet_l5", "comet-l5-solenoid-test.json"),
	"switch-test-l5": ("comet_l5", "comet-l5-switch-test.json"),
	"gameplay-l5": ("comet_l5", "comet-l5-gameplay.json"),
	"special-award-l5": ("comet_l5", "comet-l5-special-award.json"),
	"million-l5": ("comet_l5", "comet-l5-million.json"),
	"ramp-order-l5": ("comet_l5", "comet-l5-ramp-order.json"),
	"corkscrew-order-l5": ("comet_l5", "comet-l5-corkscrew-order.json"),
	"solenoid-test-l4": ("comet_l4", "comet-l4-solenoid-test.json"),
}
INIT_SCENARIO = {"comet_l5": "comet-l5-nvram-init-boot.json", "comet_l4": "comet-l4-nvram-init-boot.json"}
DIGITS = {0: " ", 0x3F: "0", 6: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 7: "7", 0x7F: "8", 0x6F: "9"}
# LibPinMAME display indices for s11_dispS9: 2 and 3 are players 1 and 2, 0 and 1 players 3 and 4,
# 4 and 5 the credit digits, 6 and 7 the ball-in-play / match digits.
PLAYER_1, CREDIT, MATCH = (2,), (4, 5), (6, 7)


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def digits(segments: list[int]) -> str:
	return "".join(DIGITS.get(value & 0x7F, "?") for value in segments)


def display_text(snapshot: dict, indices: tuple[int, ...]) -> str:
	by_index = {d["index"]: d for d in snapshot["displays"] if "segments" in d}
	return "".join(digits(by_index[i]["segments"]) for i in indices)


def responses(snapshot: dict, indices: tuple[int, ...], diagnostic_address: int | None = None) -> list[dict]:
	by_index = {d["index"]: d for d in snapshot["displays"] if "segments" in d}
	rows = []
	for index in indices:
		row = {"snapshot_label": snapshot["label"], "display_index": index, "segments": by_index[index]["segments"],
		       "decoded_segment_positions": list(range(len(by_index[index]["segments"]))),
		       "interpreted_text": digits(by_index[index]["segments"])}
		if diagnostic_address is not None:
			row["diagnostic_address"] = diagnostic_address
		rows.append(row)
	return rows


def step_snapshots(run: dict) -> list[dict]:
	"""One snapshot after boot, then one per step in order; step labels may repeat."""
	snapshots = [s for s in run["snapshots"] if not s["label"].endswith(" (held)")][1:]
	if len(snapshots) != len(run["steps"]) or any(s["label"] != st["label"] for s, st in zip(snapshots, run["steps"])):
		raise RuntimeError("Snapshots do not pair one-to-one with steps")
	return snapshots


def turned_on(step: dict) -> list[int]:
	return sorted({t["number"] for t in step["transitions"]["solenoids"] if 1 in t["states"]})


def transitioned(step: dict) -> list[int]:
	return sorted({t["number"] for t in step["transitions"]["solenoids"]})


def seen(run: dict) -> list[int]:
	return sorted({e["number"] for e in run["events"] if e["event"] == "solenoid"})


def action(step: dict, snapshot: dict, display: list[dict] | None = None, held: dict | None = None) -> dict:
	row = {"label": step["label"], "input_kind": "switch", "input_address": step["switch"],
	       "observed_switch_addresses": [], "host_stimulus_switch_addresses": [step["switch"]],
	       "active_solenoid_addresses": sorted((held or snapshot)["active_solenoids"]),
	       "transitioned_solenoid_addresses": transitioned(step),
	       "result": "observed" if transitioned(step) or display else "no_matching_transition"}
	if display:
		row["display_responses"] = display
	return row


def solenoid_test(run: dict, name: str) -> tuple[list[dict], dict[str, int]]:
	actions, mapping, shown_steps = [], {}, []
	held = False
	for step, snapshot in zip(run["steps"], step_snapshots(run)):
		if step["label"].startswith("Manual-Down: hold"):
			held = True
		if not held:
			continue
		if display_text(snapshot, CREDIT) != "02":
			raise RuntimeError(f"{name}: left Test 02 at step {step['step']}")
		shown = display_text(snapshot, MATCH)
		if not shown.isdigit():
			raise RuntimeError(f"{name}: unreadable step number {shown!r}")
		number = int(shown)
		pulsed = turned_on(step)
		if number not in pulsed or any(s not in (number - 1, number + 1) for s in pulsed if s != number):
			raise RuntimeError(f"{name}: step {shown} pulsed {pulsed}")
		mapping[str(number)] = number
		shown_steps.append(number)
		actions.append(action(step, snapshot, responses(snapshot, MATCH)))
	if shown_steps != [*range(1, 17), 1, 2, 3]:
		raise RuntimeError(f"{name}: solenoid test did not step 01-16 and wrap to 01: {shown_steps}")
	return actions, mapping


def switch_test(run: dict) -> list[dict]:
	snapshots = {s["label"]: s for s in run["snapshots"] if s["label"].endswith(" (held)")}
	actions = []
	for step in run["steps"]:
		if step.get("type") != "pulse" or step.get("switch", 0) < 1:
			continue
		held = snapshots[step["label"] + " (held)"]
		if display_text(held, CREDIT) != "03":
			raise RuntimeError(f"Switch test left Test 03 at {step['label']!r}")
		address = step["switch"]
		shown = display_text(held, MATCH).strip()
		if address <= 50 and shown != f"{address:02d}":
			raise RuntimeError(f"Switch test did not name {address}: {shown!r}")
		if address > 50 and shown:
			raise RuntimeError(f"Switch test named unscanned {address}: {shown!r}")
		specials = sorted(set(held["active_solenoids"]) & set(range(17, 23)))
		expected = [data.SPECIAL_SWITCH_SOLENOIDS[address]] if address in data.SPECIAL_SWITCH_SOLENOIDS else []
		if specials != expected:
			raise RuntimeError(f"Switch {address} drove specials {specials}")
		actions.append(action(step, held, responses(held, MATCH, address), held))
	if [r["input_address"] for r in actions] != list(range(1, 65)):
		raise RuntimeError("Switch test sweep is incomplete")
	return actions


def require(condition: bool, message: str) -> None:
	if not condition:
		raise RuntimeError("Comet gameplay claim not supported by the run: " + message)


def score(snapshot: dict) -> int:
	text = display_text(snapshot, PLAYER_1).strip()
	require(text.isdigit(), f"player 1 shows a steady score, not {text!r}")
	return int(text)


def by_label(run: dict) -> dict[str, tuple[dict, dict]]:
	pairs = list(zip(run["steps"], step_snapshots(run)))
	require(len({st["label"] for st, _snap in pairs}) == len(pairs), "every step has its own label")
	return {st["label"]: (st, snap) for st, snap in pairs}


def lit(snapshot: dict, *lamps: int) -> set[int]:
	return set(snapshot["active_lamps"]) & set(lamps)


def showing(step: dict, snapshot: dict, *lamps: int) -> set[int]:
	"""Lamps that are lit or blinking during a step; one snapshot alone can catch a blinking lamp dark."""
	return lit(snapshot, *lamps) | ({t["number"] for t in step["transitions"]["lamps"]} & set(lamps))


def switch_actions(run: dict) -> list[dict]:
	held = {s["label"]: s for s in run["snapshots"] if s["label"].endswith(" (held)")}
	actions = []
	for step, snapshot in zip(run["steps"], step_snapshots(run)):
		if "switch" not in step:
			continue
		snap = held.get(step["label"] + " (held)")
		row = action(step, snapshot, held=snap)
		if snap is not None:
			row["held_synthetic_solenoid_addresses"] = sorted(set(snap["active_solenoids"]) & {45, 46, 47, 48})
		actions.append(row)
	return actions


def gameplay(run: dict) -> list[dict]:
	held = {s["label"]: s for s in run["snapshots"] if s["label"].endswith(" (held)")}
	steps = by_label(run)
	on = lambda label: set(turned_on(steps[label][0]))
	lamps = lambda label, *numbers: lit(steps[label][1], *numbers)
	require(transitioned(steps["observe attract mode with the ball home"][0]) == [], "attract mode moves no solenoid")
	require({1, 2, 13, 23} <= on("credit button: start a one-player game"), "game start kicks the outhole (1), resets the drop target (2), turns 13 on and enables 23")
	for switch, coil in data.SPECIAL_SWITCH_SOLENOIDS.items():
		require(any(st.get("switch") == switch and coil in turned_on(st) for st in run["steps"]), f"switch {switch} fires special {coil}")
	right = held["right flipper button (flipper column 82) (held)"]
	left = held["left flipper button (flipper column 84) (held)"]
	watched = lambda snap: {w["number"]: w["state"] for w in snap["watched_switches"] if w["number"] in (30, 82, 84)}
	require(watched(right) == {30: 1, 82: 1, 84: 0} and {45, 46} <= set(right["active_solenoids"]), "82 copies into 30 and fabricates 45/46")
	require(watched(left) == {30: 0, 82: 0, 84: 1} and {47, 48} <= set(left["active_solenoids"]), "84 fabricates 47/48 and leaves 30")
	lanes = [lamps(label, 20, 21, 22, 23) for label in ("top lane \"1\" (20)", "right flipper button (flipper column 82)", "left flipper button (flipper column 84)",
	                                                    "right flipper button back", "right flipper button again", "right flipper button fourth press")]
	require(lanes == [{20}, {21}, {21}, {22}, {23}, {20}], "each right-button press moves the lit top lane one to the right and the left button does not")
	require(lamps("after the top lanes", 53, 54, 55) == {53}, "completing 1-9-8-6 on ball 1 lights the 2X scoring lamp 53")
	bullseye = "bull's-eye behind the dropped dummy target (18)"
	require(2 in on(bullseye) and lamps(bullseye, 61) == {61} and not lamps("dummy drop target down (29)", 61), "the bull's-eye behind the dropped target lights 2X (61) and fires the reset (2)")
	require(lamps("duck target #4 (13)", 19, 48) == {19, 48}, "the duck bank lights 48 and the corkscrew collect lamp 19")
	require(4 in on("corkscrew lower gate (19)") and 4 in on("corkscrew upper rollover (9)"), "the corkscrew flashers (4) fire on both corkscrew switches")
	require(showing(*steps["corkscrew lower gate (19)"], 19) == {19} and showing(*steps["rabbit target #2 (15)"], 19) == set(), "riding the corkscrew up (19, then 9) collects the duck bonus and clears lamp 19")
	require(showing(*steps["rabbit bank complete"], 24, 40, 49) == {24, 40, 49} and showing(*steps["duck bank complete"], 24, 49) == set(), "the rabbit bank lights 40, the funhouse collect lamp 24 and the ramp 30K lamp 49")
	served = [st for st in run["steps"] if re.fullmatch(r"ball \d on the plunger switch", st["label"])]
	require(len(served) == 3 and all({t["number"]: t["states"] for t in st["transitions"]["solenoids"]}.get(13, [0])[-1] == 0 for st in served) and
	        {t["number"]: t["states"] for t in served[0]["transitions"]["solenoids"]}.get(13) == [0], "13 drops when the served ball closes the plunger switch 46")
	for number, step in enumerate(served, 1):
		# the closure, the falling edge and the opening in the order the run logged them
		edges = [e for e in run["events"] if (e["event"], e.get("number")) in (("switch", 46), ("solenoid", 13))]
		closures, openings = ([k for k, e in enumerate(edges) if (e["event"], e["state"]) == ("switch", state)] for state in (1, 0))
		require((step["switch"], step["state"]) == (46, 1) and len(closures) == len(openings) == 3 and all(c < o for c, o in zip(closures, openings)), f"ball {number} closes the plunger switch 46")
		closed, opened = edges[closures[number - 1]], edges[openings[number - 1]]
		require((closed["step"], opened["step"]) == (step["step"], steps[f"ball {number} plunged"][0]["step"]), f"the edges of 46 belong to the steps that serve and plunge ball {number}")
		between = edges[closures[number - 1] + 1:openings[number - 1]]
		require([e["state"] for e in between] == [0] if number == 1 else 1 not in [e["state"] for e in between], "13 drops while 46 is closed, before the plunge")
		require(all(closed["time_s"] <= e["time_s"] <= opened["time_s"] for e in between), "13 drops while 46 is closed, before the plunge")
	require(all(13 not in transitioned(steps[f"ball {n} plunged"][0]) for n in (1, 2, 3)), "13 does not move when the ball leaves the plunger switch")
	require(on("COMET ramp entrance gate (50)") == {13}, "the ramp entrance starts solenoid 13")
	require(3 in on("ROM ejects the funhouse eject hole with solenoid 3"), "a ball resting on 24 is ejected by 3")
	require({5, 6} <= on("ROM ejects the Cycle Jump lower ring with solenoid 6") and {5, 6} <= on("ROM ejects the ball after the center ring"), "a ball resting on 25 is ejected by 6 with the flashers 5")
	require({1, 2} <= on("ROM kicks ball 2 out of the outhole (1)"), "the ROM kicks ball 2 out of the outhole (1)")
	tilt, tilted = steps["one playfield tilt closure (49)"]
	require({t["number"]: t["states"] for t in tilt["transitions"]["solenoids"]}.get(23) == [0], "one playfield-tilt closure drops the game-on enable 23")
	require(lit(tilted, 3) == {3} and 11 in tilted["active_solenoids"], "the tilt lights lamp 3 and holds the G.I. relay 11 on")
	require(transitioned(steps["left jet bumper while tilted (41)"][0]) == [], "a bumper closure fires nothing while tilted")
	require({1, 23} <= on("ROM kicks ball 3 out of the outhole (1)"), "the tilted ball's drain serves ball 3 and restores 23")
	require(not set(seen(run)) & (data.UNUSED_SOLENOIDS | data.OPTIONAL_SOLENOIDS), "gameplay drives no unfitted solenoid")
	return switch_actions(run)


def million(run: dict) -> list[dict]:
	steps = by_label(run)
	lamps = lambda label, *numbers: lit(steps[label][1], *numbers)
	require(not any(lit(snap, 57, 59) for label, (_st, snap) in steps.items() if label.startswith("ball 1") or label.startswith("ball 2")), "57 and 59 stay dark on balls 1 and 2")
	require(lamps("ball 3: top lane \"8\" (22)", 55, 57, 59) == set(), "57 and 59 are dark before 1-9-8-6 is complete on ball 3")
	require(lamps("ball 3: 5X lit", 55, 57, 59) == {55, 57, 59}, "completing 1-9-8-6 on ball 3 lights 5X (55) and both One Million addresses 57 and 59")
	require({11, 13} <= set(turned_on(steps["ball 3: top lane \"6\" (23)"][0])), "lighting One Million pulses 11 and turns 13 on")
	before = score(steps["ball 3: left return lane lights the rings (44)"][1])
	after = score(steps["ball falls from the upper ring into the lower eject (25)"][1])
	require(after - before == 1_000_000, "the lit upper ring (27), then 26 and 25 on the way down, add exactly 1,000,000 together")
	require(lamps("end of game, match and attract", 57, 59) == set(), "57 and 59 go out at the end of the game")
	switching = {number: [(e["time_s"], e["state"]) for e in run["events"] if e["event"] == "lamp" and e["number"] == number] for number in (57, 59)}
	require(len(switching[57]) > 0 and [s for _t, s in switching[57]] == [s for _t, s in switching[59]] and
	        all(abs(a[0] - b[0]) <= 0.1 for a, b in zip(switching[57], switching[59])), "57 and 59 switch together throughout the run")
	return switch_actions(run)


def special_award(run: dict) -> list[dict]:
	pairs = list(zip(run["steps"], step_snapshots(run)))
	index = {st["label"]: i for i, (st, _snap) in enumerate(pairs)}
	credits = [display_text(snap, CREDIT) for _st, snap in pairs]
	actions = []
	for label, before, after in (("right drain with the drain specials lit (31)", "00", "01"), ("left drain with the drain specials lit (32)", "01", "02")):
		i = index[label]
		step, snapshot = pairs[i]
		require((credits[i - 1], credits[i]) == (before, after), f"{label} awards one credit")
		require({12, 15} <= set(turned_on(step)), f"{label} pulses the token-dispenser output 12 and the knocker 15")
		actions.append(action(step, snapshot, responses(snapshot, CREDIT)))
	for label in ("right drain again (31)", "left drain again (32)"):
		i = index[label]
		require(credits[i] == "02" and turned_on(pairs[i][0]) == [13], f"{label} gives no second credit and turns on only 13")
		actions.append(action(pairs[i][0], pairs[i][1], responses(pairs[i][1], CREDIT)))
	require(lit(pairs[index["pass 4: COMET ramp exit gate (28)"]][1], 31, 32) == {31, 32}, "both drain specials are lit before the award")
	pulses = [st["label"] for st in run["steps"] if 12 in turned_on(st)]
	require(pulses == [a["label"] for a in actions[:2]], "12 moves only with the two credit awards")
	require(14 not in seen(run) and 22 not in seen(run), "14 and 22 never move")
	return actions


def gate_closures(run: dict, pair: tuple[int, int]) -> list[tuple[int, float]]:
	"""The closures of two switches in the order the run made them, each with the seconds to the next closure of the pair."""
	closed = [(e["number"], e["time_s"]) for e in run["events"] if e["event"] == "switch" and e["number"] in pair and e["state"] == 1]
	require([n for n, _t in closed] == [st["switch"] for st in run["steps"] if st.get("switch") in pair], f"every step on {pair} closes the switch it names")
	for step in run["steps"]:
		named = re.search(r"switch (\d+)", step["label"])
		require(named is None or step.get("switch") == int(named[1]), f"step {step['label']!r} drives the switch it names")
	return [(number, round(after[1] - time, 1) if after else 0.0) for (number, time), after in zip(closed, [*closed[1:], None])]


def corkscrew_order(run: dict) -> list[dict]:
	"""Which way the ball rides the corkscrew: 9 collects the lit duck bonus only after 19."""
	closures = gate_closures(run, (9, 19))
	require([n for n, _gap in closures] == [19, 9, 9, 19, 19, 9, 19, 9], "the unlit pair, then 9 before 19, 19 before 9 and 19 before 9")
	require(4.0 <= closures[4][1] <= 4.6 and 0.6 <= closures[6][1] <= 1.0, f"9 follows 19 by about 4 s in trial 2 and under 1 s in trial 3, not {closures}")
	steps = by_label(run)
	value = lambda label: score(steps[label][1])
	target = 1_000  # one repeated duck target
	collect_lit = lambda label: showing(*steps[label], 19) == {19}
	require(value("trial 1: duck target #1 (10)") - 2_000 == 20_010, "unlit, 19 and 9 score 20,010 together")
	require(collect_lit("trial 2: duck target #1 (10)"), "9 and then 19 leave the duck bonus lit")
	require(not collect_lit("trial 3: duck target #1 (10)"), "19 and then 9 collect the duck bonus and clear lamp 19")
	require(value("trial 2: duck target #1 (10)") - target - value("trial 1: duck bank complete") == 20_010, "9 and then 19 score only 20,010")
	require(value("trial 3: switch 19") - value("trial 3: duck bank complete") == 20_000, "19 alone scores 20,000")
	require(value("trial 3: duck target #1 (10)") - target - value("trial 2: duck bank complete") == 41_000, "19 and then 9 score 41,000: the ride and the lit duck bonus")
	for label in ("trial 2: switch 9 after 19", "trial 3: switch 9 0.6 s after 19"):
		require({4, 11} <= set(turned_on(steps[label][0])), f"{label} fires the collect show, 4 and 11")
	return switch_actions(run)


def ramp_order(run: dict) -> list[dict]:
	"""Which of the two ramp gates awards the ride: 50 scores 10 points, 28 the ride, in either order."""
	closures = gate_closures(run, (28, 50))
	require([n for n, _gap in closures] == [50, 28, 50, 28, 28, 50, 50, 28, 28, 28], "the unlit pair, 50 before 28, 28 before 50, 50 before 28, and 28 twice")
	require(0.6 <= closures[6][1] <= 1.0, f"28 follows 50 by under 1 s in trial 3, not {closures}")
	steps = by_label(run)
	value = lambda label: score(steps[label][1])
	require(value("unlit ramp: switch 50 alone") == 10, "50 alone scores 10 points")
	require(value("trial 1: duck target #1 (10)") - 2_000 - 10 == 10_000, "28 scores the unlit ride, 10,000")
	target = 1_000  # one repeated duck target, from the next pair of steady readings
	require(value("trial 2: duck target #2 (11)") - value("trial 2: duck target #1 (10)") == target, "a repeated target scores 1,000")
	require(value("trial 2: duck target #1 (10)") - target - value("trial 1: rabbit target #4 (17)") == 30_000 + 10, "50 then 28 score the 30K ride and 10 points")
	require(value("trial 3: duck target #1 (10)") - target - value("trial 2: both banks complete, ramp value lit") == 50_000 + 10, "28 then 50 score the 50K ride and 10 points")
	require(value("trial 3: switch 50") - value("trial 3: rabbit target #4 (17)") == 10, "50 scores only 10 points with 100K lit")
	require(value("trial 4: duck target #1 (10)") - target - value("trial 3: switch 50") == 100_000, "28 after 50 scores the 100K ride")
	require(value("trial 4: switch 28") - value("trial 4: both banks complete, ramp value lit") == 100_000, "28 alone scores the 100K ride")
	return switch_actions(run)


def raw_run(runs_root: Path, name: str, game: str, scenario_name: str, run: dict) -> dict:
	scenario_path = ROOT / SCENARIOS / scenario_name
	init_path = ROOT / SCENARIOS / INIT_SCENARIO[game]
	init = load_json(runs_root / name / "init.json")
	for label, value, scenario in (("run", run, scenario_path), ("init", init, init_path)):
		if value["failure"] is not None or value["game"] != game or value["library_sha256"] != data.LIBRARY_SHA256:
			raise RuntimeError(f"Unsuccessful or unpinned Comet {label}: {name}")
		if value["handle_mechanics"] != 0 or value["scenario"]["sha256"] != sha256(scenario):
			raise RuntimeError(f"Unexpected mechanism model or scenario drift: {name} {label}")
	scenario = load_json(scenario_path)
	stimulus = lambda row: {key: row.get(key) for key in ("type", "label", "switch", "state")}
	if [stimulus(step) for step in run["steps"]] != [stimulus(a) for a in scenario["actions"]]:
		raise RuntimeError(f"Comet run {name} did not make its scenario's switch actions")
	return {
		"name": name, "sha256": sha256(runs_root / name / "run.json"), "retained_from": f"{name}/run.json",
		"scenario_path": (SCENARIOS / scenario_name).as_posix(), "scenario_sha256": sha256(scenario_path),
		"action_count": len(scenario["actions"]), "watch_switches": scenario["watch_switches"],
		"self_test_pulses": sum(a.get("switch") == -7 for a in scenario["actions"]),
		"nvram_initialization": f"A newly created state directory initialized by one 20 s empty-CMOS power-up ({name}/init.json, SHA-256 {sha256(runs_root / name / 'init.json')}, scenario {(SCENARIOS / INIT_SCENARIO[game]).as_posix()} SHA-256 {sha256(init_path)}); no state from any other run.",
		"snapshot_count": len(run["snapshots"]), "initial_switches": [],
	}


def envelope(game: str, manifest_digest: str, raw_runs: list[dict], observations: dict) -> dict:
	return {
		"format": "pinmame-machine-evidence", "version": 1,
		"extractor": {"id": "tools/summarize_comet_runtime.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": data.PINMAME_REVISION,
			"path": f"external:pinmame-review-artifacts/{data.MACHINE_ID}/harness/manifest.json", "sha256": manifest_digest,
			"license": "NOASSERTION", "quality": "validated",
			"attribution": "Locally generated from the user-authorized ROMs and pinned PinMAME; ROM bytes and mutable state remain external.",
			"manifest_algorithm": "tools/build_external_evidence_manifest.py: case-sensitive sorted relative POSIX paths, every file except root manifest.json and manifest.sha256; SHA-256 of the canonical manifest bytes.",
		},
		"driver_ids": [game], "machine_ids": [data.MACHINE_ID],
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": game, "rom_archive_sha256": data.ROM_SHA256[game],
			"emulator": {"binary": "pinmame64.dll", "sha256": data.LIBRARY_SHA256, "built_from_revision": data.PINMAME_REVISION},
			"raw_runs": raw_runs,
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game {game} --rom-path <authorized-read-only-ROM-root> --work-dir <new-state-directory> --scenario <init scenario> --output init.json, then the same command with the evidentiary scenario and --output run.json. Direct switch writes only: no keyboard handling, mechanics mask 0.",
			"observations": observations,
		},
	}


def build(runs_root: Path) -> dict[str, dict]:
	manifest_digest = check_manifest(runs_root, "comet")
	runs = {name: load_json(runs_root / name / "run.json") for name in RUNS}
	raws = {name: raw_run(runs_root, name, game, scenario, runs[name]) for name, (game, scenario) in RUNS.items()}

	sol_l5, map_l5 = solenoid_test(runs["solenoid-test-l5"], "L-5")
	sol_l4, map_l4 = solenoid_test(runs["solenoid-test-l4"], "L-4")
	l5_runs = [n for n in RUNS if RUNS[n][0] == "comet_l5"]
	entry = lambda name, actions, **text: {"named_action_observations": actions, "solenoid_addresses_seen": seen(runs[name]), **text}
	l5 = envelope("comet_l5", manifest_digest, [raws[n] for n in l5_runs], {
		"solenoid_addresses_seen": sorted(set().union(*(seen(runs[n]) for n in l5_runs))),
		"physical_service_solenoid_to_public": map_l5,
		"display_indices_seen": sorted({d["index"] for d in runs["gameplay-l5"]["snapshots"][-1]["displays"]}),
		"runs": {
			"solenoid-test-l5": entry("solenoid-test-l5", sol_l5,
				note="Test 02 shows 02 in the credit display (indices 4-5); each Advance steps the match display (indices 6-7) through 01-16 and wraps to 01, and the shown step pulses the same public solenoid, so the manual's printed solenoid numbers are the public addresses. The specials 17-22 are not stepped. The coin lockout 16, energized in attract mode, drops on entry to the display test.",
				limitation="The manual's procedure says the match display sequences 01 through 25 and that sub-test 25 de-energizes the flipper relay; this ROM steps 01-16 only, so the test does not exercise the game-on enable 23. The sweep is not fitment."),
			"switch-test-l5": entry("switch-test-l5", switch_test(runs["switch-test-l5"]),
				note="Test 03: each isolated closure of public 1-50 shows its own number in the ball-in-play display (indices 6-7); 51-64 show nothing. Closures of 40, 41, 42, 47 and 48 also publish specials 19, 20, 21, 17 and 18 (PinMAME sxx.ssSw while the enable 23 is set).",
				limitation="The harness reasserts each closure about every 10 ms, so the test can show 30 although PinMAME rewrites 30 from flipper-column button 82 on every update. That names the matrix cell; it is not a way to drive it. The gameplay run holds 82 and reads 30 at 1."),
			"gameplay-l5": entry("gameplay-l5", gameplay(runs["gameplay-l5"]),
				note="Direct-write game with one ball. No solenoid moves while attract mode is observed. Start kicks the outhole (1), resets the drop target (2), turns 13 on and sets 23; 13 drops again when the served ball closes the plunger switch 46. Specials follow their switches. Holding 82 sets 30 and 45/46 and each press moves the lit top lane one to the right; 84 sets 47/48, leaves 30 at 0 and moves no lane. The bull's-eye (18) behind the dropped target lights 61 and fires 2. The duck bank lights 19 and 48; riding the corkscrew up (19, then 9) fires its flashers (4) and collects the bonus; the rabbit bank lights 24, 40 and 49. A ball resting on 24 is ejected by 3, one on 25 by 6 with the flashers 5. One closure of 49 tilts: 23 drops, lamp 3 lights, 11 stays on and a bumper closure fires nothing until the ball drains and ball 3 is served."),
			"special-award-l5": entry("special-award-l5", special_award(runs["special-award-l5"]),
				note="Both banks completed and the ramp ridden four times light the drain specials 31 and 32. The lit right drain takes the credit display from 00 to 01 and the lit left drain from 01 to 02, both pulsing 7-10, 12, 13 and 15; repeating either gives no credit and only turns on 13. So 12, the token-dispenser output of German games, and the knocker 15 accompany a free-credit award."),
			"million-l5": entry("million-l5", million(runs["million-l5"]),
				note="Completing 1-9-8-6 on the last ball lights 5X (55) and both lamp addresses the matrix names One Million, 57 and 59, which switch together throughout; the return lane (44) lights the rings, and the upper ring (27) followed by 26 and 25 as the ball rolls down then adds exactly 1,000,000.",
				limitation="The ROM drives 57 and 59 alike. That does not show whether a bulb is fitted at 59."),
			"ramp-order-l5": entry("ramp-order-l5", ramp_order(runs["ramp-order-l5"]),
				note="Closing the two COMET ramp gates in either order: 50 always scores 10 points, 28 scores the ride (10,000 unlit, then 30,000, 50,000 and 100,000), and neither order changes the values. 28 is therefore the gate that completes the ride."),
			"corkscrew-order-l5": entry("corkscrew-order-l5", corkscrew_order(runs["corkscrew-order-l5"]),
				note="Closing the two Corkscrew switches in either order with the duck bonus lit: 19 scores 20,000 whenever it closes; 9 scores 10 points on its own but collects the lit duck bonus when it follows 19, after 0.6 s or 4 s. 9 before 19 leaves the bonus lit. The ROM therefore expects the ball to enter at the lower gate (19) and leave over the upper rollover (9)."),
		},
	})
	l4 = envelope("comet_l4", manifest_digest, [raws["solenoid-test-l4"]], {
		"solenoid_addresses_seen": seen(runs["solenoid-test-l4"]),
		"physical_service_solenoid_to_public": map_l4,
		"runs": {"solenoid-test-l4": {
			"named_action_observations": sol_l4,
			"note": "The L-4 ROM's Test 02 steps the identical 01-16 sequence, the shown step pulsing the same public solenoid. After the wrap, coil 2 pulses once more at the start of the step-03 window: each window opens with the Advance press, before the ROM has moved on.",
		}},
	})
	return {"comet_l5": l5, "comet_l4": l4}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	args = parser.parse_args()
	results = build(args.runs)
	for game, result in results.items():
		if args.write:
			write_json(ROOT / OUTPUTS[game], result)
		elif (ROOT / OUTPUTS[game]).read_bytes() != canonical_bytes(result):
			raise RuntimeError(f"Comet runtime evidence for {game} drifted from the retained runs")
	print("Comet runtime evidence matches the retained runs.")


if __name__ == "__main__":
	main()

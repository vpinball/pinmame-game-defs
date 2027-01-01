"""Derive the compact Genie (Gottlieb 1979, System 1) observations from the retained harness runs.

Every run is pinned by digest, and each rule the knowledge note states from them is checked here, so
the compact evidence cannot be rebuilt from runs that say something else. The readers of a System 1 run
are shared with Count-Down, Joker Poker and Sinbad.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

import count_down_runtime_evidence as system1
from build_external_evidence_manifest import check_manifest
from count_down_runtime_evidence import digest, displays, require, snapshots, title
from joker_poker_runtime_evidence import ball, check_flippers, check_scoring, credit, lamps, pulses, score
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/gottlieb/genie-1979-runs.json"
OUTPUT = ROOT / "evidence/runtime/gts1/genie-1979.json"
MACHINE_ID = "gottlieb.genie.1979"
GAME = "genie"
SCENARIOS = "tools/harness-scenarios/gts1"
FIVE_BALLS, EXTRA_BALL_AWARD = "-s9-off", "-s11-off"
ASSIGNED_CELLS = {1, 2, 3, 10, 11, 13, 14, 20, 21, 23, 24, 30, 31, 33, 40, 41, 43, 44, 50, 51, 53, 54, 60, 61, 63, 64, 70, 71, 73, 74}
LANES = {"A": {9, 16}, "B": {10, 15}, "C": {8, 13}, "D": {7, 14}}
ALL_LANES = set().union(*LANES.values())
SPIN, ADVANCE, LEFT_EXTRA_BALL, WHITE_LIT, SPECIAL, SCORE_BONUS, RIGHT_EXTRA_BALL, SHOOT_AGAIN = 5, 6, 11, 12, 17, 18, 36, 4
MULTIPLIERS = {1: 37, 2: 21, 3: 22, 4: 20, 5: 19}
FLAGS = {"red": (38, 39, 40, 41), "white": (42, 43, 44)}
BONUS = tuple(range(23, 32))
TEN, TWENTY = 32, 33
# Lamp outputs without a load that the ROM uses in play to remember the 1X multiplier and the targets that are down.
FLAG_LAMPS = set(range(37, 45))
MAXIMUM = 29


def bonus_lit(lit: set[int]) -> int:
	"""The bonus in thousands: one of nine lamps, with the 10,000 or the 20,000 lamp."""
	units = [BONUS.index(lamp) + 1 for lamp in lit & set(BONUS)]
	require(len(units) <= 1 and not {TEN, TWENTY} <= lit, f"more than one bonus value is lit: {sorted(lit)}")
	return sum(units) + 10 * (TEN in lit) + 20 * (TWENTY in lit)


def bonus_step(value: int) -> tuple[set[int], set[int]]:
	"""The lamps that change when the bonus goes from value to value + 1, in thousands."""
	def shown(thousands: int) -> set[int]:
		tens, units = divmod(thousands, 10)
		return ({BONUS[units - 1]} if units else set()) | {0: set(), 1: {TEN}, 2: {TWENTY, SCORE_BONUS}}[tens]
	before, after = shown(value), shown(value + 1)
	return after - before, before - after


def scoring() -> list[tuple[str, str, str, int, str, str]]:
	claims: list[tuple[str, str, str, int, str, str]] = []
	for run in ("gameplay", "gameplay" + FIVE_BALLS):
		five = run.endswith(FIVE_BALLS)
		top, lane_again, hole = (200, 500, 5000) if five else (2000, 2000, 10000)
		shots = (("10-point contact", 10, "", ""), ("spinning target", 100, "", ""), ("3000-point rollover", 3000, "", ""), ("500-point rollover or centre target", 500, "24", "23"),
			("special target", 500, "25", "24"), ("left extra ball target", 500, "26", "25"), ("right extra ball target", 500, "27", "26"), ("outside rollover", 10000, "", ""),
			("bottom pop bumper", 2000, "6", ""), ("top pop bumper or button", top, "", "6"), ("bottom rollover button", 500, "5 28", "27"), ("spinning target lit", 100, "29", "28"),
			("top pop bumper or button again", top, "6", "5"), ("spinning target after the top bumper", 100, "", ""), ("A rollover lit", 5000, "30", "9 16 29"), ("A rollover again", lane_again, "31", "30"),
			("kickout hole: the kicker fires", hole, "", ""), ("yellow target 1 drops", 2000, "21", "6 37"), ("red target 1 drops", 2000, "32 38", "31"), ("white target 1 drops", 2000, "23 42", ""),
			("ball 1 in outhole", 22000, "", "32"), ("ball 2 leaves outhole", 0, "9 16 37", "21 38 42"), ("10-point contact on ball 2", 10, "", ""))
		before = "ball leaves outhole"
		for shot, points, on, off in shots:
			claims.append((run, before, shot, points, on, off))
			before = shot
	for run in ("spinning-target", "spinning-target" + FIVE_BALLS):
		claims += [(run, before, after, 100, on, off) for before, after, on, off in (
			("bottom rollover button lights the spinning target", "spinning target lit, turn 1", "25", "24"), ("spinning target lit, turn 1", "spinning target lit, turn 2", "26", "25"),
			("spinning target lit, turn 2", "spinning target lit, turn 3", "27", "26"), ("spinning target lit, turn 3", "spinning target lit, turn 4", "28", "27"))]
	return claims


def check_lanes(runs: dict[str, dict[str, Any]]) -> None:
	"""A lane puts out both lamps of its letter, the whole set lights the left extra ball target, and hitting that lights the lanes again."""
	for name in ("lanes-abcd", "lanes-abcd" + FIVE_BALLS, "lanes-abcd" + EXTRA_BALL_AWARD, "lanes-dbca"):
		run, order = runs[name], name.split("-")[1].upper()
		before = "ball leaves outhole"
		for suffix in ("lit", "lit again"):
			left = set(ALL_LANES)
			for letter in order:
				label = f"{letter} rollover {suffix}"
				left -= LANES[letter]
				lit = lamps(run, label)
				require(score(run, label) - score(run, before) == 5000 and bonus_lit(lit) == bonus_lit(lamps(run, before)) + 1, f"{name}: {label} scores otherwise")
				require(lit & ALL_LANES == left and (LEFT_EXTRA_BALL in lit) == (not left), f"{name}: lamps after {label}")
				before = label
			target = "left extra ball target lit" if suffix == "lit" else "left extra ball target after the second set"
			lit = lamps(run, target)
			require(score(run, target) - score(run, before) == 500 and ALL_LANES <= lit and LEFT_EXTRA_BALL not in lit and SHOOT_AGAIN in lit, f"{name}: {target}")
			before = target
			if suffix == "lit":
				before = "left extra ball target again"
				require(score(run, before) - score(run, target) == 500 and ALL_LANES <= lamps(run, before), f"{name}: {before}")
		require(ball(run, "10-point contact after the outhole") == "1" and SHOOT_AGAIN not in lamps(run, "10-point contact after the outhole"), f"{name}: the ball is not shot again")
		require(ball(run, "B rollover on the ball after that") == "2", f"{name}: a second extra ball was given")
		require(not LANES["A"] & lamps(run, "A rollover on the next ball") and LANES["A"] <= lamps(run, "ball after that leaves outhole"), f"{name}: the lanes are not lit at the next ball")


def check_multiplier(runs: dict[str, dict[str, Any]]) -> None:
	"""Every bumper or top button hit turns lamp 6 over; a yellow target with the lamp lit raises the multiplier instead of the bonus."""
	for name in ("multiplier", "multiplier" + FIVE_BALLS):
		run, top = runs[name], 200 if name.endswith(FIVE_BALLS) else 2000
		before, lit, value, dropped = "ball leaves outhole", False, 1, 0
		for label in snapshots(run):
			if "pop bumper" in label:
				gained = score(run, label) - score(run, before)
				lit = not lit and value < 5
				require(gained == (2000 if label.startswith("bottom") else top), f"{name}: {label} scores {gained}")
				require((ADVANCE in lamps(run, label)) == lit, f"{name}: lamp 6 after {label}")
			elif label.endswith(" drops"):
				dropped += 1
				base, bonus = score(run, before), bonus_lit(lamps(run, before))
				settled = label.replace(" drops", " raised") if dropped % 4 == 0 else label
				raised, lit = lit, False
				value += raised
				shown = lamps(run, settled)
				require(shown & set(MULTIPLIERS.values()) == {MULTIPLIERS[value]} and ADVANCE not in shown, f"{name}: multiplier after {label}")
				require(bonus_lit(shown) == bonus + (not raised), f"{name}: bonus after {label}")
				require(score(run, settled) - base == (2000 + 5000 if dropped % 4 == 0 else 2000), f"{name}: {label} scores {score(run, settled) - base}")
				require(bool(pulses(run, label, range(7, 8))) == (dropped % 4 == 0) and not pulses(run, label, range(8, 9)), f"{name}: bank resets at {label}")
				before = settled
				continue
			elif label.endswith(" raised") or dropped == 0:
				continue
			else:
				break
			before = label
		require(value == 5 and dropped == 8, f"{name}: {value}X after {dropped} targets")
		require(score(run, "ball 1 in outhole") - score(run, before) == 5 * 1000 * bonus_lit(lamps(run, before)), f"{name}: the bonus count")
		require(MULTIPLIERS[1] in lamps(run, "ball 2 leaves outhole"), f"{name}: the multiplier survives the ball")


def check_seven_bank(runs: dict[str, dict[str, Any]]) -> None:
	"""The red targets and the white targets are two sets in one bank: completing either raises all seven."""
	for name in ("red-and-white", "red-and-white" + FIVE_BALLS, "red-and-white" + EXTRA_BALL_AWARD, "white-then-red", "white-then-red" + FIVE_BALLS):
		run = runs[name]
		award, before, lit_white, sets = 5000 if name.endswith(FIVE_BALLS) else 10000, "ball leaves outhole", False, 0
		down: dict[str, int] = {"red": 0, "white": 0}
		for label in snapshots(run):
			if label.endswith((" drops", " drops unlit", " drops lit", " drops after the reset")):
				colour = "red" if "red target" in label else "white"
				down[colour] += 1
				complete = down[colour] == len(FLAGS[colour])
				points, bonus = (5000, 3) if colour == "white" and lit_white else (2000, 1)
				settled = label
				if complete:
					sets += 1
					settled = next(entry for entry in snapshots(run) if entry.startswith({1: "first", 2: "second", 3: "third", 4: "fourth"}[sets]) and entry.endswith("74 opens"))
					down, lit_white = {"red": 0, "white": 0}, True
				require(score(run, settled) - score(run, before) == points + award * complete, f"{name}: {label} scores {score(run, settled) - score(run, before)}")
				require(bonus_lit(lamps(run, settled)) == min(MAXIMUM, bonus_lit(lamps(run, before)) + bonus), f"{name}: bonus after {label}")
				require((WHITE_LIT in lamps(run, settled)) == lit_white, f"{name}: lamp 12 after {label}")
				require(bool(pulses(run, label, range(8, 9))) == complete and not pulses(run, label, range(6, 8)), f"{name}: bank resets at {label}")
				before = settled
			elif label.startswith(("special target", "right extra ball target", "10-point", "ball 1 shot again")):
				if label.startswith("ball 1"):
					lit_white, down = False, {"red": 0, "white": 0}
					require(WHITE_LIT not in lamps(run, label), f"{name}: lamp 12 survives the ball")
				before = label
	def special(run: dict[str, Any], before: str, label: str, replay: bool) -> None:
		require(SPECIAL in lamps(run, before) and SPECIAL not in lamps(run, label), f"{label}: lamp 17")
		require(credit(run, label) - credit(run, before) == (1 if replay else 0) and bool(pulses(run, label, range(2, 3))) == replay and (SHOOT_AGAIN in lamps(run, label)) == (not replay), f"{label}: the award")
	for name in ("red-and-white", "red-and-white" + FIVE_BALLS, "red-and-white" + EXTRA_BALL_AWARD):
		run, replay = runs[name], not name.endswith(EXTRA_BALL_AWARD)
		special(run, "first reset, 7-target bank switch 74 opens", "special target lit", replay)
		special(run, "fourth reset, 7-target bank switch 74 opens", "special target lit on the next ball", replay)
		require(SPECIAL not in lamps(run, "third reset, 7-target bank switch 74 opens"), f"{name}: a second special in one ball")
		require((RIGHT_EXTRA_BALL in lamps(run, "second reset, 7-target bank switch 74 opens")) == replay, f"{name}: lamp 36 after the white targets")
		require(SHOOT_AGAIN in lamps(run, "right extra ball target lit") and RIGHT_EXTRA_BALL not in lamps(run, "right extra ball target lit") and ball(run, "10-point contact after the outhole") == "1", f"{name}: the extra ball")
	for name in ("white-then-red", "white-then-red" + FIVE_BALLS):
		run = runs[name]
		require(RIGHT_EXTRA_BALL in lamps(run, "white target 2 drops after the reset") and SHOOT_AGAIN in lamps(run, "right extra ball target lit"), f"{name}: the extra ball")
		require(SPECIAL in lamps(run, "second reset, 7-target bank switch 74 opens") and credit(run, "special target lit") == 1, f"{name}: the special")


def check_bonus(runs: dict[str, dict[str, Any]]) -> None:
	for name in ("bonus-maximum", "bonus-maximum" + FIVE_BALLS):
		run, hole, before = runs[name], 5000 if name.endswith(FIVE_BALLS) else 10000, "ball leaves outhole"
		for step in range(1, 33):
			label = f"500-point rollover {step}"
			lit = lamps(run, label)
			require(score(run, label) - score(run, before) == 500 and bonus_lit(lit) == min(MAXIMUM, 1 + step) and (SCORE_BONUS in lit) == (step >= 19), f"{name}: {label}")
			if step < MAXIMUM:
				require((lit - lamps(run, before), lamps(run, before) - lit) == bonus_step(step), f"{name}: lamps at {label}")
			before = label
		require(score(run, "kickout hole lit: the kicker fires") - score(run, before) == hole + 1000 * MAXIMUM, f"{name}: the lit hole")
		lit = lamps(run, "kickout hole lit: the kicker fires")
		require(bonus_lit(lit) == 1 and SCORE_BONUS not in lit, f"{name}: the bonus does not start again at 1,000")
		require(score(run, "kickout hole unlit: the kicker fires") - score(run, "10-point contact after the hole") == hole, f"{name}: the unlit hole")
		require(score(run, "ball 1 in outhole") - score(run, "500-point rollover after the hole") == 2000, f"{name}: the new bonus")
	run = runs["hole-multiplied"]
	require(MULTIPLIERS[2] in lamps(run, "500-point rollover 19") and score(run, "kickout hole lit: the kicker fires") - score(run, "500-point rollover 19") == 10000 + 2 * 20000 and MULTIPLIERS[2] in lamps(run, "kickout hole lit: the kicker fires"), "the lit hole does not multiply the bonus")


def check_spinning_target(runs: dict[str, dict[str, Any]]) -> tuple[list[str], list[str]]:
	"""Which switches put the lamp of the spinning target out, the same with three and five balls."""
	found = []
	for name in ("spinning-target", "spinning-target" + FIVE_BALLS):
		run, out, kept = runs[name], [], []
		for label in snapshots(run):
			if label.endswith(" with the spinning target lit"):
				(kept if SPIN in lamps(run, label) else out).append(label.removesuffix(" with the spinning target lit"))
			elif label.startswith("lit again after the "):
				require(SPIN in lamps(run, label), f"{name}: {label}")
		found.append((out, kept))
	require(found[0] == found[1] and found[0][1] == ["bottom rollover button", "3000-point rollover", "outside rollover"] and len(found[0][0]) == 8, f"lamp 5: {found}")
	return found[0]


def check_rest(runs: dict[str, dict[str, Any]]) -> None:
	run = runs["banks-at-ball-change"]
	require(FLAGS["red"][0] in lamps(run, "ball 1 in outhole") and FLAGS["red"][0] not in lamps(run, "ball 2 leaves outhole") and ball(run, "10-point contact on ball 2") == "2", "a target counts on the next ball")
	run = runs["no-ball-home"]
	require(ball(run, "ball leaves outhole again") == "1", "a ball without a score counts")
	run = runs["two-player"]
	require([displays(snapshots(run)["10-point contact, player 2"])[index].strip() for index in (0, 1)] == ["4000", "3010"], "the players do not alternate")
	run = runs["replay-button-after-score"]
	require(ball(run, "later") == "1" and score(run, "later") == 0 and credit(run, "later") == credit(run, "10-point contact") - 1 + 3, "the replay button after a score does not start a new game")
	run = runs["replay-button-on-ball-2"]
	require((ball(run, "10-point contact on ball 2"), ball(run, "replay button on ball 2")) == ("2", "1") and score(run, "replay button on ball 2") == 0, "the replay button on ball 2 does not start a new game")


def check_options(runs: dict[str, dict[str, Any]]) -> None:
	sounds, default = range(3, 6), runs["option-flags-default"]
	for switch, label in ((14, "replay button starts game"), (20, "bottom pop bumper on ball 1"), (23, "coin chute 1")):
		require(pulses(default, label, sounds) > 0 and pulses(runs[f"option-flags-s{switch}-off"], label, sounds) == 0, f"S{switch} does not silence {label}")
	require(ball(default, "game over") != "" and ball(runs["option-flags-s10-off"], "game over") == "", "S10 does not control the match number")
	require(displays(snapshots(runs["option-flags-s13-off"])["coin chute 1"])[5] == "", "S13 does not hide the credits")
	system1.check_high_score_award({name: credit(runs[name], "game over") for name in ("option-flags-default", "option-flags-s21-off", "option-flags-s22-off")})
	for name in ("option-flags-s15-on", "option-flags-s16-on", "option-flags-s24-on"):
		require(all(lamps(runs[name], label) == lamps(default, label) and displays(entry)[1:] == displays(snapshots(default)[label])[1:] for label, entry in snapshots(runs[name]).items()), f"{name}: the switch changes the game")
	for (first, second), limit in {("off", "off"): 5, ("off", "on"): 8, ("on", "off"): 10, ("on", "on"): 15}.items():
		require(credit(runs[f"option-credit-limit-s17-{first}-s18-{second}"], "coin 20") == limit, f"credit limit with S17 {first} and S18 {second}")
	require(system1.credits_after_coins(runs["option-coins-s1-on-s19-off"]) == [1, 2, 3, 4], "S19 off: chute 2 follows chute 1")
	require(system1.credits_after_coins(runs["option-coins-s1-on-s19-on"]) == [9, 15, 15, 15], "S19 on: chute 2 does not follow chute 1")


def check_outputs_in_play(runs: dict[str, dict[str, Any]]) -> set[int]:
	"""Outside the self test the only lamp outputs without a load that come on are the flags 37 to 44."""
	solenoids, flags = {*range(1, 9), 17, *range(45, 49)}, set()
	for name, run in runs.items():
		if name == "service" or name.startswith("switch-test-"):
			continue
		for event in run["events"]:
			if event["event"] == "solenoid" and event["state"]:
				require(event["number"] in solenoids, f"{name}: unexpected solenoid {event['number']}")
			elif event["event"] == "lamp" and event["state"]:
				require(event["number"] <= 33 or event["number"] == RIGHT_EXTRA_BALL or event["number"] in FLAG_LAMPS, f"{name}: unexpected lamp {event['number']}")
				flags |= {event["number"]} & FLAG_LAMPS
	require(flags == FLAG_LAMPS, f"flags seen: {sorted(flags)}")
	return flags


def slam(events: list[dict[str, Any]]) -> str:
	"""An open slam contact ends the game after three knocks."""
	later = [event for event in events if event["event"] in ("switch", "lamp", "solenoid")]
	opened = next(event["time_s"] for event in later if event["event"] == "switch" and event["number"] == 76 and event["state"])
	ended = next(event["time_s"] for event in later if event["event"] == "lamp" and event["number"] == 1 and not event["state"] and event["time_s"] > opened)
	knocks = [event["time_s"] - opened for event in later if event["event"] == "solenoid" and event["number"] == 2 and event["state"] and event["time_s"] > opened]
	require(len(knocks) == 3 and abs(ended - opened - 1.34) <= 0.05 and max(knocks) < ended - opened, "the slam does not end the game with three knocks and after 1.3 s")
	return f" After the slam contact opens, solenoid 2 pulses {len(knocks)} times and lamp 1 goes off {ended - opened:.2f} s later."


def derive(runtime_root: Path) -> dict[str, Any]:
	seed = load_json(SEED)
	require(check_manifest(runtime_root, GAME) == seed["manifest_sha256"], "retained run folder differs from its pinned manifest")
	raw, loaded, observed, named_cells, coin_tables = [], {}, {}, set(), {1: {}, 2: {}}
	lamps_seen, displays_seen, sequence = set(), set(), []
	for name, info in seed["runs"].items():
		path = runtime_root / name / "run.json"
		require(path.is_file() and digest(path) == info["sha256"], f"missing or changed run: {path}")
		run = loaded[name] = load_json(path)
		scenario = ROOT / SCENARIOS / f"{GAME}-{info['scenario']}.json"
		require(run["failure"] is None and run["game"] == GAME and run["handle_mechanics"] == 0, f"unusable run: {name}")
		require(run["library_sha256"] == seed["emulator"]["sha256"], f"wrong emulator: {name}")
		require(run["scenario"]["sha256"] == digest(scenario), f"scenario drift: {name}")
		initial = "New empty state directory; no inherited NVRAM, so the emulator's default option switches apply."
		if "option_bytes" in info:
			state = (runtime_root / name / f"state/nvram/{GAME}.nv").read_bytes()
			require(len(state) == 302 and list(state[-6:-3]) == info["option_bytes"], f"option switches were not applied: {name}")
			initial = f"New state directory with a preset NVRAM file made by this recipe, whose 302 bytes have the SHA-256 {hashlib.sha256(system1.preset_nvram(info['option_bytes'])).hexdigest()}: zeros, with the option switches {info['option_bytes']} at offset 296 (S1-S8 in printed order 4,3,2,1,8,7,6,5; then S9-S16; then S17-S24). The fourth option byte, which holds the two switches of the sound board, is zero too, so the attract mode tune is off in this run. No copy of the file was kept from before the launch; the one the run left behind holds these option bytes."
		raw.append({"name": name, "sha256": info["sha256"], "self_test_pulses": sum(1 for step in run["steps"] if step.get("switch") == 0 and step["type"] in ("pulse", "pulse_until_output")),
			"scenario_path": f"{SCENARIOS}/{scenario.name}", "scenario_sha256": run["scenario"]["sha256"], "action_count": run["scenario"]["action_count"],
			"nvram_initialization": initial, "initial_switches": run["initial_switches"], "watch_switches": run["watch_switches"], "snapshot_count": len(run["snapshots"])})
		lamps_seen |= {event["number"] for event in run["events"] if event["event"] == "lamp" and event["state"]}
		displays_seen |= {event["index"] for event in run["events"] if event["event"] == "display_available" and event["type"] in (3, 6)}
		if name.startswith("switch-test-"):
			note, cells = system1.check_switch_test(name, run)
			named_cells |= cells
		elif name.startswith("option-coins-"):
			credits = system1.credits_after_coins(run)
			require(len(credits) == 4, f"{name}: coin snapshots")
			if name.startswith("option-coins-chute-"):
				chute, setting = (int(value) for value in name.split("-")[3:5])
				coin_tables[chute][setting] = credits
			note = f"Credits after each of four coins: {', '.join(map(str, credits))} (the display stops at the credit limit of 15)."
		else:
			note = system1.describe(run)
			if name == "tilt-and-slam":
				note += system1.tilt_release(run["events"]) + slam(run["events"])
			if name == "option-tilt-s12-off":
				note += system1.tilt_ends_game(run["events"])
		observed[name] = {"note": note}
		if name == "service":
			start = snapshots(run)["test button press 14"]["time_s"]
			sequence = observed[name]["ordered_solenoid_on_sequence"] = [event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"] and event["number"] <= 16 and event["time_s"] > start]
	require(named_cells == ASSIGNED_CELLS, f"cells the switch test named: {sorted(named_cells ^ ASSIGNED_CELLS)}")
	require(sequence == list(range(1, 13)), f"service solenoid order: {sequence}")
	require(set(coin_tables[1]) == set(range(16)) and coin_tables[1] == coin_tables[2], "the two chutes price differently")
	for setting, added in system1.COINS_PER_SETTING.items():
		require(coin_tables[1][setting] == system1.expected_credits(added), f"price setting {setting}: {coin_tables[1][setting]}")
	check_scoring(loaded, scoring())
	check_lanes(loaded)
	check_multiplier(loaded)
	check_seven_bank(loaded)
	check_bonus(loaded)
	out, kept = check_spinning_target(loaded)
	check_rest(loaded)
	check_options(loaded)
	check_flippers(loaded["flippers"])
	check_outputs_in_play(loaded)
	return {
		"format": "pinmame-machine-evidence", "version": 1,
		"extractor": {"id": Path(__file__).name, "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": seed["emulator"]["revision"],
			"path": f"runtime-evidence/{MACHINE_ID}/manifest.json", "sha256": seed["manifest_sha256"],
			"license": "Locally generated factual observations; ROM and NVRAM files are not redistributed", "quality": "observed", "attribution": "PinMAME contributors and the curator"},
		"driver_ids": [GAME], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": text} for text in (
			seed["rom_note"],
			"Credits per coin by the option value S1 + 2*S2 + 4*S3 + 8*S4 for chute 1 and S5 + 2*S6 + 4*S7 + 8*S8 for chute 2: " + "; ".join(f"{value}: {system1.describe_price(added)}" for value, added in system1.COINS_PER_SETTING.items()) + ".",
			f"Lamp 5 of the spinning target goes out with: {', '.join(out)}. It stays lit with: {', '.join(kept)}, and when the target itself turns. The same with three and five balls a game.",
			"Lamp outputs without a load in play: 37 is on while the multiplier is 1X, 38 to 41 each stand for one dropped red target and 42 to 44 for one dropped white target, in the order of the drops.",
			"Host-written switch states are stimulus. Only the lamps, solenoids and displays that changed afterwards are ROM output.",
		)],
		"runtime": {"game": GAME, "rom_archive_sha256": seed["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": seed["emulator"]["sha256"], "built_from_revision": seed["emulator"]["revision"]},
			"raw_runs": raw,
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game {GAME} --rom-path <working-root>/roms/{MACHINE_ID} --work-dir <new-state-directory> --scenario {SCENARIOS}/{GAME}-<scenario>.json --output <working-root>/runtime-evidence/{MACHINE_ID}/<run>/run.json",
			"observations": {"lamp_addresses_seen": sorted(lamps_seen), "display_indices_seen": sorted(displays_seen), "ordered_solenoid_on_sequence": sequence,
				"physical_service_solenoid_to_public": {str(number): number for number in sequence if number <= 8}, "runs": observed}},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True, help="Folder holding one subfolder per retained run")
	parser.add_argument("--check", action="store_true")
	arguments = parser.parse_args()
	payload = canonical_bytes(derive(arguments.runtime_root))
	if arguments.check:
		require(OUTPUT.is_file() and OUTPUT.read_bytes() == payload, "Genie compact runtime evidence drift")
	else:
		OUTPUT.parent.mkdir(parents=True, exist_ok=True)
		OUTPUT.write_bytes(payload)
	print("Genie runtime evidence verified" if arguments.check else OUTPUT.relative_to(ROOT).as_posix())
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

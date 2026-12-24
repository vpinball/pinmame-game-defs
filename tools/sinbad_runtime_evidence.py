"""Derive the compact Sinbad (Gottlieb 1978, System 1) observations from the retained harness runs.

Both game PROMs are covered: the runs named norway-* load sinbadn, all others sinbad. Every run is
pinned by digest, and each rule the knowledge note states from them is checked here, so the compact
evidence cannot be rebuilt from runs that say something else. The readers of a System 1 run are shared
with Count-Down and Joker Poker.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

import count_down_runtime_evidence as system1
from build_external_evidence_manifest import check_manifest
from count_down_runtime_evidence import digest, displays, require, snapshots, title
from joker_poker_runtime_evidence import ball, check_flippers, check_scoring, credit, lamps, pulses, score, tilt_release
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/gottlieb/sinbad-1978-runs.json"
OUTPUT = ROOT / "evidence/runtime/gts1/sinbad-1978.json"
MACHINE_ID = "gottlieb.sinbad.1978"
GAME, NORWAY = "sinbad", "sinbadn"
NORWAY_RUNS = "norway-"
SCENARIOS = "tools/harness-scenarios/gts1"
FIVE_BALLS, EXTRA_BALL_AWARD = "-s9-off", "-s11-off"
ASSIGNED_CELLS = {1, 2, 3, 10, 14, 20, 21, 24, 30, 31, 34, 40, 41, 44, 50, 51, 54, 60, 61, 70, 71, 74}
TARGETS = {"white": 1, "yellow": 2, "purple": 3, "red": 4}
SPECIAL, EXTRA_BALL, SHOOT_AGAIN, FULL_BONUS = 5, 6, 4, 13
# The lamps each completed bank lights with three balls a game; with five the yellow bank lights one pair.
BANK_LAMPS = {"white": {9, 10, 11}, "yellow": {7, 8, 33, 34}, "purple": {EXTRA_BALL}, "red": {SPECIAL}}
YELLOW_PAIRS = ({33, 34}, {7, 8})
MULTIPLIERS = {2: 22, 3: 20, 4: 21, 5: 19}
MULTIPLIER_CHAIN = ("white", "yellow", "purple")
ADVANCE = (14, 15, 16, 17, 18)
BONUS = tuple(range(23, 33))
# Lamps with no load that the ROM lights outside its self test: the flag of a bonus above 10,000, and
# all of them once the probe of unfitted cells has closed number 62.
UNFITTED_LAMPS, LAMP_CELL, LAMP_CELL_RUN = {12, 13, 35, 36}, 62, "unwired-d"


def base(name: str) -> str:
	return name.removeprefix(NORWAY_RUNS).removesuffix(FIVE_BALLS).removesuffix(EXTRA_BALL_AWARD)


def both(name: str) -> tuple[str, str]:
	return name, name + FIVE_BALLS


def norway(name: str) -> tuple[str, str]:
	return name, NORWAY_RUNS + name


def shots() -> list[tuple[str, int]]:
	"""The unlit value of every scoring switch, in the order of the gameplay scenario."""
	return [("10-point contact", 10), ("pop bumper", 100), ("swinging target", 100), ("rollover button", 100), ("left yellow rollover", 500), ("right yellow rollover", 500),
		("white rollover or target", 100), ("red rollover", 5000), ("purple rollover", 1000)]


def scoring() -> list[tuple[str, str, str, int, str, str]]:
	claims: list[tuple[str, str, str, int, str, str]] = []
	for run in (name for game in norway("gameplay") for name in both(game)):
		five, before = run.endswith(FIVE_BALLS), "ball leaves outhole"
		for index, (shot, points) in enumerate(shots()):
			advance = {2: ("15", "14"), 3: ("16", "15")}.get(index, ("", ""))
			claims.append((run, before, f"{shot} unlit", 10 if five and advance[0] else points, *advance))
			before = f"{shot} unlit"
		small = 500 if five else 3000
		for target, points, on, off in (("white target", small, "9 10 11 22 24", "23"), ("yellow target 1", small, "25", "24"), ("purple target 1", small, "26", "25"), ("red target 1", 3000, "27", "26")):
			claims.append((run, before, f"{target} drops", points, on, off))
			before = f"{target} drops"
		claims.append((run, before, "ball 1 in outhole", 10000, "", "27"))
	for run in both("white-and-yellow"):
		five = run.endswith(FIVE_BALLS)
		claims += [(run, "white target drops", "white rollover lit", 1000, "", ""), (run, "white rollover lit", "white rollover lit again", 1000, "", ""),
			(run, "yellow target 1 drops", "yellow target 2 drops", 500 if five else 3000, "20 26 33 34" if five else "7 8 20 26 33 34", "22 25"),
			(run, "yellow target 2 drops", "left yellow rollover", 500 if five else 5000, "", ""), (run, "left yellow rollover", "right yellow rollover", 5000, "", ""),
			(run, "right yellow rollover", "pop bumper", 100, "7 8" if five else "", "33 34" if five else ""), (run, "pop bumper", "left yellow rollover after the bumper", 5000, "", ""),
			(run, "left yellow rollover after the bumper", "right yellow rollover after the bumper", 500 if five else 5000, "", ""),
			(run, "right yellow rollover after the bumper", "ball 1 in outhole", 12000, "", "26"),
			(run, "ball 2 leaves outhole", "white rollover on ball 2", 100, "", ""), (run, "white rollover on ball 2", "left yellow rollover on ball 2", 500, "", "")]
	for run in ("special", "special" + FIVE_BALLS, "special" + EXTRA_BALL_AWARD):
		claims += [(run, "red target 4 drops", "red rollover lit", 5000, "4" if run.endswith(EXTRA_BALL_AWARD) else "", "5"), (run, "red rollover lit", "red rollover again", 5000, "", ""),
			(run, "again red target 3 drops", "again red target 4 drops", 3000, "31", "30"), (run, "again red target 4 drops", "red rollover after the second bank", 5000, "", ""),
			(run, "ball 2 red target 3 drops", "ball 2 red target 4 drops", 3000, "5 27", "26")]
	for run in (NORWAY_RUNS + "special", NORWAY_RUNS + "special" + EXTRA_BALL_AWARD):
		claims += [(run, "red target 4 drops", "red rollover lit", 50000, "", ""), (run, "red rollover lit", "red rollover again", 50000, "", ""),
			(run, "again red target 4 drops", "red rollover after the second bank", 50000, "", ""), (run, "ball 1 in outhole", "ball 2 leaves outhole", 0, "23", "5")]
	for run in ("extra-ball", "extra-ball" + FIVE_BALLS, "extra-ball" + EXTRA_BALL_AWARD):
		claims += [(run, "purple target 3 drops", "purple rollover lit", 1000, "4", "6"), (run, "purple rollover lit", "purple rollover again", 1000, "", ""),
			(run, "again purple target 3 drops", "purple rollover after the second bank", 1000, "", ""), (run, "ball 1 in outhole", "10-point contact after the outhole", 10, "23", "4")]
	for run in (NORWAY_RUNS + "extra-ball", NORWAY_RUNS + "extra-ball" + EXTRA_BALL_AWARD):
		claims += [(run, "purple target 3 drops", "purple rollover lit", 50000, "", ""), (run, "purple rollover lit", "purple rollover again", 50000, "", ""),
			(run, "again purple target 3 drops", "purple rollover after the second bank", 50000, "", "")]
	claims += [("second-set", "all targets raised", "again white target drops", 3000, "24", "23"), ("second-set", "again yellow target 2 drops", "ball 1 in outhole", 20000, "", "26"),
		("second-set" + FIVE_BALLS, "all targets raised", "again white target drops", 500, "22 24", "23"), ("second-set" + FIVE_BALLS, "again yellow target 2 drops", "ball 1 in outhole", 12000, "", "26"),
		("target-twice", "white target raised", "again white target drops", 3000, "25", "24"), ("target-twice", "yellow target 1 raised", "again yellow target 1 drops", 3000, "27", "26"),
		("target-twice", "again yellow target 1 drops", "yellow target 2 drops", 3000, "7 8 20 28 33 34", "22 27")]
	return claims


def bonus_lit(lit: set[int]) -> int:
	"""The bonus in thousands: one lamp up to 10,000, then the 10,000 lamp with a second one."""
	shown = {BONUS.index(lamp) + 1 for lamp in lit & set(BONUS)}
	return sum(shown)


def check_orders(runs: dict[str, dict[str, Any]]) -> str:
	"""Only white, then white and yellow, then white, yellow and purple raise the multiplier, however the banks fall."""
	verdicts = []
	for name in sorted(name for name in runs if name.startswith("order-")):
		run, five = runs[name], name.endswith(FIVE_BALLS)
		order = [{"w": "white", "y": "yellow", "p": "purple", "r": "red"}[letter] for letter in base(name).removeprefix("order-")]
		done, dropped, previous, steps = set(), 0, "ball leaves outhole", []
		for bank in order:
			last = f"{bank} target{'' if bank == 'white' else f' {TARGETS[bank]}'} drops"
			gained = score(run, last) - score(run, previous)
			done.add(bank)
			dropped += TARGETS[bank]
			points = TARGETS[bank] * (3000 if bank == "red" or not five else 500)
			lit = lamps(run, last)
			if dropped < 10:
				chain = 1
				while chain <= len(MULTIPLIER_CHAIN) and MULTIPLIER_CHAIN[chain - 1] in done:
					chain += 1
				require(lit & set(MULTIPLIERS.values()) == ({MULTIPLIERS[chain]} if chain > 1 else set()), f"{name}: multiplier after {bank}")
				require(gained == points and bonus_lit(lit) == dropped + 1, f"{name}: score or bonus after {bank}")
				steps.append(f"{bank} {chain}X")
			else:
				require(gained == points + 5 * 11 * 1000, f"{name}: the last bank scores {gained}")
				require(bonus_lit(lit) == 1, f"{name}: the bonus does not start again")
				require(lit & set(MULTIPLIERS.values()) == (set() if five else {MULTIPLIERS[5]}), f"{name}: multiplier after the last bank")
				require(all(pulses(run, last, range(number, number + 1)) for number in (6, 7, 8)), f"{name}: a bank is not reset")
				steps.append(f"{bank} 5X")
			expected = set().union(*(BANK_LAMPS[done_bank] for done_bank in done if done_bank != "yellow" or not five))
			require(expected <= lit, f"{name}: feature lamps after {bank}")
			require("yellow" not in done or not five or (lit & {7, 8, 33, 34}) in YELLOW_PAIRS, f"{name}: yellow lamps after {bank}")
			previous = last
		home = score(run, "ball 1 in outhole") - score(run, "10-point contact")
		require(home == (1000 if five else 5000), f"{name}: the new bonus pays {home}")
		require(not {5, 6, 7, 8, 9, 10, 11, 19, 33, 34} & lamps(run, "ball 2 leaves outhole"), f"{name}: a feature survives the ball change")
		verdicts.append(f"{name.removeprefix('order-')}: " + ", ".join(steps))
	require(len(verdicts) == 6, "order runs are missing")
	return "Multiplier after each completed bank: " + "; ".join(verdicts) + "."


def check_no_early_reset(runs: dict[str, dict[str, Any]]) -> int:
	"""Solenoids 6, 7 and 8 fire together, on the last of the ten targets or when a ball is served."""
	seen = 0
	for name, run in runs.items():
		if name.endswith("service") or name == LAMP_CELL_RUN or name.startswith("switch-test-"):
			continue
		dropped = 0
		for step in run["steps"]:
			fired = {entry["number"] for entry in step["transitions"]["solenoids"] if entry["number"] in (6, 7, 8) and any(entry["states"])}
			label = title(step["label"])
			dropped += label.endswith(" drops")
			last = name.startswith(("order-", "second-set")) and label.endswith(" drops") and dropped % 10 == 0
			require(fired or not last, f"{name}: no bank is reset at {label}")
			if fired:
				require(fired == {6, 7, 8}, f"{name}: {label} resets only {sorted(fired)}")
				require(last or "leaves outhole" in label or "replay button" in label or label == "later", f"{name}: banks reset at {label}")
				seen += 1
	return seen


def check_advance(runs: dict[str, dict[str, Any]]) -> None:
	for name in both("advance"):
		run, small, before = runs[name], 10 if name.endswith(FIVE_BALLS) else 100, "ball leaves outhole"
		for step in range(1, 13):
			label = f"advance {step}"
			require(score(run, label) - score(run, before) == (1000 if step % 5 == 0 else small), f"{name}: {label}")
			require(lamps(run, label) & set(ADVANCE) == {ADVANCE[step % 5]} and bonus_lit(lamps(run, label)) == 1 + step // 5, f"{name}: lamps after {label}")
			before = label
		require(score(run, "ball 1 in outhole") - score(run, before) == 3000 and lamps(run, "ball 2 leaves outhole") & set(ADVANCE) == {ADVANCE[0]}, f"{name}: end of the ball")
	run = runs["bonus-maximum"]
	require(bonus_lit(lamps(run, "red target 4 drops")) == 10 and FULL_BONUS not in lamps(run, "red target 4 drops"), "ten thousand bonus")
	for step in range(1, 36):
		lit = lamps(run, f"advance {step}")
		require(bonus_lit(lit) == min(15, 10 + step // 5) and (FULL_BONUS in lit) == (step >= 5), f"bonus-maximum: advance {step}")
	require(score(run, "advance 35") - score(run, "advance 34") == 1000 and score(run, "ball 1 in outhole") - score(run, "settled") == 15000, "the bonus does not stop at 15,000")


def check_alternation(runs: dict[str, dict[str, Any]]) -> None:
	"""With five balls each pop bumper hit moves the lit yellow pair and switches the special off or on; with three nothing moves."""
	for name in both("pop-bumper-alternation"):
		run, five = runs[name], name.endswith(FIVE_BALLS)
		pair, special, spent = 0, True, False
		labels = [label for label in snapshots(run) if label.startswith("shot ")]
		require(len(labels) == 10, f"{name}: shots")
		for label in labels:
			if five and label.endswith("pop bumper"):
				pair, special = 1 - pair, not special
			if label.endswith("red rollover"):
				require(credit(run, label) == 1, f"{name}: {label} pays")
				spent = True
			lit = lamps(run, label)
			require(lit & {7, 8, 33, 34} == (YELLOW_PAIRS[pair] if five else {7, 8, 33, 34}), f"{name}: yellow lamps at {label}")
			require((SPECIAL in lit) == (special and not spent), f"{name}: special lamp at {label}")


def check_features(runs: dict[str, dict[str, Any]]) -> None:
	for name in ("special", "special" + FIVE_BALLS):
		run = runs[name]
		require(credit(run, "red target 4 drops") == 0 and credit(run, "red rollover lit") == 1 and pulses(run, "red rollover lit", range(2, 3)) == 1, f"{name}: the special is not a replay with a knock")
		require((credit(run, "red rollover after the second bank"), ball(run, "ball 2 leaves outhole"), credit(run, "red rollover on ball 2")) == (1, "2", 2), f"{name}: later specials")
	run = runs["special" + EXTRA_BALL_AWARD]
	require(credit(run, "red rollover lit") == 0 and ball(run, "ball 2 leaves outhole") == "1" and SHOOT_AGAIN not in lamps(run, "10-point contact on ball 2"), "S11 off: the special is not an extra ball")
	for name in ("extra-ball", "extra-ball" + FIVE_BALLS, "extra-ball" + EXTRA_BALL_AWARD):
		run = runs[name]
		require(ball(run, "settled") == "1" and SHOOT_AGAIN in lamps(run, "settled") and credit(run, "purple rollover lit") == 0, f"{name}: the ball is not shot again")
	for name in (NORWAY_RUNS + "special", NORWAY_RUNS + "special" + EXTRA_BALL_AWARD, NORWAY_RUNS + "extra-ball", NORWAY_RUNS + "extra-ball" + EXTRA_BALL_AWARD):
		run = runs[name]
		require(all(SHOOT_AGAIN not in entry["active_lamps"] for entry in run["snapshots"]) and not any(credit(run, label) for label in snapshots(run) if label != "replay button starts game"), f"{name}: an award other than points")
		require(ball(run, "10-point contact after the outhole" if "extra" in name else "10-point contact on ball 2") == "2", f"{name}: the next ball is not ball 2")
	run = runs["no-ball-home"]
	require(ball(run, "ball leaves outhole again") == "1", "a ball without a score counts")
	run = runs["two-player"]
	require([displays(snapshots(run)["10-point contact, player 2"])[index].strip() for index in (0, 1)] == ["1100", "110"], "the players do not alternate")
	run = runs["replay-button-after-score"]
	require(ball(run, "later") == "1" and credit(run, "later") == credit(run, "10-point contact") - 1 + 3 and not displays(snapshots(run)["later"])[1].strip(), "the replay button after a score does not start a new game")
	run = runs["replay-button-on-ball-2"]
	require((ball(run, "10-point contact on ball 2"), ball(run, "replay button on ball 2")) == ("2", "1") and score(run, "replay button on ball 2") == 0, "the replay button on ball 2 does not start a new game")


def check_options(runs: dict[str, dict[str, Any]]) -> None:
	tones, default = range(3, 6), runs["option-flags-default"]
	for switch, label in ((14, "replay button starts game"), (20, "pop bumper on ball 1"), (23, "coin chute 1")):
		require(pulses(default, label, tones) > 0 and pulses(runs[f"option-flags-s{switch}-off"], label, tones) == 0, f"S{switch} does not silence {label}")
	require(ball(default, "game over") != "" and ball(runs["option-flags-s10-off"], "game over") == "", "S10 does not control the match number")
	require(displays(snapshots(runs["option-flags-s13-off"])["coin chute 1"])[5] == "", "S13 does not hide the credits")
	for prefix in ("", NORWAY_RUNS):
		system1.check_high_score_award({name: credit(runs[prefix + name], "game over") for name in ("option-flags-default", "option-flags-s21-off", "option-flags-s22-off")})
	for (first, second), limit in {("off", "off"): 5, ("off", "on"): 8, ("on", "off"): 10, ("on", "on"): 15}.items():
		require(credit(runs[f"option-credit-limit-s17-{first}-s18-{second}"], "coin 20") == limit, f"credit limit with S17 {first} and S18 {second}")
	require(system1.credits_after_coins(runs["option-coins-s1-on-s19-off"]) == [1, 2, 3, 4], "S19 off: chute 2 follows chute 1")
	require(system1.credits_after_coins(runs["option-coins-s1-on-s19-on"]) == [9, 15, 15, 15], "S19 on: chute 2 does not follow chute 1")


def check_outputs_in_play(runs: dict[str, dict[str, Any]]) -> None:
	"""Outside the self test no output without a load comes on, except lamp 13 with a bonus above 10,000 and what the probe of cell 62 lights."""
	solenoids, bonus_runs = {*range(1, 9), 17, *range(45, 49)}, {"bonus-maximum", *(name for name in runs if name.startswith(("order-", "second-set")))}
	for name, run in runs.items():
		if name.endswith("service") or name.startswith("switch-test-"):
			continue
		probed, strays = False, set()
		for event in run["events"]:
			probed |= event["event"] == "switch" and event["number"] == LAMP_CELL
			if event["event"] == "solenoid" and event["state"]:
				require(event["number"] in solenoids, f"{name}: unexpected solenoid {event['number']}")
			elif event["event"] == "lamp" and event["state"] and (event["number"] > 34 or event["number"] in UNFITTED_LAMPS):
				require(name in bonus_runs and event["number"] == FULL_BONUS or name == LAMP_CELL_RUN and probed and event["number"] in UNFITTED_LAMPS, f"{name}: unexpected lamp {event['number']}")
				strays.add(event["number"])
		expected = {FULL_BONUS} if name in bonus_runs else UNFITTED_LAMPS if name == LAMP_CELL_RUN else set()
		require(strays == expected, f"{name}: lamps without a load {sorted(strays)}")


def slam(events: list[dict[str, Any]]) -> str:
	"""An open slam contact ends the game after three knocks."""
	later = [event for event in events if event["event"] in ("switch", "lamp", "solenoid")]
	opened = next(event["time_s"] for event in later if event["event"] == "switch" and event["number"] == 76 and event["state"])
	ended = next(event["time_s"] for event in later if event["event"] == "lamp" and event["number"] == 1 and not event["state"] and event["time_s"] > opened)
	knocks = [event["time_s"] - opened for event in later if event["event"] == "solenoid" and event["number"] == 2 and event["state"] and event["time_s"] > opened]
	require(len(knocks) == 3 and abs(ended - opened - 1.4) <= 0.05 and max(knocks) < ended - opened, "the slam does not end the game with three knocks and after 1.4 s")
	return f" After the slam contact opens, solenoid 2 pulses {len(knocks)} times and lamp 1 goes off {ended - opened:.2f} s later."


def derive(runtime_root: Path) -> dict[str, Any]:
	seed = load_json(SEED)
	require(check_manifest(runtime_root, GAME) == seed["manifest_sha256"], "retained run folder differs from its pinned manifest")
	raw, loaded, observed, named_cells, coin_tables = [], {}, {}, set(), {1: {}, 2: {}}
	lamps_seen, displays_seen, sequences = set(), set(), {}
	for name, info in seed["runs"].items():
		game = NORWAY if name.startswith(NORWAY_RUNS) else GAME
		path = runtime_root / name / "run.json"
		require(path.is_file() and digest(path) == info["sha256"], f"missing or changed run: {path}")
		run = loaded[name] = load_json(path)
		scenario = ROOT / SCENARIOS / f"{game}-{info['scenario']}.json"
		require(run["failure"] is None and run["game"] == game and run["handle_mechanics"] == 0, f"unusable run: {name}")
		require(run["library_sha256"] == seed["emulator"]["sha256"], f"wrong emulator: {name}")
		require(run["scenario"]["sha256"] == digest(scenario), f"scenario drift: {name}")
		initial = "New empty state directory; no inherited NVRAM, so the emulator's default option switches apply."
		if "option_bytes" in info:
			state = (runtime_root / name / f"state/nvram/{game}.nv").read_bytes()
			require(len(state) == 302 and list(state[-6:-3]) == info["option_bytes"], f"option switches were not applied: {name}")
			initial = f"New state directory with a preset NVRAM file made by this recipe, whose 302 bytes have the SHA-256 {hashlib.sha256(system1.preset_nvram(info['option_bytes'])).hexdigest()}: zeros, with the option switches {info['option_bytes']} at offset 296 (S1-S8 in printed order 4,3,2,1,8,7,6,5; then S9-S16; then S17-S24). No copy of the file was kept from before the launch; the one the run left behind holds these option bytes."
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
			if base(name) == "tilt-and-slam":
				note += tilt_release(run["events"]) + slam(run["events"])
			if name == "option-tilt-s12-off":
				note += system1.tilt_ends_game(run["events"])
		observed[name] = {"note": note}
		if base(name) == "service":
			start = snapshots(run)["test button press 14"]["time_s"]
			sequences[name] = observed[name]["ordered_solenoid_on_sequence"] = [event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"] and event["number"] <= 16 and event["time_s"] > start]
	require(named_cells == ASSIGNED_CELLS, f"cells the switch test named: {sorted(named_cells ^ ASSIGNED_CELLS)}")
	require(sequences == {name: list(range(1, 13)) for name in norway("service")}, f"service solenoid order: {sequences}")
	require(set(coin_tables[1]) == set(range(16)) and coin_tables[1] == coin_tables[2], "the two chutes price differently")
	for setting, added in system1.COINS_PER_SETTING.items():
		require(coin_tables[1][setting] == system1.expected_credits(added), f"price setting {setting}: {coin_tables[1][setting]}")
	check_scoring(loaded, scoring())
	orders = check_orders(loaded)
	resets = check_no_early_reset(loaded)
	check_advance(loaded)
	check_alternation(loaded)
	check_features(loaded)
	check_options(loaded)
	for name in norway("flippers"):
		check_flippers(loaded[name])
	check_outputs_in_play(loaded)
	return {
		"format": "pinmame-machine-evidence", "version": 1,
		"extractor": {"id": Path(__file__).name, "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": seed["emulator"]["revision"],
			"path": f"runtime-evidence/{MACHINE_ID}/manifest.json", "sha256": seed["manifest_sha256"],
			"license": "Locally generated factual observations; ROM and NVRAM files are not redistributed", "quality": "observed", "attribution": "PinMAME contributors and the curator"},
		"driver_ids": [GAME, NORWAY], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": text} for text in (
			seed["rom_note"],
			f"The runs named {NORWAY_RUNS}* load {NORWAY} from the archive with the SHA-256 {seed['norway_rom_archive_sha256']}; all others load {GAME}.",
			"Credits per coin by the option value S1 + 2*S2 + 4*S3 + 8*S4 for chute 1 and S5 + 2*S6 + 4*S7 + 8*S8 for chute 2: " + "; ".join(f"{value}: {system1.describe_price(added)}" for value, added in system1.COINS_PER_SETTING.items()) + ".",
			orders,
			f"Solenoids 6, 7 and 8 fire together in each of the {resets} resets seen in play, either on the last of the ten targets or when a ball is served; completing one bank alone resets nothing.",
			"Host-written switch states are stimulus. Only the lamps, solenoids and displays that changed afterwards are ROM output.",
		)],
		"runtime": {"game": GAME, "rom_archive_sha256": seed["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": seed["emulator"]["sha256"], "built_from_revision": seed["emulator"]["revision"]},
			"raw_runs": raw,
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game <{GAME} or {NORWAY}> --rom-path <working-root>/roms/{MACHINE_ID} --work-dir <new-state-directory> --scenario {SCENARIOS}/<game>-<scenario>.json --output <working-root>/runtime-evidence/{MACHINE_ID}/<run>/run.json",
			"observations": {"lamp_addresses_seen": sorted(lamps_seen), "display_indices_seen": sorted(displays_seen), "ordered_solenoid_on_sequence": sequences["service"],
				"physical_service_solenoid_to_public": {str(number): number for number in sequences["service"] if number <= 8}, "runs": observed}},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True, help="Folder holding one subfolder per retained run")
	parser.add_argument("--check", action="store_true")
	arguments = parser.parse_args()
	payload = canonical_bytes(derive(arguments.runtime_root))
	if arguments.check:
		require(OUTPUT.is_file() and OUTPUT.read_bytes() == payload, "Sinbad compact runtime evidence drift")
	else:
		OUTPUT.parent.mkdir(parents=True, exist_ok=True)
		OUTPUT.write_bytes(payload)
	print("Sinbad runtime evidence verified" if arguments.check else OUTPUT.relative_to(ROOT).as_posix())
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

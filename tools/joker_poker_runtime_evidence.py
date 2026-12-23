"""Derive the compact Joker Poker (Gottlieb 1978, System 1) observations from the retained harness runs.

Every run is pinned by digest, and each rule the knowledge note states from them is checked here, so
the compact evidence cannot be rebuilt from runs that say something else. The readers of a System 1 run
are shared with Count-Down.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

import count_down_runtime_evidence as system1
from build_external_evidence_manifest import check_manifest
from count_down_runtime_evidence import digest, displays, require, snapshots, title
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/gottlieb/joker-poker-1978-runs.json"
OUTPUT = ROOT / "evidence/runtime/gts1/joker-poker-1978.json"
MACHINE_ID = "gottlieb.joker-poker.1978"
GAME = "jokrpokr"
SCENARIOS = "tools/harness-scenarios/gts1"
FIVE_BALLS = "-s9-off"
# An unfitted position whose closure makes the ROM light most lamps, among them three that have no load.
LAMP_CELL = 62
CELL_62_LAMPS = {5, 6, 7}
CELL_62_RUN = "unwired-a"
ASSIGNED_CELLS = {1, 2, 3, *range(10, 14), *range(20, 24), *range(30, 34), *range(40, 45), *range(50, 55)}
# Rank bonus lamps, in the order in which a game of five balls spots them, and the flag beside each.
RANK_LAMPS = {"ten": 12, "jacks": 11, "queens": 9, "kings": 10, "aces": 8}
RANK_FLAGS = {"ten": 33, "jacks": 32, "queens": 31, "kings": 30, "aces": 29}
SPOTTED = {3: ("ten", "queens", "aces"), 5: ("ten", "jacks", "queens", "kings", "aces")}
BONUS = {"ten": 1000, "jacks": 2000, "queens": 3000, "kings": 4000, "aces": 5000}
SPECIAL, EXTRA_BALL, FIVE_TIMES, SHOOT_AGAIN = 19, 20, 28, 4
# (run, step before, step after, points, lamps that came on, lamps that went out)
SCORING = [
	("gameplay", "ball leaves outhole", "10-point contact", 10, "", ""),
	("gameplay", "10-point contact", "pop bumper", 1000, "", ""),
	("gameplay-s9-off", "10-point contact", "pop bumper", 100, "", ""),
	*((run, before, after, points, on, off) for run in ("gameplay", "gameplay-s9-off") for before, after, points, on, off in (
		("pop bumper", "extra ball target unlit", 500, "", ""), ("extra ball target unlit", "special rollover unlit", 500, "", ""),
		("special rollover unlit", "A lane lit", 5000, "", "23 27"), ("A lane lit", "A lane spent", 500, "", ""),
		("A lane spent", "B lane lit", 5000, "", "21 25 26"), ("B lane lit", "B lane spent", 500, "", ""),
		("B lane spent", "king 1 drops", 500, "", ""), ("king 1 raised", "queen 1 drops", 500, "", ""), ("queen 2 drops", "queen 3 drops", 5500, "9", ""),
		("queens raised", "again queen 1 drops", 5000, "", ""), ("again queen 2 drops", "again queen 3 drops", 10000, "", ""))),
	("ten-and-jacks", "ball leaves outhole", "ball 1 ten drops", 5000, "28", ""),
	("ten-and-jacks", "ball 1 jack 1 drops", "ball 1 jack 2 drops", 5500, "11", ""),
	("ten-and-jacks", "ball 1 ten-jacks raised", "ball 1 in outhole", 15000, "", ""),
	("ten-and-jacks", "ball 2 jack 1 drops", "ball 2 jack 2 drops", 500, "11", ""),
	("ten-and-jacks", "ball 2 jack 2 drops", "ball 2 ten drops", 5500, "12", ""),
	("sequence", "ace 3 drops", "ace 4 drops", 5500, "8 19 20", ""),
	("sequence", "aces raised", "ball 1 in outhole", 15000, "", ""),
	("sequence-without-spotted", "queen 2 drops", "queen 3 drops", 10000, "28", ""),
	("sequence-without-spotted", "queens raised", "ball 2 in outhole", 75000, "", ""),
	("sequence-without-spotted-s9-off", "jack 1 drops", "jack 2 drops", 10000, "28", ""),
	("sequence-without-spotted-s9-off", "queens raised", "ball 2 in outhole", 75000, "", ""),
	("aces-awards", "aces raised", "extra ball target lit", 500, "4", "20"),
	("aces-awards", "extra ball target lit", "special rollover lit", 500, "", "19"),
	("aces-awards", "again ace 3 drops", "again ace 4 drops", 10000, "", ""),
	("lane-awards", "B lane lit", "C lane lit", 5000, "19 20", "22 24"),
	("lane-awards", "B lane spent", "C lane spent", 500, "", ""),
	("lane-awards", "B lane on the extra ball", "C lane on the extra ball", 5000, "19 20", "22 24"),
	("lane-awards-s9-off", "B lane lit", "C lane lit", 5000, "20", "22 24"),
]


def score(run: dict[str, Any], label: str) -> int:
	"""Player 1's score. A fresh ball shows it flashing; the one blank reading used is the start of a game."""
	entry = snapshots(run)[label]
	shown = displays(entry)[0].strip()
	require(bool(shown) or label == "ball leaves outhole", f"{label}: the score is not on display")
	return int(shown or 0)


def lamps(run: dict[str, Any], label: str) -> set[int]:
	return set(snapshots(run)[label]["active_lamps"])


def credit(run: dict[str, Any], label: str) -> int:
	return int(displays(snapshots(run)[label])[5].strip() or 0)


def ball(run: dict[str, Any], label: str) -> str:
	return displays(snapshots(run)[label])[4].strip()


def check_scoring(runs: dict[str, dict[str, Any]], claims: list[tuple[str, str, str, int, str, str]] = SCORING) -> None:
	for name, before, after, points, on, off in claims:
		run = runs[name]
		gained = score(run, after) - score(run, before)
		require(gained == points, f"{name}: {after} scores {gained}, not {points}")
		first, second = lamps(run, before), lamps(run, after)
		require(second - first == set(map(int, on.split())), f"{name}: {after} lights {sorted(second - first)}")
		require(first - second == set(map(int, off.split())), f"{name}: {after} puts out {sorted(first - second)}")


def check_spotted(runs: dict[str, dict[str, Any]]) -> None:
	"""Each ball starts with one rank's lamp lit, and only completing that rank lights 5X."""
	for name, balls in (("spotted-ranks", 3), ("spotted-ranks" + FIVE_BALLS, 5)):
		for number, rank in enumerate(SPOTTED[balls], 1):
			lit = lamps(runs[name], f"ball {number} contact")
			require(lit & set(RANK_LAMPS.values()) == {RANK_LAMPS[rank]}, f"{name}: ball {number} spots {sorted(lit)}")
			require(lit & set(RANK_FLAGS.values()) == {RANK_FLAGS[rank]}, f"{name}: ball {number} sets the wrong flag")
	last = {"ten": "ten drops", "jacks": "jack 2 drops", "queens": "queen 3 drops", "kings": "king 4 drops", "aces": "ace 4 drops"}
	for name, balls in (("spotted-groups-3-balls", 3), ("spotted-groups-5-balls", 5)):
		for number, rank in enumerate(SPOTTED[balls], 1):
			label = f"ball {number} {last[rank]}"
			require(FIVE_TIMES in lamps(runs[name], label), f"{name}: completing the {rank} on ball {number} does not light 5X")
			if number < balls:
				before = score(runs[name], label)
				gained = score(runs[name], f"ball {number} in outhole") - before
				require(gained == 5 * BONUS[rank], f"{name}: ball {number} counts out {gained}")
	run = runs["sequence"]
	require(set(RANK_LAMPS.values()) <= lamps(run, "ace 4 drops") and FIVE_TIMES not in lamps(run, "ace 4 drops"), "sequence: 5X without the spotted rank")
	for name in ("sequence-without-spotted", "sequence-without-spotted" + FIVE_BALLS):
		labels = [label for label in snapshots(runs[name]) if label.endswith(" drops")]
		first = next(label for label in labels if FIVE_TIMES in lamps(runs[name], label))
		require(first == ("jack 2 drops" if name.endswith(FIVE_BALLS) else "queen 3 drops"), f"{name}: 5X lights at {first}")


def check_groups(runs: dict[str, dict[str, Any]]) -> str:
	"""Five balls: aces or lanes light the extra ball; the special needs the kings as well."""
	verdicts = []
	for name in sorted(name for name in runs if name.startswith("groups-")):
		done = name.removeprefix("groups-")
		label = list(snapshots(runs[name]))[-2]
		lit = lamps(runs[name], label)
		aces_or_lanes = "aces" in done or "lanes" in done
		require((EXTRA_BALL in lit) == aces_or_lanes, f"{name}: extra-ball lamp")
		require((SPECIAL in lit) == (aces_or_lanes and "kings" in done), f"{name}: special lamp")
		require(credit(runs[name], "special rollover") == (1 if SPECIAL in lit else 0), f"{name}: special award")
		verdicts.append(f"{done}: {'extra ball' if EXTRA_BALL in lit else 'none'}{' and special' if SPECIAL in lit else ''}")
	require(len(verdicts) == 11, "group runs are missing")
	return "Awards lit with five balls a game after completing: " + "; ".join(verdicts) + "."


def check_features(runs: dict[str, dict[str, Any]]) -> None:
	run = runs["aces-awards"]
	require(credit(run, "special rollover lit") == 1 and credit(run, "extra ball target lit") == 0, "the special does not add a credit")
	require(not {SPECIAL, EXTRA_BALL} & lamps(run, "again ace 4 drops"), "a second ace bank lights the awards again")
	require({EXTRA_BALL, SPECIAL} & lamps(runs["aces-awards" + FIVE_BALLS], "ace 4 drops") == {EXTRA_BALL}, "five balls: aces light more than the extra ball")
	run = runs["partial-features"]
	require({SPECIAL, EXTRA_BALL, RANK_LAMPS["kings"]} <= lamps(run, "king 4 drops"), "partial-features: lamps before the ball change")
	require(not {SPECIAL, EXTRA_BALL, RANK_LAMPS["kings"]} & lamps(run, "ball 2 leaves outhole"), "features survive the ball change")
	require(set(range(21, 28)) <= lamps(run, "ball 2 leaves outhole"), "the lanes are not lit afresh")
	run = runs["lane-awards"]
	require(ball(run, "A lane on the extra ball") == "1" and SHOOT_AGAIN not in lamps(run, "A lane on the extra ball"), "the extra ball is not replayed as the same ball")
	run = runs["no-ball-home"]
	require(ball(run, "ball leaves outhole again") == "1", "a ball without a score counts")
	run = runs["two-player"]
	require([displays(snapshots(run)["10-point contact, player 2"])[index].strip() for index in (0, 1)] == ["2000", "1010"], "the players do not alternate")
	run = runs["replay-button-after-score"]
	require(ball(run, "later") == "1" and credit(run, "later") == credit(run, "10-point contact") - 1 + 3 and not displays(snapshots(run)["later"])[1].strip(), "the replay button after a score does not start a new game")
	run = runs["replay-button-on-ball-2"]
	require((ball(run, "10-point contact on ball 2"), ball(run, "later")) == ("2", "1") and score(run, "later") == 0, "the replay button on ball 2 does not start a new game")


def check_flippers(run: dict[str, Any]) -> None:
	"""PinMAME answers the cabinet buttons only while a game is on and not tilted."""
	labels = [title(step["label"]) for step in run["steps"]]
	require(len(labels) == len(set(labels)), "flippers: a step label repeats")
	fired = {title(step["label"]): {entry["number"] for entry in step["transitions"]["solenoids"] if entry["number"] >= 45 and 1 in entry["states"]} for step in run["steps"]}
	expected = {"left flipper button": {47, 48}, "right flipper button": {45, 46}, "left flipper button on ball 2": {47, 48}}
	silent = {"left flipper button before the game", "right flipper button before the game", "left flipper button while tilted", "right flipper button while tilted"}
	require(expected.keys() | silent <= fired.keys(), "flippers: a button press is missing")
	for label, solenoids in fired.items():
		require(solenoids == expected.get(label, set()), f"flippers: {label} raises {sorted(solenoids)}")


def check_outputs_in_play(runs: dict[str, dict[str, Any]]) -> None:
	"""Outside the self test the ROM raises no output without a load, except the flags of the spotted rank and three lamps while the probe of unfitted cells holds number 62 closed."""
	known = {"lamp": {*range(1, 5), *range(8, 34)}, "solenoid": {*range(1, 9), 17, *range(45, 49)}}
	for name, run in runs.items():
		if name == "service" or name.startswith("switch-test-"):
			continue
		held, closures, strays = False, [], set()
		steps = {step["step"] for step in run.get("steps", []) if title(step["label"]) == f"unwired cell {LAMP_CELL}"}
		for event in run["events"]:
			if event["event"] == "switch" and event["number"] == LAMP_CELL:
				held = bool(event["state"])
				closures.append(held)
				require(name != CELL_62_RUN or steps == {event["step"]}, f"{name}: cell {LAMP_CELL} moves outside its own step")
			elif event["event"] in known and event["state"]:
				if name == CELL_62_RUN and held and event["event"] == "lamp" and event["number"] in CELL_62_LAMPS:
					strays.add(event["number"])
				else:
					require(event["number"] in known[event["event"]], f"{name}: unexpected {event['event']} {event['number']}")
		require(strays == (CELL_62_LAMPS if name == CELL_62_RUN else set()), f"{name}: cell {LAMP_CELL} raised {sorted(strays)}")
		require(name != CELL_62_RUN or closures == [True, False], f"{name}: cell {LAMP_CELL} raised its lamps in more than one pulse")


def check_kings_supply(runs: dict[str, dict[str, Any]]) -> tuple[int, dict[str, float]]:
	"""Lamp output 17 fires the kings' reset only while relay Q is on and relay T is off, and keeps both so to its end.

	Returns the number of pulses seen whole and, per run that ends with the output on, the seconds it had been on.
	"""
	whole, unfinished = 0, {}
	for name, run in runs.items():
		on: set[int] = set()
		for event in run["events"]:
			if event["event"] != "lamp":
				continue
			whole += event["number"] == 17 and 17 in on and not event["state"]
			(on.add if event["state"] else on.discard)(event["number"])
			if event["number"] == 17:
				since = event["time_s"]
			require(17 not in on or 1 in on and 2 not in on, f"{name}: the kings are reset without power")
		if 17 in on:
			unfinished[name] = round(run["events"][-1]["time_s"] - since, 1)
	require(whole > 0, "no reset of the kings is seen whole")
	return whole, unfinished


def pulses(run: dict[str, Any], label: str, addresses: range) -> int:
	step = next(step for step in run["steps"] if title(step["label"]) == label)
	return sum(sum(entry["states"]) for entry in step["transitions"]["solenoids"] if entry["number"] in addresses)


def check_options(runs: dict[str, dict[str, Any]]) -> None:
	tones, base = range(3, 6), runs["option-flags-default"]
	for switch, label in ((14, "replay button starts game"), (20, "pop bumper on ball 1"), (23, "coin chute 1")):
		require(pulses(base, label, tones) > 0 and pulses(runs[f"option-flags-s{switch}-off"], label, tones) == 0, f"S{switch} does not silence {label}")
	require(ball(base, "game over") != "" and ball(runs["option-flags-s10-off"], "game over") == "", "S10 does not control the match number")
	require(displays(snapshots(runs["option-flags-s13-off"])["coin chute 1"])[5] == "", "S13 does not hide the credits")
	system1.check_high_score_award({name: credit(runs[name], "game over") for name in ("option-flags-default", "option-flags-s21-off", "option-flags-s22-off")})
	label = "special rollover lit"
	require((credit(runs["option-award-default"], label), SHOOT_AGAIN in lamps(runs["option-award-default"], label)) == (1, False), "S11 on: the special is not a replay")
	require((credit(runs["option-award-s11-off"], label), SHOOT_AGAIN in lamps(runs["option-award-s11-off"], label)) == (0, True), "S11 off: the special is not an extra ball")
	for (first, second), limit in {("off", "off"): 5, ("off", "on"): 8, ("on", "off"): 10, ("on", "on"): 15}.items():
		require(credit(runs[f"option-credit-limit-s17-{first}-s18-{second}"], "coin 20") == limit, f"credit limit with S17 {first} and S18 {second}")
	require(system1.credits_after_coins(runs["option-coins-s1-on-s19-off"]) == [1, 2, 3, 4], "S19 off: chute 2 follows chute 1")
	require(system1.credits_after_coins(runs["option-coins-s1-on-s19-on"]) == [9, 15, 15, 15], "S19 on: chute 2 does not follow chute 1")


def tilt_release(events: list[dict[str, Any]]) -> str:
	"""T has to stay on while the kicker works on the tilted ball and let go once the outhole opens."""
	def times(kind: str, number: int, state: int) -> list[float]:
		return [event["time_s"] for event in events if event["event"] == kind and event["number"] == number and event["state"] == state]

	tilt = times("switch", 4, 1)[0]
	closed = next(time for time in times("switch", 66, 1) if time > tilt)
	require(any(tilt < time < closed for time in times("lamp", 2, 1)), "lamp 2 does not come on with the tilt")
	opened = next(time for time in times("switch", 66, 0) if time > closed)
	released = next(time for time in times("lamp", 2, 0) if time > tilt)
	raised = min(time for kind, number in (("solenoid", 6), ("solenoid", 7), ("solenoid", 8), ("lamp", 17)) for time in times(kind, number, 1) if time > tilt)
	require(opened < released < raised, "lamp 2 does not go off between the outhole opening and the first bank reset")
	kicks = [time for time in times("solenoid", 1, 1) if closed < time < released]
	require(bool(kicks), "the outhole kicker does not fire while lamp 2 is on")
	return f" Lamp 2 stays on through {len(kicks)} pulses of solenoid 1 and goes off {released - opened:.2f} s after switch 66 opens, {raised - released:.2f} s before the first bank reset."


def derive(runtime_root: Path) -> dict[str, Any]:
	seed = load_json(SEED)
	require(check_manifest(runtime_root, GAME) == seed["manifest_sha256"], "retained run folder differs from its pinned manifest")
	raw, loaded, observed, named_cells, coin_tables = [], {}, {}, set(), {1: {}, 2: {}}
	lamps_seen, displays_seen, service_sequence = set(), set(), []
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
			if name == "tilt-and-slam":
				note += tilt_release(run["events"]) + system1.slam(run["events"])
			if name == "option-tilt-s12-off":
				note += system1.tilt_ends_game(run["events"])
		observed[name] = {"note": note}
		if name == "service":
			start = snapshots(run)["test button press 14"]["time_s"]
			service_sequence = [event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"] and event["number"] <= 16 and event["time_s"] > start]
			observed[name]["ordered_solenoid_on_sequence"] = service_sequence
	require(ASSIGNED_CELLS <= named_cells, f"cells the switch test never named: {sorted(ASSIGNED_CELLS - named_cells)}")
	require(service_sequence == list(range(1, 13)), f"service solenoid order: {service_sequence}")
	require(set(coin_tables[1]) == set(range(16)) and coin_tables[1] == coin_tables[2], "the two chutes price differently")
	for setting, added in system1.COINS_PER_SETTING.items():
		require(coin_tables[1][setting] == system1.expected_credits(added), f"price setting {setting}: {coin_tables[1][setting]}")
	check_scoring(loaded)
	check_spotted(loaded)
	check_features(loaded)
	check_options(loaded)
	check_flippers(loaded["flippers"])
	check_outputs_in_play(loaded)
	whole, unfinished = check_kings_supply(loaded)
	require(set(unfinished) == {CELL_62_RUN}, f"runs that end with lamp output 17 on: {sorted(unfinished)}")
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
			check_groups(loaded),
			f"Lamp output 17 resets the kings in {whole} pulses seen from start to end, each with lamp 1 on and lamp 2 off throughout. The run {CELL_62_RUN} raises it once more, after the host closes the unfitted switch {LAMP_CELL}; it is still on when the recording ends {unfinished[CELL_62_RUN]} s later, so no falling edge was observed.",
			"Host-written switch states are stimulus. Only the lamps, solenoids and displays that changed afterwards are ROM output.",
		)],
		"runtime": {"game": GAME, "rom_archive_sha256": seed["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": seed["emulator"]["sha256"], "built_from_revision": seed["emulator"]["revision"]},
			"raw_runs": raw,
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game {GAME} --rom-path <working-root>/roms/{MACHINE_ID} --work-dir <new-state-directory> --scenario {SCENARIOS}/{GAME}-<scenario>.json --output <working-root>/runtime-evidence/{MACHINE_ID}/<run>/run.json",
			"observations": {"lamp_addresses_seen": sorted(lamps_seen), "display_indices_seen": sorted(displays_seen), "ordered_solenoid_on_sequence": service_sequence,
				"physical_service_solenoid_to_public": {str(number): number for number in service_sequence if number <= 8}, "runs": observed}},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True, help="Folder holding one subfolder per retained run")
	parser.add_argument("--check", action="store_true")
	arguments = parser.parse_args()
	payload = canonical_bytes(derive(arguments.runtime_root))
	if arguments.check:
		require(OUTPUT.is_file() and OUTPUT.read_bytes() == payload, "Joker Poker compact runtime evidence drift")
	else:
		OUTPUT.parent.mkdir(parents=True, exist_ok=True)
		OUTPUT.write_bytes(payload)
	print("Joker Poker runtime evidence verified" if arguments.check else OUTPUT.relative_to(ROOT).as_posix())
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

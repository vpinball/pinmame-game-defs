"""Derive the compact Amazing Spider-Man (Gottlieb 1980, System 80) observations from the retained harness runs.

Every run is pinned by digest. The scoring rules that the knowledge note states are written down here as a small
model of the game, which plays each scenario along with the ROM: after every step its lamps, its score, its credits
and its ball number have to be the ones the ROM shows. The evidence cannot be rebuilt from runs that follow other rules.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from count_down_runtime_evidence import digest, require
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/gottlieb/the-amazing-spider-man-1980-runs.json"
OUTPUT = ROOT / "evidence/runtime/gts80/the-amazing-spider-man-1980.json"
MACHINE_ID = "gottlieb.the-amazing-spider-man.1980"
MANIFEST_NAME = "the-amazing-spider-man"
SCENARIOS = "tools/harness-scenarios/gts80/the-amazing-spider-man-1980"
DRIVERS = ("spidermn", "spiderm7")

DIGITS = {0x00: " ", 0x3F: "0", 0x06: "1", 0x300: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7C: "6", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x67: "9", 0x6F: "9"}
COMMA = 0x80
OUTHOLE, TILT, SLAM = 67, 57, -1
RIGHT_BANK, LEFT_BANK = (0, 10, 20, 30, 40), (1, 11, 21)
# Switch of a hole: its lamp.
HOLES = {2: 12, 12: 13, 22: 14}
TEN, FIFTY, SPINNER, BUMPER, BUTTON, TOP_TARGET, SIDE_TARGET = 32, 42, 60, 72, 50, 70, 71
LANE_A, LANE_B, FROM_A, FROM_B = 31, 41, 51, 61
# The lamps the rules speak of: 12 to 51 on the playfield. Lamp 3 flashes and is followed by the ball number instead.
RULE_LAMPS = range(12, 52)
# Runs that another check reads, or whose end lies outside the model.
OTHER_RUNS = ("service", "bookkeeping", "slam", "flippers", "no-score", "coins", "attract", "players", "tilt-ends-game")


def title(label: str) -> str:
	"""A step's label without its running number."""
	return label.split(" ", 1)[1]


def snapshots(run: dict[str, Any]) -> dict[str, dict[str, Any]]:
	return {title(entry["label"]): entry for entry in run["snapshots"] if entry["label"][:3].isdigit()}


def display(entry: dict[str, Any], *indexes: int) -> str:
	"""The digits in some display windows, side by side. A question mark stands for a pattern caught between two digits."""
	shown = {item["index"]: item.get("segments", []) for item in entry["displays"]}
	return "".join(DIGITS.get(value & ~COMMA if value != COMMA else value, "?") for index in indexes for value in shown.get(index, [])).strip()


def credits(entry: dict[str, Any]) -> str:
	return display(entry, 4, 5)


def pulses(run: dict[str, Any], label: str) -> dict[int, int]:
	"""How often each solenoid came on during a step."""
	step = next(step for step in run["steps"] if title(step["label"]) == label)
	return {entry["number"]: sum(entry["states"]) for entry in step["transitions"]["solenoids"] if any(entry["states"])}


def option(options: list[int], number: int) -> bool:
	return bool(options[(number - 1) // 8] >> (number - 1) % 8 & 1)


class Game:
	"""One player's game as the rules have it."""

	def __init__(self, options: list[int]) -> None:
		self.five = not option(options, 17)
		self.novelty = option(options, 20)
		self.special_is_extra_ball = option(options, 21) or option(options, 22)
		self.highest = 20 if self.five else 29
		self.score, self.ball, self.replays = 0, 1, 0
		# Kept from ball to ball: the lit places of the right bank, the holes not yet made, and the rollover button.
		self.spots, self.holes, self.bumpers_lit = {0}, set(HOLES.values()), False
		self.extra_ball = False
		self.new_ball()

	def new_ball(self) -> None:
		self.bonus, self.multiplier = 1, 1
		self.collect = self.multi_bonus = self.advance = self.special = self.spinner_lit = self.left_extra_ball = False
		self.extra_ball_given = self.blink = False
		self.lanes, self.top_hits, self.down = {LANE_A, LANE_B}, 0, set()

	def add_bonus(self, steps: int) -> None:
		self.bonus = min(self.highest, self.bonus + steps)
		self.collect |= self.bonus >= 20

	def advance_multiplier(self) -> None:
		self.multiplier = min(5, self.multiplier + 1)

	def give_extra_ball(self) -> None:
		if not self.extra_ball_given:
			self.extra_ball = self.extra_ball_given = True

	def right_extra_ball(self) -> bool:
		return not self.lanes and 2 in self.spots and not self.extra_ball_given

	def left_extra_ball_lit(self) -> bool:
		# With five balls a game the pop bumpers turn it off and on again.
		return self.left_extra_ball and not (self.five and self.blink)

	def close(self, switch: int) -> None:
		if switch in (TEN, FIFTY):
			self.score += 10 if switch == TEN else 50
		elif switch == SPINNER:
			self.score += 1000 if self.spinner_lit else 100
			self.add_bonus(int(self.spinner_lit))
		elif switch == BUMPER:
			self.score += 1000 if self.bumpers_lit else 100
			self.spots = {(place + 1) % 5 for place in self.spots}
			self.blink = not self.blink
		elif switch == BUTTON:
			self.score += 100 if self.bumpers_lit else 1000
			self.bumpers_lit = True
		elif switch == TOP_TARGET:
			self.score += 500
			self.top_hits += 1
			self.multi_bonus |= self.top_hits == 1
			self.advance |= self.top_hits == 2
			self.special |= self.top_hits == 3
		elif switch == SIDE_TARGET:
			self.score += 5000 if self.special else 500
			if self.special:
				self.special = False
				if self.novelty:
					self.score += 50000
				elif self.special_is_extra_ball:
					self.give_extra_ball()
				else:
					self.replays += 1
			self.add_bonus(1)
		elif switch in (LANE_A, LANE_B):
			self.score += 5000 if switch in self.lanes else 500
			self.lanes.discard(switch)
			if self.multi_bonus:
				self.add_bonus(3 if self.five else 5)
		elif switch in (FROM_A, FROM_B):
			lit = {FROM_A: LANE_A, FROM_B: LANE_B}[switch] not in self.lanes
			self.score += 5000 if lit else 500
			if lit:
				self.advance_multiplier()
			self.add_bonus(1)
		elif switch in HOLES:
			self.score += 5000 if HOLES[switch] in self.holes else 500
			self.holes.discard(HOLES[switch])
			self.add_bonus(1)
			if not self.holes:
				self.holes, self.collect = set(HOLES.values()), True
				self.spots.add(next(place for place in ((max(self.spots) + step) % 5 for step in range(1, 5)) if place not in self.spots))
			if switch == 12 and self.collect:
				self.score += 1000 * self.bonus * self.multiplier
				self.bonus, self.collect = 1, False
		elif switch in RIGHT_BANK:
			place = RIGHT_BANK.index(switch)
			if place == 2 and self.right_extra_ball():
				self.give_extra_ball()
			if place in self.spots:
				self.score += 10000
				self.advance_multiplier()
			else:
				self.score += 500 if self.five else 3000
				self.add_bonus(1)
			self.down.add(switch)
			if self.down >= set(RIGHT_BANK):
				# Both banks are raised.
				self.down, self.blink, self.spinner_lit, self.left_extra_ball = set(), False, True, not self.extra_ball_given
		elif switch in LEFT_BANK:
			self.score += 500 if self.five else 3000
			self.add_bonus(1)
			self.down.add(switch)
			if self.down >= set(LEFT_BANK):
				self.down -= set(LEFT_BANK)
				self.score += 5000
				if self.left_extra_ball_lit():
					self.give_extra_ball()
					self.left_extra_ball = False
				if self.advance:
					self.advance_multiplier()
		else:
			raise ValueError(f"the rules know no switch {switch}")

	def end_ball(self) -> None:
		self.score += 1000 * self.bonus * self.multiplier

	def serve(self) -> None:
		self.ball += not self.extra_ball
		self.extra_ball = False
		self.new_ball()

	def lamps(self) -> set[int]:
		lit = self.holes | {15 + place for place in self.spots}
		lit |= {lamp for lamp, on in ((20 + self.top_hits, self.top_hits < 3), (23, self.special), (24, self.advance), (25, self.multi_bonus and self.bonus < self.highest),
			(26, self.right_extra_ball()), (27, self.left_extra_ball_lit()), (28, self.spinner_lit), (27 + self.multiplier, self.multiplier > 1), (44, self.collect), (48, not self.collect),
			(45, LANE_A not in self.lanes), (49, LANE_A in self.lanes), (46, LANE_B not in self.lanes), (50, LANE_B in self.lanes), (47, self.bumpers_lit), (51, not self.bumpers_lit)) if on}
		tens, units = divmod(self.bonus, 10)
		return lit | ({32 + units} if units else set()) | ({41 + tens} if tens else set())


def play(name: str, run: dict[str, Any], options: list[int]) -> dict[str, int]:
	"""Play a run along with the ROM and compare the two after every step that has settled."""
	game, shown, started, counting = Game(options), snapshots(run), False, False
	compared = {"steps": 0, "scores": 0, "credits": 0, "balls": 0}
	first_credits = 0
	for step in run["steps"]:
		label, switch = title(step["label"]), step.get("switch")
		closes = step["type"] == "pulse" or step["type"] == "set_switch" and step["state"] == 1
		if not started:
			if label == "ball leaves outhole":
				started, first_credits = True, int(credits(shown[label]) or 0)
			else:
				continue
		elif closes and switch == OUTHOLE:
			game.end_ball()
			counting = True
			continue
		elif closes and switch == TILT:
			break
		elif closes:
			game.close(switch)
		elif switch == OUTHOLE:
			game.serve()
			counting = False
		if counting or step["type"] == "wait_until_output":
			continue
		# The single targets of a bank that is being raised, and the one that completes a bank, change before the ROM has counted.
		if step.get("settle_s", 1) < 0.9:
			continue
		entry = shown[label]
		lit = set(entry["active_lamps"]) & set(RULE_LAMPS)
		require(lit == game.lamps(), f"{name}: {label}: lamps {sorted(lit ^ game.lamps())} differ from the rules")
		compared["steps"] += 1
		for key, text, expected in (("scores", display(entry, 0), game.score), ("credits", credits(entry), first_credits + game.replays), ("balls", display(entry, 6, 7), game.ball)):
			if text.isdigit():
				require(int(text) == expected, f"{name}: {label}: {key} {text}, by the rules {expected}")
				compared[key] += 1
	require(compared["steps"] >= 2 and compared["scores"] >= compared["steps"] * 0.85 - 1, f"{name}: too little to compare: {compared}")
	return compared


def times(run: dict[str, Any], kind: str, number: int, state: int, after: float = 0.0) -> list[float]:
	return [event["time_s"] for event in run["events"] if event["event"] == kind and event["number"] == number and event["state"] == state and event["time_s"] > after]


def check_tilt(runs: dict[str, dict[str, Any]], prefix: str = "") -> None:
	"""A tilt costs the ball with S29 on and the game with S29 off. Nothing scores, the holes still kick."""
	run = runs[prefix + "tilt"]
	shown = snapshots(run)
	require(pulses(run, "tilt").get(11) == 1 and 1 in shown["tilt"]["active_lamps"] and 10 not in shown["tilt"]["active_solenoids"], "a tilt does not work the T relay")
	require(all(display(shown[label], 0) == "5000" for label in ("A rollover", "tilt", "10 point contact after the tilt", "A rollover after the tilt", "hole 2 after the tilt")), "a tilted ball scores")
	require(pulses(run, "hole 2 after the tilt: ball drops in") == {1: 1} or pulses(run, "hole 2 after the tilt: kicker fires") == {1: 1}, "a hole does not kick during a tilt")
	home = times(run, "switch", OUTHOLE, 1, times(run, "switch", TILT, 1)[0])[0]
	released, kicked = times(run, "lamp", 1, 0, home)[0], times(run, "solenoid", 9, 1, home)[0]
	require(home < released < kicked and display(shown["10 point contact on the next ball"], 0) == "5010" and display(shown["10 point contact on the next ball"], 6, 7) == "2", "T does not let go before the tilted ball is kicked")
	if prefix:
		return
	run = runs["tilt-ends-game-s29-off"]
	shown = snapshots(run)
	entry = shown["10 point contact after the tilt"]
	require(not {0, 1} & set(entry["active_lamps"]) and display(entry, 0) == "5000" and not pulses(run, "ball in outhole after the tilt") and display(shown["10 point contact in the new game"], 0) == "10", "S29 off: a tilt does not end the game")


def check_slam(run: dict[str, Any]) -> None:
	shown = snapshots(run)
	require(0 in shown["10 point contact"]["active_lamps"] and 0 not in shown["slam contact opens"]["active_lamps"] and display(shown["10 point contact after the slam"], 0) == "10", "an open slam contact does not end the game")


def check_flippers(run: dict[str, Any]) -> None:
	for step in run["steps"]:
		label = title(step["label"])
		if "flipper button" in label:
			expected = ({45, 46} if label.startswith("right") else {47, 48}) if label.endswith("button in play") else set()
			raised = {entry["number"] for entry in step["transitions"]["solenoids"] if entry["number"] >= 45 and 1 in entry["states"]}
			require(raised == expected, f"flippers: {label} raises {sorted(raised)}")


def check_players(runs: dict[str, dict[str, Any]]) -> None:
	run = runs["players"]
	shown = snapshots(run)
	for turn in range(2, 13):
		entry, player = shown[f"50 point contact, turn {turn}"], (turn - 1) % 4
		require(4 + player in entry["active_lamps"] and not {4, 5, 6, 7} - {4 + player} & set(entry["active_lamps"]), f"player lamp at turn {turn}")
		require(display(entry, 6, 7) == str((turn - 1) // 4 + 1), f"ball number at turn {turn}")
	end, without = shown["last ball in outhole"], snapshots(runs["players-s18-off"])["last ball in outhole"]
	require([display(end, index) for index in range(4)] == ["3110", "3150", "3150", "3150"], "the players' scores")
	require((credits(end), display(end, 6, 7), credits(without), display(without, 6, 7)) == ("9", "50", "6", ""), "the match")


def check_coins(runs: dict[str, dict[str, Any]], prefix: str = "") -> None:
	labels = [f"{chute} coin{again}" for chute in ("left", "right", "center") for again in ("", " again")]
	expected = {"coins": ["1", "2", "3", "4", "4", "8"], "coins-pricing": ["4", "8", "13", "18", "18", "25"], "coins-s14-on": ["3", "6", "9", "12", "12", "16"], "coins-s28-off": [""] * 6}
	for name, values in expected.items():
		if prefix and name != "coins":
			continue
		run = runs[prefix + name]
		require([credits(snapshots(run)[label]) for label in labels] == values, f"{prefix}{name}: {[credits(snapshots(run)[label]) for label in labels]}")
		counters = [next(iter(pulses(run, label))) for label in labels]
		require(counters == ([3, 3, 3, 3, 7, 7] if name == "coins-s14-on" else [3, 3, 4, 4, 7, 7]), f"{prefix}{name}: coin counters {counters}")


def check_attract(runs: dict[str, dict[str, Any]]) -> None:
	"""Lamp 10 comes on in turn with the high score; lamp 11 flashes all the time. Only S30 makes the playfield lamps run."""
	run = runs["attract"]
	settled = 15.0
	high, over = (times(run, "lamp", number, 1, settled) for number in (10, 11))
	require(len(high) >= 4 and len(over) >= 60, "lamps 10 and 11 in attract mode")
	require(len(times(run, "lamp", 12, 1, settled)) >= 2 and not times(runs["attract-s30-off"], "lamp", 12, 1, settled), "S30 does not run the lamps")
	dark = runs["attract-s23-s24-off"]
	require(not times(dark, "lamp", 10, 1, settled) and len(times(dark, "lamp", 11, 1, settled)) >= 60, "S23 and S24 off: the high score is announced")


def check_sounds(runs: dict[str, dict[str, Any]]) -> None:
	"""What S25 to S27 silence: the commands to the sound board after the first one at power-up."""
	heard = {name: [event["command"] for event in runs[name]["events"] if event["event"] == "sound_command" and event["command"] and event["time_s"] > 1] for name in ("gameplay", "gameplay-s25-off", "gameplay-s26-s27-off")}
	require(heard["gameplay"][:2] == [5, 4] and len(heard["gameplay"]) > 100, "the coin, the replay button and the scores make sounds")
	require(heard["gameplay-s25-off"] == [5, 4], "S25 off: only the coin and the replay button make a sound")
	require(not {4, 5} & set(heard["gameplay-s26-s27-off"]) and len(heard["gameplay-s26-s27-off"]) > 100, "S26 and S27 off: the coin and the replay button are silent, the scores are not")


def check_no_score(run: dict[str, Any]) -> None:
	shown = snapshots(run)
	require([display(shown[label], 6, 7) for label in ("ball after ball 1 leaves outhole", "10 point contact", "ball after ball 2 leaves outhole")] == ["1", "1", "2"], "a ball without a score counts")


def check_service(run: dict[str, Any]) -> tuple[list[int], list[int], list[str]]:
	"""The lamps, solenoids and switches the self test goes through."""
	shown = snapshots(run)
	begin, end = shown["credit: step 16"]["time_s"], shown["lamp test runs"]["time_s"]
	lamps = [event["number"] for event in run["events"] if event["event"] == "lamp" and event["state"] and begin < event["time_s"] <= end]
	start = end
	coils = [event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"] and start < event["time_s"] <= shown["test: step 17"]["time_s"]]
	require(coils == [1, 2, 5, 6, 8, 9], f"solenoid test: {coils}")
	# The step number and the switch number stand in the credit and ball windows. The number may blink, so the events are followed.
	readings, window = [], dict.fromkeys(range(4, 8), " ")
	for event in run["events"]:
		if event["event"] == "display" and event["index"] in window:
			window[event["index"]] = DIGITS.get(event["segments"][0], "?")
			readings.append((event["time_s"], "".join(window.values())))
	cells = [f"{strobe}{line}" for strobe in range(8) for line in range(8) if (strobe, line) not in ((0, 7), (4, 7), (5, 7), (7, 7))]
	for cell in cells:
		closed = next(event["time_s"] for event in run["events"] if event["event"] == "switch" and event["number"] == int(cell) and event["state"] and event["time_s"] > shown["test: step 18"]["time_s"])
		require("18" + cell in {text for when, text in readings if closed < when < shown[f"switch {cell}"]["time_s"]}, f"switch test: {cell} is not shown")
	return lamps, coils, cells


def check_outputs(runs: dict[str, dict[str, Any]]) -> set[int]:
	"""The solenoid addresses seen in play, and no others; lamps 8 and 9 only ever come on in the lamp test."""
	solenoids, lamps = {*range(1, 12), *range(45, 49)}, set()
	for name, run in runs.items():
		for event in run["events"]:
			if event["event"] == "solenoid" and event["state"]:
				require(event["number"] in solenoids, f"{name}: unexpected solenoid {event['number']}")
			elif event["event"] == "lamp" and event["state"]:
				require(event["number"] < 52, f"{name}: unexpected lamp {event['number']}")
				if not name.endswith("service"):
					lamps.add(event["number"])
	return lamps


def derive(runtime_root: Path) -> dict[str, Any]:
	seed = load_json(SEED)
	require(check_manifest(runtime_root, MANIFEST_NAME) == seed["manifest_sha256"], "retained run folder differs from its pinned manifest")
	loaded, raw, observed, compared = {}, [], {}, {"steps": 0, "scores": 0, "credits": 0, "balls": 0}
	for name, info in seed["runs"].items():
		path = runtime_root / name / "run.json"
		require(path.is_file() and digest(path) == info["sha256"], f"missing or changed run: {path}")
		run = loaded[name] = load_json(path)
		game = "spiderm7" if name.startswith("spiderm7-") else "spidermn"
		scenario = ROOT / SCENARIOS / f"{info['scenario']}.json"
		require(run["failure"] is None and run["game"] == game and run["handle_mechanics"] == 0, f"unusable run: {name}")
		require(run["library_sha256"] == seed["emulator"]["sha256"], f"wrong emulator: {name}")
		require(run["scenario"]["sha256"] == digest(scenario), f"scenario drift: {name}")
		options = info["option_bytes"]
		state = (runtime_root / name / f"state/nvram/{game}.nv").read_bytes()
		require(len(state) == 302 and list(state[-6:]) == options, f"option switches were not applied: {name}")
		raw.append({"name": name, "sha256": info["sha256"], "self_test_pulses": sum(1 for step in run["steps"] if step.get("switch") == 7),
			"scenario_path": f"{SCENARIOS}/{scenario.name}", "scenario_sha256": run["scenario"]["sha256"], "action_count": run["scenario"]["action_count"],
			"nvram_initialization": f"New state directory with a preset NVRAM file of 302 bytes, zeros with the option bytes {options} at offset 296 (S1-S8 first, S1 the lowest bit; the last byte holds the two switches of the sound board). SHA-256 of the preset: {hashlib.sha256(bytes(296) + bytes(options)).hexdigest()}.",
			"initial_switches": run["initial_switches"], "watch_switches": run["watch_switches"], "snapshot_count": len(run["snapshots"])})
		switched = [str(number) for number in range(1, 43) if option(options, number)]
		note = f"{run['scenario']['notes']} Option switches on: {', '.join(switched)}."
		if not name.removeprefix("spiderm7-").startswith(OTHER_RUNS):
			figures = play(name, run, options)
			compared = {key: compared[key] + figures[key] for key in compared}
			note += f" The ROM and the rules agree after {figures['steps']} steps in every playfield lamp, and in {figures['scores']} readable scores."
		observed[name] = {"note": note}
	check_tilt(loaded)
	check_tilt(loaded, "spiderm7-")
	check_slam(loaded["slam"])
	check_flippers(loaded["flippers"])
	check_flippers(loaded["spiderm7-flippers"])
	check_players(loaded)
	check_coins(loaded)
	check_coins(loaded, "spiderm7-")
	check_attract(loaded)
	check_sounds(loaded)
	check_no_score(loaded["no-score"])
	lamps, coils, cells = check_service(loaded["service"])
	require(check_service(loaded["spiderm7-service"]) == (lamps, coils, cells), "the two drivers' self tests differ")
	in_play = check_outputs(loaded)
	require(in_play == set(range(52)) - {8, 9}, f"lamps seen outside the self test: {sorted(in_play)}")
	return {
		"format": "pinmame-machine-evidence", "version": 1,
		"extractor": {"id": Path(__file__).name, "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": seed["emulator"]["revision"],
			"path": f"runtime-evidence/{MACHINE_ID}/manifest.json", "sha256": seed["manifest_sha256"],
			"license": "Locally generated factual observations; ROM and NVRAM files are not redistributed", "quality": "observed", "attribution": "PinMAME contributors and the curator"},
		"driver_ids": list(DRIVERS), "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": text} for text in (
			seed["rom_note"],
			f"The rules are written down in the class Game of tools/{Path(__file__).name}. Played along with every scoring run, they give the ROM's lamps 12 to 51 after {compared['steps']} steps, {compared['scores']} readable scores, {compared['credits']} credit counts and {compared['balls']} ball numbers without a difference.",
			"Lamps 8 and 9, which drive nothing in this machine, came on in no run except the lamp test.",
			f"Runs whose name starts with spiderm7- use the seven-digit conversion, ROM archive SHA-256 {seed['conversion_rom_archive_sha256']}.",
			"Host-written switch states are stimulus. Only the lamps, solenoids and displays that changed afterwards are ROM output.",
		)],
		"runtime": {"game": DRIVERS[0], "rom_archive_sha256": seed["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": seed["emulator"]["sha256"], "built_from_revision": seed["emulator"]["revision"]},
			"raw_runs": raw,
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game <driver> --rom-path <working-root>/roms/{MACHINE_ID} --work-dir <new-state-directory> --scenario {SCENARIOS}/<scenario>.json --output <working-root>/runtime-evidence/{MACHINE_ID}/<run>/run.json",
			"observations": {"lamp_addresses_seen": sorted(in_play | set(lamps)), "display_indices_seen": sorted({item["index"] for run in loaded.values() for entry in run["snapshots"] for item in entry["displays"] if "segments" in item}), "ordered_solenoid_on_sequence": coils,
				"physical_service_solenoid_to_public": {str(number): number for number in coils}, "runs": observed}},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True, help="Folder holding one subfolder per retained run")
	parser.add_argument("--check", action="store_true")
	arguments = parser.parse_args()
	payload = canonical_bytes(derive(arguments.runtime_root))
	if arguments.check:
		require(OUTPUT.is_file() and OUTPUT.read_bytes() == payload, "Spider-Man compact runtime evidence drift")
	else:
		OUTPUT.parent.mkdir(parents=True, exist_ok=True)
		OUTPUT.write_bytes(payload)
	print("Spider-Man runtime evidence verified" if arguments.check else OUTPUT.relative_to(ROOT).as_posix())
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

"""Derive Riverboat Gambler L-3's compact runtime evidence from the retained harness runs.

Two kinds of run: the ROM's own service tests, which name every coil, lamp and switch on the alphanumeric
display and turn the roulette wheel, and a game played by direct switch writes.
Every assertion about a run is checked against its raw trace before the compact file is written.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import canonical_bytes, write_json
from run_pinmame_harness import SEGMENT_16_CHARACTERS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence/runtime/williams/riverboat-gambler-l3-service-and-gameplay.json"
SCENARIOS = Path("tools/harness-scenarios/system-11")
HARNESS = "riverboat-gambler-1990/harness"
GAME = "rvrbt_l3"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM = "319fc3fdc8efe90e7dcf2a0d85d4ffd3098de3953a95202ac9ab2075ab4065b9"
MANIFEST = "8109404a480c65da2e80d546b1392f4fd173935142507d00787a04edd66358df"
# Run -> digest of its raw trace, digest of its committed scenario.
RUNS = {
	"nvram-init": ("126aedcbd99a5c0aa6a505ba50b1006bffdf5271cca743f89f05bbe1b28e153e", "fa46b59ef056ad07143fcbb8f71ef391b34d6d9f0a9939882bf8ea39c6603c32"),
	"coil-test": ("c85248871dbe974552d76fb8c7886d3fe1b4fadd525cdd8250a3f6d0eaae1350", "97411b6c9ebe2e31ba4c93afd840871ea7af291b76d6badf6a831a5903b9a97c"),
	"single-lamps": ("adf6c71ec732cb1ad31a69152e2ca7a14d2b15111d2ee309c552637fcccd2b9a", "fb8f7bcebecf8ebd6cfc90629dcbe52d94e643504ac129373dd6544978f90d49"),
	"switch-levels": ("dd1bafee99d51d97ed362a3e98e5f420727be390342061e7ebec45ec000eed8c", "736f882498b425470481207408778cc6b7d7f90b1e58d98fc0311de8d48b5f78"),
	"wheel-test": ("dc02deb82de84fd0b1a7df8a6398526fdbc3d5db2290e97a2100c752bf3685d6", "a02136b0f409e242ba5c3d781e8ff5f1c9001235a304e7af470a14e257afcb65"),
	"gameplay": ("6e60603e83218f34ccfc8a3f21bbf05c72a624d47db1d712d7f9c3460909553a", "d4ba73b606298e52f4bfa07a6ece700908917492b232ac64ad78bf8703287eda"),
	"diverter": ("a497d1d2dbe397cd023d331b55be468130b799420be65ed507cf11c8dd602ef1", "98b822b126f52c41ca71622c10f54a8c32fe973b6c2802db2a239077009da0f3"),
}
SELECT, GI, WHEEL_A, WHEEL_B, WHEEL_FLASHERS, DIVERTER, RAMP_UP, RAMP_DOWN = 12, 10, 15, 14, (11, 16), 13, 5, 8
# The displays by index: jackpot, chips, the alphanumeric one with every name and message, and the one that counts the seconds.
JACKPOT, CHIPS, MESSAGE, LOWER = 0, 1, 2, 3
# The step of COIL TEST -> the public address that moves, in the order of the test.
COILS: tuple[tuple[int, str], ...] = (
	(1, "OUTHOLE"), (25, "2 F.L. LEFT SLING"), (2, "TROUGH"), (26, "2 F.L. RIGHT SLING"), (3, "LEFT DROP BANK"), (27, "2 F.L. LEFT BANK"), (4, "RGT DROP BANK"), (28, "2 F.L. RIGHT BANK"),
	(5, "RAMP UP"), (29, "2 F.L. STAND UP"), (6, "BALL KICKER"), (30, "2 F.L. LEFT RAMP"), (7, "KNOCKER"), (31, "2 F.L. RIGHT RAMP"), (8, "RAMP DOWN"), (32, "LEFT BACK FLSH"),
	(9, "RIGHT BACK FLSH"), (10, "PLAYFIELD G.I."), (11, "2 F.L. ROULETTE 1"), (12, "A/C SELECT"), (13, "DIVERTER"), (14, "ROULETTE WHL B"), (15, "ROULETTE WHL A"), (16, "2 F.L. ROULETTE 2"),
	(17, "TOP JET"), (18, "LEFT SLING"), (19, "BOTTOM JET"), (20, "RIGHT SLING"), (21, "RIGHT JET"), (22, "NOT USED"),
)
LAMPS: dict[int, str] = dict(enumerate((
	"RED", "GREEN", "BLACK", "PLAY ROULETTE", "GOLD STAR 1", "GOLD STAR 2", "GOLD STAR 3", "SPOT CARD", "7 OF DIMONDS", "7 OF HEARTS", "7 OF CLUBS", "21 HIT LAMP", "LEFT OUT LANE", "LEFT RETURN LANE", "RGT RETURN LANE", "RIGHT OUT LANE",
	*(f"{letter} CASINO LAMP" for letter in "CASINO"), "HOLD CARD", "COLLECT ROYAL", "20 CHIPS", "10 CHIPS", "50 CHIPS", "SPOT STAR", "TOP JET AND 1", "BOTTOM JET AND 3", "RIGHT JET AND 2", "NOT USED",
	*(f"{letter} STAND UP" for letter in "CHIPS"), "NOT USED", "WINNING STREAK", "SLOT SHOT", "TEN", "JACK", "QUEEN", "KING", "ACE", "200 CHIPS", "100 CHIPS", "SHOOT AGAIN",
	*(f"{letter} LEFT BANK" for letter in "FIVE"), *(f"{letter} RIGHT BANK" for letter in "CARD"), "METER 1 LOW", *(f"METER {n}" for n in range(2, 7)), "METER 7 HIGH", "BUST CARD"), 1))
# SWITCH LEVELS: the name that each closed switch shows. 2 follows the select relay, and 57 and 58 the flipper column.
SWITCHES: dict[int, str] = {
	1: "PLUMB TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HI SCORE RESET", 9: "SHOOTER", 10: "OUTHOLE", 11: "TROUGH LEFT", 12: "TROUGH CENTER", 13: "TROUGH RIGHT",
	14: "RGT RAMP ENTRY", 15: "TOP RAMP ENTRY", 16: "LFT RAMP ENTRY", 17: "LFT RAMP RETURN", 18: "LEFT OUT LANE", 19: "LFT RETURN LANE", 20: "SKILL SHOOT MADE", 21: "NOT USED", 22: "RGT RETURN LANE", 23: "RIGHT OUT LANE", 24: "RGT RAMP RETURN",
	25: "1/4 SKILL SHOT", 26: "1/2 SKILL SHOT", 27: "3/4 SKILL SHOT", 28: "LEFT SLING", 29: "TOP JET", 30: "BOTTOM JET", 31: "RIGHT JET", 32: "RIGHT SLING", **{33 + i: f"{letter} STAND UP" for i, letter in enumerate("CHIPS")}, 38: "NOT USED",
	39: "TOP RAMP EXIT", 40: "BUST CARD", 41: "NOT USED", 42: "PAST SKILL SHOT", 43: "21 STAND UP", 44: "LOCKER", 45: "RAMP DOWN NOW", 46: "NOT USED", 47: "NOT USED", 48: "BALL AT DIVERTER",
	**{49 + i: f"LEFT DROP {letter}" for i, letter in enumerate("FIVE")}, **{53 + i: f"RIGHT DROP {letter}" for i, letter in enumerate("CARD")}, 58: "LEFT FLIPPER", 59: "ROULETTE WHEEL", 60: "RED BUTTON", 61: "PASS BUTTON", 62: "GREEN BUTTON", 63: "BLACK BUTTON", 64: "REBOUND SWITCH",
	82: "RIGHT FLIPPER", 84: "LEFT FLIPPER",
}
NO_NAME = (2, 57)


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def one(items: list[dict[str, Any]], label: str) -> dict[str, Any]:
	matches = [item for item in items if item["label"] == label]
	if len(matches) != 1:
		raise ValueError(f"expected one {label!r}, found {len(matches)}")
	return matches[0]


# Digits of a seven-segment display that have no 16-segment character of the same code.
SEVEN = {0x3F: "0", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x7F: "8", 0x6F: "9"}


def glyph(value: int) -> str:
	"""A 16-segment code in letters. The high bit of each half is the dot (0x8000) and the comma (0x0080)."""
	if value == 6:
		return "1"
	if value in SEGMENT_16_CHARACTERS:
		return SEGMENT_16_CHARACTERS[value]
	base = value & ~0x8080
	char = "1" if base == 6 else SEGMENT_16_CHARACTERS.get(base)
	if value & 0x8080 and char is not None:
		return char + ("," if value & 0x80 else "") + ("." if value & 0x8000 else "")
	return SEVEN.get(value, "?")


def text(lines: list[list[int]]) -> str:
	return " ".join(" ".join("".join(map(glyph, line)) for line in lines).split())


def letters(value: str) -> str:
	"""The display draws 5 and S, and 0 and O, with one pattern each; compare names without that difference."""
	return value.replace("5", "S").replace("0", "O").replace(" ", "")


def shown(run: dict[str, Any], index: int, time_s: float) -> str:
	"""What a display shows at a time."""
	frames = [e for e in run["events"] if e["event"] == "display" and e["index"] == index and e["time_s"] <= time_s]
	if not frames:
		raise ValueError("no display frame")
	return text([frames[-1]["segments"]])


def states(step: dict[str, Any], channel: str) -> dict[int, list[int]]:
	return {item["number"]: item["states"] for item in step["transitions"][channel]}


def level(run: dict[str, Any], number: int, time_s: float) -> int:
	"""The state of a solenoid address at a time; an address that never moved is off."""
	return ([e["state"] for e in run["events"] if e["event"] == "solenoid" and e["number"] == number and e["time_s"] <= time_s] or [0])[-1]


def coil_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each step of COIL TEST: the address that moves, whether the select relay is energized with it, and the name on the display."""
	start = one(run["snapshots"], "locate COIL TEST")["time_s"]
	pulses = [e for e in run["events"] if e["event"] == "solenoid" and e["time_s"] > start and e["state"] == 1]
	# The select relay pulls in before each load of its C side; that pull is not a step of its own.
	steps = [e for i, e in enumerate(pulses) if not (e["number"] == SELECT and i + 1 < len(pulses) and 25 <= pulses[i + 1]["number"] <= 32)]
	if len(steps) < 2 * len(COILS) or any(e["number"] != COILS[i % len(COILS)][0] for i, e in enumerate(steps)):
		raise ValueError("the coil sequence differs")
	for i, pulse in enumerate(steps):
		address, name = COILS[i % len(COILS)]
		seen = shown(run, MESSAGE, pulse["time_s"] + .15)
		if letters(seen) != letters(name) or bool(level(run, SELECT, pulse["time_s"] + .03)) != (address == SELECT or address >= 25):
			raise ValueError(f"step {i + 1} reads {seen!r}, expected {name!r}, or the select relay is in the wrong state")
	return [{"step": step, "address": address, "name": name, "select_relay": address >= 25} for step, (address, name) in enumerate(COILS, 1)]


def lamp_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each step of SINGLE LAMPS: the public lamp that blinks and the name on the display."""
	rows, labels = [], [s["label"] for s in run["snapshots"]]
	for number, name in LAMPS.items():
		at = labels.index("first lamp (01) blinking" if number == 1 else f"Start: step to designator {number:02}")
		begin, end = run["snapshots"][at - 1]["time_s"], run["snapshots"][at]["time_s"]
		blinking = {e["number"] for e in run["events"] if e["event"] == "lamp" and begin < e["time_s"] <= end}
		# The previous lamp may still go out after the button is pressed.
		if number not in blinking or not blinking <= {number, number - 1}:
			raise ValueError(f"designator {number} blinks {sorted(blinking)}")
		seen = shown(run, MESSAGE, end)
		if letters(seen) != letters(name):
			raise ValueError(f"lamp {number} reads {seen!r}, expected {name!r}")
		rows.append({"address": number, "name": name})
	return rows


def standing_name(run: dict[str, Any], label: str) -> str:
	"""The text that stands longest on the display while a switch is held."""
	step, end = one(run["steps"], label), one(run["snapshots"], label)["time_s"]
	times = [e["time_s"] for e in run["events"] if e["event"] == "display" and e["index"] == MESSAGE and end - step["settle_s"] - .05 < e["time_s"] <= end + .2]
	stands: dict[str, float] = {}
	for begin, until in zip(times, [*times[1:], end + .2]):
		seen = shown(run, MESSAGE, begin)
		stands[seen] = stands.get(seen, 0) + until - begin
	return max(stands, key=lambda key: stands[key]) if stands else ""


def switch_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	rows = []
	for number in (*range(1, 65), 82, 84):
		label = f"public {number} active hold"
		step = one(run["steps"], label)
		if (step["type"], step["switch"], step["state"]) != ("set_switch", number, 1):
			raise ValueError(f"bad switch probe {number}")
		seen, name = standing_name(run, label), SWITCHES.get(number)
		if (number in NO_NAME) != (name is None) or (name is None and letters(seen) not in ("", "SWITCHLEVELS")) or (name is not None and letters(seen) != letters(name)):
			raise ValueError(f"switch {number} reads {seen!r}, expected {name!r}")
		rows.append({"address": number, "name": name})
	return rows


def require(condition: bool, what: str) -> None:
	if not condition:
		raise ValueError(f"the run does not show it: {what}")


def wheel_note(run: dict[str, Any]) -> str:
	def at(label: str) -> tuple[str, str]:
		time_s = one(run["snapshots"], label)["time_s"]
		return shown(run, MESSAGE, time_s), shown(run, LOWER, time_s)
	turning = [(e["number"], e["state"]) for e in run["events"] if e["event"] == "solenoid" and e["time_s"] > one(run["snapshots"], "locate WHEEL TEST")["time_s"]]
	require(turning[:2] == [(WHEEL_B, 1), (WHEEL_A, 1)] and {number for number, _ in turning} == {WHEEL_A, WHEEL_B}, "the test drives the two phases of the wheel")
	opened = [at("opto (59) open"), *(at(f"opto (59) open, {n}") for n in range(1, 13) if n != 7)]
	require(all(words[0] == "WHEEL BLACK" and words[1].endswith("256") for words in opened), "without the home position the test shows 256")
	closed = [letters(at(f"opto (59) closed, {n}")[1])[-3:] for n in range(1, 13)]
	require(all(value[0] == "O" and value[1:].isalnum() for value in closed) and len(set(closed)) > 2, "a closure of 59 gives a position")
	return ("WHEEL TEST, display 08. The ROM drives the phases 14 and 15 and shows the color at the pointer and a position. While 59 stays open for 2.5 s the wheel keeps turning and the display shows BLACK and 256. "
		"At each of the twelve closures of 0.25 s it shows a position below 100.")


# Step label -> switch, the outputs that answer. The step names are the scenario's.
ANSWERS: dict[str, tuple[int, dict[int, list[int]]]] = {
	"top jet (29)": (29, {17: [1, 0], 30: [1, 0], 32: [1, 0]}), "bottom jet (30)": (30, {19: [1, 0], 28: [1, 0], 32: [1, 0]}), "right jet (31)": (31, {21: [1, 0], 31: [1, 0], 32: [1, 0]}),
	"left slingshot (28)": (28, {18: [1, 0], 25: [1, 0]}), "right slingshot (32)": (32, {20: [1, 0], 26: [1, 0]}), "rebound switch (64)": (64, {}),
	**{f"{letter} stand-up target ({n})": (n, {29: [1, 0]}) for n, letter in enumerate("CHIPS", 33)},
	**{f"left drop target {letter} ({n}) down": (n, {27: [1, 0]}) for n, letter in enumerate("FIV", 49)}, **{f"right drop target {letter} ({n}) down": (n, {28: [1, 0]}) for n, letter in enumerate("CAR", 53)},
	"left flipper button held (84)": (84, {47: [1], 48: [1]}), "left flipper button released": (84, {47: [0], 48: [0]}),
}


def gameplay_note(run: dict[str, Any]) -> str:
	when = lambda label: one(run["snapshots"], label)["time_s"]
	coils = lambda label: states(one(run["steps"], label), "solenoids")
	def said(begin: str, seconds: float) -> set[str]:
		"""Every text that stood on the alphanumeric display in the seconds after the end of a step."""
		return {shown(run, MESSAGE, e["time_s"]) for e in run["events"] if e["event"] == "display" and e["index"] == MESSAGE and when(begin) < e["time_s"] <= when(begin) + seconds}
	def span(begin: str, end: str, number: int) -> list[tuple[float, int]]:
		return [(e["time_s"], e["state"]) for e in run["events"] if e["event"] == "solenoid" and e["number"] == number and when(begin) < e["time_s"] <= when(end)]
	ramp = [e for e in run["events"] if e["event"] == "solenoid" and e["number"] == RAMP_UP and e["state"] == 1 and e["time_s"] < when("start")]
	require(len(ramp) >= 8 and ramp[-1]["time_s"] < when("attract mode, ramp switch (45) closed") and RAMP_DOWN not in coils("attract mode, ramp switch (45) closed"), "the ROM pulses 5 until 45 opens")
	require(coils("start") == {23: [1]} and coils("shooter lane feeder (2) fires").get(2) == [1], "the start of the game")
	require(coils("skill shot made (20)") == {WHEEL_B: [1], WHEEL_A: [1]} and level(run, GI, when("top ramp exit (39)")) == 1 and "PICK A COLOR" in said("skill shot made (20)", 1), "the skill shot turns the wheel and darkens the playfield")
	require(set(WHEEL_FLASHERS) <= set(coils("ball at the diverter (48)")), "the wheel's flashers")
	open_s, later_s = (when(f"diverter (13) opens{shot}") - when(f"{button}{shot}") for shot, button in (("", "red button (60)"), (", shot 1", "black button (63)")))
	require(coils("diverter (13) opens").get(DIVERTER) == [1] and abs(open_s - later_s) < .5 and DIVERTER not in coils("ball at the diverter (48)"), "the diverter lets the ball go after the bet")
	require(one(run["steps"], "red button (60)")["switch"] == 60 and any(words.startswith("YEAA") and words.endswith("RED WINS") for words in said("red button (60)", 4)), "red wins")
	require(span("diverter (13) opens", "right ramp return (24)", DIVERTER)[0][1] == 0, "the diverter closes within the step of 24")
	for label, (switch, expected) in ANSWERS.items():
		if one(run["steps"], label)["switch"] != switch or coils(label) != expected:
			raise ValueError(f"{label}: switch {one(run['steps'], label)['switch']} gives {coils(label)}")
	require(coils("left bank reset (3)").get(3) == [1] and coils("right bank reset (4)").get(4) == [1], "each bank is reset after its fourth target")
	require("TEN HELD" in said("right ramp entry (14)", 4), "the right ramp holds a card")
	require(coils("right return lane (22)").get(RAMP_DOWN) == [1, 0, 1, 0] and coils("right return lane (22)").get(RAMP_UP) == [1, 0] and coils("left return lane (19)") == {}, "the right return lane lowers the ramp")
	first = span("left return lane (19)", "right return lane (22)", RAMP_DOWN)
	retry = span("left return lane (19)", "right return lane (22)", RAMP_UP)
	require(first[0][0] < first[1][0] < retry[0][0] < first[2][0] < retry[1][0] < first[3][0], "the retry raises the ramp a little and then releases it")
	require(any(words.startswith("DARN") for words in said("black button (63), shot 2", 3)) and "JACKPOT GROWS" in said("black button (63), shot 2", 5), "black loses")
	require({RAMP_UP, RAMP_DOWN}.isdisjoint(coils("left ramp entry (16)")) and not span("ramp down, switch (45) closed", "ball in the locker (44)", RAMP_DOWN), "the retries stop when 45 closes")
	require(coils("ramp up coil (5) fires").get(RAMP_UP) == [1] and when("ramp up coil (5) fires") - when("ball in the locker (44)") < .5, "the ramp goes up behind the locked ball")
	require("BALL LOCKED" in said("ball in the locker (44)", 2) and coils("feeder (2) serves the next ball").get(2) == [1], "a locked ball brings the next one")
	require(6 not in coils("right ramp entry (14), second ball") and coils("locker kicker (6) fires").get(6) == [1] and coils("locker empty").get(DIVERTER) == [1], "the locker lets its ball go and the diverter opens")
	require(level(run, GI, when("top ramp entry (15), shot 1")) == 0 and coils("top ramp exit (39), shot 1").get(GI) == [1], "39 and not 15 opens the roulette table")
	require(coils("top ramp entry (15), two balls in play") == {} and coils("top ramp exit (39), two balls in play") == {DIVERTER: [1]}, "with two balls in play the diverter opens at 39, before the ball reaches it")
	two = span("top ramp entry (15), two balls in play", "right ramp return (24), two balls in play", DIVERTER)
	require(len(two) == 2 and abs(two[1][0] - two[0][0] - 2.02) < .05 and when("past the open diverter (48)") + .1 < two[1][0], "with two balls in play 24 does not end the pulse")
	require(coils("outhole kicker (1) fires, first ball").get(1) == [1] and coils("outhole kicker (1) fires, last ball").get(1) == [1] and "SHOOT AGAIN" in said("feeder (2) fires for the next ball", 1), "the outhole and the next ball")
	return (
		"Direct switch writes, three balls in the trough. With 45 closed at power-on the ROM pulses 5 about once a second until 45 opens. 3 starts a game and 2 feeds a ball. "
		"After 25, 26, 27 and 20 the wheel's phases 14 and 15 run, 10 is energized, 11 and 16 flash and the message is PICK A COLOR. "
		f"10 comes on as 39 closes. The button 60 chooses red and wins; {open_s:.0f} s after the bet the ROM energizes the diverter 13. A wrong bet later shows DARN and JACKPOT GROWS. "
		"29, 30 and 31 pulse the jet bumpers 17, 19 and 21 with the flashers 30, 28 and 31, each time with 32. 28 pulses 18 and 25, 32 pulses 20 and 26, and 64 pulses nothing. 33 to 37 flash 29. "
		"Each of the targets 49 to 52 flashes 27 and the fourth one brings 3; 53 to 56 flash 28 and bring 4. 14 and 17 after a full bank show TEN HELD. "
		f"22 lowers the ramp: one pulse of 8, and while 45 stays open a second later 5 for {retry[1][0] - retry[0][0]:.2f} s with 8 for {first[3][0] - first[2][0]:.2f} s, the later one starting {first[2][0] - retry[0][0]:.2f} s after the other, about every two seconds until 45 closes. "
		"16 and a ball on 44 show BALL LOCKED, 5 raises the ramp and 2 feeds the next ball. 14 with that ball in play makes the ROM kick the locker with 6 and pulse the diverter; from then on it opens as 39 closes, not at 15, so before the ball arrives, and stays open for two seconds also when 24 closes. "
		"84 holds 47 and 48. 10 brings 1, and with all balls back 2 feeds the next one.")


def diverter_note(run: dict[str, Any]) -> str:
	ends = {s["label"]: s["time_s"] for s in run["snapshots"]}
	coil = [(e["time_s"], e["state"]) for e in run["events"] if e["event"] == "solenoid" and e["number"] == DIVERTER]
	def pulse(label: str) -> tuple[float, float]:
		"""Start of the pulse that ended a wait, and its length."""
		start = max(t for t, state in coil if state == 1 and t <= ends[label])
		return start, min(t for t, state in coil if state == 0 and t > start) - start
	free, stuck, cut, passed, idle = (pulse(f"diverter (13) opens{suffix}") for suffix in ("", ", ball sticks", ", 24 first", ", pass", ", no button"))
	require(all(abs(length - 2.02) < .05 for _, length in (free, stuck, passed, idle)), "13 is a pulse of two seconds, whether 48 opens or not")
	require(cut[1] < .1, "a closure of 24 ends the pulse, also with 48 still closed")
	pass_s, idle_s = passed[0] - ends["pass button (61), pass"], idle[0] - ends["top ramp exit (39), no button"]
	require(0 < pass_s < .6 and 7 < idle_s < 10, "the ball is let go after a pass and after a while without a button")
	return (f"The diverter's pulse, by direct switch writes. 13 stays energized for {free[1]:.1f} s, also when 48 opens at once and when the ball stays on 48. A closure of 24 ends the pulse within a tenth of a second, also with 48 still closed. "
		f"After the pass button 61 it comes {pass_s:.1f} s later, and without any button {idle_s:.0f} s after 48 closed.")


def build(review_root: Path) -> dict[str, Any]:
	folder = review_root / HARNESS
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("the retained harness folder differs from its pin")
	runs, raw = {}, []
	nvram = sha(folder / f"nvram-init-state/nvram/{GAME}.nv")
	for name, (digest, scenario_digest) in RUNS.items():
		scenario = SCENARIOS / f"riverboat-gambler-{name}.json"
		if sha(folder / f"{name}-run.json") != digest or sha(ROOT / scenario) != scenario_digest:
			raise ValueError(f"raw run or scenario drift: {name}")
		run = json.loads((folder / f"{name}-run.json").read_bytes())
		if (run["failure"], run["game"], run["library_sha256"], run["handle_mechanics"], run["scenario"]["sha256"]) != (None, GAME, LIBRARY, 0, scenario_digest):
			raise ValueError(f"invalid run parameters: {name}")
		runs[name] = run
		raw.append({"name": name, "sha256": digest, "self_test_pulses": sum(s.get("pulses", 1) for s in run["steps"] if s.get("switch") == -7 and s["type"].startswith("pulse")),
			"scenario_path": scenario.as_posix(), "scenario_sha256": scenario_digest, "action_count": run["scenario"]["action_count"], "snapshot_count": len(run["snapshots"]),
			"watch_switches": run["watch_switches"], "initial_switches": run["initial_switches"], "retained_from": f"external:pinmame-review-artifacts/{HARNESS}/{name}-run.json",
			"nvram_initialization": "Empty state." if name == "nvram-init" else f"A fresh state with only the NVRAM of the nvram-init run, whose retained file has SHA-256 {nvram}."})
	dump = lambda rows: json.dumps(rows, separators=(",", ":"))
	notes = {
		"coil-test": {"note": "COIL TEST, every step of the cycle with the name on the display 0.15 s after the pulse, and whether the select relay 12 was energized with it: " + dump(coil_rows(runs["coil-test"])),
			"limitation": "A pulse and a name do not prove that a load is fitted, nor where it is."},
		"single-lamps": {"note": "SINGLE LAMPS, the public lamp that blinks with each step and the name on the display: " + dump(lamp_rows(runs["single-lamps"])),
			"limitation": "The display draws 5 and S, and 0 and O, alike. A name does not say where the bulb is."},
		"switch-levels": {"note": "SWITCH LEVELS, the name that stands longest on the display while each public switch is held closed: " + dump(switch_rows(runs["switch-levels"])),
			"limitation": "null means that no name appeared. PinMAME writes 2 from the select relay and 57 and 58 from the flipper column, so 57 was reached through 82; the ROM read 58 once before PinMAME cleared it again, and then through 84. A name does not prove that a switch is fitted."},
		"wheel-test": {"note": wheel_note(runs["wheel-test"]), "limitation": "The scenario writes 59 at fixed times and does not simulate the wheel, so the positions and colors mean nothing for the real wheel."},
		"gameplay": {"note": gameplay_note(runs["gameplay"]), "limitation": "Switch writes stand in for the ball, the ramp and the targets. An output that stayed still is not proved unused. What made the ROM kick the locker, 14 or a timer, is not separated."},
		"diverter": {"note": diverter_note(runs["diverter"]), "limitation": "Switch writes stand in for the ball. The ramp switch 45 stays open, so the ROM tries to lower the ramp in between."},
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["williams.riverboat-gambler.1990"], "driver_ids": [GAME], "extractor": {"id": "tools/riverboat_gambler_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and a ROM set from the owner's library; ROM bytes and NVRAM remain external."},
		"runtime": {"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROM,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game rvrbt_l3 --rom-path <read-only-roms> --work-dir <fresh-state> --handle-mechanics 0 --scenario <committed-scenario> --output <external-run.json>",
			"raw_runs": raw, "observations": {"service_language": "English", "runs": notes}},
	}


def rows_of(document: dict[str, Any], run: str) -> list[dict[str, Any]]:
	"""The table inside a service run's note."""
	return json.loads(document["runtime"]["observations"]["runs"][run]["note"].split(": ", 1)[1])


def validate_compact(document: dict[str, Any]) -> None:
	"""Check the core of the compact file when the raw runs are not at hand."""
	if document["source"]["sha256"] != MANIFEST or document["runtime"]["game"] != GAME:
		raise ValueError("wrong compact source or driver")
	if [(r["address"], r["name"]) for r in rows_of(document, "coil-test")] != list(COILS):
		raise ValueError("compact coil names differ")
	if {r["address"] for r in rows_of(document, "coil-test") if r["select_relay"]} != set(range(25, 33)):
		raise ValueError("compact select-relay steps differ")
	if {r["address"]: r["name"] for r in rows_of(document, "single-lamps")} != LAMPS:
		raise ValueError("compact lamp names differ")
	if {r["address"]: r["name"] for r in rows_of(document, "switch-levels")} != {**SWITCHES, **dict.fromkeys(NO_NAME)}:
		raise ValueError("compact switch names differ")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	args = parser.parse_args()
	review = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not review:
		if args.write:
			raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is needed to write")
		validate_compact(json.loads(OUT.read_bytes()))
		return
	document = build(Path(review))
	validate_compact(document)
	if args.write:
		write_json(OUT, document)
	elif OUT.read_bytes() != canonical_bytes(document):
		raise SystemExit("Riverboat Gambler runtime evidence drifted from its raw runs")


if __name__ == "__main__":
	main()

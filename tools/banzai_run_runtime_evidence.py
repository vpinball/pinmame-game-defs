"""Derive Banzai Run L-3's compact runtime evidence from the retained harness runs.

Two kinds of run: the ROM's own service tests, which name every coil, lamp and switch on the
displays and watch the ball lifter, and a game played by direct switch writes on both playfields.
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
OUT = ROOT / "evidence/runtime/williams/banzai-run-l3-service-and-gameplay.json"
SCENARIOS = Path("tools/harness-scenarios/system-11")
HARNESS = "banzai-run-1988/harness"
GAME = "bnzai_l3"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM = "4db9de9e5bada35eadfc1c2bbb7fb8897a24ad14ebe9d7c5800c20a28b5f6181"
MANIFEST = "ac22b61fac1f11b47e03934580297c0fb9a68ee56a5966e412698df03fcffb74"
# Run -> digest of its raw trace, digest of its committed scenario.
RUNS = {
	"nvram-init": ("ba9223817e5c086ed1bf37351e21674f394273faecdeddc28276b07ad16ee8b9", "351eb4f634d8741cb8f5bb0c1c2efe3455f5941f1064dd8366331c9e7b2402ed"),
	"coil-test": ("b14a29d518b9521c6199673a27fd34ea776409bbbb9b93110bb6930916588797", "fb0917939712332c6253db97fe602e1ef696c300f13a69199fc1c4504885eb47"),
	"single-lamps": ("53e9f2daeb41a64ca12ae9301f78c494e96fea8cc8d77577e73168a8abfd38cc", "f3f58490d708901d9e9f331b82186a3d7d22ca8295b55081445c51e3c1a656ea"),
	"switch-levels": ("79eec20d127c5b1539850e0f5885d0a29875e4d514f7b69511f5ec27cd1fb82a", "54aaaff2eaf95e84ffa5d1522e9cd5850463cddf54effba9884ae4692999bf7f"),
	"lifter-test": ("9baaf6ee67f750c5690d4ce50c0069ad5364d10853ac54b3e8dcce6f9f3359e6", "89d8bde22c805f14c8db415705f097c07ce206646a3f98a4935be11acd1a1b97"),
	"gameplay": ("98a4aeaf1d22767ab59cb253a1bcaadf25efc1b685869f400a778699ff6c31bc", "aa75ee0797c240462c87ce4fca37516ca7f080f258fcf681cd79b50e5c896709"),
}
SELECT, LAMPS_RELAY, MOTOR, MAGNET, POST, FLIPPERS = 12, 22, 15, 13, 5, 9
# The step of COIL TEST -> the public address that moves, in the order of the test.
COILS: tuple[tuple[int, str], ...] = (
	(1, "OUTHOLE"), (25, "LEFT SPINNER"), (2, "BALL RELEASE"), (26, "RIGHT SPINNER"), (3, "BALL POPPER"), (27, "1 OF 6/ ARROW"), (4, "BALL CANNON"), (28, "2 OF 6/ SPEED-O"),
	(5, "FLIPPER POST"), (29, "3 OF 6/ U. PF. HI"), (6, "FRESTYL. KICKER"), (30, "4 OF 6/ U. PF. LO"), (7, "KNOCKER"), (31, "5 OF 6/ TACH."), (8, "CENTER EJECT"), (32, "6 OF 6/ CAPTIVE"),
	(9, "FLIPPER UP/DN"), (10, "LOWER ILLUM."), (11, "UPPER ILLUM."), (12, "A-C SEL. RELAY"), (13, "LIFTER MAGNET"), (14, "KICK BACK"), (15, "LIFTER MOTOR"), (16, "LEFT EJECT"),
	(17, "L. JET BUMPER"), (18, "LEFT KICKER"), (19, "U.R. JET BUMPER"), (20, "RIGHT KICKER"), (21, "L.R. JET BUMPER"), (22, "LAMPS UP/DN"),
)


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def one(items: list[dict[str, Any]], label: str) -> dict[str, Any]:
	matches = [item for item in items if item["label"] == label]
	if len(matches) != 1:
		raise ValueError(f"expected one {label!r}, found {len(matches)}")
	return matches[0]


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
	return "?"


def text(lines: list[list[int]]) -> str:
	return " ".join(" ".join("".join(map(glyph, line)) for line in lines).split())


def letters(value: str) -> str:
	"""The display draws 5 and S, and 0 and O, with one pattern each; compare names without that difference."""
	return value.replace("5", "S").replace("0", "O").replace(" ", "")


def lines_at(run: dict[str, Any], time_s: float) -> list[list[int]]:
	out = []
	for index in (0, 1):
		shown = [e for e in run["events"] if e["event"] == "display" and e["index"] == index and e["time_s"] <= time_s]
		if not shown:
			raise ValueError("no display frame")
		out.append(shown[-1]["segments"])
	return out


def states(step: dict[str, Any], channel: str) -> dict[int, list[int]]:
	return {item["number"]: item["states"] for item in step["transitions"][channel]}


def level(run: dict[str, Any], number: int, time_s: float) -> int:
	"""The state of a solenoid address at a time; an address that never moved is off."""
	return ([e["state"] for e in run["events"] if e["event"] == "solenoid" and e["number"] == number and e["time_s"] <= time_s] or [0])[-1]


def coil_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each step of COIL TEST: the address that moves, whether the select relay is energized with it, and the name on the displays."""
	start = one(run["snapshots"], "locate COIL TEST")["time_s"]
	events = [e for e in run["events"] if e["event"] == "solenoid" and e["time_s"] > start]
	pulses = [e for e in events if e["state"] == 1]
	# The select relay pulls in before each load of its C side; that pull is not a step of its own. The lamp relay stands energized when the test starts and its step only changes it.
	steps = [e for i, e in enumerate(pulses) if e["number"] != LAMPS_RELAY and not (e["number"] == SELECT and i + 1 < len(pulses) and 25 <= pulses[i + 1]["number"] <= 32)]
	order = [address for address, _ in COILS if address != LAMPS_RELAY]
	if len(steps) < 2 * len(order) or any(e["number"] != order[i % len(order)] for i, e in enumerate(steps)):
		raise ValueError("the coil sequence differs")
	rows = []
	for step, (address, name) in enumerate(COILS, 1):
		mine = [e for e in events if e["number"] == LAMPS_RELAY] if address == LAMPS_RELAY else [e for e in steps if e["number"] == address]
		for pulse in mine[:2]:
			seen = text(lines_at(run, pulse["time_s"] + .15))
			if letters(seen) != letters(name):
				raise ValueError(f"step {step} reads {seen!r}, expected {name!r}")
			# Only the loads 1 to 8 and 25 to 32 hang on the relay; after the last of them it stays energized for a while.
			if (address <= 8 or address >= 25) and bool(level(run, SELECT, pulse["time_s"] + .03)) != (address >= 25):
				raise ValueError(f"{address}: the select relay is in the wrong state")
		if address == LAMPS_RELAY and [e["state"] for e in mine[:3]] != [0, 1, 0]:
			raise ValueError("the lamp relay's step differs")
		rows.append({"step": step, "address": address, "name": name, "select_relay": 25 <= address <= 32})
	return rows


# SINGLE LAMPS: designator -> name. Designators 65 to 72 light the public lamps 17 to 24 with the lamp relay released.
LAMPS: dict[int, str] = {
	1: "B. HILL", 2: "RANK-1", 3: "RACE AGAIN", 4: "BALL IN PLAY", 5: "KIKBACK", 6: "CAPTIVE EX. BALL", 7: "50000", 8: "25000", 9: "CENT. EJ. LOCK", 10: "CENT. EJ. FRESTYL.", 11: "CENT. EJ. TIM. LOK.",
	12: "CENT. EJ. KIKBACK", 13: "LEFT SPINNER", 14: "GREEN LANE 1", 15: "GREEN LANE 2", 16: "GREEN LANE 3", 17: "SUPER", 18: "CYCLE", 19: "STUNT", 20: "DUB. LAP", 21: "SPOT", 22: "RIGHT SPINNER",
	23: "FLIPPER LANES", 24: "1 LAP TARGETS", 25: "FRESTYL. LO BLUE", 26: "FRESTYL. HI BLUE", 27: "FRESTYL. LO YEL.", 28: "FRESTYL. HI YEL.", 29: "FRESTYL. LO GRN.", 30: "FRESTYL. HI GRN.",
	31: "FRESTYL. LO RED", 32: "FRESTYL. HI RED", 33: "RANK 6", 34: "RANK 5", 35: "RANK 4", 36: "RANK 3", 37: "RANK 2/ UP. LOCK", 38: "LEFT YELLOW", 39: "CENTER YELLOW", 40: "RIGHT YELLOW",
	41: "LOW RED", 42: "CENTER RED", 43: "U. RED", 44: "L. BLUE", 45: "CENTER BLUE", 46: "UPPER BLUE", 47: "CH. BLU./ DEF. BLU.", 48: "CH. YEL./ DEF. YEL.", 49: "CH. GRN./ DEF. GRN.",
	50: "CH. RED/ DEF. RED", 51: "PR. BLUE", 52: "PR. YEL.", 53: "PR. GRN.", 54: "PR. RED", 55: "RIGHT OUTLANE", 56: "POPPER", 57: "LEFT OUTLANE",
	**{58 + i: f"LAPS {n}" for i, n in enumerate((1, 2, 3, 4, 5, 10, 20))},
	65: "JUMP 2X", 66: "UPPER EX. BALL", 67: "RANK-1", 68: "TARGET A", 69: "TARGET B", 70: "TARGET C", 71: "POST",
}
# SWITCH LEVELS: the name that each closed switch shows. 1 shows none, and 25 and 34 follow the flipper column.
SWITCHES: dict[int, str] = {
	2: "PLAYFLD. TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HISCORE RESET", 9: "OUTHOLE", 10: "LOWER TROUGH", 11: "CENTER TROUGH",
	12: "UPPER TROUGH", 13: "LEFT EJECT", 14: "GREEN LANE 1", 15: "GREEN LANE 2", 16: "GREEN LANE 3", 17: "CENTER EJECT", 18: "CENTER RED", 19: "BALL SHOOTER", 20: "RIGHT OUTLANE", 21: "LEFT SPINNER",
	22: "RIGHT SPINNER", 23: "L. FLIPR. LANE", 24: "R. FLIPR. LANE", 26: "RAMP HI EXIT", 27: "L. JET BUMPER", 28: "U.R. JET BUMPER", 29: "L.R. JET BUMPER", 30: "LEFT KICKER", 31: "RIGHT KICKER",
	32: "LEFT OUTLANE", 33: "RAMP ENTRNCE", 35: "RAMP LO EXIT", 36: "BALL CANNON", 37: "LO. CAPT. BALL", 38: "LEFT YELLOW", 39: "CENTER YELLOW", 40: "RIGHT YELLOW", 41: "LOW RED", 42: "FRESTYL. HI BLUE",
	43: "UP. RED/ FR. L. YE.", 44: "LO. BLU./ FR. U. YE.", 45: "CENTER BLUE", 46: "UPPER BLUE", 47: "L. 1LAP/ FR. L. RD.", 48: "R. 1LAP/ FR. U. RD.", 49: "FRESTYL. LO BLUE", 50: "FLIPPER POST",
	51: "LOWER LIFTER", 52: "CLIFF JUMP", 53: "DEFEAT YELLOW", 54: "DEFEAT BLUE", 55: "UP. CAPT. BALL", 56: "DEFEAT GREEN", 57: "FRESTYL. LO GRN.", 58: "FRESTYL. HI GRN.", 59: "DRAIN CHANNEL",
	60: "TARGET A", 61: "TARGET B", 62: "TARGET C", 63: "UPPER LIFTER", 64: "BALL POPPER", 82: "R. FLIPR. BUTTON", 84: "L. FLIPR. BUTTON",
}
NO_NAME = (1, 25, 34)


def lamp_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each designator of SINGLE LAMPS: the public lamp that blinks with it, the state of the lamp relay, and the name on the displays."""
	rows, labels = [], [s["label"] for s in run["snapshots"]]
	for number, name in LAMPS.items():
		at = labels.index(f"Credit: step to designator {number + 2:02}" if number < 71 else "Credit: step past 72")
		begin, end = run["snapshots"][at - 1]["time_s"], run["snapshots"][at]["time_s"]
		blinking = {e["number"] for e in run["events"] if e["event"] == "lamp" and begin < e["time_s"] <= end}
		lamp, relay = (number, 1) if number <= 64 else (number - 48, 0)
		previous = 64 if number == 65 else lamp - 1
		# The previous lamp may still go out after the button is pressed.
		if lamp not in blinking or not blinking <= {lamp, previous} or level(run, LAMPS_RELAY, end) != relay:
			raise ValueError(f"designator {number} blinks {sorted(blinking)}")
		seen = text(lines_at(run, end))
		if letters(seen) != letters(name):
			raise ValueError(f"lamp {number} reads {seen!r}, expected {name!r}")
		rows.append({"designator": number, "address": lamp, "lamp_relay": relay, "name": name})
	return rows


def standing_name(run: dict[str, Any], label: str) -> str:
	"""The text that stands longest on the displays while a switch is held."""
	step, end = one(run["steps"], label), one(run["snapshots"], label)["time_s"]
	times = [e["time_s"] for e in run["events"] if e["event"] == "display" and e["index"] in (0, 1) and end - step["settle_s"] - .05 < e["time_s"] <= end + .2]
	stands: dict[str, float] = {}
	for begin, until in zip(times, [*times[1:], end + .2]):
		shown = text(lines_at(run, begin))
		stands[shown] = stands.get(shown, 0) + until - begin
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


def moved(run: dict[str, Any], number: int, state: int, after: str) -> float:
	"""When ``number`` first takes ``state`` after the end of one step."""
	begin = one(run["snapshots"], after)["time_s"]
	times = [e["time_s"] for e in run["events"] if e["event"] == "solenoid" and (e["number"], e["state"]) == (number, state) and e["time_s"] > begin]
	require(bool(times), f"solenoid {number} goes to {state} after {after!r}")
	return times[0]


def lifter_note(run: dict[str, Any]) -> str:
	on, off = one(run["steps"], "Credit: lifter on"), one(run["steps"], "Credit: lifter off")
	require(states(on, "solenoids") == {MOTOR: [1]} and states(off, "solenoids") == {MOTOR: [0]}, "the credit button starts and stops the motor")
	shown = lambda label: letters(text(lines_at(run, one(run["snapshots"], label)["time_s"])))
	stages = [shown(f"cycle 2: {which}") for which in ("lower lifter switch going down", "lower lifter switch going up", "upper lifter switch going up", "upper lifter switch going down")]
	require(stages == [f"LIFTERON{n}" for n in (1, 2, 3, 4)], "the four stages of a cycle")
	require(shown("wrong switch") == "LIFTERON44", "a switch out of order shows an error code")
	return (
		"LIFTER TEST. The credit button switches the lifter motor 15 on and off. One turn of the cycle closes 51 twice and then 63 twice; the displays count its four stages. "
		"63 again in place of 51 shows the error code 44.")


# Lower playfield: step label -> switch, the outputs that answer, apart from the relays of the light shows.
ANSWERS: dict[str, tuple[int, dict[int, list[int]]]] = {
	"left jet": (27, {}), "upper right jet": (28, {}), "lower right jet": (29, {}), "left slingshot": (30, {18: [1, 0]}), "right slingshot": (31, {20: [1, 0]}),
	"left flipper button held": (84, {47: [1], 48: [1]}), "left flipper button released": (84, {47: [0], 48: [0]}),
	"right flipper button held": (82, {45: [1], 46: [1]}), "right flipper button released": (82, {45: [0], 46: [0]}),
	"ball in the ball cannon": (36, {4: [1, 0]}), "left outlane": (32, {14: [1, 0]}), "left outlane again": (32, {14: [1, 0]}),
}


def gameplay_note(run: dict[str, Any]) -> str:
	steps, snaps = (lambda label: one(run["steps"], label)), (lambda label: one(run["snapshots"], label)["time_s"])
	coils = lambda label: states(steps(label), "solenoids")
	# Calibration at power-on, then the run to the lower end at the start of a game.
	require(coils("auto up").get(POST) == [1, 0] and coils("post switch closes") == {POST: [0]}, "the post is pulsed while 50 is open")
	require(level(run, MOTOR, snaps("auto up")) == 1, "the motor runs at power-on")
	require(all(coils(f"calibration {n}: upper lifter switch going down").get(MOTOR) == [0] for n in (3, 4, 5)) and not coils("calibrated, motor parked"), "the motor parks after the fifth cycle")
	require(coils("motor runs at the start of the game").get(MOTOR) == [1] and coils("start: lower switch going down").get(MOTOR) == [0], "the start of a game runs the carrier to the lower switch")
	require(coils("start: lower switch going down").get(2, [])[:2] == [1, 0], "the first ball is released after it")
	# The lift: eject hole, motor, magnet, upper end, post.
	# The target is hit again later; the first hit is the one that completes the three.
	yellow = next(step for step in run["steps"] if step["label"] == "right yellow target")
	require(states(yellow, "lamps").get(48, []).count(1) > 5, "the third yellow target flashes lamp 48")
	require(not {16, 13} & set(coils("ball in the left eject hole")), "the eject hole keeps the ball")
	motor = moved(run, MOTOR, 1, "ball in the left eject hole")
	magnet = moved(run, MAGNET, 1, "ball in the left eject hole")
	away = "the ball has left the eject hole with the carrier"
	require(motor < magnet < snaps("lift: lower switch going up"), "the magnet pulls in after the motor starts")
	require(coils(away).get(FLIPPERS) == [1] and level(run, LAMPS_RELAY, snaps(away)) == 0, "the flippers and the lamp column change over on the way up")
	require(coils("lift: upper switch going up").get(MAGNET) == [0], "the magnet lets go at the upper switch")
	require(coils("post pulsed on the upper playfield").get(POST) == [1] and coils("post switch opens") == {POST: [0]}, "the post goes up")
	require(coils("return: lower switch going down").get(MOTOR) == [0], "the carrier returns to the lower switch")
	post = moved(run, POST, 1, "target C") - moved(run, POST, 1, "lift: upper switch going up")
	require(5 < post < 17, "the post is pulsed again after its time")
	for side, number, held in (("left", 84, {47: [1], 48: [1]}), ("right", 82, {45: [1], 46: [1]})):
		label = f"{side} flipper button held on the upper playfield"
		require(coils(label) == held and steps(label)["switch"] == number, "the flipper outputs on the upper playfield")
	require(coils("ball in the ball popper").get(3) == [1, 0], "the ball popper kicks")
	search = coils("ball in the center eject")
	require({1, 3, 4, 5, 8, 16} <= set(search) and search.get(FLIPPERS) == [0] and search.get(LAMPS_RELAY) == [1], "the ball search and the change back to the lower playfield")
	for label, (switch, expected) in ANSWERS.items():
		seen = {k: v for k, v in coils(label).items() if k not in (10, 11, SELECT, *range(25, 33))}
		if steps(label)["switch"] != switch or seen != expected:
			raise ValueError(f"{label}: switch {steps(label)['switch']} gives {seen}")
	require(8 in coils("ball in the center eject again"), "the center eject kicks")
	require(23 not in coils("plumb bob tilt") and coils("playfield tilt").get(23) == [0], "the playfield tilt ends the ball")
	require(coils("ball in the outhole").get(1, [])[:1] == [1] and coils("outhole empty").get(2, [])[:2] == [1, 0], "the outhole and the ball release")
	return (
		"Direct switch writes, three balls in the trough. At power-on the lifter motor 15 runs and the post coil 5 is pulsed while 50 is open. After the third, fourth and fifth cycle of 51, 51, 63, 63 the motor stops; after the fifth it stays off. "
		f"A new game runs the motor until 51 closes once, then 2 releases a ball. With 38, 39 and 40 made, lamp 48 flashes and a ball on 13 is not kicked out: motor 15 starts, the magnet 13 follows {magnet - motor:.2f} s later, "
		f"the flipper relay 9 pulls in and the lamp relay 22 drops out on the way up, the magnet lets go after 63, and 5 is pulsed until 50 opens. 5 is pulsed again {post:.1f} s later. The carrier returns and the motor stops at 51. "
		"On both playfields 82 holds 45 and 46, and 84 holds 47 and 48. 64 pulses 3. When play goes on below, the ROM searches for the ball with 1, 3, 4, 5, 8 and 16, releases 9 and energizes 22. "
		"30 and 31 pulse 18 and 20; 27, 28 and 29 pulse nothing. 17 pulses 8, 36 pulses 4, and 32 pulses 14. A closure of 1 only warns; 2 drops 23. 9 pulses 1, and 2 follows.")


def build(review_root: Path) -> dict[str, Any]:
	folder = review_root / HARNESS
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("the retained harness folder differs from its pin")
	runs, raw = {}, []
	nvram = sha(folder / f"nvram-init-state/nvram/{GAME}.nv")
	for name, (digest, scenario_digest) in RUNS.items():
		scenario = SCENARIOS / f"banzai-run-{name}.json"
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
		"coil-test": {"note": "COIL TEST, every step of the cycle with the name on the displays 0.15 s after the pulse, and whether the select relay 12 was energized with it. The lamp relay 22 stands energized when the test starts; its step changes it: " + dump(coil_rows(runs["coil-test"])),
			"limitation": "A pulse and a name do not prove that a load is fitted, nor where it is."},
		"single-lamps": {"note": "SINGLE LAMPS, the public lamp that blinks with each designator, the state of the lamp relay 22, and the name on the displays: " + dump(lamp_rows(runs["single-lamps"])),
			"limitation": "The run ends on designator 71; 72 was not stepped through. The display draws 5 and S, and 0 and O, alike. A name does not say where the bulb is."},
		"switch-levels": {"note": "SWITCH LEVELS, the name that stands longest on the displays while each public switch is held closed: " + dump(switch_rows(runs["switch-levels"])),
			"limitation": "null means that no name appeared. 25 and 34 are rewritten from the flipper column, so they were reached through 84 and 82. A name does not prove that a switch is fitted."},
		"lifter-test": {"note": lifter_note(runs["lifter-test"]), "limitation": "The scenario closes 51 and 63 itself; the run shows the order that the ROM expects, not how the carrier moves."},
		"gameplay": {"note": gameplay_note(runs["gameplay"]), "limitation": "Switch writes stand in for the ball, the carrier and the post. An output that stayed still is not proved unused."},
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["williams.banzai-run.1988"], "driver_ids": [GAME], "extractor": {"id": "tools/banzai_run_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and a ROM set from the owner's library; ROM bytes and NVRAM remain external."},
		"runtime": {"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROM,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game bnzai_l3 --rom-path <read-only-roms> --work-dir <fresh-state> --handle-mechanics 0 --scenario <committed-scenario> --output <external-run.json>",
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
	if {r["designator"]: r["name"] for r in rows_of(document, "single-lamps")} != LAMPS:
		raise ValueError("compact lamp names differ")
	if {(r["address"], r["lamp_relay"]) for r in rows_of(document, "single-lamps")} != {(n, 1) for n in range(1, 65)} | {(n, 0) for n in range(17, 24)}:
		raise ValueError("compact lamp addresses differ")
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
		raise SystemExit("Banzai Run runtime evidence drifted from its raw runs")


if __name__ == "__main__":
	main()

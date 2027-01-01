"""Derive Gilligan's Island L-9's compact runtime evidence from the retained harness runs.

Three kinds of run: the ROM's own service tests, which name every switch, coil, flasher, lamp and
illumination string on the dot-matrix display and turn the island; power-on runs that show how the
ROM homes the island; and games played by direct switch writes. Every assertion about a run is
checked against its raw trace and its saved frames before the compact file is written.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from hurricane_runtime_evidence import LAMP_ROWS, SWITCH_ROWS, Run, one, require, rows_of, sha, wires
from pinmame_game_defs.jsonio import canonical_bytes, write_json
from wpc_dmd_text import WIDTH, load_glyphs, pixels

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence/runtime/bally/gilligan-s-island-l9-service-and-gameplay.json"
SCENARIOS = Path("tools/harness-scenarios/wpc-alpha")
HARNESS = "gilligan-s-island-1991/harness"
GAME = "gi_l9"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM = "2ee2fe74b0be545e4cb7af1d56b11a018f604eb609d049ed75bca8ca96ebb042"
MANIFEST = "62dbed5869845c30f5ae8fdad6cf747e6323abf4b6f129b60e039526565723ee"
# Run -> digest of its raw trace, digest of its committed scenario, PinMAME mechanisms in use:
# 1 is the ramp, 2 the island.
RUNS = {
	"switch-edges": ("3cf487fb29322cd95c703bbdf498287f81f03a1c62e5757ecf7741ddb53df8f8", "c6c4c3bfd40370ee9f9e9c81a2ac7aa55df2cffcdb002093c7d95133698116fe", 0),
	"switch-levels": ("6e611849c34e47e65c292836abfa27f2b32b3d715bd747a40537e082111293c4", "a3ae045abf272b820c1de29a786dbc250ba99198669f0c27335edea883a5bac5", 0),
	"solenoid-test": ("16eaaf69d8a90f3996bda0b0e1b270a0200d9a4914fbb3b8934fd4c53e1eb6ce", "d392ffb4d8b6b9cc784b98ef36e9aa07420d4e45aef5c0255c2e7abb92678ebf", 0),
	"flasher-test": ("0b9d4be311ffa96d8ccec1d10d112cd2a55a8f969316d71e2d8d6a156eb0aa14", "aa1016d7c249716fe64c1b8fc5fd6b6074b6b00eec38d7b03478819609c12cd4", 0),
	"gi-test": ("0e24081d8036d018604d3b05cef5f3e9f0b5df4834921189a263d1c3087a203f", "e4674a14348b56708f5eae2945c15d221b2af7f64622c41ce7caa4626bfbd748", 0),
	"gi-information": ("c2bdc680b528972b449cc8e4300ccff7cfef78c48004e6496c24a2054d3d9943", "15323a7dfae7f1b8f0e6b08639084449f816f3442b78d0f96e0d00828802fb14", 0),
	"single-lamps": ("e741d575cc97ce30ea548bb03fe27e64e6d0a5b9506669f705794af1274f3933", "5c2f2511aa13792a4709a916c7422b7244ba3b51124d550640f04f8956da800a", 0),
	"motor-test": ("a9237d9ddd498711c65628e9f09c16314ff7b6043ecdb396c42dea3049b98dfb", "3bea4f47c9fc78f9680a8fe7eb69c17c52755870c2839afb0390e79d4fbe67d7", 3),
	"island-homing": ("313f26c2087d98ecc347c41eba8b829b386be3b7e334000066f380ff6b8a58c9", "832344de0278224cf0ea9b6f4fce3c2ee0aafde56aafc83fa1f3843e701f0d9e", 1),
	"island-lock-stuck": ("4cadec610c5a810fc18626ce3d38346a0b805a872c6f37f4a6583eaf5133aec5", "15c7c547efa99c892430cd68f6b009c9cc26da3ee49251bc6042454b4a19305d", 1),
	"flippers-in-play": ("86855bdf8406434209cdfc77f63e1f27b27f996ac99405ec0310cf763c97ec3a", "216c9b4358088835e712ccda1720598e1995d9d588dba420232abc6d59521fb1", 3),
	"ball-in-play": ("7adc7ce9c9118175af73d78fc858909bad49a8f10861b98da576753ca40564e9", "04c955b8b619c9b6f2c2f5994edbc7b66358a1d40a1fb8fd9ca6b889b5c7f241", 3),
	"lava-seltzer": ("01ec5e8b651715c8c440f76e7d53e967bec078dd84fddee4e3eeccff8cd87a7b", "ad64b12559ae1ef939cdb150211456a5b5c7821a62eae78849316f50fc067a7b", 3),
	"lava-seltzer-other-exit": ("6390266807f1cf1a6cba748ed20bbc2bfdc3423a8c543f2fd471fe42760f3639", "417132e3e29fbb7f6651b38a7f4f98d2087b1b4f3e5be2d36e39aa421df331bd", 3),
}
# Two shapes that this ROM draws and the shared table lacks: a D set against a period, and the hyphen.
GLYPHS = {"6:f228a28a2f01": "D.", "5:1f": "-"}
COLUMNS = ("BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY")
LAMP_COLUMNS = ("BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY")
# T.1 SWITCH EDGES: the name of each matrix address.
SWITCHES: dict[int, str] = {
	13: "START BUTTON", 14: "PLUMB BOB TILT", 15: "NOT USED", 16: "TROUGH LEFT", 17: "TROUGH RIGHT", 18: "OUTHOLE", 21: "SLAM TILT", 22: "COIN DOOR CLOSED", 23: "TICKET OPTO.", 24: "ALWAYS CLOSED",
	25: "LEFT OUT LANE", 26: "LEFT RETURN LN", 27: "RIGHT RETURN LN", 28: "RIGHT OUT LANE", 31: "PAYOFF MID. LEFT", 32: "RIGHT 10PT", 33: "LEFT LOCK", 34: "NOT USED", 35: "LEFT STAND UP",
	36: "LEFT BANK LEFT", 37: "LEFT BANK MIDDLE", 38: "LEFT BANK RIGHT", 41: "LEFT JET", 42: "RIGHT JET", 43: "BOTTOM JET", 44: "LEFT SLING", 45: "RIGHT SLING", 46: "RIGHT BANK LEFT",
	47: "RIGHT BANK MID.", 48: "RIGHT BANK RIGHT", 51: "LAGOON - N", 52: "LAGOON - O", 53: "LAGOON - O", 54: "LAGOON - G", 55: "LAGOON - A", 56: "LAGOON - L", 57: "RAMP-SUP", 58: "JET 10PTS",
	61: "ISLAND ENTRANCE", 62: "RAMP STATUS", 63: "LEFT LOOP", 64: "RIGHT LOOP", 65: "S-TURN", 66: "BALL POPPER", 67: "TOP EJECT", 68: "TOP RIGHT", 71: "PAYOFF TOP LEFT", 72: "PAYOFF TOP RITE",
	73: "PAYOFF BOT RITE", 74: "PAYOFF BOT. LEFT", 75: "LOCK LANE", 76: "WHEEL LOCK", 77: "WHEEL OPTO", 78: "SHOOTER", 81: "NOT USED", 82: "NOT USED", 83: "TOP LEFT LOOP", 84: "TOP RIGHT LOOP",
	85: "NOT USED", 86: "NOT USED", 87: "NOT USED", 88: "NOT USED",
}
FLIPPER_COLUMN = {112: (11, "RIGHT FLIPPER", (45, 46)), 114: (12, "LEFT FLIPPER", (47, 48))}
# Switches whose name appears when the public input goes to 0: the strap and the two inverted contacts.
ON_ZERO = (24, 76, 77)
COILS = {1: "LEFT LOCK", 2: "ISLAND-LOCK", 3: "OUTHOLE", 4: "BALL-POPPER", 5: "R-SLING", 6: "L-SLING", 7: "KNOCKER", 8: "KICK-BACK", 10: "TROUGH", 12: "ISLAND LIGHT", 13: "L-JET", 14: "R-JET", 15: "B-JET",
	16: "TOP-EJECT", 23: "RAMP-UP", 24: "RAMP-DOWN"}
FLASHERS = {17: "FLS HEAD 1", 18: "FLS ISLAND", 19: "FLS LEFT BANK", 20: "FLS LEFT FLIP", 21: "FLS RIGHT FLIP", 22: "FLS HEAD 2", 25: "FLS RIGHT BANK", 26: "FLS JACKPOT -2-", 27: "FLS TITLE -2-",
	28: "FLS INS. PROF."}
LAMPS: dict[int, str] = {
	11: "OUTLN B.BALL", 12: "OUTLN 2 MILL", 13: "OUTLN GODS", 14: "OUTLN 500K", 15: "OUTLN 100K", 16: "LEFT RETURN", 17: "RIGHT RETURN", 18: "RIGHT OUTLN",
	21: "LAGOON - N", 22: "LAGOON - O", 23: "LAGOON - O", 24: "LAGOON - G", 25: "LAGOON - A", 26: "LAGOON - L", 27: "TOP LOCK TOP", 28: "TOP LOCK BOT.",
	31: "LEFT BK LEFT", 32: "LEFT BK MIDDLE", 33: "LEFT BK RIGHT", 34: "RIGHT BK LEFT", 35: "RIGHT BK MIDDLE", 36: "RIGHT BK RIGHT", 37: "POP READY TOP", 38: "POP READY BOT.",
	41: "ITEM 7", 42: "ITEM 6", 43: "ITEM 5", 44: "ITEM 1", 45: "ITEM 2", 46: "ITEM 4", 47: "ITEM 3", 48: "BONUS BALL", 51: "LEAF 1", 52: "LEAF 2", 53: "LEAF 3", 54: "LEAF 4", 55: "LEAF 5",
	56: "TREASURE", 57: "HEAD HUNTER", 58: "BANANAS", 61: "TURTLE TOP", 62: "TURTLE BOTTOM", 63: "TURTLE 2", 64: "TURTLE 3", 65: "KONA TOP", 66: "KONA BOTTOM", 67: "JUNGLE RUN TOP", 68: "JUNGLE RUN BOT.",
	71: "EJECT KICKER", 72: "EJECT RMP DN", 73: "EJECT SPOT", 74: "EJECT RMP DN", 75: "NU", 76: "ROPE TOP", 77: "ROPE BOTTOM", 78: "NU", 81: "NU", 82: "NU", 83: "NU", 84: "NU", 85: "NU", 86: "NU", 87: "NU",
	88: "START BUTTON",
}
# T.6: public string -> name, wires, playfield pins, backbox pins, fuse, driver.
STRINGS = (
	("INSERT RIGHT 4", "WHT-BRN BRN", "P.F. J120-7 120-1", "B.B. J121-7 121-1", "F110 5 AMP S.B.", "DRIVER Q18"),
	("PYFLD BOT. STRG 2", "WHT-ORN ORN", "P.F. J120-8 120-2", "B.B. J121-8 121-2", "F109 5 AMP S.B.", "DRIVER Q10"),
	("PYFLD MID. STRG 3", "WHT-YEL YEL", "P.F. J120-9 120-3", "B.B. J121-9 121-3", "F108 5 AMP S.B.", "DRIVER Q14"),
	("INSERT LEFT 1", "WHT-GRN GRN", "P.F. J120-10 120-5", "B.B. J121-10 121-5", "F107 5 AMP S.B.", "DRIVER Q16"),
	("PYFLD TOP STRING", "WHT-VIO VIO", "P.F. J120-11 120-6", "B.B. J121-11 121-6", "F106 5 AMP S.B.", "DRIVER Q12"),
)
STRING_STEPS = ("brown string", "orange string", "yellow string", "green string", "violet string")


def switch_rows(run: Run) -> list[dict[str, Any]]:
	rows = []
	for address in [c * 10 + r for c in range(1, 9) for r in range(1, 9)]:
		name, closing = SWITCHES.get(address), 0 if address in ON_ZERO else 1
		seen, number, pair = run.lines(f"{address} -> {closing}")
		require((seen, number) == (name or "SWITCH EDGES", f"T.1 LAST SW. {address}"), f"{address} is named {name}, not {seen}, {number}")
		row, column = address % 10 - 1, address // 10 - 1
		require(pair == f"WHT-{SWITCH_ROWS[row]} GRN-{COLUMNS[column]}", f"wires of {address}: {pair}")
		if address not in (22, 24, 76, 77):
			require(run.lines(f"{address} -> {1 - closing}")[0] == "SWITCH EDGES", f"{address} is unnamed again")
		rows.append({"address": address, "name": name, "wires": wires(pair)})
	# A contact that reads as closed while public 0 keeps its name on the display; going to 1 names nothing new.
	require(run.lines("76 -> 1")[1] == "T.1 LAST SW. 75" and run.lines("77 -> 1")[1] == "T.1 LAST SW. 76", "76 and 77 are not named when they go to 1")
	for address in range(111, 119):
		seen, number, _ = run.lines(f"{address} -> 1")
		if address in FLIPPER_COLUMN:
			matrix, name, outputs = FLIPPER_COLUMN[address]
			require((seen, number) == (name, f"T.1 LAST SW. {matrix}"), f"{address} is seen as {matrix}")
			require(set(run.moved(f"{address} -> 1")) == set(outputs), f"{address} moves {outputs}")
			rows.append({"address": address, "name": name, "wires": None, "seen_as": matrix})
		else:
			require(seen == "SWITCH EDGES" and not run.moved(f"{address} -> 1"), f"{address} does nothing")
			rows.append({"address": address, "name": None, "wires": None})
	return rows


def closed_switches(raster: bytes) -> set[int]:
	"""The matrix switches that the grid of T.2 draws as a ring of dots instead of one dot."""
	data, found = pixels(raster), set()
	for column in range(1, 9):
		for row in range(1, 9):
			x, y = 4 + 3 * column, 3 + 3 * row
			if all(data[(y + dy) * WIDTH + x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dx, dy) != (0, 0)):
				found.add(column * 10 + row)
	return found


def level_note(run: Run) -> str:
	for label, expected in (("no further switch closed", {24, 76, 77}), ("right flipper cabinet column 112 held", {11, 24, 76, 77}), ("left flipper cabinet column 114 held too", {11, 12, 24, 76, 77}),
			("76 -> 1", {24, 77}), ("76 -> 0", {24, 76, 77}), ("77 -> 1", {24, 76}), ("77 -> 0", {24, 76, 77})):
		seen = closed_switches(run.raster(one(run.data["snapshots"], label)))
		require(seen == expected, f"{label}: {sorted(seen)} are closed")
	return ("The grid of T.2, which draws every closed switch as a ring. With public 76 and 77 at 0 the grid shows 24, 76 and 77 closed; public 76 at 1 opens 76 and public 77 at 1 opens 77. Public 112 closes 11 and public 114 closes 12.")


def sweep_rows(run: Run, test: str, names: dict[int, str]) -> list[dict[str, Any]]:
	"""Each step of T.4 or T.5: the name, the wires and the one public output that pulses with it."""
	rows, before = [], None
	for step, (address, name) in enumerate(names.items()):
		labels = [label for label in run.labels(f"{test} step {step}") if label.split(",")[0] == f"{test} step {step}"]
		shown = [run.lines(label) for label in labels]
		require({line[0] for line in shown} - {""} == {name}, f"{test} {address} is named {name}")
		require({line[1] for line in shown} <= {f"{test} {address:02} REPEAT", f"{test} REPEAT"}, f"{test} {address} shows its number")
		[pair] = {line[2] for line in shown}
		pulses = {number for label in labels for number in run.moved(label)}
		require(address in pulses and pulses <= {address, before}, f"{test} {address} pulses {sorted(pulses)}")
		rows.append({"address": address, "name": name, "wires": wires(pair)})
		before = address
	return rows


def lamp_rows(run: Run) -> list[dict[str, Any]]:
	rows = []
	for step, (address, name) in enumerate(LAMPS.items()):
		labels = [label for label in run.labels(f"T.8 step {step}") if label.split(",")[0] == f"T.8 step {step}"]
		shown, lit = [run.lines(label) for label in labels], set().union(*(run.active(label) for label in labels))
		require({line[0] for line in shown} - {""} == {name}, f"lamp {address} is named {name}")
		require(all(line[1].endswith(f"LAMP {address}") for line in shown) and lit == {address}, f"lamp {address} blinks {sorted(lit)}")
		[pair] = {line[2] for line in shown}
		row, column = address % 10 - 1, address // 10 - 1
		require(pair == f"RED-{LAMP_ROWS[row]} YEL-{LAMP_COLUMNS[column]}", f"wires of lamp {address}: {pair}")
		rows.append({"address": address, "name": name})
	return rows


def string_rows(test: Run, information: Run) -> list[dict[str, Any]]:
	rows = []
	for address, (step, (name, pair, playfield, backbox, fuse, driver)) in enumerate(zip(STRING_STEPS, STRINGS, strict=True)):
		pages = {f"Start on the {step} (wires)": pair, f"{step}, Up (playfield connector)": playfield, f"{step}, Up (backbox connector)": backbox, f"{step}, Up (fuse)": fuse, f"{step}, Up (driver)": driver}
		for label, text in pages.items():
			require(information.lines(label)[:2] == (name, text), f"string {address}: {label}")
			require(information.active(label, "gis") == {address}, f"only string {address} is lit")
		rows.append({"address": address, "name": name, "screens": [pair, playfield, backbox, fuse, driver]})
	alone = [s["active_gis"] for s in test.data["snapshots"] if s["label"].startswith("T.6 step") and len(s["active_gis"]) == 1]
	require({g for gis in alone for g in gis} == {0, 1, 2, 3, 4}, "T.6 lights each string alone")
	return rows


def motor_note(run: Run) -> str:
	require(run.lines("Enter (start T.14 MOTOR TEST)")[:2] == ("OPTO SWITCH 1", "LOCK SWITCH 1"), "both switches read 1 at rest")
	require(run.lines("T.14 running, frame 2")[:2] == ("OPTO SWITCH O", "LOCK SWITCH O"), "both switches read O while the island turns")
	require(run.lines("T.14 running, frame 4")[:2] == ("OPTO SWITCH 1", "LOCK SWITCH 1"), "both switches read 1 again")
	began = one(run.data["steps"], "Enter (start T.14 MOTOR TEST)")["transitions"]["solenoids"]
	require({item["number"] for item in began} == {2, 9, 11}, "the test starts the island")
	events = [(e["time_s"], e["number"], e["state"]) for e in run.data["events"] if e["event"] == "solenoid" and e["number"] in (2, 9, 11)][6:]
	moves = [events[n:n + 6] for n in range(0, len(events), 6)]
	require(len(moves) == 7 and all([(number, state) for _, number, state in move] == [(11, 1), (2, 1), (2, 0), (9, 1), (9, 0), (11, 0)] for move in moves), "each move uses 11, 2 and 9 once")
	pauses = [later[0][0] - earlier[-1][0] for earlier, later in zip(moves, moves[1:])]
	require([n for n, pause in enumerate(pauses, 1) if pause > 6] == [5], "the long pause follows the fifth move")
	return ("T.14 MOTOR TEST with PinMAME's own island. Each move turns 11 on, pulses 2, runs 9 for less than a second and then drops 9 and 11. Five moves follow each other after about three seconds each, then the test waits longer and goes on. "
		"The display reads OPTO SWITCH 1 and LOCK SWITCH 1 at rest and O for both while the island turns.")


def homing_note(run: Run, stuck: Run) -> str:
	require({n: run.moved("lock coil 2 fires").get(n) for n in (2, 11)} == {2: [1], 11: [1]}, "2 and 11 come on together")
	require(run.moved("island motor 9 starts") == {2: [0], 9: [1]}, "9 starts after 76 went to 0")
	labels = [s["label"] for s in run.data["steps"]]
	first, last = labels.index("beam blocked 1"), labels.index("pin up, 76 -> 1")
	moved = {label: run.moved(label) for label in labels[first:last + 1] if run.moved(label)}
	require(moved == {"beam blocked 7": {11: [0]}, "notch 7": {9: [0]}}, f"11 and then 9 stop at the second wide notch: {moved}")
	require({n: stuck.moved("lock coil 2 fires").get(n) for n in (2, 11)} == {2: [1], 11: [1]} and stuck.moved("76 stays at 1") == {2: [0], 11: [0]}, "with 76 stuck the motor never starts")
	return ("The ROM looks for the island's home position after power-on. 2 and 11 fire together. When 76 goes to 0, 9 starts and 2 drops. The scenario then alternates 77 between blocked, 1, and a notch, 0, with every fifth notch held longer. "
		"11 drops while the beam is blocked before the second long notch and 9 stops in that notch; nothing else follows.")


def stuck_note(run: Run) -> str:
	require(all(item["number"] != 9 for s in run.data["steps"] for item in s["transitions"]["solenoids"]), "9 never runs")
	return "The same start with 76 held at 1: 2 and 11 fire and drop again, and motor 9 never starts."


def flipper_note(run: Run) -> str:
	for side, outputs in (("right", (45, 46)), ("left", (47, 48))):
		for when in ("in attract mode", "after the tilt"):
			require(not run.moved(f"{side} flipper button {when}"), f"{side} button {when}")
		require(run.moved(f"{side} flipper button in play") == {n: [1, 0] for n in outputs}, f"{side} button in play")
	require(all(not run.moved(f"matrix switch {n} closed directly in play") for n in (11, 12)), "writes to 11 and 12 do nothing")
	require(run.moved("trough coil fires for the first ball").get(31) == [1] and run.moved("plumb-bob tilt 3") == {31: [0]}, "31 follows the game")
	require(run.active("plumb-bob tilt 3", "gis") == set() and run.active("plumb-bob tilt 2", "gis") != set(), "the third tilt darkens every string")
	return ("31 comes on when the game starts and goes off at the third plumb-bob closure. While it is on, public 112 moves 45 and 46 and public 114 moves 47 and 48 for as long as they are held; in attract mode and after the tilt they move nothing. "
		"Writing 11 or 12 directly changes nothing. At the third plumb-bob closure all five illumination strings go dark.")


ANSWERS = {"left jet 41": 13, "right jet 42": 14, "bottom jet 43": 15, "left slingshot 44": 6, "right slingshot 45": 5, "left outlane 25": 8}
FLASHES = {"standup 36": 19, "standup 37": 19, "standup 46": 25, "standup 47": 25, "standup 51": 18, "standup 53": 18, "standup 56": 18, "lock lane 75": 20}


def ball_note(run: Run) -> str:
	require({n: run.moved("trough coil fires for the first ball").get(n) for n in (10, 31)} == {10: [1], 31: [1]}, "10 serves the ball and 31 starts with it")
	require(run.moved("first ball leaves the trough").get(23) == [1, 0], "23 raises the ramp as the ball is served")
	require(run.moved("top eject coil fires").get(16) == [1] and all(n in run.moved("top eject coil fires") for n in (2, 9, 11, 24)), "67 fires 16 and turns the island")
	for label, coil in ANSWERS.items():
		moved = {n: states for n, states in run.moved(label).items() if n < 12 or 12 < n < 17}
		require(moved == {coil: [1, 0]}, f"{label} fires {coil}: {moved}")
	for label, flasher in FLASHES.items():
		require(1 in run.moved(label).get(flasher, []), f"{label} flashes {flasher}")
	require(run.moved("lock lane 75").get(21) == [1, 0], "75 flashes 21 too")
	require(run.moved("ball popper coil fires").get(4) == [1] and run.moved("ball popper coil fires again").get(4) == [1], "66 fires 4")
	for label in ("island entrance 61", "island entrance 61 again", "island entrance 61, third", "island entrance 61, fourth", "island entrance 61, fifth"):
		require(run.moved(label).get(23) == [1, 0] and 24 not in run.moved(label), f"{label} raises the ramp")
	for label in ("payoff bottom left 74", "payoff bottom right 73", "payoff top right 72", "payoff top left 71"):
		require(1 in run.moved(label).get(24, []) and 23 not in run.moved(label), f"{label} lowers the ramp")
	require(set(run.moved("payoff middle left 31")) <= {12} and run.moved("ball in the left lock 33").get(24) == [1], "31 alone does nothing, 33 lowers the ramp")
	require(run.moved("left lock coil fires").get(1) == [1], "33 fires 1")
	require(run.moved("outhole coil fires").get(3) == [1] and run.moved("trough coil fires for the second ball").get(10) == [1], "18 fires 3 and then 10 serves")
	blinks = sum(1 for e in run.data["events"] if e["event"] == "solenoid" and e["number"] == 12 and e["state"] == 1)
	require(blinks > 40, "12 blinks through the ball")
	return ("One ball by direct switch writes, two balls in the trough. 10 serves the ball and 31 comes on with it; 23 raises the ramp as the ball leaves the trough. A ball held on 67 is ejected by 16 while 2, 11 and 9 turn the island and 24 lowers the ramp. "
		"41, 42 and 43 fire 13, 14 and 15; 44 fires 6 and 45 fires 5; 25 fires 8. 36 and 37 flash 19, 46 and 47 flash 25, 51, 53 and 56 flash 18, 75 flashes 20 and 21. Each closure of 61 raises the ramp with 23, and 71, 72, 73 and 74 lower it with 24. "
		"31 moves nothing by itself; a ball on 33 lowers the ramp and is kicked out by 1. A ball on 66 is thrown by 4. 18 fires 3, and with the trough full again 10 serves the next ball. From the first ball in play on, 12 blinks all the time.")


FORMULA = range(41, 48)
FORMULA_STEPS = (("pineapples", {44}, "the targets 36, 37 and 38"), ("coconuts", {41, 44}, "46, 47 and 48"), ("left standup 35: shrunken head", {41, 43, 44}, "35"), ("left loop 63 after it", {41, 43, 44, 47}, "the right loop, 64 to 84, 83 and 63"),
	("ramp standup 57: bananas", {41, 42, 43, 44, 47}, "57"), ("lock lane 75: shells", {41, 42, 43, 44, 45, 47}, "75"))


def seltzer_note(run: Run) -> str:
	lit = {label: run.active(label) for label, *_ in FORMULA_STEPS}
	for label, expected, _ in FORMULA_STEPS:
		require({n for n in lit[label] if n in FORMULA} == expected, f"{label}: {sorted(lit[label])}")
	require({37, 38, 46} <= run.active("top left loop 83, third turtle shot"), "the third turtle shot lights 46, 37 and 38")
	require(not {65, 66} & run.active("all seven ingredients") and {65, 66} <= run.active("lava seltzer mixed"), "65 and 66 light only after the popper")
	require({67, 68} <= run.active("all seven ingredients"), "67 and 68 are lit before it")
	require(run.moved("ball popper coil fires").get(4) == [1], "66 fires 4")
	for turn in range(1, 7):
		require(run.moved(f"jungle run {turn}: island entrance 61").get(23) == [1, 0], f"run {turn} raises the ramp")
		require({2, 9, 11, 24} <= set(run.moved(f"jungle run {turn}: payoff top left 71")), f"run {turn} turns the island")
	require([turn for turn in range(1, 8) if 7 in run.moved(f"jungle run {turn}: payoff top left 71")] == [6], "the knocker fires at the sixth run")
	require({17, 18, 19, 20, 22, 26} <= set(run.moved("jungle run 6: payoff top left 71")), "the sixth run flashes")
	return ("Kona's Treasure by direct switch writes. Formula lamps lit after each ingredient, in the order played: 44 after 36, 37 and 38; 41 after 46, 47 and 48; 43 after 35; 47 after the right loop, 64 to 84, 83 and 63; 42 after 57; 45 after 75; 46, together with 37 and 38, after the third shot over 63 and 83. "
		"67 and 68 are lit before the mixture is complete. 66 then fires 4, and only after that are 65 and 66 lit. Each of the first six runs, 61 and then 71, raises the ramp with 23, lowers it with 24 and turns the island with 2, 11 and 9; the sixth fires the knocker 7 and flashes 17, 18, 19, 20, 22 and 26.")


def other_exit_note(run: Run) -> str:
	for turn in (1, 2):
		require({2, 9, 11, 24} <= set(run.moved(f"jungle run {turn}: payoff bottom left 74")), f"run {turn} turns the island")
	for turn in range(3, 7):
		moved = run.moved(f"jungle run {turn}: payoff bottom left 74")
		require({2, 11} <= set(moved) and not {9, 23, 24} & set(moved), f"run {turn} fires only 2 and 11")
	require([turn for turn in range(1, 8) if 7 in run.moved(f"jungle run {turn}: payoff bottom left 74")] == [6], "the knocker fires at the sixth run")
	return ("The same mixture, with every run ending on 74 instead of 71. The first two runs turn the island with 2, 11 and 9 and lower the ramp with 24. In runs 3 to 6, 2 and 11 fire but neither 9 nor 24 follows; the sixth still fires the knocker 7.")


def build(review_root: Path) -> dict[str, Any]:
	folder, glyphs = review_root / HARNESS, load_glyphs() | GLYPHS
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("the retained harness folder differs from its pin")
	runs, raw = {}, []
	for name, (digest, scenario_digest, mechanics) in RUNS.items():
		scenario = SCENARIOS / f"gilligan-s-island-{name}.json"
		if sha(folder / f"{name}-run.json") != digest or sha(ROOT / scenario) != scenario_digest:
			raise ValueError(f"raw run or scenario drift: {name}")
		run = runs[name] = Run(folder, name, glyphs)
		data = run.data
		if (data["failure"], data["game"], data["library_sha256"], data["handle_mechanics"], data["scenario"]["sha256"]) != (None, GAME, LIBRARY, mechanics, scenario_digest):
			raise ValueError(f"invalid run parameters: {name}")
		raw.append({"name": name, "sha256": digest, "self_test_pulses": sum(s.get("pulses", 1) for s in data["steps"] if s.get("switch") == 8 and s["type"].startswith("pulse")),
			"scenario_path": scenario.as_posix(), "scenario_sha256": scenario_digest, "action_count": data["scenario"]["action_count"], "snapshot_count": len(data["snapshots"]),
			"watch_switches": data["watch_switches"], "initial_switches": data["initial_switches"], "retained_from": f"external:pinmame-review-artifacts/{HARNESS}/{name}-run.json",
			"nvram_initialization": "Empty state; the ROM restores its factory settings at power-on."})
	dump = lambda rows: json.dumps(rows, separators=(",", ":"))
	named = "A name and a pulse do not prove that a load is fitted, nor where it is."
	writes = "Switch writes stand in for the ball. An output that stayed still is not proved unused."
	notes = {
		"switch-edges": {"note": "T.1 SWITCH EDGES, the name and wires that each public switch shows when it closes; null means that no name appeared: " + dump(switch_rows(runs["switch-edges"])),
			"limitation": "Public 24, 76 and 77 show their names when they go to 0. 11 and 12 are rewritten from the flipper column, so 112 and 114 reach them. A name does not prove that a switch is fitted."},
		"switch-levels": {"note": level_note(runs["switch-levels"]), "limitation": "The grid shows what the ROM reads, not how a contact is built."},
		"solenoid-test": {"note": "T.4 SOLENOID TEST, the public output that pulses with each name and wire pair: " + dump(sweep_rows(runs["solenoid-test"], "T.4", COILS)), "limitation": named + " The test skips 9 and 11, which T.14 uses."},
		"flasher-test": {"note": "T.5 FLASHER TEST, the public output that pulses with each name and wire pair: " + dump(sweep_rows(runs["flasher-test"], "T.5", FLASHERS)), "limitation": named},
		"gi-test": {"note": "T.6 GENERAL ILLUMINATION in run mode: all strings at each brightness, then each of the public strings 0 to 4 alone.", "limitation": "The run shows the strings, not their bulbs."},
		"gi-information": {"note": "T.6 information screens, the wires, playfield and backbox pins, fuse and driver of each public string while it alone is lit: " + dump(string_rows(runs["gi-test"], runs["gi-information"])),
			"limitation": "The ROM prints one fixed set of pins for both connectors of every string; it does not know which one this game plugs in."},
		"single-lamps": {"note": "T.8 SINGLE LAMPS, the one public lamp that blinks with each name: " + dump(lamp_rows(runs["single-lamps"])), "limitation": "A name does not say where the bulb is."},
		"motor-test": {"note": motor_note(runs["motor-test"]), "limitation": "The two switches come from PinMAME's simulation of the island. It lets 76 follow 77, which the machine's lock switch does not do."},
		"island-homing": {"note": homing_note(runs["island-homing"], runs["island-lock-stuck"]), "limitation": "The scenario plays the lock switch and the opto, with lengths of its own choosing."},
		"island-lock-stuck": {"note": stuck_note(runs["island-lock-stuck"]), "limitation": "The run covers the power-on search only."},
		"flippers-in-play": {"note": flipper_note(runs["flippers-in-play"]), "limitation": "On the machine the cabinet buttons switch the flipper coils themselves."},
		"ball-in-play": {"note": ball_note(runs["ball-in-play"]), "limitation": writes},
		"lava-seltzer": {"note": seltzer_note(runs["lava-seltzer"]), "limitation": writes},
		"lava-seltzer-other-exit": {"note": other_exit_note(runs["lava-seltzer-other-exit"]), "limitation": "Observed only; the run does not explain why the motor stays off."},
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["bally.gilligan-s-island.1991"], "driver_ids": [GAME], "extractor": {"id": "tools/gilligans_island_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and a ROM set from the owner's library; ROM bytes and NVRAM remain external."},
		"runtime": {"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROM,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game gi_l9 --rom-path <read-only-roms> --work-dir <fresh-state> --handle-mechanics <0, 1 or 3> --scenario <committed-scenario> --dmd-dir <frames> --output <external-run.json>",
			"raw_runs": raw, "observations": {"service_language": "English", "runs": notes}},
	}


def validate_compact(document: dict[str, Any]) -> None:
	"""Check the core of the compact file when the raw runs are not at hand."""
	if document["source"]["sha256"] != MANIFEST or document["runtime"]["game"] != GAME:
		raise ValueError("wrong compact source or driver")
	switches = {row["address"]: row["name"] for row in rows_of(document, "switch-edges")}
	if {n: name for n, name in switches.items() if name and n < 100} != SWITCHES or {n for n, name in switches.items() if name and n > 100} != set(FLIPPER_COLUMN):
		raise ValueError("compact switch names differ")
	for run, names in (("solenoid-test", COILS), ("flasher-test", FLASHERS), ("single-lamps", LAMPS)):
		if {row["address"]: row["name"] for row in rows_of(document, run)} != names:
			raise ValueError(f"compact {run} names differ")
	if [(row["name"], *row["screens"]) for row in rows_of(document, "gi-information")] != list(STRINGS):
		raise ValueError("compact illumination screens differ")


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
		raise SystemExit("Gilligan's Island runtime evidence drifted from its raw runs")


if __name__ == "__main__":
	main()

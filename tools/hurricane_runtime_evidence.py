"""Derive Hurricane L-2's compact runtime evidence from the retained harness runs.

Two kinds of run: the ROM's own service tests, which name every switch, coil, flasher, lamp and
illumination string on the dot-matrix display, and three games played by direct switch writes. Every
assertion about a run is checked against its raw trace and its saved frames before the compact file is
written.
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
from wpc_dmd_text import WIDTH, load_glyphs, pixels, read_lines

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence/runtime/williams/hurricane-l2-service-and-gameplay.json"
SCENARIOS = Path("tools/harness-scenarios/wpc-fliptronic")
HARNESS = "hurricane-1991/harness"
GAME = "hurr_l2"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM = "cf9653ba31ed522112782fcbd0dcf825512bbc65e353bfb321074cf564efc759"
MANIFEST = "82ed80c91ac7d0f0a20af385e978ef700d90629bfae72c796eb3f282262d1388"
# Run -> digest of its raw trace, digest of its committed scenario.
RUNS = {
	"switch-edges": ("69854686ebc84ce83f0675d42ed2f2205fae5489b6b884de3e3b6929e1c80f36", "a433e6d8d2fb6732e003afaf73ca66c20c166f254a024db62200eb7e84609c7c"),
	"switch-levels": ("52dcc31d34599fb7fe42e37800ff3e1f98eedacd3b4c404e99f73b53c6183c5c", "9bc901223d34ab340a062ffb9ff6e64ac32089931338685f9cb4291c9f34a704"),
	"solenoid-test": ("f9b60eef4303c5c78787b2a0dda9c4a27ec880aa73ebc9ccb3ed856390c9f015", "2c07943722131922fdbb6569994be8d3abfa7c9fd0f1ae7e7c217a703068ef7a"),
	"flasher-test": ("52767cd97ae1eaedc79de72471a09b6c489108ff412233d7db059244fc773437", "2ab512013581bbca9f85534fbf82f58d25898f6583bca030cfa6819f6bce9258"),
	"gi-test": ("122dda556dfa93ae97d0f3c6b046bae2f371670020c4b2f8e05641b44eb0cf8e", "5a37ed240a168d8998dffe8167dddc869473d8e2862ff5c5e6b762427254a403"),
	"gi-information": ("2f5c44ed2299e086f9848668d9f882f5fb76d5d736eaf253c14d9f9d0bf7f177", "7b50c6af1e8ede4281232049f88c53e8d52af8ac75c12b0f28a680d172ab23d5"),
	"single-lamps": ("6b6b0ce6e18fe170a5f0bd6a14979619ec8d3af488f4e62d606adfa637b4f339", "99f9271ca1ec8b3ba86c85d9b189cb6a3b17614d882b3246a793579fcde0657e"),
	"flippers-in-play": ("6c3f8eb028a39bff6c45a92285bdcf1829e0e6692af29b25119200a4c098ca64", "eda6f7121bbc35b3bf31e79a1165af13b6920b839ef4fe615ceafee92b232727"),
	"ball-in-play": ("8f7b26b5cdce75cf256cbb7af8605aaa84d8535a0617ce4e429712772b38034a", "b0077afa3518abc5994e1c1bf3ea88d2d0579545c93c4bb21320d9205bd67412"),
	"multiball": ("232006dd0b7e316929d48ca74bac46d52ccda5683acb2ac6503699a62e591664", "1fb54cde4f07eb1767bbe18947ca870022c1560ec3eb9dec15dbcaf258f9a191"),
}
SHORT = {"BRN": "Brown", "RED": "Red", "ORN": "Orange", "YEL": "Yellow", "GRN": "Green", "BLU": "Blue", "VIO": "Violet", "GRY": "Gray", "BLK": "Black", "WHT": "White"}
# The second colour of each matrix wire, in order.
SWITCH_ROWS = ("BRN", "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
SWITCH_COLUMNS = ("BRN", "RED", "ORN", "YEL", "BLK", "BLU")
LAMP_ROWS = ("BRN", "BLK", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
LAMP_COLUMNS = ("BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY")
# T.1 SWITCH EDGES: the name of each matrix address; columns 7 and 8 show none.
SWITCHES: dict[int, str] = {
	13: "CREDIT BUTTON", 14: "PLUMB BOB TILT", 15: "OUTHOLE", 16: "TROUGH 1", 17: "TROUGH 2", 18: "TROUGH 3", 21: "SLAM TILT", 22: "COIN DOOR CLOSED", 23: "TICKET OPTO.", 24: "ALWAYS CLOSED",
	25: "RIGHT SLING", 26: "RIGHT RETURN", 27: "RIGHT OUTLANE", 28: "BALL SHOOTER", 31: "FERRIS WHEEL", 32: "UNUSED", 33: "L DROP 1", 34: "L DROP 2", 35: "L DROP 3", 36: "LEFT SLING",
	37: "LEFT RETURN", 38: "LEFT OUTLANE", 41: "UNUSED", 42: "RIGHT STANDUP 1", 43: "RIGHT STANDUP 2", 44: "RIGHT STANDUP 3", 45: "RIGHT STANDUP 4", 46: "UNUSED", 47: "UNUSED", 48: "UNUSED",
	51: "LEFT JET", 52: "RIGHT JET", 53: "BOTTOM JET", 54: "UNUSED", 55: "DUNK THE DUMMY", 56: "LEFT JUGGLER", 57: "RIGHT JUGGLER", 58: "UNUSED", 61: "HURRICANE ENTRY", 62: "HURRICANE EXIT",
	63: "COMET ENTRY", 64: "COMET EXIT", 65: "UNUSED", 66: "UNUSED", 67: "UNUSED", 68: "UNUSED",
}
FLIPPER_COLUMN = {112: (11, "RIGHT FLIPPER", (45, 46)), 114: (12, "LEFT FLIPPER", (47, 48))}
# Switches whose name appears when the public input goes to 0.
INVERTED = (31,)
COILS = ("BACKBOX MOTOR", "LEFT BANK", "UNUSED", "LEFT JUGGLER", "RIGHT JUGGLER", "FERRIS WHEELS", "KNOCKER", "UNUSED", "OUTHOLE", "BALL RELEASE", "LEFT SLING", "RIGHT SLING", "LEFT JET", "RIGHT JET",
	"BOTTOM JET", "UNUSED")
FLASHERS = ("RIGHT SIDE", "TOP RIGHT", "ALL SCORES X5", "COMET MILLION", "JACKPOT", "FERRIS WHEEL", "TOP LEFT", "LEFT RETURN", "RIGHT RETURN", "JET BUMPER", "DUNK THE DUMMY", "LEFT SIDE")
LAMPS: dict[int, str] = {
	11: "LEFT CLOWN EYE", 12: "RIGHT CLOWN EYE", 13: "LEFT CLOWN CHEEK", 14: "CLOWN NOSE", 15: "RGHT. CLOWN CHEEK", 16: "CLOWN MOUTH", 17: "LEFT OUTLANE", 18: "LEFT RETURN LANE",
	21: "BONUS 2X", 22: "BONUS 3X", 23: "BONUS 4X", 24: "BONUS 5X", 25: "BONUS 6X", 26: "LEFT DROP 1", 27: "LEFT DROP 2", 28: "LEFT DROP 3",
	31: "PALACE 'P'", 32: "PALACE 'A'", 33: "PALACE 'L'", 34: "PALACE 'A'", 35: "PALACE 'C'", 36: "PALACE 'E'", 37: "RIGHT OUTLANE", 38: "RGHT. RETURN LANE",
	41: "SPECIAL", 42: "CLOWN TIME", 43: "SPOT PALACE", 44: "SKILL SHOT", 45: "HURRICANE VALUE", 46: "HURR. 1 MILL.", 47: "HURR. 2 MILL.", 48: "HURR. 5 MILL.",
	51: "LOCK 2", 52: "LOCK 1", 53: "MYSTERY", 54: "JACKPOT", 55: "PLAY IT AGAIN", 56: "QUICK SCORE", 57: "FERRIS WHEEL", 58: "MILLION",
	61: "COMET 50K", 62: "COMET 100K", 63: "COMET 200K", 64: "COMET 300K", 65: "UNUSED", 66: "UNUSED", 67: "UNUSED", 68: "DUNK THE DUMMY",
	71: "ALL SCORES X2", 72: "ALL SCORES X3", 73: "ALL SCORES X5", 74: "PALACE CLOCK", 75: "RIGHT STANDUP 4", 76: "RIGHT STANDUP 3", 77: "RIGHT STANDUP 2", 78: "RIGHT STANDUP 1",
	81: "JUGGLER 1", 82: "JUGGLER 2", 83: "JUGGLER 3", 84: "JUGGLER 4", 85: "FLIPPER LANES", 86: "CREDIT BUTTON", 87: "LEFT SLING", 88: "RIGHT SLING",
}
# T.6: public string -> name, wires, playfield pins, backbox pins, fuse, driver.
STRINGS = (
	("BACKBOX STRING 1", "WHT-BRN BRN", "P.F. J120-7 120-1", "B.B. J121-7 121-1", "F110 5 AMP S.B.", "DRIVER Q18"),
	("BACKBOX STRING 2", "WHT-ORN ORN", "P.F. J120-8 120-2", "B.B. J121-8 121-2", "F109 5 AMP S.B.", "DRIVER Q10"),
	("PLAYFIELD ST. 1", "WHT-YEL YEL", "P.F. J120-9 120-3", "B.B. J121-9 121-3", "F108 5 AMP S.B.", "DRIVER Q14"),
	("BACKBOX STRING 3", "WHT-GRN GRN", "P.F. J120-10 120-5", "B.B. J121-10 121-5", "F107 5 AMP S.B.", "DRIVER Q16"),
	("PLAYFIELD ST. 2", "WHT-VIO VIO", "P.F. J120-11 120-6", "B.B. J121-11 121-6", "F106 5 AMP S.B.", "DRIVER Q12"),
)
STRING_STEPS = ("backbox string 1", "backbox string 2", "playfield string 1", "backbox string 3", "playfield string 2")


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, what: str) -> None:
	if not condition:
		raise ValueError(f"the run does not show it: {what}")


def one(items: list[dict[str, Any]], label: str) -> dict[str, Any]:
	matches = [item for item in items if item["label"] == label]
	if len(matches) != 1:
		raise ValueError(f"expected one {label!r}, found {len(matches)}")
	return matches[0]


class Run:
	"""One raw run with the frames that its snapshots saved."""

	def __init__(self, folder: Path, name: str, glyphs: dict[str, str]) -> None:
		self.data = json.loads((folder / f"{name}-run.json").read_bytes())
		self.frames, self.glyphs = folder / f"{name}-dmd", glyphs

	def raster(self, snapshot: dict[str, Any]) -> bytes:
		[display] = snapshot["displays"]
		return (self.frames / display["artifact"].replace("\\", "/").rsplit("/", 1)[-1]).read_bytes()

	def lines(self, label: str) -> tuple[str, str, str]:
		return read_lines(self.raster(one(self.data["snapshots"], label)), self.glyphs)

	def moved(self, label: str, channel: str = "solenoids") -> dict[int, list[int]]:
		return {item["number"]: item["states"] for item in one(self.data["steps"], label)["transitions"][channel]}

	def active(self, label: str, kind: str = "lamps") -> set[int]:
		return set(one(self.data["snapshots"], label)[f"active_{kind}"])

	def labels(self, prefix: str) -> list[str]:
		return [s["label"] for s in self.data["snapshots"] if s["label"].startswith(prefix)]


def wires(text: str) -> list[str]:
	return ["-".join(SHORT[part] for part in pair.split("-")) for pair in text.split()]


def switch_rows(run: Run) -> list[dict[str, Any]]:
	rows = []
	for address in [c * 10 + r for c in range(1, 9) for r in range(1, 9)]:
		if address in (11, 12):
			for label in (f"{address} -> 1", f"{address} -> 0"):
				require(run.lines(label)[0] == "SWITCH EDGES", f"a write to {address} names nothing")
			rows.append({"address": address, "name": None, "wires": None})
			continue
		closing, opening = (0, 1) if address in INVERTED else (1, 0)
		name = SWITCHES.get(address)
		seen, number, pair = run.lines(f"{address} -> {closing if address != 24 else 0}")
		if name is None:
			require(seen == "SWITCH EDGES" and number == "T.1 LAST SW. 68", f"{address} names nothing")
			rows.append({"address": address, "name": None, "wires": None})
			continue
		require((seen, number) == (name, f"T.1 LAST SW. {address}"), f"{address} is named {name}, not {seen}, {number}")
		row, column = address % 10 - 1, address // 10 - 1
		require(pair == f"WHT-{SWITCH_ROWS[row]} GRN-{SWITCH_COLUMNS[column]}", f"wires of {address}: {pair}")
		if address not in (22, 24):
			require(run.lines(f"{address} -> {opening}")[0] == "SWITCH EDGES", f"{address} is unnamed again")
		rows.append({"address": address, "name": name, "wires": wires(pair)})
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
	for column in range(1, 7):
		for row in range(1, 9):
			x, y = 4 + 3 * column, 3 + 3 * row
			if all(data[(y + dy) * WIDTH + x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dx, dy) != (0, 0)):
				found.add(column * 10 + row)
	return found


def level_note(run: Run) -> str:
	def closed(label: str) -> set[int]:
		return closed_switches(run.raster(one(run.data["snapshots"], label)))
	require(closed("no further switch closed") == {24, 31}, "24 and 31 are closed at rest")
	require(closed("right flipper cabinet column 112 held") == {11, 24, 31} and closed("left flipper cabinet column 114 held too") == {11, 12, 24, 31}, "112 and 114 close 11 and 12")
	require(closed("31 -> 1") == {24} and closed("31 -> 0") == {24, 31}, "public 1 opens 31")
	return ("The grid of T.2, which draws every closed switch as a ring. At rest, with public 31 at 0, 24 and 31 are closed. Public 31 at 1 opens 31. Public 112 closes 11 and public 114 closes 12.")


def sweep_rows(run: Run, test: str, names: tuple[str, ...], first: int) -> list[dict[str, Any]]:
	"""Each step of T.4 or T.5: the name, the wires and the one public output that pulses with it."""
	rows = []
	for step, name in enumerate(names):
		address = first + step
		labels = [label for label in run.labels(f"{test} step {step}") if label.split(",")[0] == f"{test} step {step}"]
		shown = [run.lines(label) for label in labels]
		require({line[0] for line in shown} - {""} == {name}, f"{test} {address} is named {name}")
		require({line[1] for line in shown} <= {f"{test} {address:02} REPEAT", f"{test} REPEAT"}, f"{test} {address} shows its number")
		[pair] = {line[2] for line in shown}
		pulses = [number for label in labels for number in run.moved(label)]
		require(address in pulses and set(pulses) <= {address, address - 1}, f"{test} {address} pulses {sorted(set(pulses))}")
		rows.append({"address": address, "name": name, "wires": wires(pair)})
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
		pages = {f"Start on {step} (wires)": pair, f"{step}, Up (playfield connector)": playfield, f"{step}, Up (backbox connector)": backbox, f"{step}, Up (fuse)": fuse, f"{step}, Up (driver)": driver}
		for label, text in pages.items():
			require(information.lines(label)[:2] == (name, text), f"string {address}: {label}")
			require(information.active(label, "gis") == {address}, f"only string {address} is lit")
		rows.append({"address": address, "name": name, "screens": [pair, playfield, backbox, fuse, driver]})
	alone = [s["active_gis"] for s in test.data["snapshots"] if s["label"].startswith("T.6 step") and len(s["active_gis"]) == 1]
	require({g for gis in alone for g in gis} == {0, 1, 2, 3, 4}, "T.6 lights each string alone")
	return rows


def flipper_note(run: Run) -> str:
	for when in ("in attract mode", "in play", "after the tilt"):
		for side, outputs in (("right", (45, 46)), ("left", (47, 48))):
			require(run.moved(f"{side} flipper button {when}") == {n: [1, 0] for n in outputs}, f"{side} button {when}")
	require(all(not run.moved(f"matrix switch {n} closed directly in play") for n in (11, 12)), "writes to 11 and 12 do nothing")
	require(run.moved("start button") == {31: [1]} and run.moved("plumb-bob tilt 3") == {31: [0]}, "31 follows the game")
	require(run.active("plumb-bob tilt 3", "gis") == set() and run.active("plumb-bob tilt 2", "gis") != set(), "the third tilt darkens every string")
	return ("The start button turns 31 on and the third plumb-bob closure turns it off. Public 112 moves 45 and 46 and public 114 moves 47 and 48, each for as long as it is held, in attract mode, in play and after the tilt alike, "
		"so these four states say nothing about the flipper relay. Writing 11 or 12 directly changes nothing. At the third plumb-bob closure all five illumination strings go dark.")


ANSWERS = {"left slingshot 36": 11, "right slingshot 25": 12, "left jet 51": 13, "right jet 52": 14, "bottom jet 53": 15}


def ball_note(run: Run) -> str:
	require(run.moved("ball release fires").get(10) == [1] and run.moved("ball release fires").get(6) == [1], "10 serves the ball and 6 starts with it")
	wheel = [e["state"] for e in run.data["events"] if e["event"] == "solenoid" and e["number"] == 6]
	require(wheel == [1], "6 stays on for the whole game")
	served = next(s for s in run.data["steps"] if s["label"] == "ball leaves the trough")
	require({"number": 2, "states": [1]} in served["transitions"]["solenoids"], "2 raises the bank when the ball is served")
	for label, coil in ANSWERS.items():
		moved = {n: states for n, states in run.moved(label).items() if n < 17}
		require(moved == {coil: [1, 0]}, f"{label} fires {coil}: {moved}")
	require(run.moved("left juggler coil fires").get(4) == [1] and run.moved("right juggler coil fires").get(5) == [1], "56 fires 4 and 57 fires 5")
	require(run.moved("right juggler coil fires").get(1) == [1, 0], "the backbox motor runs")
	require(all(2 not in run.moved(f"drop target {n} down") for n in (33, 34, 35)) and run.moved("drop bank complete")[2].count(1) >= 3, "the full bank is reset, again and again while it stays down")
	require(run.moved("outhole coil fires").get(9) == [1] and run.moved("ball release fires for ball 2").get(10) == [1], "15 fires 9 and then 10 serves")
	return ("One ball by direct switch writes, three balls in the trough. Solenoid 10 serves the ball; 6, the Ferris wheel motor, comes on with it and stays on for the rest of the run; 2 raises the drop targets once. "
		"36 fires 11, 25 fires 12, 51, 52 and 53 fire 13, 14 and 15. A ball held on 56 is thrown by 4, a ball held on 57 by 5. The backbox motor 1 runs for a few seconds while 57 is held. "
		"With 33, 34 and 35 all held down, 2 pulses repeatedly until they open. 15 fires 9, and with the trough full again 10 serves the next ball.")


def multiball_note(run: Run) -> str:
	banks = [set(s["active_lamps"]) for s in run.data["snapshots"] if s["label"] == "drop bank complete"]
	require(len(banks) == 2 and all({51, 52} <= bank for bank in banks), "the full bank lights the lock lamps 51 and 52")
	require(run.moved("left juggler coil fires").get(4) == [1], "4 throws the first ball over")
	stays = [s["label"] for s in run.data["steps"]]
	first, last = stays.index("first ball in the right juggler 57"), stays.index("third ball plunged")
	require(all(item["number"] != 5 for s in run.data["steps"][first:last + 1] for item in s["transitions"]["solenoids"]), "the first ball stays locked on 57")
	require(all(item["number"] != 4 for s in run.data["steps"][stays.index("second ball in the left juggler 56"):last + 1] for item in s["transitions"]["solenoids"]), "the second ball stays on 56")
	require(run.moved("ball release fires for the third ball").get(10) == [1], "10 serves the third ball")
	require(5 in run.moved("third ball, Hurricane exit 62"), "the first switch of the third ball releases the juggler")
	require(run.moved("left juggler coil fires for the second ball").get(4) == [1] and run.moved("right juggler coil fires for the second ball").get(5) == [1], "then 4 and 5 for the second ball")
	return ("Multiball in the ROM's order. 33, 34 and 35 down light the lock lamps 51 and 52. The first ball on 56 is thrown to 57 by 4 and stays there; 10 serves the second ball. With the bank down again, the second ball stays on 56 and 10 serves the third. "
		"The first playfield switch that the third ball closes releases the juggler: 5 throws the first ball out, 4 throws the second one from 56 to 57, and 5 throws it out too.")


def build(review_root: Path) -> dict[str, Any]:
	folder, glyphs = review_root / HARNESS, load_glyphs()
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("the retained harness folder differs from its pin")
	runs, raw = {}, []
	for name, (digest, scenario_digest) in RUNS.items():
		scenario = SCENARIOS / f"hurricane-{name}.json"
		if sha(folder / f"{name}-run.json") != digest or sha(ROOT / scenario) != scenario_digest:
			raise ValueError(f"raw run or scenario drift: {name}")
		run = runs[name] = Run(folder, name, glyphs)
		data = run.data
		if (data["failure"], data["game"], data["library_sha256"], data["handle_mechanics"], data["scenario"]["sha256"]) != (None, GAME, LIBRARY, 0, scenario_digest):
			raise ValueError(f"invalid run parameters: {name}")
		raw.append({"name": name, "sha256": digest, "self_test_pulses": sum(s.get("pulses", 1) for s in data["steps"] if s.get("switch") == 8 and s["type"].startswith("pulse")),
			"scenario_path": scenario.as_posix(), "scenario_sha256": scenario_digest, "action_count": data["scenario"]["action_count"], "snapshot_count": len(data["snapshots"]),
			"watch_switches": data["watch_switches"], "initial_switches": data["initial_switches"], "retained_from": f"external:pinmame-review-artifacts/{HARNESS}/{name}-run.json",
			"nvram_initialization": "Empty state; the ROM restores its factory settings at power-on."})
	dump = lambda rows: json.dumps(rows, separators=(",", ":"))
	named = "A name and a pulse do not prove that a load is fitted, nor where it is."
	notes = {
		"switch-edges": {"note": "T.1 SWITCH EDGES, the name and wires that each public switch shows when it closes; null means that no name appeared: " + dump(switch_rows(runs["switch-edges"])),
			"limitation": "Public 31 shows its name when it goes to 0. 11 and 12 are rewritten from the flipper column, so 112 and 114 reach them. A name does not prove that a switch is fitted."},
		"switch-levels": {"note": level_note(runs["switch-levels"]), "limitation": "Columns 7 and 8 have no place in the grid."},
		"solenoid-test": {"note": "T.4 SOLENOID TEST, the public output that pulses with each name and wire pair: " + dump(sweep_rows(runs["solenoid-test"], "T.4", COILS, 1)), "limitation": named},
		"flasher-test": {"note": "T.5 FLASHER TEST, the public output that pulses with each name and wire pair: " + dump(sweep_rows(runs["flasher-test"], "T.5", FLASHERS, 17)), "limitation": named},
		"gi-test": {"note": "T.6 GENERAL ILLUMINATION in run mode: all strings at each brightness, then each of the public strings 0 to 4 alone.", "limitation": "The run shows the strings, not their bulbs."},
		"gi-information": {"note": "T.6 information screens, the wires, playfield and backbox pins, fuse and driver of each public string while it alone is lit: " + dump(string_rows(runs["gi-test"], runs["gi-information"])),
			"limitation": "The ROM prints one fixed set of pins for both connectors of every string; it does not know which one this game plugs in."},
		"single-lamps": {"note": "T.8 SINGLE LAMPS, the one public lamp that blinks with each name: " + dump(lamp_rows(runs["single-lamps"])), "limitation": "A name does not say where the bulb is."},
		"flippers-in-play": {"note": flipper_note(runs["flippers-in-play"]), "limitation": "On the machine the cabinet buttons switch the flipper coils themselves."},
		"ball-in-play": {"note": ball_note(runs["ball-in-play"]), "limitation": "Switch writes stand in for the ball. An output that stayed still is not proved unused."},
		"multiball": {"note": multiball_note(runs["multiball"]), "limitation": "The scenario itself moves the balls between the switches when a coil fires; the run does not show how the juggler throws."},
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["williams.hurricane.1991"], "driver_ids": [GAME], "extractor": {"id": "tools/hurricane_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and a ROM set from the owner's library; ROM bytes and NVRAM remain external."},
		"runtime": {"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROM,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game hurr_l2 --rom-path <read-only-roms> --work-dir <fresh-state> --handle-mechanics 0 --scenario <committed-scenario> --dmd-dir <frames> --output <external-run.json>",
			"raw_runs": raw, "observations": {"service_language": "English", "runs": notes}},
	}


def rows_of(document: dict[str, Any], run: str) -> list[dict[str, Any]]:
	"""The table inside a service run's note."""
	return json.loads(document["runtime"]["observations"]["runs"][run]["note"].split(": ", 1)[1])


def validate_compact(document: dict[str, Any]) -> None:
	"""Check the core of the compact file when the raw runs are not at hand."""
	if document["source"]["sha256"] != MANIFEST or document["runtime"]["game"] != GAME:
		raise ValueError("wrong compact source or driver")
	switches = {row["address"]: row["name"] for row in rows_of(document, "switch-edges")}
	if {n: name for n, name in switches.items() if name and n < 100} != SWITCHES or {n for n, name in switches.items() if name and n > 100} != set(FLIPPER_COLUMN):
		raise ValueError("compact switch names differ")
	for run, names, first in (("solenoid-test", COILS, 1), ("flasher-test", FLASHERS, 17)):
		if [(row["address"], row["name"]) for row in rows_of(document, run)] != list(enumerate(names, first)):
			raise ValueError(f"compact {run} names differ")
	if {row["address"]: row["name"] for row in rows_of(document, "single-lamps")} != LAMPS:
		raise ValueError("compact lamp names differ")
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
		raise SystemExit("Hurricane runtime evidence drifted from its raw runs")


if __name__ == "__main__":
	main()

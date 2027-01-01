"""Derive Road Kings L-4's compact runtime evidence from the retained harness runs.

Two kinds of run: the ROM's own service tests, which name every coil, lamp and switch on the
displays, and two games played by direct switch writes. Every assertion about a run is checked
against its raw trace before the compact file is written.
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
OUT = ROOT / "evidence/runtime/williams/road-kings-l4-service-and-gameplay.json"
SCENARIOS = Path("tools/harness-scenarios/system-11")
HARNESS = "road-kings-1986/harness"
GAME = "rdkng_l4"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM = "fc182dd5c3ee110b99e0893660426acccbcd4288160395fdb03784fa15eb3d93"
MANIFEST = "cc13a438310a0616de06064a882033d752fc9b26549a1adf74b7ed1472a03dbc"
# Run -> digest of its raw trace, digest of its committed scenario.
RUNS = {
	"nvram-init": ("bce57daad2a7ef004626070d2971c1a0a2f38aaa0904ee75c992fd0c72452c52", "a726c053721e1d852af273972d680e487c5fab3bcb7e9576ec5b171e7ec16f14"),
	"coil-test": ("f7733ec46a9362bb9aeb44cd27e8ed999e7ac6d30a0fff1ce9768e9a9b23dab5", "c3005a7e9167a5a5164ebd2f5cd28f957d2ffa1dcfad348193b1bfcf826a06ac"),
	"single-lamps": ("e7fafc4a8faa9a5a8f7a3065926891c3a4c5a7163da51de6bdbfb90cc0059cad", "3b70bab8e86d607ec94af35b0bc41e4b502d20f65be3c6a2678344676e489451"),
	"switch-levels": ("e3c4b2e5afe4ff8f13bc2b7cf259f62db29d303dad9559d71648f2708dcd2267", "83664358c5bf75e3ef4acd368a7e3deb7b46100f9617b5460f38968aa42b06a9"),
	"gameplay": ("aa9bd1aec78d05786e823911f25da8f5c7fd1069e90ceb75c082047c26bb4154", "a2efc999866094eb55eb1df04161b8c5a96f438d174597792ab1b80eebee4a85"),
	"ramp-and-locks": ("032a32c7a87f6f5fe7f5b34014881000fb55b331040e71d5b214ac564144ef2d", "ba1e9406f36cdf27aee2dc5b8a5a4b440dc6ac70010a34f1068bdff4f4cdf8f6"),
}
RELAY = 12
# The step of COIL TEST -> the public address that moves, in the order of the test.
COILS: tuple[tuple[int, str], ...] = (
	(1, "OUTHOLE"), (2, "BALL RELEASE"), (3, "LEFT EJECT"), (4, "CENTER EJECT"), (5, "REAR FLASH"), (25, "UPPER L. KICKER"), (6, "LOWER L. KICKER"), (7, "LEFT Z-BOLT"),
	(8, "RIGHT Z-BOLT"), (9, "LEFT GATE"), (10, "RIGHT GATE"), (11, "GEN'L ILLUM."), (12, "SELECT RELAY"), (13, "KNOCKER"), (26, "RAMP UP"), (14, "CHARIOT FLASH"),
	(27, "RAMP DOWN"), (15, "BIKES FLASH"), (28, "DROP TARGET"), (16, "COIN LOCKOUT"), (17, "LEFT KICKER"), (18, "RIGHT KICKER"), (19, "T. JET BUMPER"), (20, "L. JET BUMPER"),
	(21, "R. JET BUMPER"), (22, "B. JET BUMPER"),
)
SWITCHED = {25: 5, 26: 13, 27: 14, 28: 15}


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


def coil_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each step of COIL TEST: the address that moves, whether the select relay is energized with it, and the name on the displays."""
	start = one(run["snapshots"], "locate COIL TEST")["time_s"]
	events = [e for e in run["events"] if e["event"] == "solenoid" and e["time_s"] > start]
	pulses = [e for e in events if e["state"] == 1]
	# The select relay pulls in before each load of its C side; that pull is not a step of its own.
	steps = [e for i, e in enumerate(pulses) if not (e["number"] == RELAY and i + 1 < len(pulses) and pulses[i + 1]["number"] in SWITCHED)]
	order = [address for address, _ in COILS]
	if len(steps) < 2 * len(order) or any(e["number"] != order[i % len(order)] for i, e in enumerate(steps)):
		raise ValueError("the coil sequence differs")
	rows = []
	for step, (address, name) in enumerate(COILS, 1):
		mine = steps[step - 1::len(order)]
		for pulse in mine[:2]:
			seen = text(lines_at(run, pulse["time_s"] + .15))
			if letters(seen) != letters(name):
				raise ValueError(f"step {step} reads {seen!r}, expected {name!r}")
			relay = [e["state"] for e in events if e["number"] == RELAY and e["time_s"] <= pulse["time_s"]]
			if address != RELAY and bool(relay and relay[-1]) != (address in SWITCHED):
				raise ValueError(f"{address}: the select relay is in the wrong state")
		rows.append({"step": step, "address": address, "name": name, "relay": address in SWITCHED, "pulses": len(mine)})
	return rows


# SINGLE LAMPS: the name of each lamp; the opening quotation mark has no decoded glyph. The run ends on lamp 63.
LAMPS: dict[int, str] = {
	1: "GAME OVER", 2: "MATCH", 3: "SHOOT AGAIN", 4: "BALL IN PLAY", 5: "HOLD BONUS", 6: "SPOTS LETTER", 7: "LEFT LOCK", 8: "CENTER LOCK",
	**{9 + i: f'TARGET ?{letter}"' for i, letter in enumerate("ROADKINGS")}, **{18 + i: f'LANE ?{i + 1}"' for i in range(4)},
	22: "BON.HOLD W/LIT", 23: "DOUBLE SCORE", 24: "DETOUR L. EXIT", 25: "DETOUR R. EXIT", 26: "L. TIME LOCK", 27: "C. TIME LOCK", 28: "POWER KICK", 29: "RIGHT SPECIAL", 30: "LEFT SPECIAL",
	31: "R. TIME LOCK", 32: "RIGHT LOCK", 33: "R. RAMP EX. BALL", 34: "MEGA SCORE", 35: "B. MULT. 2X", 36: "B. MULT. 3X", 37: "B. MULT. 4X", 38: "B. MULT. 5X",
	39: "BONUS 10000", 40: "BONUS 20000", 41: "BONUS 40000", 42: "BONUS 60000", 43: "BONUS 80000", 44: "CRUISE AGAIN", **{44 + i: f"BONUS {i}000" for i in range(1, 10)},
	54: "DETOUR EX. BALL", 55: "DETOUR VALUE", **{n: "NOT USED" for n in range(56, 64)},
}
# SWITCH LEVELS: the name that each closed switch shows. 1 and 55-64 show none, and 47 and 48 follow the flipper column.
SWITCHES: dict[int, str] = {
	2: "BALL TILT", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.", 6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HISCORE RESET",
	**{9 + i: f'TARGET ?{letter}"' for i, letter in enumerate("ROADKINGS")}, **{18 + i: f'LANE ?{i + 1}"' for i in range(4)},
	22: "R. RAMP RIGHT", 23: "R. RAMP E.O.S.", 24: "T. JET BUMPER", 25: "L. JET BUMPER", 26: "R. JET BUMPER", 27: "B. JET BUMPER", 28: "LEFT OUTLANE", 29: "RIGHT OUTLANE", 30: "DROP TARGET",
	31: "DETOUR ENTER", 32: "DETOUR R. EXIT", 33: "RIGHT 100 PNT.", 34: "UPPER L. KICKER", 35: "RIGHT LOOP", 36: "LEFT LOOP", 37: "LEFT EJECT", 38: "CENTER EJECT", 39: "BALL SHOOTER", 40: "OUTHOLE",
	41: "RIGHT TROUGH", 42: "LEFT TROUGH", 43: "LEFT KICKER", 44: "RIGHT KICKER", 45: "MIDDLE 100 PNT.", 46: "FIELD TILT", **{n: "UNUSED SWITCH" for n in range(49, 54)}, 54: "R. RAMP LEFT",
	82: "RIGHT FLIPPER", 84: "LEFT FLIPPER",
}
NO_NAME = (1, 47, 48, *range(55, 65))


def lamp_rows(run: dict[str, Any]) -> list[dict[str, Any]]:
	"""Each designator of SINGLE LAMPS: the public lamp that blinks with it, and the name on the displays."""
	rows, labels = [], [s["label"] for s in run["snapshots"]]
	for number, name in LAMPS.items():
		label = f"Credit: step to designator {number + 2:02}" if number < 63 else "Credit: step past 64"
		at = labels.index(label)
		begin, end = run["snapshots"][at - 1]["time_s"], run["snapshots"][at]["time_s"]
		blinking = {e["number"] for e in run["events"] if e["event"] == "lamp" and begin < e["time_s"] <= end}
		# The previous lamp may still go out after the button is pressed.
		if number not in blinking or not blinking <= {number, number - 1}:
			raise ValueError(f"designator {number} blinks {sorted(blinking)}")
		seen = text(lines_at(run, end))
		if letters(seen) != letters(name):
			raise ValueError(f"lamp {number} reads {seen!r}, expected {name!r}")
		rows.append({"address": number, "name": name})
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
	for number in (*range(1, 65), 84, 82):
		label = f"public {number} active hold"
		step = one(run["steps"], label)
		if (step["type"], step["switch"], step["state"], step["settle_s"]) != ("set_switch", number, 1, 1):
			raise ValueError(f"bad switch probe {number}")
		seen, name = standing_name(run, label), SWITCHES.get(number)
		if (number in NO_NAME) != (name is None) or (name is None and letters(seen) not in ("", "SWITCHLEVELS")) or (name is not None and letters(seen) != letters(name)):
			raise ValueError(f"switch {number} reads {seen!r}, expected {name!r}")
		rows.append({"address": number, "name": name})
	return rows


_LIFT = {RELAY, 26}
_LOWER = {RELAY, 27}
# Gameplay: step label -> switch, the exact outputs that answer, and what lights.
ANSWERS: dict[str, tuple[int, dict[int, list[int]]]] = {
	"left flipper button held": (84, {47: [1], 48: [1]}), "left flipper button released": (84, {47: [0], 48: [0]}),
	"right flipper button held": (82, {45: [1], 46: [1]}), "right flipper button released": (82, {45: [0], 46: [0]}),
	"top jet": (24, {19: [1, 0]}), "left jet": (25, {20: [1, 0]}), "right jet": (26, {21: [1, 0]}), "bottom jet": (27, {22: [1, 0]}),
	"left slingshot": (43, {17: [1, 0]}), "right slingshot": (44, {18: [1, 0]}), "right ten point": (33, {}), "left ten point": (45, {}),
	"lane 2": (19, {}), "lane switch 20": (20, {}), "lane switch 21": (21, {}), "left outlane with the kickback lit": (28, {6: [1, 0]}), "left outlane again": (28, {}),
}


def lit(run: dict[str, Any], label: str, only: tuple[int, ...]) -> set[int]:
	return set(one(run["snapshots"], label)["active_lamps"]) & set(only)


def require(condition: bool, what: str) -> None:
	if not condition:
		raise ValueError(f"the run does not show it: {what}")


def gameplay_note(run: dict[str, Any]) -> str:
	for label, (switch, expected) in ANSWERS.items():
		step = one(run["steps"], label)
		if step["switch"] != switch or states(step, "solenoids") != expected:
			raise ValueError(f"{label}: switch {step['switch']} gives {states(step, 'solenoids')}")
	lanes = (18, 19, 20, 21)
	for label, lamp in (("lane 1", 18), ("lane 2", 19), ("lane switch 20", 20)):
		require(states(one(run["steps"], label), "lamps").get(lamp) == [1], f"{label} lights {lamp}")
	require([lit(run, label, lanes) for label in ("after lane switch 20", "left flipper button held", "right flipper button held")] == [{18, 19, 20}, {18, 19, 20}, {19, 20, 21}], "lane change")
	for label, lamp in (("target R", 9), ("target O", 10)):
		require(states(one(run["steps"], label), "lamps").get(lamp) == [1], f"{label} lights {lamp}")
	outlane = one(run["steps"], "left outlane with the kickback lit")
	require(len(states(outlane, "lamps")[28]) > 2 and 28 not in states(one(run["steps"], "left outlane again"), "lamps"), "lamp 28 blinks out after the kick")
	upper = states(one(run["steps"], "ball in the upper left kicker"), "solenoids")
	require({RELAY, 25} <= set(upper) and 5 not in upper, "the upper left kicker fires through the relay")
	tilt = states(one(run["steps"], "playfield tilt"), "solenoids")
	require(tilt.get(23) == [0] and tilt.get(11) == [1], "the playfield tilt ends the ball")
	return (
		"Direct switch writes, two balls in the trough. 24, 25, 26 and 27 pulse solenoids 19, 20, 21 and 22; 43 and 44 pulse 17 and 18. 82 holds 45 and 46, 84 holds 47 and 48. "
		"18, 19 and 20 light lamps 18, 19 and 20; then 82 moves the lit lanes from 18, 19, 20 to 19, 20, 21, and 84 leaves them. 33 and 45 fire nothing. 9 and 10 light lamps 9 and 10. "
		"With the kickback lit, 28 pulses solenoid 6, lamp 28 blinks out, and a second closure fires nothing. A ball on 34 is kicked out by 25 with the select relay 12 energized, not by 5. 46 tilts: 23 drops out and 11 pulls in.")


def ramp_note(run: dict[str, Any]) -> str:
	def coils(label: str) -> dict[int, list[int]]:
		return states(one(run["steps"], label), "solenoids")
	def lamps(label: str) -> dict[int, list[int]]:
		return states(one(run["steps"], label), "lamps")
	opened = [e for e in run["events"] if e["event"] == "solenoid" and e["number"] == 27 and e["state"] == 1 and e["time_s"] < one(run["snapshots"], "ramp switch closed before the ramp test")["time_s"]]
	require(len(opened) >= 2, "the ROM lowers the ramp again while switch 23 is open")
	require(not coils("attract mode with the ramp switch closed"), "no more lowering once 23 is closed")
	require(not {26, 27} & set(coils("ramp switch opened in attract mode")), "the ramp is not checked in attract mode")
	lifting = coils("the ROM raises the ramp while the switch stays closed")
	require(_LIFT <= set(lifting) and lifting[26].count(1) >= 3, "the ROM raises the ramp again while 23 stays closed")
	require(not {26, 27} & set(coils("ramp switch opens")), "it stops when 23 opens")
	require(_LIFT <= set(coils("ramp switch closed in multiball")) and not {26, 27} & set(coils("ramp switch opens in multiball")), "the same in multiball")
	require(_LOWER <= set(coils("upper left kicker empty")) | set(coils("left eject empty")), "the ramp is lowered when multiball starts")
	require(lamps("target D").get(24) == [1] and len(lamps("target D")[32]) > 4, "R-O-A-D lights 24 and flashes 32")
	require(len(lamps("after K-I-N-G-S")[7]) > 20, "K-I-N-G-S flashes 7")
	ejected = {**coils("upper left kicker empty"), **coils("left eject empty")}
	require({3, RELAY, 25} <= set(ejected), "both locked balls are kicked out")
	require(len(lamps("after both time locks")[33]) > 20 and {3, 4} <= set(coils("after both time locks")), "the time locks light 33 and eject")
	loop = lamps("left rollunder after the right one")
	require(33 in loop and 34 in lamps("drop target raised"), "35 then 36 collects lamp 33 and lights 34")
	return (
		"Two balls. With 23 open at power-on the ROM pulses the select relay 12 and 27 (ramp down) about every half second, and stops once 23 closes: 23 is closed while the ramp is down. "
		"R-O-A-D lights lamp 24 and flashes the right lock lamp 32. A ball held on 34 is accepted as locked; the ROM then pulses 12 and 26 (ramp up) again and again until 23 opens. "
		"K-I-N-G-S flashes the left lock lamp 7. A ball held on 37 starts multiball: the ROM lowers the ramp with 27, then 12 with 25 and 3 kick the balls out. In multiball, 23 closed brings 26 again until 23 opens. "
		"Balls held on 38 and 37 complete the time lock, flash lamp 33 (right extra ball), and 4 and 3 kick them out. 35 followed by 36 collects it, and lamp 34 (Mega Score) flashes next.")


def build(review_root: Path) -> dict[str, Any]:
	folder = review_root / HARNESS
	if check_manifest(folder, GAME) != MANIFEST:
		raise ValueError("the retained harness folder differs from its pin")
	runs, raw = {}, []
	nvram = sha(folder / "nvram-init-state/nvram/rdkng_l4.nv")
	for name, (digest, scenario_digest) in RUNS.items():
		scenario = SCENARIOS / f"road-kings-{name}.json"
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
		"coil-test": {"note": "COIL TEST, every step of the cycle with the name on the displays 0.15 s after the pulse, and whether the select relay 12 was energized with it: " + dump(coil_rows(runs["coil-test"])),
			"limitation": "A pulse and a name do not prove that a load is fitted, nor where it is."},
		"single-lamps": {"note": "SINGLE LAMPS, the public lamp that blinks with each name; ? is the opening quotation mark, which has no decoded glyph: " + dump(lamp_rows(runs["single-lamps"])),
			"limitation": "The run ends on lamp 63. The display draws 5 and S, and 0 and O, alike. A name does not say where the bulb is."},
		"switch-levels": {"note": "SWITCH LEVELS, the name that stands longest on the displays while each public switch is held closed for a second: " + dump(switch_rows(runs["switch-levels"])),
			"limitation": "null means that no name appeared. 47 and 48 are rewritten from the flipper column, so they were reached through 84 and 82. A name does not prove that a switch is fitted."},
		"gameplay": {"note": gameplay_note(runs["gameplay"]), "limitation": "Switch writes stand in for the ball. An output that stayed still is not proved unused."},
		"ramp-and-locks": {"note": ramp_note(runs["ramp-and-locks"]), "limitation": "The scenario opens and closes 23 itself; the run shows what the ROM expects of the ramp, not how the ramp moves."},
	}
	return {
		"format": "pinmame-machine-evidence", "version": 1, "machine_ids": ["williams.road-kings.1986"], "driver_ids": [GAME], "extractor": {"id": "tools/road_kings_runtime_evidence.py", "version": 1},
		"switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"source": {"kind": "runtime_scenario", "quality": "observed", "path": f"external:pinmame-review-artifacts/{HARNESS}", "sha256": MANIFEST,
			"manifest_algorithm": "SHA-256 of canonical manifest.json bytes with one LF; tools/build_external_evidence_manifest.py lists every file recursively except root manifest.json and manifest.sha256, sorted by case-sensitive POSIX path.",
			"revision": REVISION, "repository": "https://github.com/vpinball/pinmame", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and a ROM set from the owner's library; ROM bytes and NVRAM remain external."},
		"runtime": {"game": GAME, "emulator": {"binary": "pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY}, "rom_archive_sha256": ROM,
			"command_template": "python -B tools/run_pinmame_harness.py --library <pinned-pinmame64.dll> --game rdkng_l4 --rom-path <read-only-roms> --work-dir <fresh-state> --handle-mechanics 0 --scenario <committed-scenario> --output <external-run.json>",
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
	if {r["address"] for r in rows_of(document, "coil-test") if r["relay"]} != set(SWITCHED):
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
		raise SystemExit("Road Kings runtime evidence drifted from its raw runs")


if __name__ == "__main__":
	main()

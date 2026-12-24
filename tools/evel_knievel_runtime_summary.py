#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Evel Knievel from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, derives every
observation the definition cites (the printed-number to public-address pairing of the ROM's solenoid
test, the switch test's displayed numbers, the coils, lamps and points of each playfield switch, the
S-U-P-E-R, C-Y-C-L-E and drop target progressions, what each 10-point score alternates, the bonus
count, four-player play, the match, tilt and slam), refuses runs that do not show them, and writes
``evidence/runtime/by17/evel-knievel-1977-harness.json``.

Every display reading it cites is pinned in
``tools/seeds/bally/evel-knievel-1977-frame-readings.json`` by the run, the event's time and
display index, the SHA-256 of its segment words and the digits they show. A run whose cited display
event differs in any of those is refused. ``--pin-readings`` rewrites that seed from the runs; review
it before committing.
"""

import argparse
import bisect
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402
from build_external_evidence_manifest import build_manifest  # noqa: E402

OUTPUT = ROOT / "evidence" / "runtime" / "by17" / "evel-knievel-1977-harness.json"
READINGS_PATH = ROOT / "tools" / "seeds" / "bally" / "evel-knievel-1977-frame-readings.json"
MACHINE_ID = "bally.evel-knievel.1977"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
SCENARIO_DIR = "tools/harness-scenarios/by17"
RETAINED_ROOT = "external:pinmame-review-artifacts/evel-knievel-1977/runs"
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}
DRIVERS = ("evelknie", "evelknib")
SWITCH_TEST_PARTS = ("switch-test-1-12", "switch-test-13-24", "switch-test-25-36", "switch-test-37-48")
SHARED = ("solenoid-test", *SWITCH_TEST_PARTS, "gameplay", "super", "cycle", "cle-first", "drop-targets", "game-end", "four-players", "tilt")
# run name -> (driver, scenario)
RUNS = {f"{driver}-{name}": (driver, name) for driver in DRIVERS for name in SHARED}
ROM_ARCHIVES = {
	"evelknie": "966f0209859f1ed095c8f9b15b126adc3d816c41e8e9e6e2fadde595cb2c18fe",
	"evelknib": "4bb41947e4f7ec46cf93ebc3aa623a00f636fab55b7b5131c695ef6eabe39ed5",
}
# Printed solenoid test number -> public address the ROM fires while it displays that number.
EXPECTED_PAIRS = {1: 7, 2: 6, 3: 8, 4: 2, 5: 3, 6: 4, 7: 5, 8: 9, 9: 10, 10: 11, 11: 12, 12: 14, 13: 13, 14: 18, 15: 19}
CHIMES = {2, 3, 4, 5}
# Playfield switch -> the public coil its closure fires in gameplay.
EXPECTED_COILS = {37: 12, 36: 14, 40: 9, 39: 10, 38: 11, 29: 8, 5: 13}
# The JUMP lamps chase all the time, in attract and in play, so no step's lamp changes include them.
JUMP_LAMPS = {12, 28, 44, 60}
# The lit arrow and its rear sprocket circle, in the order each 10-point score moves them.
ARROWS = (4, 20, 36, 52, 5)
# The S-U-P-E-R letter each arrow spots.
LETTERS = {4: 7, 20: 23, 36: 39, 52: 55, 5: 8}
# Top lane or C-L-E target -> the lamp its closure puts out.
OUT_LAMPS = {21: 9, 20: 25, 19: 10, 18: 26, 17: 42}
SWITCH_TEST_RANGE = range(1, 41)
# Bonus ladder lamp -> its thousands.
BONUS_LAMPS = {1: 1, 17: 2, 33: 3, 49: 4, 2: 5, 18: 6, 34: 7, 50: 8, 3: 9, 19: 10}
START_UP_LABEL = "before the first input"
# What player 1's display shows between the power-up and the first host input; the free-play set shows its version in turn with 00.
START_UP_READINGS = {"evelknie": "00", "evelknib": "02"}
# (scenario, step label, points) read on player 1's display.
SCORES = (
	("gameplay", "public 37 left slingshot", 10),
	("gameplay", "public 36 right slingshot", 10),
	("gameplay", "public 40 top thumper bumper", 10),
	("gameplay", "public 39 middle thumper bumper", 100),
	("gameplay", "public 38 bottom thumper bumper", 10),
	("gameplay", "public 25 E.K. scoring bumper", 10),
	("gameplay", "public 26 top red target", 100),
	("gameplay", "public 30 right spinner, first", 1000),
	("gameplay", "public 31 left spinner, first", 10),
	("gameplay", "public 32 flipper feeder lane", 500),
	("gameplay", "public 30 right spinner, second", 10),
	("gameplay", "public 31 left spinner, second", 1000),
	("gameplay", "public 22 center target", 3000),
	("gameplay", "public 29 saucer: ball enters", 3000),
	("gameplay", "public 24 left outlane", 1000),
	("gameplay", "public 23 right outlane", 1000),
	("gameplay", "public 8 ball drains to the outhole", 4000),
	*(("super", f"public 22 center target, hit {hit}", 3000) for hit in range(1, 8)),
	("super", "public 40 top thumper bumper", 100),
	("super", "public 29 saucer: ball enters", 3000),
	("super", "public 8 ball drains to the outhole", 9000),
	("cycle", "public 21 top C lane, set 1", 500),
	("cycle", "public 38 bottom thumper bumper after the top C lane, set 1", 10),
	("cycle", "public 20 top Y lane, set 1", 500),
	("cycle", "public 19 C target, set 1", 500),
	("cycle", "public 18 L target, set 1", 500),
	("cycle", "public 17 E target, set 1", 500),
	("cycle", "public 38 bottom thumper bumper after C-Y-C-L-E, set 1", 1000),
	("cycle", "public 24 left outlane after C-Y-C-L-E, set 1", 1000),
	("cycle", "public 23 right outlane after C-Y-C-L-E, set 1", 0),
	("cycle", "public 24 left outlane after C-Y-C-L-E, set 2", 0),
	("cycle", "public 23 right outlane after C-Y-C-L-E, set 2", 1000),
	("cycle", "public 8 ball drains to the outhole", 11000),
	("cle-first", "public 38 bottom thumper bumper after C-L-E", 1000),
	("cle-first", "public 24 left outlane, first", 1000),
	("cle-first", "public 23 right outlane, first", 1000),
	("cle-first", "public 24 left outlane, second", 1000),
	("cle-first", "public 23 right outlane, second", 1000),
	("drop-targets", "public 1 drop target A falls, set 1", 500),
	("drop-targets", "public 5 drop target E falls, set 1", 5500),
	("drop-targets", "public 5 drop target E falls, set 2", 500),
	("drop-targets", "public 5 drop target E falls, set 3", 500),
	("drop-targets", "public 5 drop target E falls, set 4", 500),
	("drop-targets", "public 8 ball drains to the outhole", 30000),
	("game-end", "public 8 ball drains with two targets down", 3000),
	("game-end", "public 8 ball 3 drains and the game ends", 1000),
	("tilt", "public 37 left slingshot after the tilt", 0),
	("tilt", "public 40 top thumper bumper after the tilt", 0),
	("tilt", "public 8 tilted ball drains to the outhole", 0),
	("tilt", "public 37 left slingshot, second ball", 10),
	("tilt", "public 37 left slingshot, third ball", 10),
)


def decode(segments: list[int]) -> str:
	return "".join(SEGMENTS.get(value & 0x7F, "?") for value in segments)


def segments_sha256(segments: list[int]) -> str:
	return hashlib.sha256(json.dumps(segments, separators=(",", ":")).encode("ascii")).hexdigest()


def load_run(runs: Path, name: str) -> dict:
	return json.loads((runs / f"{name}.json").read_text(encoding="utf-8"))


def display_events(run: dict, index: int = 0) -> list[dict]:
	return [e for e in run["events"] if e["event"] == "display" and e["index"] == index and "segments" in e]


def reading_of(event: dict) -> dict:
	return {"time_s": event["time_s"], "index": event["index"], "segments_sha256": segments_sha256(event["segments"]), "reading": decode(event["segments"]).strip()}


def verify_cited(pins: dict, name: str, label: str, event: dict) -> str:
	"""The pinned reading of one cited display event; refuses an event that is not the pinned one."""
	pinned = (pins.get(name) or {}).get(label)
	if pinned is None:
		raise SystemExit(f"{name}: no pinned reading for {label!r}")
	if reading_of(event) != pinned:
		raise SystemExit(f"{name}: the display event cited as {label!r} differs from its pinned reading {pinned}")
	return pinned["reading"]


def solenoid_test_events(run: dict) -> list[tuple[dict, dict]]:
	"""(solenoid on-event, the player-1 display event in effect 0.25 s later) for the first full cycle."""
	shown = display_events(run)
	times = [e["time_s"] for e in shown]
	pairs: list[tuple[dict, dict]] = []
	started = False
	for event in run["events"]:
		if event["event"] != "solenoid" or event["state"] != 1:
			continue
		position = bisect.bisect_right(times, event["time_s"] + 0.25) - 1
		if position < 0:
			continue
		text = decode(shown[position]["segments"]).strip()
		if not started:
			started = text == "01"
		if started and text.isdigit():
			if pairs and int(text) <= int(decode(pairs[-1][1]["segments"]).strip()):
				break
			pairs.append((event, shown[position]))
	return pairs


def solenoid_test_pairs(pins: dict, name: str, run: dict) -> dict[int, int]:
	return {int(verify_cited(pins, name, f"solenoid test {int(decode(shown['segments']).strip()):02d}", shown)): pulse["number"] for pulse, shown in solenoid_test_events(run)}


def addresses(run: dict, kind: str) -> list[int]:
	return sorted({e["number"] for e in run["events"] if e["event"] == kind})


def switch_windows(run: dict) -> list[tuple[int, float, float]]:
	switches = [e for e in run["events"] if e["event"] == "switch" and e["number"] > 0]
	windows = []
	for index, event in enumerate(switches):
		if event["state"] == 1:
			release = next(x["time_s"] for x in switches[index + 1:] if x["number"] == event["number"] and x["state"] == 0)
			windows.append((event["number"], event["time_s"], release))
	return windows


def switch_test_events(run: dict) -> dict[tuple[int, int], dict]:
	"""(public N, player display) -> the first event showing N there while N is closed in the switch test."""
	found: dict[tuple[int, int], dict] = {}
	for number, closed, release in switch_windows(run):
		for index in range(4):
			window = [e for e in display_events(run, index) if closed <= e["time_s"] <= release + 0.05]
			match = next((e for e in window if decode(e["segments"]).strip() == f"{number:02d}"), None)
			if number in SWITCH_TEST_RANGE:
				if match is None:
					raise SystemExit(f"the switch test did not show {number:02d} on display {index}")
				found[(number, index)] = match
			elif any(decode(e["segments"]).strip() for e in window):
				raise SystemExit(f"the switch test showed something for public {number}")
	return found


def verify_switch_test(pins: dict, name: str, run: dict) -> list[int]:
	windows = switch_windows(run)
	for (number, index), event in switch_test_events(run).items():
		if index == 0 and verify_cited(pins, name, f"switch test {number:02d}", event) != f"{number:02d}":
			raise SystemExit(f"{name}: switch test reading for {number} is not {number:02d}")
	for number, closed, release in windows:
		if any(e["event"] == "solenoid" and e["state"] == 1 and closed <= e["time_s"] <= release + 0.6 for e in run["events"]):
			raise SystemExit(f"{name}: switch test closure {number} fired a coil")
	return [number for number, _, _ in windows]


def labelled(run: dict, label: str) -> dict:
	matches = [s for s in run["steps"] if s.get("label") == label]
	if len(matches) != 1:
		raise SystemExit(f"expected one step labelled {label!r}, found {len(matches)}")
	return matches[0]


def score_event(run: dict, label: str) -> tuple[dict, dict]:
	"""Player 1's last readable score event before a step's closure and before the next step's."""
	steps = [s for s in run["steps"] if s["type"] in ("pulse", "set_switch")]
	starts = {}
	for event in run["events"]:
		if event["event"] == "switch" and event.get("step") is not None:
			starts.setdefault(event["step"], event["time_s"])
	position = next(i for i, s in enumerate(steps) if s["label"] == label)
	end = next((starts[s["step"]] for s in steps[position + 1:] if s["step"] in starts), float("inf"))
	readable = [e for e in display_events(run) if decode(e["segments"]).strip().isdigit()]
	return (
		[e for e in readable if e["time_s"] < starts[steps[position]["step"]]][-1],
		[e for e in readable if e["time_s"] < end][-1],
	)


def start_up_event(run: dict) -> dict:
	"""Player 1's last two-digit display event during start-up, before the first host input, preferring one that is not 00."""
	first = min(e["time_s"] for e in run["events"] if e["event"] == "switch" and e.get("step") is not None)
	shown = [e for e in display_events(run) if e["time_s"] < first and re.fullmatch(r"\d\d", decode(e["segments"]).strip())]
	return ([e for e in shown if decode(e["segments"]).strip() != "00"] or shown)[-1]


def verify_scores(pins: dict, loaded: dict[str, dict], driver: str) -> None:
	for scenario, label, points in SCORES:
		name = f"{driver}-{scenario}"
		before, after = score_event(loaded[name], label)
		gained = int(verify_cited(pins, name, f"after: {label}", after)) - int(verify_cited(pins, name, f"before: {label}", before))
		if gained != points:
			raise SystemExit(f"{name}: {label!r} scored {gained}, expected {points}")


def fired(step: dict) -> set[int]:
	return {t["number"] for t in step["transitions"]["solenoids"] if 1 in t["states"]}


def final(step: dict, kind: str, state: int) -> set[int]:
	return {t["number"] for t in step["transitions"][kind] if t["states"][-1] == state}


def expect(condition: bool, message: str) -> None:
	if not condition:
		raise SystemExit(message)


def lit_and_out(step: dict) -> tuple[set[int], set[int]]:
	"""The lamps a step left lit and left out, without the JUMP lamps, which chase on their own."""
	return final(step, "lamps", 1) - JUMP_LAMPS, final(step, "lamps", 0) - JUMP_LAMPS


def lit_at(run: dict, label: str) -> set[int]:
	"""The lamps lit at a step's snapshot, without the JUMP lamps."""
	(snapshot,) = [item for item in run["snapshots"] if item["label"] == label]
	return set(snapshot["active_lamps"]) - JUMP_LAMPS


def verify_lamp_test(run: dict) -> None:
	"""Every lamp blinks between the first and the second press of the self-test button."""
	first, second = (next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e.get("step") == labelled(run, f"self-test button press {press}")["step"]) for press in (1, 2))
	blinks = {number: [e["state"] for e in run["events"] if e["event"] == "lamp" and e["number"] == number and first <= e["time_s"] < second] for number in range(1, 64) if number % 16}
	expect(all(len(states) >= 8 and set(states) == {0, 1} and all(old != new for old, new in zip(states, states[1:])) for states in blinks.values()), "a lamp did not blink in the lamp test")
	expect(all(sum(states) in (4, 5) and states[-1] == 0 for states in blinks.values()), "a lamp did not blink in step with the others in the lamp test")


def verify_version_display(name: str, run: dict, version: bool) -> None:
	"""Player 1's display shows 02 before the first coin only on the ROM with the version display, and never once the game has started."""
	coin, start = (next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == number) for number in (10, 6))
	readings = [(e["time_s"], decode(e["segments"]).strip()) for e in display_events(run)]
	# A reading lasts until the next one, so an interval also shows the one it opens with.
	shown = lambda begin, end: {text for (time, text), (until, _) in zip(readings, [*readings[1:], (float("inf"), "")]) if max(time, begin) < min(until, end)}
	expect(("02" in shown(0, coin)) == version, f"{name}: the version display before the coin differs")
	expect(not name.endswith("-four-players") or ("02" in shown(coin, start)) == version, f"{name}: the version display between the coins and the start differs")
	# The slam ends the game, and the attract mode after it shows the version again.
	end = next((e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == 16), float("inf"))
	expect("00" in shown(start + 0.25, start + 0.5) and "02" not in shown(start + 0.25, end), f"{name}: the game did not start at 00")


def moves_arrow(run: dict, label: str, moved: bool = True) -> bool:
	"""Whether a step moved the lit arrow one place round, and toggled the bumper caps' lamp 53, or left both alone."""
	steps = [step["label"] for step in run["steps"] if step["type"] in ("pulse", "set_switch")]
	before, after = lit_at(run, steps[steps.index(label) - 1]), lit_at(run, label)
	(old,), (new,) = sorted(before & set(ARROWS)), sorted(after & set(ARROWS))
	if moved:
		return new == ARROWS[(ARROWS.index(old) + 1) % 5] and (53 in before) != (53 in after)
	return new == old and (53 in before) == (53 in after)


def bonus_shown(run: dict, label: str) -> int:
	"""The bonus, in thousands, that the ladder lamps lit at a step's snapshot add up to."""
	return sum(BONUS_LAMPS.get(lamp, 0) for lamp in lit_at(run, label))


def verify_start(run: dict) -> None:
	start = labelled(run, "public 6 credit button")
	expect(fired(start) == {5, 7, 8, 13, 19} and {13, 14, 15} <= final(start, "lamps", 1) and 45 in final(start, "lamps", 0), "the game start differs")
	expect(59 in final(labelled(run, "public 10 coin chute I"), "lamps", 1), "the coin did not light the credit indicator")
	expect(lit_at(run, "public 6 credit button") >= {1, 4, 9, 10, 25, 26, 40, 42, 54}, "the lamps lit at the start of a ball differ")


def verify_gameplay(run: dict) -> None:
	verify_start(run)
	for label, switch in (("public 37 left slingshot", 37), ("public 36 right slingshot", 36), ("public 40 top thumper bumper", 40), ("public 39 middle thumper bumper", 39),
	                      ("public 38 bottom thumper bumper", 38), ("public 29 saucer: ball enters", 29)):
		expect(fired(labelled(run, label)) - CHIMES == {EXPECTED_COILS[switch]}, f"switch {switch} did not fire {EXPECTED_COILS[switch]}")
	for label in ("public 25 E.K. scoring bumper", "public 26 top red target", "public 30 right spinner, first", "public 31 left spinner, first", "public 32 flipper feeder lane", "public 22 center target", "public 24 left outlane", "public 23 right outlane"):
		expect(len(fired(labelled(run, label))) == 1 and fired(labelled(run, label)) <= CHIMES, f"{label} fired {fired(labelled(run, label))}")
	for label in ("public 37 left slingshot", "public 36 right slingshot", "public 40 top thumper bumper", "public 38 bottom thumper bumper", "public 25 E.K. scoring bumper", "public 31 left spinner, first", "public 30 right spinner, second"):
		expect(moves_arrow(run, label), f"{label} did not move the arrow and toggle lamp 53")
	for label in ("public 39 middle thumper bumper", "public 26 top red target", "public 30 right spinner, first", "public 32 flipper feeder lane", "public 31 left spinner, second", "public 24 left outlane", "public 23 right outlane"):
		expect(moves_arrow(run, label, moved=False), f"{label} moved the arrow or toggled lamp 53")
	expect(53 in lit_at(run, "public 40 top thumper bumper") and 53 not in lit_at(run, "public 36 right slingshot"), "bumper 40 was not hit with lamp 53 out, and 39 with it lit")
	expect(lit_and_out(labelled(run, "public 32 flipper feeder lane")) == ({17, 56}, {1, 40}), "the feeder lane did not advance the bonus and move the lit spinner")
	expect(lit_and_out(labelled(run, "public 22 center target")) == ({33, 39, 52}, {17, 36}), "the center target did not spot P, move the arrow and advance the bonus")
	expect(lit_and_out(labelled(run, "public 29 saucer: ball enters")) == ({5, 49, 55}, {33, 52}), "the saucer did not spot E, move the arrow and advance the bonus")
	expect(fired(labelled(run, "public 84 left flipper button held")) == {47, 48} and fired(labelled(run, "public 82 right flipper button held")) == {45, 46}, "the flipper buttons differ")
	for label in ("public 83 upper left generic position held", "public 81 upper right generic position held"):
		expect(not fired(labelled(run, label)), f"{label} raised an output")
	expect(fired(labelled(run, "public 8 ball drains to the outhole")) == {4, 7, 8, 13, 18}, "the drain differs")
	expect(not {39, 55, 53} & lit_at(run, "public 8 ball drains to the outhole"), "the S-U-P-E-R letters stayed lit on the new ball")


def verify_super(run: dict) -> None:
	shown = set()
	for hit, arrow in enumerate(ARROWS, start=1):
		label = f"public 22 center target, hit {hit}"
		shown.add(LETTERS[arrow])
		letters = lit_at(run, label) & set(LETTERS.values())
		expect(letters == (shown if hit < 5 else set()), f"{label}: letters {sorted(letters)}")
		expect(bonus_shown(run, label) == hit + 1, f"{label}: bonus {bonus_shown(run, label)}")
	expect({lamp for hit in (1, 2, 3, 4) for lamp in lit_at(run, f"public 22 center target, hit {hit}") & set(ARROWS)} == {20, 36, 52, 5}, "the center target did not step the arrow")
	last = labelled(run, "public 22 center target, hit 5")
	expect(any(t["number"] == 8 and 1 in t["states"] and t["states"][-1] == 0 for t in last["transitions"]["lamps"]), "the fifth letter did not light before the set went out")
	expect(fired(last) == {4}, "the completed S-U-P-E-R fired more than the 1000 chime")
	expect(lit_at(run, "public 22 center target, hit 6") & set(LETTERS.values()) == {7}, "the second S-U-P-E-R did not start over")


def verify_cycle(run: dict) -> None:
	expect(lit_at(run, "public 6 credit button") >= set(OUT_LAMPS.values()), "the C-Y-C-L-E lamps did not start lit")
	for switch, name in ((21, "top C lane"), (20, "top Y lane"), (19, "C target"), (18, "L target"), (17, "E target")):
		label = f"public {switch} {name}, set 1"
		expect(OUT_LAMPS[switch] in final(labelled(run, label), "lamps", 0), f"{label} did not put out lamp {OUT_LAMPS[switch]}")
		expect(not {9, 25, 10, 26, 42} & final(labelled(run, f"public {switch} {name}, set 2"), "lamps", 1), f"a C-Y-C-L-E lamp came back in set 2 at {switch}")
	expect({37, 57} <= lit_at(run, "public 17 E target, set 1") and 41 not in lit_at(run, "public 17 E target, set 1"), "C-Y-C-L-E did not light the bottom bumper and the left outlane")
	for label, on, off in (("public 37 left slingshot after C-Y-C-L-E, set 1", 41, 57), ("public 37 left slingshot after C-Y-C-L-E, set 2", 57, 41)):
		expect(on in final(labelled(run, label), "lamps", 1) and off in final(labelled(run, label), "lamps", 0), f"{label} did not move the outlane special")
	for label in ("public 23 right outlane after C-Y-C-L-E, set 1", "public 24 left outlane after C-Y-C-L-E, set 2"):
		expect(not fired(labelled(run, label)), f"{label}: the lit outlane fired {fired(labelled(run, label))}")
	expect(lit_at(run, "public 8 ball drains to the outhole") >= set(OUT_LAMPS.values()) and not {37, 41, 57} & lit_at(run, "public 8 ball drains to the outhole"), "the new ball did not reset C-Y-C-L-E")


def verify_cle_first(run: dict) -> None:
	expect(37 not in lit_at(run, "public 18 L target") and 37 in lit_at(run, "public 17 E target"), "C-L-E did not light the bottom bumper")
	for label in ("public 17 E target", "public 37 left slingshot, first", "public 37 left slingshot, second", "public 21 top C lane"):
		expect(not {41, 57} & lit_at(run, label), f"{label} lit an outlane special before C-Y-C-L-E was complete")
	expect(57 in lit_at(run, "public 20 top Y lane"), "the completed C-Y-C-L-E did not light an outlane special")


def verify_drop_targets(run: dict) -> None:
	for number, lit in ((1, {38, 51}), (2, {22, 51}), (3, {22, 51}), (4, {22, 51})):
		for switch, letter in enumerate("ABCDE", start=1):
			step = labelled(run, f"public {switch} drop target {letter} falls, set {number}")
			expect(fired(step) == ({3, 13} if switch == 5 else {3}), f"{step['label']} fired {fired(step)}")
			expect(not fired(labelled(run, f"public {switch} drop target {letter} stands, set {number}")), "a target standing up fired a coil")
		expect(lit_at(run, f"public 5 drop target E falls, set {number}") & {22, 38, 51, 54} == lit, f"the drop target lamps differ after set {number}")
	expect(bonus_shown(run, "public 5 drop target E falls, set 3") == bonus_shown(run, "public 5 drop target E falls, set 4") == 15, "the bonus did not stop at 15,000")
	drain = labelled(run, "public 8 ball drains to the outhole")
	expect(next(t["states"].count(1) for t in drain["transitions"]["solenoids"] if t["number"] == 4) == 30, "the doubled bonus did not strike chime 4 thirty times")
	expect(lit_at(run, "public 8 ball drains to the outhole") & {22, 38, 51, 54} == {54}, "the new ball did not reset the drop target lamps")


def match_events(run: dict) -> dict[str, dict]:
	"""The score, ball/match and credit readings the end of the game leaves."""
	begin = next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e.get("step") == labelled(run, "public 8 ball 3 drains and the game ends")["step"])
	score = [e for e in display_events(run) if begin < e["time_s"] < begin + 3 and decode(e["segments"]).strip().isdigit()][-1]
	match = [e for e in display_events(run, 5) if e["time_s"] > begin][-1]
	return {"final score": score, "match number": match}


def verify_game_end(pins: dict, name: str, run: dict) -> bool:
	"""Whether the match number equals the last two digits of the score; the knocker and a credit then follow, and only then."""
	first = labelled(run, "public 8 ball drains with two targets down")
	expect(13 in fired(first) and not fired(labelled(run, "public 1 drop target A stands")), "the drain did not reset the drop targets")
	step = labelled(run, "public 8 ball 3 drains and the game ends")
	expect(7 not in fired(step) and 19 in final(step, "solenoids", 0) and {27, 45} <= final(step, "lamps", 1) and 13 in final(step, "lamps", 0), "the game over differs")
	readings = {label: verify_cited(pins, name, label, event) for label, event in match_events(run).items()}
	matched = readings["final score"][-2:] == readings["match number"]
	expect((6 in fired(step)) == matched == (59 in final(step, "lamps", 1)), f"{name}: the match award differs: {readings}")
	return matched


def verify_four_players(run: dict) -> None:
	for press, lamp in ((1, 14), (2, 30), (3, 46), (4, 62)):
		expect(lit_at(run, f"public 6 credit button press {press}") & {14, 30, 46, 62} == {lamp}, f"credit {press} did not light player count lamp {lamp}")
	order = (15, 31, 47, 63)
	for player in (1, 2, 3, 4):
		step = labelled(run, f"public 8 player {player} ball drains")
		expect(fired(step) == {4, 7, 8, 13, 18} and order[player % 4] in final(step, "lamps", 1) and order[player - 1] in final(step, "lamps", 0), f"player {player}: the drain differs")


def verify_tilt(run: dict) -> None:
	expect(fired(labelled(run, "public 82 right flipper button held")) == {45, 46}, "the right flipper button did not raise 45 and 46")
	step = labelled(run, "public 7 tilt")
	expect(final(step, "solenoids", 0) == {19, 45, 46} and 61 in final(step, "lamps", 1), "the tilt differs")
	for label in ("public 84 left flipper button held after the tilt", "public 37 left slingshot after the tilt", "public 40 top thumper bumper after the tilt"):
		expect(not labelled(run, label)["transitions"]["solenoids"], f"{label} fired a coil")
	expect(moves_arrow(run, "public 37 left slingshot after the tilt") and moves_arrow(run, "public 40 top thumper bumper after the tilt", moved=False), "the arrows after the tilt differ")
	for label in ("public 8 tilted ball drains to the outhole", "public 8 ball drains with the tilt held closed"):
		expect(fired(labelled(run, label)) == {7, 8, 13, 18, 19} and 61 in final(labelled(run, label), "lamps", 0), f"{label} differs")
	expect(not labelled(run, "public 7 tilt released")["transitions"]["solenoids"], "releasing the tilt did something")
	slam = labelled(run, "public 16 slam")
	expect(fired(slam) == {2, 3, 4, 5, 8, 13, 17, 18, 19, 20} and 45 in final(slam, "lamps", 1) and {13, 14, 15} & final(slam, "lamps", 0) == {14, 15}, "the slam differs")


def step_observations(run: dict, name: str) -> list[dict]:
	snapshots = {snapshot["label"]: snapshot for snapshot in run["snapshots"]}
	items = []
	for step in run["steps"]:
		if step["type"] not in ("pulse", "set_switch"):
			continue
		transitioned = sorted({item["number"] for item in step["transitions"]["solenoids"]})
		items.append({
			"label": f"{name}: {step['label']}",
			"input_kind": "switch",
			"input_address": step["switch"],
			"observed_switch_addresses": [],
			"host_stimulus_switch_addresses": [step["switch"]],
			"active_solenoid_addresses": sorted(snapshots[step["label"]]["active_solenoids"]),
			"transitioned_solenoid_addresses": transitioned,
			"result": "observed" if transitioned else "no_matching_transition",
		})
	return items


def raw_run_entry(runs: Path, name: str) -> dict:
	driver, scenario = RUNS[name]
	path = runs / f"{name}.json"
	run = json.loads(path.read_text(encoding="utf-8"))
	presses = sum(step.get("pulses", 1) if isinstance(step.get("pulses", 1), int) else 1 for step in run["steps"] if step.get("switch") == -7)
	entry: dict = {
		"name": name,
		"sha256": file_sha256(path),
		"self_test_pulses": presses,
		"nvram_initialization": "empty; the run created its own isolated PinMAME state directory and sends no keyboard input",
		"snapshot_count": len(run["snapshots"]),
		"retained_from": f"{RETAINED_ROOT}/{name}.json",
		"scenario_path": f"{SCENARIO_DIR}/evelknie-{scenario}.json",
		"scenario_sha256": file_sha256(ROOT / SCENARIO_DIR / f"evelknie-{scenario}.json"),
		"action_count": run["scenario"]["action_count"],
	}
	if run["watch_switches"]:
		entry["watch_switches"] = sorted(run["watch_switches"])
	if run["initial_switches"]:
		entry["initial_switches"] = sorted(run["initial_switches"], key=lambda item: item["switch"])
	return entry


def canonical_json(manifest: dict) -> bytes:
	return json.dumps(manifest, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def check_clean(loaded: dict[str, dict]) -> None:
	for name, run in loaded.items():
		driver, scenario = RUNS[name]
		if run["failure"] is not None or run["library_sha256"] != LIBRARY_SHA256 or run["game"] != driver or run["handle_mechanics"] != 0:
			raise SystemExit(f"run {name} is not a clean pinned-library run")
		if run["scenario"]["sha256"] != file_sha256(ROOT / SCENARIO_DIR / f"evelknie-{scenario}.json"):
			raise SystemExit(f"run {name} used another scenario than {scenario}")


def pin_readings(runs: Path) -> dict:
	"""The display events this tool cites, read from the runs (for review before committing)."""
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	pins: dict[str, dict] = {}
	for driver in DRIVERS:
		name = f"{driver}-solenoid-test"
		pins[name] = {f"solenoid test {int(decode(shown['segments']).strip()):02d}": reading_of(shown) for _, shown in solenoid_test_events(loaded[name])}
		for part in SWITCH_TEST_PARTS:
			name = f"{driver}-{part}"
			readings = {f"switch test {number:02d}": reading_of(event) for (number, index), event in switch_test_events(loaded[name]).items() if index == 0}
			if readings:
				pins[name] = readings
		pins[f"{driver}-gameplay"] = {START_UP_LABEL: reading_of(start_up_event(loaded[f"{driver}-gameplay"]))}
		for scenario, label, _ in SCORES:
			name = f"{driver}-{scenario}"
			before, after = score_event(loaded[name], label)
			pins.setdefault(name, {}).update({f"before: {label}": reading_of(before), f"after: {label}": reading_of(after)})
		pins[f"{driver}-game-end"].update({label: reading_of(event) for label, event in match_events(loaded[f"{driver}-game-end"]).items()})
	return {
		"format": "pinmame-segment-readings",
		"machine_id": MACHINE_ID,
		"note": (
			"Every player-1 display event the compact runtime evidence cites, pinned by run, event time, display index, the SHA-256 of the event's seven-segment words "
			"(compact JSON of the list, as the harness recorded it) and the digits they show (segment words decoded with the standard 0-9 seven-segment patterns, blanks stripped). "
			"tools/evel_knievel_runtime_summary.py refuses a run whose cited event differs in any of them."
		),
		"runs": pins,
	}


def build(runs: Path) -> dict:
	pins = json.loads(READINGS_PATH.read_text(encoding="utf-8"))["runs"]
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	reference = loaded["evelknie-solenoid-test"]
	lamps, solenoids = addresses(reference, "lamp"), addresses(reference, "solenoid")
	expect(lamps == [n for n in range(1, 64) if n % 16], f"the lamp addresses differ: {lamps}")
	expect(solenoids == [*range(2, 15), 17, 18, 19, 20], f"the solenoid addresses differ: {solenoids}")
	matched = {}
	for driver in DRIVERS:
		name = f"{driver}-solenoid-test"
		run = loaded[name]
		pairs = solenoid_test_pairs(pins, name, run)
		expect(pairs == EXPECTED_PAIRS and list(pairs) == sorted(pairs), f"{name}: the pairing differs: {pairs}")
		expect(addresses(run, "lamp") == lamps and addresses(run, "solenoid") == solenoids, f"{name}: published addresses differ")
		widths = {index: {len(e["segments"]) for e in display_events(run, index)} for index in range(6)}
		expect(widths == {0: {6}, 1: {6}, 2: {6}, 3: {6}, 4: {2}, 5: {2}}, f"{name}: display widths {widths}")
		pulses = [(e["number"], e["time_s"]) for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] < 13.0]
		expect({number for number, time in pulses[:4]} == {17, 18, 19, 20} and pulses[3][1] - pulses[0][1] < 0.1, f"{name}: the power-on pulse drove {pulses[:4]}")
		expect([number for number, _ in pulses[4:] if number not in CHIMES] == [13, 8, 18, 19], f"{name}: the start-up drove {pulses[4:]}")
		tune = [number for number, _ in pulses[4:] if number in CHIMES]
		expect(set(tune) == CHIMES and len(tune) > 10, f"{name}: the start-up tune struck {tune}")
		covered = [number for part in SWITCH_TEST_PARTS for number in verify_switch_test(pins, f"{driver}-{part}", loaded[f"{driver}-{part}"])]
		expect(sorted(covered) == list(range(1, 49)), f"{driver}: the switch test covered {covered}")
		verify_gameplay(loaded[f"{driver}-gameplay"])
		verify_super(loaded[f"{driver}-super"])
		verify_cycle(loaded[f"{driver}-cycle"])
		verify_cle_first(loaded[f"{driver}-cle-first"])
		verify_drop_targets(loaded[f"{driver}-drop-targets"])
		matched[driver] = verify_game_end(pins, f"{driver}-game-end", loaded[f"{driver}-game-end"])
		verify_four_players(loaded[f"{driver}-four-players"])
		verify_tilt(loaded[f"{driver}-tilt"])
		verify_scores(pins, loaded, driver)
		shown = verify_cited(pins, f"{driver}-gameplay", START_UP_LABEL, start_up_event(loaded[f"{driver}-gameplay"]))
		expect(shown == START_UP_READINGS[driver], f"{driver}: player 1 showed {shown} during start-up")
	expect(matched == {"evelknie": True, "evelknib": False}, f"the match results differ: {matched}")
	driven = {e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1}
	expect(not driven & {1, 15, 16}, f"an output the definition calls unused was driven: {sorted(driven)}")
	for name, run in loaded.items():
		if name.endswith("-solenoid-test"):
			verify_lamp_test(run)
		elif "-switch-test-" not in name:
			verify_version_display(name, run, name.startswith("evelknib-"))
			expect(not any(e["event"] == "lamp" and e["number"] in (6, 11, 21, 24, 35, 43) and e["state"] == 1 for e in run["events"]), f"{name}: a shoot again lamp or an unwired lamp lit in play")
			last_58 = [e["state"] for e in run["events"] if e["event"] == "lamp" and e["number"] == 58]
			expect(last_58 == ([1, 0, 1] if name.endswith("-tilt") else [1]), f"{name}: lamp 58 did not stay lit but for the slam")
		if not name.endswith("-tilt"):
			late = {e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] >= 7.0}
			expect(not late & {17, 20}, f"{name}: 17 or 20 was driven after the power-on pulse")
	observed: list[dict] = []
	for name in ("gameplay", "super", "cycle", "cle-first", "drop-targets", "game-end", "tilt"):
		observed.extend(step_observations(loaded[f"evelknie-{name}"], name))
	order = ", ".join(f"{number}->{public}" for number, public in EXPECTED_PAIRS.items())
	notes = {
		"solenoid-test": (
			f"Three presses of the self-test button reach the solenoid test. The first starts the lamp test, in which every lamp address blinked, the two shoot again lamps (11 and 43) and the addresses without a lamp included. The third press starts the solenoid test, which fires one output at a time while every player display shows its number: {order}. "
			"At power-up the ROM pulsed the four continuous outputs 17 to 20 together, then fired the drop target reset (13) and the saucer kicker (8), raised 18 and 19 and played the start-up tune on the chimes 2 to 5, with S8, the manual's melody switch, off."
		),
		"switch-test-1-12": "Self-test pressed until the solenoid test fired its first coil and once more, which starts the switch test. Closing each of public 1 to 12 alone made the ROM show that number on all four player displays, and fired no coil.",
		"switch-test-13-24": "The same for public 13 to 24, including the blank positions 13 to 15.",
		"switch-test-25-36": "The same for public 25 to 36, including the blank positions 27, 28 and 33 to 35.",
		"switch-test-37-48": "Public 37 to 40 showed their numbers; 41 to 48 showed nothing. No closure fired a coil.",
		"gameplay": (
			"One credit and one closure at a time, with PinMAME's default option switches. The start fired the drop target reset (13), the saucer kicker (8) and the outhole kicker (7) and raised 19. Slingshots 37 and 36 fired 12 and 14 and scored 10; the top and middle thumper bumpers 40 and 39 fired 9 and 10 and scored 10 with lamp 53 out and 100 with it lit; "
			"the unlit bottom one (38) fired 11 and scored 10; the E.K. bumpers (25) scored 10 and the top red targets (26) 100. Every 10-point score moved the lit arrow one place round 4, 20, 36, 52, 5 and toggled lamp 53. The lit spinner (30 with 40, 31 with 56) scored 1,000 and the other one 10. "
			"The feeder lanes (32) scored 500, advanced the bonus and moved the lit spinner. The center target (22) and the saucer (29, which fired 8) scored 3,000, lit the letter of the lit arrow, moved the arrow and advanced the bonus. The unlit outlanes (24, 23) scored 1,000. The drain counted the bonus on chime 4, fired 13, 8 and 7, toggled the coin lockout (18) and put the letters out. "
			"The unused flipper positions 81 and 83 raised nothing."
		),
		"super": "Seven center target hits. Each lit the letter of the lit arrow (7 S, 23 U, 39 P, 55 E, 8 R) and advanced the bonus; the fifth letter lit briefly and all five went out, with no award beyond the 3,000 points, and the next hit started over with S.",
		"cycle": (
			"The top lanes C (21) and Y (20) and the targets C, L and E (19, 18, 17) each scored 500 and put out lamps 9, 25, 10, 26 and 42. The last one lit the bottom thumper bumper (37), which then scored 1,000, and the left outlane special (57); a 10-point score moved the special between 57 and 41. "
			"The lit outlane scored nothing and struck no chime in novelty mode, the unlit one scored 1,000. A second set scored 500 each and lit nothing more; the next ball lit all five again."
		),
		"cle-first": "The targets C, L and E alone lit the bottom thumper bumper (37), which then scored 1,000, and no outlane special; the special came only when both top lanes were made as well.",
		"drop-targets": (
			"Four sets of the five drop targets (1 to 5), each target held closed until its reset. Each scored 500 and advanced the bonus, and the fifth fired both reset coils' output 13. The first set scored 5,000 more, lit DOUBLE BONUS (51) and moved the lamp from 54 to 38; the second moved it to 22, where it stayed; sets two to four awarded nothing in novelty mode. "
			"The bonus stopped at 15,000 and the drain scored it twice, with thirty strikes of chime 4."
		),
		"game-end": "A drain with two targets down fired the reset (13) before the next ball. The third drain left 7 alone, dropped 19, put out BALL IN PLAY (13) and lit MATCH (27) and GAME OVER (45), and HIGH SCORE TO DATE (29) then flashed with the scores. The match number, 10, equalled the last two digits of the score, so the knocker (6) fired once and a credit was added (59).",
		"four-players": "Four coins and four credits, one ball each. The credits lit the player count lamps 14, 30, 46 and 62 in turn. The player-up lamp moved 15, 31, 47, 63 and back to 15 with the drains, and each drain fired 13, 8 and 7.",
		"tilt": (
			"The tilt (7) with the right flipper button held dropped 19, 45 and 46 and lit lamp 61. A flipper button, a slingshot and a bumper then fired no coil and scored nothing, though the slingshot still moved the arrow. The drain counted no bonus, put 61 out and served the next ball, which played normally, also with the tilt contact still held closed. "
			"The slam (16) put the game out, pulsed 17 to 20 as at power-up, fired 13 and 8, played the tune and lit GAME OVER (45)."
		),
	}
	per_run = {f"evelknie-{name}": {"note": text} for name, text in notes.items()}
	per_run["evelknie-solenoid-test"]["ordered_solenoid_on_sequence"] = list(EXPECTED_PAIRS.values())
	per_run.update({f"evelknib-{name}": {"note": "The checks made on the evelknie run hold on this run, with free play off: the same outputs and lamps, the same service test numbers and the same points."} for name in SHARED})
	per_run["evelknib-gameplay"]["note"] += " Player 1's display showed 02, the version number the set's info.txt announces, in turn with 00, also after coins (four-players run), until the start of the game cleared it; evelknie showed only 00. Every gameplay run of the two sets agrees."
	per_run["evelknib-game-end"]["note"] = "As on the evelknie run, but the match number, 30, differed from the last two digits of the score, and the knocker (6) stayed still and no credit was added."
	manifest = build_manifest(runs, "evelknie")
	files = manifest["files"]
	return {
		"driver_ids": list(DRIVERS),
		"extractor": {"id": "tools/evel_knievel_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				"python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
				"--scenario tools/harness-scenarios/by17/evelknie-<scenario>.json --output <external-run.json>; keyboard handling off. Every run kept PinMAME's shared Bally defaults (input_ports_by35) for the MPU option switches (src/wpc/by35.h lines 79-84): S20 (credit display) and S21 (match) on, the other thirty off, "
				"which is 3 balls and novelty mode (no award from S14, S15 and S24 to S32). "
				f"Runs of evelknib used the ROM archive with SHA-256 {ROM_ARCHIVES['evelknib']}. evelknic was not run: its ROM is not in the authorized library. "
				"Each set_switch or pulse is a host stimulus, never a ROM observation; the display values are the harness's seven-segment words read as digits, and every cited one is pinned in tools/seeds/bally/evel-knievel-1977-frame-readings.json "
				f"(SHA-256 {file_sha256(READINGS_PATH)}). observations.switch_to_lamp lists the lamp each C-Y-C-L-E lane or target closure put out."
			),
			"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION},
			"game": "evelknie",
			"observations": {
				"lamp_addresses_seen": lamps,
				"lamp_decoder_holes_not_seen": [16, 32, 48],
				"solenoid_addresses_seen": solenoids,
				"public_solenoid_decoder_holes_not_seen": [1, 15, 16],
				"physical_service_solenoid_to_public": {str(number): public for number, public in EXPECTED_PAIRS.items()},
				"switch_to_lamp": {str(switch): lamp for switch, lamp in sorted(OUT_LAMPS.items())},
				"display_indices_seen": sorted({e["index"] for e in reference["events"] if e["event"] == "display" and "segments" in e}),
				"named_action_observations": observed,
				# The evidence schema keys runs by lower-case hyphenated names; raw_runs keeps each retained file name.
				"runs": {name.replace("_", "-"): entry for name, entry in per_run.items()},
			},
			"raw_runs": [raw_run_entry(runs, name) for name in RUNS],
			"rom_archive_sha256": ROM_ARCHIVES["evelknie"],
		},
		"source": {
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external. PinMAME raises its generic flipper outputs in pairs, 45 with 46 for the right button and 47 with 48 for the left.",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": (
				"source.sha256 is a directory manifest digest, not a file hash: the SHA-256 recorded in manifest.sha256 beside manifest.json, built by tools/build_external_evidence_manifest.py, "
				"which lists every file below source.path as {path, size, sha256} with path relative and POSIX-separated, sorted by path, serialised as compact canonical JSON "
				f"(separators=(',',':'), sort_keys=True, ensure_ascii=False) plus a newline, encoded UTF-8. At capture time the tree held {len(files)} files totalling {sum(item['size'] for item in files)} bytes. "
				"Individual run hashes are in runtime.raw_runs[].sha256."
			),
			"path": RETAINED_ROOT,
			"quality": "validated",
			"repository": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"sha256": hashlib.sha256(canonical_json(manifest) + b"\n").hexdigest(),
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True)
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--pin-readings", action="store_true")
	args = parser.parse_args()
	if args.pin_readings:
		READINGS_PATH.write_bytes((json.dumps(pin_readings(args.runs), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
		print(f"wrote {READINGS_PATH.relative_to(ROOT).as_posix()}")
		return 0
	text = canonical_bytes(build(args.runs))
	if args.check:
		if not OUTPUT.exists() or OUTPUT.read_bytes() != text:
			print("runtime summary drift", file=sys.stderr)
			return 1
		print("runtime summary matches the retained runs")
		return 0
	OUTPUT.parent.mkdir(parents=True, exist_ok=True)
	OUTPUT.write_bytes(text)
	print(f"wrote {OUTPUT.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

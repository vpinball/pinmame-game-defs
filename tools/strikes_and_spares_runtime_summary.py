#!/usr/bin/env python3
"""Build the compact runtime-evidence summary for Bally Strikes and Spares from its retained raw runs.

The raw LibPinMAME harness traces stay outside the repository. This tool reads them, derives every
observation the definition cites (the printed-number to public-address pairing of the ROM's solenoid
test, the switch test's displayed numbers, the coils, lamps and points of each playfield switch, the
rack, SPARE and lane-alternation progressions, what alternates and what advances the strike value, four-player play, tilt and slam), refuses runs that do
not show them, and writes ``evidence/runtime/by17/strikes-and-spares-1978-harness.json``.

Every display reading it cites is pinned in
``tools/seeds/bally/strikes-and-spares-1978-frame-readings.json`` by the run, the event's time and
display index, the SHA-256 of its segment words and the digits they show. A run whose cited display
event differs in any of those is refused. ``--pin-readings`` rewrites that seed from the runs; review
it before committing.

    python tools/strikes_and_spares_runtime_summary.py --runs <review-artifacts/strikes-and-spares-1978/runs> [--check | --pin-readings]
"""

from __future__ import annotations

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

OUTPUT = ROOT / "evidence" / "runtime" / "by17" / "strikes-and-spares-1978-harness.json"
READINGS_PATH = ROOT / "tools" / "seeds" / "bally" / "strikes-and-spares-1978-frame-readings.json"
MACHINE_ID = "bally.strikes-and-spares.1978"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
SCENARIO_DIR = "tools/harness-scenarios/by17"
RETAINED_ROOT = "external:pinmame-review-artifacts/strikes-and-spares-1978/runs"
SEGMENTS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x00: " "}
DRIVERS = ("stk_sprs", "stk_sprb")
SWITCH_TEST_PARTS = ("switch-test-1-12", "switch-test-13-24", "switch-test-25-36", "switch-test-37-48")
SHARED = ("solenoid-test", *SWITCH_TEST_PARTS, "gameplay", "racks", "spare", "lane-alternation", "award-probe", "tilt")
# run name -> (driver, scenario)
RUNS = {f"{driver}-{name}": (driver, name) for driver in DRIVERS for name in SHARED}
RUNS["stk_sprs-four-players"] = ("stk_sprs", "four-players")
ROM_ARCHIVES = {
	"stk_sprs": "c7d10f798682710715a35ab56b145cba60954b94bf55acd0c5c4c3aa4701715d",
	"stk_sprb": "fe07b8598f1870a442f7c1cb2ff11d61ab04cd58f6199d9d64697f93e7e8b87e",
}
# Printed solenoid test number -> public address the ROM fires while it displays that number.
EXPECTED_PAIRS = {1: 7, 2: 6, 3: 8, 4: 2, 5: 3, 6: 4, 7: 5, 8: 9, 9: 10, 10: 11, 11: 12, 12: 14, 13: 18, 14: 19}
CHIMES = {2, 3, 4, 5}
# Playfield switch -> the public coil its closure fires in gameplay.
EXPECTED_COILS = {37: 12, 36: 14, 39: 9, 40: 10, 38: 11, 32: 8}
# Pin rollover -> the pin lamp its closure puts out.
PIN_LAMPS = {17: 6, 18: 22, 19: 38, 20: 54, 21: 7, 22: 23, 23: 39, 24: 55, 26: 8, 27: 24}
# Target or top lane -> the lamp its closure puts out in the first set.
OUT_LAMPS = {33: 52, 31: 36, 30: 20, 29: 4, 28: 5, 3: 53, 1: 21, 2: 37}
# Strike value lamp lit after each completed rack.
STRIKE_VALUES = [(9, 5000), (25, 10000), (41, 15000), (57, 20000), (10, 30000), (26, None), (10, None)]
SWITCH_TEST_RANGE = range(1, 41)
# Bonus ladder lamp -> its thousands.
BONUS_LAMPS = {1: 1, 17: 2, 33: 3, 49: 4, 2: 5, 18: 6, 34: 7, 50: 8, 3: 9, 19: 10, 35: 20}
# (scenario, step label, points) read on player 1's display.
START_UP_LABEL = "before the first input"
# What player 1's display shows between the power-up and the first host input; the free-play set shows its version in turn with 00.
START_UP_READINGS = {"stk_sprs": "00", "stk_sprb": "02"}
SCORES = (
	("gameplay", "public 37 left slingshot", 10),
	("gameplay", "public 36 right slingshot", 10),
	("gameplay", "public 39 left thumper bumper", 100),
	("gameplay", "public 40 right thumper bumper", 100),
	("gameplay", "public 38 bottom thumper bumper", 100),
	("gameplay", "public 25 spinner before the B lane", 10),
	("gameplay", "public 12 side target", 500),
	("gameplay", "public 13 rebound", 10),
	("gameplay", "public 14 rebound", 50),
	("gameplay", "public 32 saucer: ball enters", 500),
	("gameplay", "public 3 A lane, set 1", 500),
	("gameplay", "public 1 B lane, set 1", 500),
	("gameplay", "public 25 spinner after the B lane, set 1", 1000),
	("gameplay", "public 38 bottom thumper bumper after the B lane, set 1", 100),
	("gameplay", "public 2 C lane, set 1", 500),
	("gameplay", "public 1 B lane, set 2", 1000),
	("gameplay", "public 38 bottom thumper bumper after the B lane, set 2", 1000),
	("gameplay", "public 1 B lane, set 4", 5500),
	("gameplay", "public 2 C lane, set 4", 5500),
	("gameplay", "public 2 C lane, set 5", 50500),
	("gameplay", "public 28 E target", 500),
	("gameplay", "public 5 left return lane", 20500),
	("gameplay", "public 4 right return lane", 500),
	("gameplay", "public 35 left outlane", 1000),
	("gameplay", "public 34 right outlane", 1000),
	("racks", "public 17 pin 1, rack 1", 1000),
	("racks", "public 27 pin 10, rack 1", 1500),
	("racks", "public 27 pin 10, rack 2", 6000),
	("racks", "public 27 pin 10, rack 3", 11000),
	("racks", "public 27 pin 10, rack 4", 16000),
	("racks", "public 27 pin 10, rack 5", 21000),
	("racks", "public 27 pin 10, rack 6", 31000),
	("racks", "public 27 pin 10, rack 7", 51000),
	("racks", "public 32 saucer after the racks: ball enters", 30000),
	("racks", "public 1 B lane after the racks", 30500),
	("spare", "public 28 E target, set 2", 500),
	("spare", "public 28 E target, set 3", 50500),
	("spare", "public 35 left outlane, set 1", 1000),
	("spare", "public 35 left outlane, set 2", 50000),
	("spare", "public 34 right outlane, set 2", 1000),
	("lane-alternation", "public 34 right outlane", 50000),
	("lane-alternation", "public 35 left outlane", 1000),
	("lane-alternation", "public 5 left return lane", 20500),
	("lane-alternation", "public 4 right return lane", 500),
	("award-probe", "public 38 bottom thumper bumper, unlit", 100),
	("award-probe", "public 25 spinner, unlit", 10),
	("award-probe", "public 39 left thumper bumper", 100),
	("award-probe", "public 40 right thumper bumper", 100),
	("award-probe", "public 1 B lane", 1000),
	("award-probe", "public 38 bottom thumper bumper, lit", 1000),
	("award-probe", "public 25 spinner, lit", 1000),
	("award-probe", "public 27 pin 10, rack 1", 6000),
	("award-probe", "public 32 saucer, visit 1: ball enters", 10000),
	("award-probe", "public 32 saucer, visit 2: ball enters", 10000),
	("award-probe", "public 1 B lane, first pass after the saucer", 500),
	("award-probe", "public 13 10 point rebound", 10),
	("award-probe", "public 1 B lane, second pass after the saucer", 10500),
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


def relit(step: dict, lamp: int) -> bool:
	"""Whether the step put ``lamp`` out and then lit it again: its own closure, then the completed set."""
	return any(t["number"] == lamp and t["states"] == [0, 1] for t in step["transitions"]["lamps"])


def verify_lamp_test(run: dict) -> None:
	"""Every lamp blinks between the first and the second press of the self-test button."""
	first, second = (next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e.get("step") == labelled(run, f"self-test button press {press}")["step"]) for press in (1, 2))
	blinks = {number: [e["state"] for e in run["events"] if e["event"] == "lamp" and e["number"] == number and first <= e["time_s"] < second] for number in range(1, 64) if number % 16}
	expect(all(len(states) >= 8 and set(states) == {0, 1} and all(old != new for old, new in zip(states, states[1:])) for states in blinks.values()), "a lamp did not blink in the lamp test")
	expect(blinks[11] == blinks[43] == [1, 0] * 5, "a shoot again lamp did not blink five times in the lamp test")


def verify_version_display(name: str, run: dict, version: bool) -> None:
	"""Player 1's display shows 02 before and after the first coin only on the ROM with the version display, and never once the start has cleared it."""
	coin, start = (next(e["time_s"] for e in run["events"] if e["event"] == "switch" and e["number"] == number) for number in (10, 6))
	readings = [(e["time_s"], decode(e["segments"]).strip()) for e in display_events(run)]
	blank = next((index for index, (time, text) in enumerate(readings) if time >= start and not text), None)
	expect(blank is not None and readings[blank][0] - start < 0.25, f"{name}: the start did not clear player 1's display")
	# A reading lasts until the next one, so an interval also shows the one it opens with.
	shown = lambda begin, end: {text for (time, text), (until, _) in zip(readings, [*readings[1:], (float("inf"), "")]) if max(time, begin) < min(until, end)}
	expect(("02" in shown(0, coin)) == version and ("02" in shown(coin, start)) == version, f"{name}: the version display before the start differs")
	expect("02" not in shown(readings[blank][0], float("inf")), f"{name}: the version display returned after the start")
	expect(readings[blank + 1][1] == "00", f"{name}: the game did not start at 00")


def verify_gameplay(run: dict) -> None:
	start = labelled(run, "credit button (public 6)")
	expect(fired(start) == {5, 7, 19} and {1, 15} <= final(start, "lamps", 1) and 45 in final(start, "lamps", 0), "the game start differs")
	expect(59 in final(labelled(run, "coin chute I (public 10)"), "lamps", 1), "the coin did not light the credit indicator")
	for label, switch in (("public 37 left slingshot", 37), ("public 36 right slingshot", 36), ("public 39 left thumper bumper", 39), ("public 40 right thumper bumper", 40),
	                      ("public 38 bottom thumper bumper", 38), ("public 32 saucer: ball enters", 32)):
		expect(fired(labelled(run, label)) - CHIMES == {EXPECTED_COILS[switch]}, f"switch {switch} did not fire {EXPECTED_COILS[switch]}")
	for step in run["steps"]:
		if step["type"] == "pulse" and step["switch"] not in (6, 10, *EXPECTED_COILS):
			expect(fired(step) <= CHIMES, f"{step['label']} fired {fired(step)}")
	first = {3: "public 3 A lane, set 1", 1: "public 1 B lane, set 1", 33: "public 33 S target", 31: "public 31 P target", 30: "public 30 A target", 29: "public 29 R target"}
	for switch, label in first.items():
		expect(OUT_LAMPS[switch] in final(labelled(run, label), "lamps", 0), f"{label} did not put out lamp {OUT_LAMPS[switch]}")
	expect(51 in final(labelled(run, "public 1 B lane, set 1"), "lamps", 1), "the B lane did not light the spinner")
	for number, lit in ((1, {56, 42}), (2, {40}), (3, {44, 60}), (4, {12})):
		expect(lit <= final(labelled(run, f"public 2 C lane, set {number}"), "lamps", 1), f"completed A-B-C set {number} did not light {sorted(lit)}")
	expect(relit(labelled(run, "public 2 C lane, set 1"), OUT_LAMPS[2]), "the C lane did not put out its lamp before the set relit it")
	expect(relit(labelled(run, "public 28 E target"), OUT_LAMPS[28]), "the E target did not put out its lamp before the set relit it")
	expect({4, 5, 20, 36, 52, 46} <= final(labelled(run, "public 28 E target"), "lamps", 1), "the completed S-P-A-R-E targets did not relight and light lamp 46")
	expect(fired(labelled(run, "public 8 ball drains to the outhole")) >= {4, 18}, "the bonus count did not chime and toggle the coin lockout")


def verify_racks(run: dict) -> None:
	for rack in range(1, 8):
		for position, (switch, lamp) in enumerate(PIN_LAMPS.items(), start=1):
			step = labelled(run, f"public {switch} pin {position}, rack {rack}")
			if switch != 27:
				expect(lamp in final(step, "lamps", 0) and fired(step) == {4}, f"rack {rack}: pin {position} did not put out lamp {lamp}")
			else:
				value = STRIKE_VALUES[rack - 1][0]
				previous = STRIKE_VALUES[rack - 2][0] if rack > 1 else None
				expect(relit(step, lamp), f"rack {rack}: pin 10 did not put out its lamp before the rack relit it")
				expect(set(PIN_LAMPS.values()) | {value} <= final(step, "lamps", 1), f"rack {rack} did not relight the pins and lamp {value}")
				expect(previous is None or previous in final(step, "lamps", 0), f"rack {rack} did not put out strike lamp {previous}")
	expect(8 in fired(labelled(run, "public 32 saucer after the racks: ball enters")), "the saucer did not kick after the racks")
	for label in ("public 32 saucer after the racks: ball enters", "public 1 B lane after the racks"):
		step = labelled(run, label)
		expect(not {value for value, _ in STRIKE_VALUES} & (final(step, "lamps", 0) | final(step, "lamps", 1)), f"{label} changed a strike value lamp")


def verify_spare(run: dict) -> None:
	expect(46 in final(labelled(run, "public 28 E target, set 1"), "lamps", 1), "the first S-P-A-R-E set did not light lamp 46")
	expect({14, 28} <= final(labelled(run, "public 28 E target, set 2"), "lamps", 1), "the second S-P-A-R-E set did not light lamps 14 and 28")


def verify_alternation(run: dict) -> None:
	for label, on, off in (
		("public 37 left slingshot, after set 1", {62}, {46, 58}), ("public 36 right slingshot, after set 1", {46, 58}, {62}), ("public 13 10 point rebound, after set 1", {62}, {46, 58}),
		("public 37 left slingshot, after set 2", {30, 46, 58}, {14, 62}), ("public 36 right slingshot, after set 2", {14, 62}, {30, 46, 58}), ("public 13 10 point rebound, after set 2", {30, 46, 58}, {14, 62}),
	):
		step = labelled(run, label)
		expect(final(step, "lamps", 1) == on and final(step, "lamps", 0) == off, f"{label}: lamps {step['transitions']['lamps']}")
	for label in ("public 14 50 point rebound, after set 1", "public 12 500 point side target, after set 1", "public 14 50 point rebound, after set 2", "public 12 500 point side target, after set 2"):
		expect(not labelled(run, label)["transitions"]["lamps"], f"{label} changed a lamp")


def bonus_shown(run: dict, label: str) -> int:
	"""The bonus, in thousands, that the ladder lamps lit at a step's snapshot add up to."""
	(snapshot,) = [item for item in run["snapshots"] if item["label"] == label]
	return sum(value for lamp, value in BONUS_LAMPS.items() if lamp in snapshot["active_lamps"])


def verify_award_probe(run: dict) -> None:
	def changed(label: str) -> tuple[set[int], set[int]]:
		"""The alternating lamps (58, the return lanes and the outlanes) a step turned on and off."""
		step = labelled(run, label)
		watched = {14, 30, 46, 58, 62}
		return final(step, "lamps", 1) & watched, final(step, "lamps", 0) & watched

	expect(changed("public 38 bottom thumper bumper, unlit") == (set(), {58}), "the unlit bottom bumper did not toggle lamp 58 alone")
	expect(changed("public 25 spinner, unlit") == ({30, 58, 62}, {14, 46}), "the unlit spinner did not alternate the lamps")
	expect(changed("public 38 bottom thumper bumper, lit") == (set(), {58}), "the lit bottom bumper did not toggle lamp 58 alone")
	expect(changed("public 13 10 point rebound") == ({14, 46, 58}, {30, 62}), "the 10 point rebound did not alternate the lamps")
	for label in ("public 39 left thumper bumper", "public 40 right thumper bumper", "public 17 pin 1, rack 1", "public 3 A lane", "public 25 spinner, lit"):
		expect(changed(label) == (set(), set()), f"{label} alternated a lamp")
	strike = {value for value, _ in STRIKE_VALUES}
	expect(9 in final(labelled(run, "public 1 B lane"), "lamps", 1), "the B lane did not advance the strike value")
	expect(25 in final(labelled(run, "public 27 pin 10, rack 1"), "lamps", 1), "the rack did not advance the strike value")
	for visit in (1, 2):
		for moment in ("enters", "leaves"):
			step = labelled(run, f"public 32 saucer, visit {visit}: ball {moment}")
			expect(not strike & (final(step, "lamps", 0) | final(step, "lamps", 1)), f"saucer visit {visit} changed a strike value lamp")
	bonus = [bonus_shown(run, label) for label in ("public 27 pin 10, rack 1", "public 32 saucer, visit 1: ball enters", "public 32 saucer, visit 2: ball enters")]
	expect(bonus == [14, 17, 20], f"the two saucer visits moved the bonus through {bonus} thousand, not 14, 17 and 20")
	expect(not strike & final(labelled(run, "public 1 B lane, first pass after the saucer"), "lamps", 1), "the B lane advanced the strike value with lamp 58 out")
	last = labelled(run, "public 1 B lane, second pass after the saucer")
	expect(41 in final(last, "lamps", 1) and 25 in final(last, "lamps", 0), "the B lane did not advance the strike value with lamp 58 lit")


def verify_tilt(run: dict) -> None:
	expect(fired(labelled(run, "public 84 left flipper button")) == {47, 48}, "the left flipper button did not raise 47 and 48")
	expect(fired(labelled(run, "public 82 right flipper button held")) == {45, 46}, "the right flipper button did not raise 45 and 46")
	step = labelled(run, "public 7 tilt")
	expect(final(step, "solenoids", 0) == {19, 45, 46} and 61 in final(step, "lamps", 1), "the tilt differs")
	for label in ("public 84 left flipper button held after tilt", "public 17 pin 1 after tilt"):
		expect(not labelled(run, label)["transitions"]["solenoids"] and not labelled(run, label)["transitions"]["lamps"], f"{label} did something")
	drain = labelled(run, "public 8 ball drains to the outhole")
	expect(fired(drain) == {7, 18, 19} and 61 in final(drain, "lamps", 0), "the ball after the tilt differs")
	slam = labelled(run, "public 16 slam")
	expect(fired(slam) == {17, 18, 19, 20} and not final(slam, "lamps", 1) and len(final(slam, "lamps", 0)) > 20, "the slam differs")


def verify_four_players(run: dict) -> None:
	order = (15, 31, 47, 63)
	for ball in (1, 2, 3):
		for player in (1, 2, 3, 4):
			step = labelled(run, f"ball {ball}, player {player}: ball drains to the outhole")
			if (ball, player) == (3, 4):
				expect(7 not in fired(step) and 19 in final(step, "solenoids", 0) and {45, 27} <= final(step, "lamps", 1) and 13 in final(step, "lamps", 0), "the game over differs")
			else:
				expect(7 in fired(step) and order[player % 4] in final(step, "lamps", 1) and order[player - 1] in final(step, "lamps", 0), f"ball {ball}, player {player}: player-up lamps differ")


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
		"scenario_path": f"{SCENARIO_DIR}/stk-sprs-{scenario}.json",
		"scenario_sha256": file_sha256(ROOT / SCENARIO_DIR / f"stk-sprs-{scenario}.json"),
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
		if run["scenario"]["sha256"] != file_sha256(ROOT / SCENARIO_DIR / f"stk-sprs-{scenario}.json"):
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
	return {
		"format": "pinmame-segment-readings",
		"machine_id": MACHINE_ID,
		"note": (
			"Every player-1 display event the compact runtime evidence cites, pinned by run, event time, display index, the SHA-256 of the event's seven-segment words "
			"(compact JSON of the list, as the harness recorded it) and the digits they show (segment words decoded with the standard 0-9 seven-segment patterns, blanks stripped). "
			"tools/strikes_and_spares_runtime_summary.py refuses a run whose cited event differs in any of them."
		),
		"runs": pins,
	}


def build(runs: Path) -> dict:
	pins = json.loads(READINGS_PATH.read_text(encoding="utf-8"))["runs"]
	loaded = {name: load_run(runs, name) for name in RUNS}
	check_clean(loaded)
	reference = loaded["stk_sprs-solenoid-test"]
	lamps, solenoids = addresses(reference, "lamp"), addresses(reference, "solenoid")
	expect(lamps == [n for n in range(1, 64) if n % 16], f"the lamp addresses differ: {lamps}")
	expect(solenoids == [*range(2, 13), 14, 17, 18, 19, 20], f"the solenoid addresses differ: {solenoids}")
	for driver in DRIVERS:
		name = f"{driver}-solenoid-test"
		run = loaded[name]
		pairs = solenoid_test_pairs(pins, name, run)
		expect(pairs == EXPECTED_PAIRS and list(pairs) == sorted(pairs), f"{name}: the pairing differs: {pairs}")
		expect(addresses(run, "lamp") == lamps and addresses(run, "solenoid") == solenoids, f"{name}: published addresses differ")
		widths = {index: {len(e["segments"]) for e in display_events(run, index)} for index in range(6)}
		expect(widths == {0: {6}, 1: {6}, 2: {6}, 3: {6}, 4: {2}, 5: {2}}, f"{name}: display widths {widths}")
		power_on = {e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] < 6.0}
		tune = [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and 6.0 < e["time_s"] < 12.0 and e["number"] in CHIMES]
		expect(set(tune) == CHIMES and len(tune) > 10, f"{name}: the start-up tune struck {tune}")
		expect({17, 18, 19, 20} <= power_on, f"{name}: the power-on pulse drove {sorted(power_on)}")
		covered = [number for part in SWITCH_TEST_PARTS for number in verify_switch_test(pins, f"{driver}-{part}", loaded[f"{driver}-{part}"])]
		expect(sorted(covered) == list(range(1, 49)), f"{driver}: the switch test covered {covered}")
		verify_gameplay(loaded[f"{driver}-gameplay"])
		verify_racks(loaded[f"{driver}-racks"])
		verify_spare(loaded[f"{driver}-spare"])
		verify_alternation(loaded[f"{driver}-lane-alternation"])
		verify_award_probe(loaded[f"{driver}-award-probe"])
		verify_tilt(loaded[f"{driver}-tilt"])
		verify_scores(pins, loaded, driver)
		shown = verify_cited(pins, f"{driver}-gameplay", START_UP_LABEL, start_up_event(loaded[f"{driver}-gameplay"]))
		expect(shown == START_UP_READINGS[driver], f"{driver}: player 1 showed {shown} during start-up")
	verify_four_players(loaded["stk_sprs-four-players"])
	driven = {e["number"] for run in loaded.values() for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1}
	expect(not driven & {1, 13, 15, 16}, f"an output the definition calls unused was driven: {sorted(driven)}")
	for name, run in loaded.items():
		if name.endswith("-solenoid-test"):
			verify_lamp_test(run)
		elif "-switch-test-" not in name:
			verify_version_display(name, run, name.startswith("stk_sprb-"))
			expect(not any(e["event"] == "lamp" and e["number"] in (11, 43) and e["state"] == 1 for e in run["events"]), f"{name}: a shoot again lamp lit in play")
		if not name.endswith("-tilt"):
			late = {e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1 and e["time_s"] >= 7.0}
			expect(not late & {17, 20}, f"{name}: 17 or 20 was driven after the power-on pulse")
	observed: list[dict] = []
	for name in ("gameplay", "spare", "lane-alternation", "award-probe", "tilt"):
		observed.extend(step_observations(loaded[f"stk_sprs-{name}"], name))
	switch_to_lamp = {**OUT_LAMPS, **PIN_LAMPS}
	order = ", ".join(f"{number}->{public}" for number, public in EXPECTED_PAIRS.items())
	notes = {
		"solenoid-test": (
			f"Three presses of the self-test button reach the solenoid test. The first starts the lamp test, in which every lamp blinked, the two shoot again lamps (11 and 43) included; they stayed dark in every gameplay run. The third press starts the solenoid test, which fires one output at a time while every player display shows its number: {order}. "
			"At power-up the ROM pulsed the four continuous outputs 17 to 20 together, then raised 18 and 19, fired the saucer kicker (8) and played the start-up tune on the chimes 2 to 5, with S8, the manual's tune switch, off."
		),
		"switch-test-1-12": "Self-test pressed until the solenoid test fired its first coil and once more, which starts the switch test. Closing each of public 1 to 12 alone made the ROM show that number on all four player displays, and fired no coil.",
		"switch-test-13-24": "The same for public 13 to 24, including the blank position 15.",
		"switch-test-25-36": "The same for public 25 to 36.",
		"switch-test-37-48": "Public 37 to 40 showed their numbers; 41 to 48 showed nothing. No closure fired a coil.",
		"gameplay": (
			"One credit and one closure at a time, with PinMAME's default option switches. The start fired the outhole kicker (7) and raised 19. Slingshots 37 and 36 fired 12 and 14 and scored 10; bumpers 39, 40 and 38 fired 9, 10 and 11 and scored 100; the spinner 25 scored 10 before the B lane "
			"was made and 1,000 after it lit lamp 51; side target 12 scored 500, rebound 13 scored 10 and rebound 14 scored 50; the saucer 32 fired 8 and scored 500 with no strike value lit. The A, B and C lanes (3, 1, 2) put out lamps 53, 21 and 37. "
			"The first completed set lit 2X (56) and the bottom bumper (42), which then scored 1,000; the second lit 3X (40), the third 5X (44) and ABC 5000 (60), the fourth scored 5,000 more and lit ABC SPECIAL (12) and the fifth scored 50,000. "
			"The B lane also scored and advanced the strike value while lamp 58 was lit. Targets 33, 31, 30, 29 and 28 put out 52, 36, 20, 4 and 5; completing them relit all five and lit the left return lane lamp (46), and lane 5 then scored 20,000 more. "
			"The drain counted the bonus with chime 4 and toggled the coin lockout (18)."
		),
		"racks": (
			"Seven racks of the ten pin rollovers. Each pin closure (17 to 24, 26, 27) scored 1,000 on chime 4 and put out its own lamp (6, 22, 38, 54, 7, 23, 39, 55, 8, 24). The tenth pin relit them all and moved the strike value lamp: 5,000 (9), 10,000 (25), 15,000 (41), "
			"20,000 (57), 30,000 (10), special (26); it scored the value lit before it, and 50,000 for the special, after which 30,000 (10) was lit again. The saucer (32) and the B lane (1) then each scored that 30,000 and left its lamp lit."
		),
		"spare": "Four completed S-P-A-R-E sets. The first lit a return lane (46); the second also lit the spare special (28) and an outlane (14); the third and fourth scored 50,000 each. With 46 lit the left return lane scored 20,000 more, and with 14 lit the left outlane scored 50,000; the unlit right outlane scored 1,000.",
		"lane-alternation": "Each 10-point closure (37, 36, 13) moved the lit return lane between 46 and 62, and after the second S-P-A-R-E set the lit outlane between 14 and 30, while lamp 58 toggled; 14 and 12 moved nothing. The right outlane (34) scored 50,000 with 30 lit and the left outlane (35) 1,000 with 14 out.",
		"award-probe": (
			"With a return lane (46) and an outlane (14) lit, the bottom thumper bumper (38) toggled lamp 58 alone, both unlit (100 points) and lit (1,000). The unlit spinner (25, 10 points) toggled 58 and moved both lane lamps, as rebound 13 did; the lit spinner (1,000), bumpers 39 and 40 (100), "
			"pin 1 and the A lane alternated nothing. With 58 lit and no strike value lit the B lane scored 500 more and lit 5,000 (9); the rack then scored 5,000 more and lit 10,000 (25). Two saucer visits (32) each scored that 10,000, advanced the bonus three steps (14,000 to 17,000 to 20,000) and left lamp 25 lit. "
			"The B lane scored 500 with 58 out, and with 58 lit 10,500 and advanced the value to 15,000 (41)."
		),
		"tilt": "Holding 84 raised 47 and 48 and holding 82 raised 45 and 46. The tilt (7) dropped 19, 45 and 46 and lit lamp 61; a flipper button and a pin rollover then did nothing. The next ball fired 7, raised 18 and 19 and put 61 out. The slam (16) pulsed 17 to 20 like a power-up and put the lamps out.",
	}
	per_run = {f"stk_sprs-{name}": {"note": text} for name, text in notes.items()}
	per_run["stk_sprs-solenoid-test"]["ordered_solenoid_on_sequence"] = list(EXPECTED_PAIRS.values())
	per_run.update({f"stk_sprb-{name}": {"note": "The checks made on the stk_sprs run hold on this run, with free play off: the same outputs and lamps, the same service test numbers and the same points."} for name in SHARED})
	per_run["stk_sprb-gameplay"]["note"] += " Player 1's display showed 02, the version number the set's info.txt announces, in turn with 00, also after the first coin, until the start of the game cleared it; stk_sprs showed only 00. Every gameplay run of the two sets agrees."
	per_run["stk_sprs-four-players"] = {"note": "Four coins and four credits, three balls each. The player-up lamp moved 15, 31, 47, 63 with every drain but the last, and each of those fired the outhole kicker (7) and toggled 18. The last drain left 7 alone, dropped 19, put out BALL IN PLAY (13) and lit GAME OVER (45) and MATCH (27)."}
	manifest = build_manifest(runs, "stk_sprs")
	files = manifest["files"]
	return {
		"driver_ids": list(DRIVERS),
		"extractor": {"id": "tools/strikes_and_spares_runtime_summary.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [],
		"runtime": {
			"command_template": (
				"python tools/run_pinmame_harness.py --library <libpinmame> --game <driver> --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --handle-mechanics 0 "
				"--scenario tools/harness-scenarios/by17/stk-sprs-<scenario>.json --output <external-run.json>; keyboard handling off. Every run kept PinMAME's shared Bally defaults (input_ports_by35) for the MPU option switches (src/wpc/by35.h lines 79-84): S20 (credit display) and S21 (match) on, the other thirty off, "
				"which is novelty mode (S14 and S15 off). "
				f"Runs of stk_sprb used the ROM archive with SHA-256 {ROM_ARCHIVES['stk_sprb']}. stk_sprc was not run: its ROM is not in the authorized library. "
				"Each set_switch or pulse is a host stimulus, never a ROM observation; the display values are the harness's seven-segment words read as digits, and every cited one is pinned in tools/seeds/bally/strikes-and-spares-1978-frame-readings.json "
				f"(SHA-256 {file_sha256(READINGS_PATH)}). observations.switch_to_lamp lists the lamp each lane, target or pin closure put out."
			),
			"emulator": {"binary": "pinmame64.dll", "sha256": LIBRARY_SHA256, "built_from_revision": PINMAME_REVISION},
			"game": "stk_sprs",
			"observations": {
				"lamp_addresses_seen": lamps,
				"lamp_decoder_holes_not_seen": [16, 32, 48],
				"solenoid_addresses_seen": solenoids,
				"public_solenoid_decoder_holes_not_seen": [1, 13, 15, 16],
				"physical_service_solenoid_to_public": {str(number): public for number, public in EXPECTED_PAIRS.items()},
				"switch_to_lamp": {str(switch): lamp for switch, lamp in sorted(switch_to_lamp.items())},
				"display_indices_seen": sorted({e["index"] for e in reference["events"] if e["event"] == "display" and "segments" in e}),
				"named_action_observations": observed,
				# The evidence schema keys runs by lower-case hyphenated names; raw_runs keeps each retained file name.
				"runs": {name.replace("_", "-"): entry for name, entry in per_run.items()},
			},
			"raw_runs": [raw_run_entry(runs, name) for name in RUNS],
			"rom_archive_sha256": ROM_ARCHIVES["stk_sprs"],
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

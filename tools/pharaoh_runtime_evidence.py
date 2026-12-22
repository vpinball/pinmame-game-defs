"""Derive Pharaoh's compact runtime evidence from its retained raw harness runs.

The four raw runs (``init``, ``sol``, ``sw`` and ``play``) stay outside Git under the review-artifacts
root. This module rebuilds ``evidence/runtime/system-7/pharaoh-1981.json`` from them and refuses a
run from another game, build or scenario, a step or snapshot that does not line up with its scenario,
and any cited display frame that differs from the reading pinned in
``tools/seeds/williams/pharaoh-1981-display-readings.json``. Every pinned frame must be cited exactly
once, so a substituted, blank or missing frame fails instead of silently changing a reading.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import check_manifest  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, load_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
GAME = "pharo_l2"
MACHINE_ID = "williams.pharaoh.1981"
BASE = "47f78fea24a3a8750984c1126454708956d3bf55"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
ROM_SHA = "f5214217ab18636c2ba7c56bf46957bd96031e920af15fca216df2e55abbaec1"
INIT_NVRAM_SHA = "f51842c5280760e17cd4271d28cca9bbfbb486169ae84c095a3893364e2e4d1b"
HARNESS = Path("pharaoh-1981/harness")
OUTPUT = Path("evidence/runtime/system-7/pharaoh-1981.json")
READINGS = Path("tools/seeds/williams/pharaoh-1981-display-readings.json")
SCENARIOS = {
	"init": "tools/harness-scenarios/system-7/pharaoh-nvram-init.json",
	"sol": "tools/harness-scenarios/system-7/pharaoh-solenoid-test.json",
	"sw": "tools/harness-scenarios/system-7/pharaoh-switch-test.json",
	"play": "tools/harness-scenarios/system-7/pharaoh-gameplay.json",
}
DECODER = {0: " ", 63: "0", 6: "1", 91: "2", 79: "3", 102: "4", 109: "5", 125: "6", 124: "6", 7: "7", 127: "8", 111: "9", 103: "9"}
BALL_IN_PLAY = (4, 5)
CREDITS = (6, 7)
PLAYER_1 = 2

RunLoader = Callable[[str], dict[str, Any]]


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def decode(segments: list[int]) -> str:
	text = ""
	for value in segments:
		if value & 0x7F not in DECODER:
			raise ValueError(f"undecodable segment value {value}")
		text += DECODER[value & 0x7F] + ("," if value & 0x80 else "")
	return text


def raw_loader(review_root: Path) -> RunLoader:
	return lambda name: load_json(review_root / HARNESS / f"{name}.json")


class Frames:
	"""Pinned display readings; each must be cited once and match its raw frame exactly."""

	def __init__(self, root: Path, runs: dict[str, dict[str, Any]]) -> None:
		seed = load_json(root / READINGS)
		if seed.get("format") != "pinmame-segment-readings" or seed.get("game") != GAME:
			raise RuntimeError("display-readings seed is not Pharaoh's")
		self.pinned = {(f["run"], f["snapshot"], f["display_index"]): f for f in seed["frames"]}
		if len(self.pinned) != len(seed["frames"]):
			raise RuntimeError("display-readings seed pins one frame twice")
		self.runs = runs
		self.cited: set[tuple[str, int, int]] = set()

	def response(self, run: str, snapshot: int, display_index: int, address: int | None = None) -> dict[str, Any]:
		key = (run, snapshot, display_index)
		pin = self.pinned.get(key)
		if pin is None:
			raise RuntimeError(f"cited frame is not pinned: {key}")
		if key in self.cited:
			raise RuntimeError(f"pinned frame cited twice: {key}")
		self.cited.add(key)
		snap = self.runs[run]["snapshots"][snapshot]
		if snap["label"] != pin["label"]:
			raise RuntimeError(f"pinned frame label differs: {key}")
		display = next((d for d in snap["displays"] if d["index"] == display_index), None)
		if display is None or display.get("segments") != pin["segments"] or content_sha256(display) != pin["display_sha256"]:
			raise RuntimeError(f"raw frame differs from the pinned reading: {key}")
		if decode(pin["segments"]) != pin["reading"]:
			raise RuntimeError(f"pinned reading does not decode from its segments: {key}")
		out = {"snapshot_label": snap["label"], "display_index": display_index, "segments": pin["segments"],
			"decoded_segment_positions": list(range(len(pin["segments"]))), "interpreted_text": pin["reading"]}
		if address is not None:
			out["diagnostic_address"] = address
		return out

	def pair(self, run: str, snapshot: int, indices: tuple[int, int], address: int | None = None) -> tuple[list[dict[str, Any]], str]:
		responses = [self.response(run, snapshot, i, address) for i in indices]
		return responses, "".join(r["interpreted_text"] for r in responses)

	def finish(self) -> None:
		if self.cited != set(self.pinned):
			raise RuntimeError(f"pinned frames not cited: {sorted(set(self.pinned) - self.cited)}")


def check_run(name: str, run: dict[str, Any], root: Path) -> None:
	if run.get("failure") is not None or run.get("game") != GAME or run.get("library_sha256") != LIBRARY_SHA:
		raise RuntimeError(f"raw run {name} failed or comes from another game or build")
	if run.get("handle_mechanics") != 0 or run.get("pulses") != []:
		raise RuntimeError(f"raw run {name} used mechanics handling or self-test pulses")
	scenario = root / SCENARIOS[name]
	if run["scenario"]["sha256"] != sha(scenario):
		raise RuntimeError(f"raw run {name} used another scenario")
	actions = load_json(scenario)["actions"]
	if len(run["steps"]) != len(actions) or run["scenario"]["action_count"] != len(actions):
		raise RuntimeError(f"raw run {name} does not cover its scenario")
	for step, action in zip(run["steps"], actions):
		if step["label"] != action["label"] or step["type"] != action["type"] or step.get("switch") != action.get("switch"):
			raise RuntimeError(f"raw run {name} step differs from its scenario action: {action['label']}")


def watched(snapshot: dict[str, Any]) -> dict[int, int]:
	return {w["number"]: w["state"] for w in snapshot["watched_switches"]}


def step_solenoids(step: dict[str, Any]) -> list[int]:
	return sorted({t["number"] for t in step["transitions"]["solenoids"]})


def init_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	snap = run["snapshots"]
	if len(snap) != 2 or snap[1]["label"] != run["steps"][0]["label"]:
		raise RuntimeError("init run snapshots do not line up")
	p1 = frames.response("init", 1, PLAYER_1)
	bip, bip_text = frames.pair("init", 1, BALL_IN_PLAY)
	credit, credit_text = frames.pair("init", 1, CREDITS)
	if (credit_text, bip_text, p1["interpreted_text"]) != ("04", "00", " 2504 2"):
		raise RuntimeError("init run is not on the Diagnostic Mode screen for 2504 2")
	return {
		"named_action_observations": [{
			"label": f"power-up from empty CMOS: credits {credit_text}, ball in play {bip_text}, player 1 '{p1['interpreted_text']}'",
			"input_kind": "key", "input_name": "power-up with no host input", "observed_switch_addresses": [],
			"display_responses": [p1, *bip, *credit], "active_solenoid_addresses": sorted(snap[1]["active_solenoids"]),
			"transitioned_solenoid_addresses": [], "result": "observed"}],
		"note": "The drawing set's Power Turn-On page describes the Diagnostic Mode as credits 04, ball in play 00 and the game identification (2504 2 for L-2) in the player 1 display; one power-up from empty CMOS stops there. This run writes the NVRAM every later run starts from.",
	}


def solenoid_test_observations(frames: Frames, run: dict[str, Any]) -> tuple[dict[str, Any], dict[str, int]]:
	steps, snaps = run["steps"], run["snapshots"]
	if len(snaps) != len(steps) + 1 or any(s["label"] != t["label"] for s, t in zip(snaps[1:], steps)):
		raise RuntimeError("solenoid-test snapshots do not pair one-to-one with steps")
	entry = next(i for i, t in enumerate(steps) if t["label"].startswith("Advance: Test 02"))
	actions, mapping = [], {}
	credit, credit_text = frames.pair("sol", entry + 1, CREDITS)
	bip, bip_text = frames.pair("sol", entry + 1, BALL_IN_PLAY, 1)
	if credit_text != "02" or bip_text != "01" or step_solenoids(steps[entry]) != [1]:
		raise RuntimeError("Test 02 entry does not show 02 / 01 with solenoid 1")
	mapping["1"] = 1
	actions.append({"label": "Advance into Test 02: credits 02, ball in play 01, solenoid 1 pulses", "input_kind": "switch", "input_address": -7,
		"observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7], "display_responses": [*credit, *bip],
		"active_solenoid_addresses": sorted(snaps[entry + 1]["active_solenoids"]), "transitioned_solenoid_addresses": [1], "result": "observed"})
	expected = 2
	for index in range(entry + 1, len(steps)):
		step = steps[index]
		if not step["label"].startswith("Advance: next solenoid step"):
			continue
		number = expected if expected <= 25 else 1
		responses, text = frames.pair("sol", index + 1, BALL_IN_PLAY, number)
		transitioned = step_solenoids(step)
		if text != f"{number:02d}" or number not in transitioned:
			raise RuntimeError(f"Test 02 step {number} did not show and pulse {number}: {text} {transitioned}")
		# Any extra address in transitioned is only the immediately preceding step finishing before Advance is sampled.
		extra = [t for t in step["transitions"]["solenoids"] if t["number"] != number]
		if any(t["number"] != number - 1 for t in extra):
			raise RuntimeError(f"Test 02 step {number} had unexpected extra transitions: {extra}")
		if expected <= 25:
			mapping[str(number)] = number
		states = next(t["states"] for t in step["transitions"]["solenoids"] if t["number"] == number)
		actions.append({"label": f"Advance: Test 02 step {text}, public solenoid {number} transitions {states}", "input_kind": "switch",
			"input_address": -7, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7], "display_responses": responses,
			"active_solenoid_addresses": sorted(snaps[index + 1]["active_solenoids"]), "transitioned_solenoid_addresses": transitioned, "result": "observed"})
		expected += 1
	if sorted(mapping, key=int) != [str(n) for n in range(1, 26)]:
		raise RuntimeError("Test 02 did not step through 01-25")
	lamps = sorted({e["number"] for e in run["events"] if e["event"] == "lamp"})
	sequence = [e["number"] for e in run["events"] if e["event"] == "solenoid" and e["state"] == 1]
	return {
		"named_action_observations": actions,
		"ordered_solenoid_on_sequence": sequence,
		"solenoid_addresses_seen": sorted(set(sequence)),
		"note": f"Each Advance in Manual-Down shows the next step number in the ball-in-play display and pulses that public solenoid (at steps 16-19 the preceding step's pulse finishes turning off as the next begins); step 25 wraps to 01. Step 16 pulses the coin lockout from its energized game-over rest and leaves it off; step 25 pulses game-on 25 off from its energized rest, matching the booklet's 'Flipper relay is de-energized with subtest 25'. Steps 8, 20, 23 and 24 are pulsed although Table 4 fits no load there. Test 01 (lamps) drove {len(lamps)} lamp addresses, {lamps[0]}-{lamps[-1]}.",
	}, mapping


def switch_test_observations(frames: Frames, run: dict[str, Any]) -> dict[str, Any]:
	snaps, steps = run["snapshots"], run["steps"]
	by_label: dict[str, int] = {}
	for index, snap in enumerate(snaps):
		by_label[snap["label"]] = -1 if snap["label"] in by_label else index

	def find(label: str) -> int:
		index = by_label.get(label, -1)
		if index < 0:
			raise RuntimeError(f"switch-test snapshot missing or repeated: {label}")
		return index

	entry = find("Advance: Test 03 switch test, 03 in the credit display, nothing reported at rest")
	credit, credit_text = frames.pair("sw", entry, CREDITS)
	bip, bip_text = frames.pair("sw", entry, BALL_IN_PLAY)
	if credit_text != "03" or bip_text.strip():
		raise RuntimeError("Test 03 entry is not 03 with a blank ball-in-play display")
	actions = [{"label": "Advance into Test 03: credits 03, ball in play blank", "input_kind": "switch", "input_address": -7,
		"observed_switch_addresses": [], "host_stimulus_switch_addresses": [-7], "display_responses": [*credit, *bip],
		"active_solenoid_addresses": sorted(snaps[entry]["active_solenoids"]), "transitioned_solenoid_addresses": [], "result": "observed"}]
	shown, blank = [], []
	for number in range(1, 65):
		index = find(f"close public switch {number} and read the ball-in-play display (held)")
		if watched(snaps[index]).get(number) != 1:
			raise RuntimeError(f"switch {number} was not held in its snapshot")
		responses, text = frames.pair("sw", index, BALL_IN_PLAY, number if number <= 44 else None)
		if number <= 44 and text != f"{number:02d}":
			raise RuntimeError(f"Test 03 does not name held switch {number}: {text!r}")
		if number > 44 and text.strip():
			raise RuntimeError(f"Test 03 names unfitted switch {number}: {text!r}")
		(shown if number <= 44 else blank).append(number)
		actions.append({"label": f"hold public switch {number}: ball in play '{text}'", "input_kind": "switch", "input_address": number,
			"observed_switch_addresses": [], "host_stimulus_switch_addresses": [number], "display_responses": responses,
			"active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]), "transitioned_solenoid_addresses": [],
			"result": "observed" if number <= 44 else "no_matching_transition"})
	for button, pair in ((84, [47, 48]), (82, [45, 46])):
		side = "left" if button == 84 else "right"
		index = find(f"hold synthetic {side} flipper button {button} and read the ball-in-play display (held)")
		levels = watched(snaps[index])
		responses, text = frames.pair("sw", index, BALL_IN_PLAY)
		held = sorted(set(snaps[index]["active_solenoids"]) & {45, 46, 47, 48})
		step = next(s for s in steps if s.get("switch") == button)
		if levels.get(button) != 1 or text.strip() or held != pair or step_solenoids(step) != pair:
			raise RuntimeError(f"button {button} did not behave as FLIP_SWNO(0,0) with outputs {pair}")
		actions.append({"label": f"hold {side} flipper button {button}: ball in play blank (FLIP_SWNO(0,0)), outputs {pair}",
			"input_kind": "switch", "input_address": button, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [button],
			"display_responses": responses, "active_solenoid_addresses": sorted(snaps[index]["active_solenoids"]),
			"transitioned_solenoid_addresses": pair, "held_synthetic_solenoid_addresses": held, "result": "observed"})
	return {
		"named_action_observations": actions,
		"note": f"Held closures of public {shown[0]}-{shown[-1]} each show their own number in the ball-in-play display (including unfitted positions 11, 12 and 37, and Right Kicker 44); {blank[0]}-{blank[-1]} show nothing. Holding flipper buttons 84 and 82 asserts synthetic outputs 47/48 and 45/46 and shows nothing in the matrix because pharo_l2 declares FLIP_SWNO(0,0).",
		"limitation": "The booklet says Test 03 shows a switch number only momentarily; readings are taken from held snapshots. That 11, 12 and 37 report in Test 03 shows the ROM scans up to 44; it does not prove contacts are fitted there.",
	}


GAMEPLAY_STEP_SOLENOIDS = {
	"credit button: start a one-player game": [9, 10, 11, 25],
	"wait for ball ramp thrower 2": [2, 11, 12],
	"upper kicker scoring switch 20": [17],
	"left kicker scoring switch 24": [18],
	"right kicker scoring switch 44": [19],
	"upper center 3-bank right target 23 down, both upper banks complete": [9, 10],
	"lower center 3-bank top target 27 down, bank complete": [11],
	"lower right 3-bank bottom target 31 down, bank complete": [12],
	"left magnet button 9 held": [21],
	"right magnet button 10 held": [22],
	"wait for Slaves Tomb ball shooter 6": [3, 4, 6],
	"wait for Hidden Tomb ball shooter relay 7": [7, 11, 12],
	"wait for upper eject hole 13": [4, 13],
	"wait for lower eject hole 14": [5, 14],
	"ball roll tilt 2, first closure": [3, 4, 5, 25],
	"wait for ball release 1": [1],
}


def gameplay_observations(run: dict[str, Any]) -> dict[str, Any]:
	steps, events, snaps = run["steps"], run["events"], run["snapshots"]
	solenoid_events = [e for e in events if e["event"] == "solenoid"]
	by_label = {s["label"]: s for s in snaps}
	actions = []
	checked = set()
	for step in steps:
		label = step["label"]
		sols = step_solenoids(step)
		if label in GAMEPLAY_STEP_SOLENOIDS:
			if sols != GAMEPLAY_STEP_SOLENOIDS[label]:
				raise RuntimeError(f"gameplay step '{label}' solenoids {sols} != expected {GAMEPLAY_STEP_SOLENOIDS[label]}")
			checked.add(label)
		if label in GAMEPLAY_STEP_SOLENOIDS or "switch" in step:
			held = f"{label} (held)"
			snap = by_label.get(held, by_label[label])
			sw = step.get("switch")
			actions.append({
				"label": f"{label}: solenoids {sols}" if sols else f"{label}: no solenoid transition",
				"input_kind": "switch" if sw is not None else "key",
				**({"input_address": sw} if sw is not None else {"input_name": step["type"]}),
				"observed_switch_addresses": [],
				"host_stimulus_switch_addresses": [sw] if sw is not None else [],
				"active_solenoid_addresses": sorted(snap["active_solenoids"]),
				"transitioned_solenoid_addresses": sols,
				"result": "observed" if sols else "no_matching_transition",
			})
	if checked != set(GAMEPLAY_STEP_SOLENOIDS):
		raise RuntimeError(f"gameplay steps missing: {sorted(set(GAMEPLAY_STEP_SOLENOIDS) - checked)}")
	tilt_step = next(s for s in steps if s["label"] == "ball roll tilt 2, first closure")
	tilt_25 = next((t["states"] for t in tilt_step["transitions"]["solenoids"] if t["number"] == 25), None)
	if tilt_25 != [0]:
		raise RuntimeError(f"ball roll tilt did not drop game-on 25: {tilt_25}")
	return {
		"named_action_observations": actions,
		"ordered_solenoid_on_sequence": [e["number"] for e in solenoid_events if e["state"] == 1],
		"solenoid_addresses_seen": sorted({e["number"] for e in solenoid_events}),
		"note": (
			"Start with two balls on the ball ramp (38, 39) asserts game-on 25, pulses all four drop-target bank resets 9-12 and fires the ball ramp thrower 2. "
			"Switches 20, 24 and 44 fire special kickers 17, 18 and 19 via PinMAME's s7.c special-switch loop (s7_vblank / setSSSol, not ROM code). Dropping both upper 3-banks (17-19 and 21-23) resets both together (9 and 10); completing "
			"the lower center 3-bank (25-27) fires 11 and the lower right 3-bank (29-31) fires 12. With Magna-Save units earned, holding magnet buttons 9 and 10 "
			"energizes magnet relays 21 and 22. Slaves Tomb (33) energizes backbox and upper playfield G.I. relays 3 and 4 and fires shooter 6; Hidden Tomb (43) "
			"resets lower banks 11 and 12 and fires Hidden Tomb relay 7. Upper eject hole (34) flashes upper playfield G.I. relay 4 and fires kicker 13; lower eject "
			"hole (35) flashes lower playfield G.I. relay 5 and fires kicker 14. Ball roll tilt (2) energizes G.I. relays 3, 4 and 5 (extinguishing all three G.I. zones) "
			"and drops game-on 25. Outhole (36) fires ball release 1."),
		"limitation": "The host writes every ball-presence switch itself (ramp positions, shooter trough, tombs, eject holes, outhole); those writes are stimulus, not ROM evidence, and a wait_until_output ends on the first transition.",
	}


def build(review_root: Path, root: Path = ROOT, loader: RunLoader | None = None) -> dict[str, Any]:
	runs = {name: (loader or raw_loader(review_root))(name) for name in SCENARIOS}
	for name, run in runs.items():
		check_run(name, run, root)
	frames = Frames(root, runs)
	init = init_observations(frames, runs["init"])
	sol, mapping = solenoid_test_observations(frames, runs["sol"])
	sw = switch_test_observations(frames, runs["sw"])
	play = gameplay_observations(runs["play"])
	frames.finish()
	lamps = sorted({e["number"] for e in runs["sol"]["events"] if e["event"] == "lamp"})
	manifest = check_manifest(review_root / HARNESS, GAME)
	raw_runs = []
	for name, run in runs.items():
		scenario = load_json(root / SCENARIOS[name])
		raw_runs.append({
			"name": name, "sha256": sha(review_root / HARNESS / f"{name}.json"),
			"scenario_path": SCENARIOS[name], "scenario_sha256": run["scenario"]["sha256"], "action_count": len(scenario["actions"]),
			"watch_switches": run["watch_switches"], "self_test_pulses": 0, "boot_wait_s": 2.0, "snapshot_count": len(run["snapshots"]),
			"nvram_initialization": ("Empty CMOS: a new state directory and one 20 s power-up." if name == "init" else
				f"A new state directory seeded only with init-state/nvram/{GAME}.nv, SHA-256 {INIT_NVRAM_SHA}, and the init run's cfg files."),
		})
	return {
		"driver_ids": [GAME],
		"extractor": {"id": "tools/pharaoh_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence",
		"machine_ids": [MACHINE_ID],
		"mechanisms": [],
		"outputs": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": (
			"pharo_l2 Test 02 steps 01-25 pulse public solenoids 1-25 one at a time; Test 03 names held switches 1-44 and nothing for 45-64; "
			"buttons 84 and 82 fabricate 47/48 and 45/46 without copying into the matrix (FLIP_SWNO(0,0)). Gameplay exercises the start sequence, "
			"all three special kickers, all four 3-bank drop target resets, both Magna-Save relays, both tomb shooters, both eject holes, all three "
			"G.I. relays, the outhole ball release and the ball roll tilt. No run establishes bulb quantity, physical location or mechanical timing.")}],
		"runtime": {
			"command_template": "python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game pharo_l2 --rom-path <authorized-rom-root> --work-dir <working-root>/review-artifacts/pharaoh-1981/harness/<name>-state --scenario <scenario_path> --output <working-root>/review-artifacts/pharaoh-1981/harness/<name>.json",
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA},
			"game": GAME,
			"observations": {
				"lamp_addresses_seen": lamps,
				"physical_service_solenoid_to_public": mapping,
				"service_language": "numeric seven-segment diagnostics",
				"runs": {"init": init, "sol": sol, "sw": sw, "play": play},
			},
			"raw_runs": raw_runs,
			"rom_archive_sha256": ROM_SHA,
		},
		"source": {
			"attribution": "pinmame-game-defs curator",
			"kind": "runtime_scenario",
			"license": "NOASSERTION",
			"manifest_algorithm": "tools/build_external_evidence_manifest.py: all relative POSIX paths, byte sizes and SHA256 sorted case-sensitively; exclude only manifest.json and manifest.sha256; canonical sorted-key compact UTF-8 JSON plus LF; SHA256 of those manifest bytes",
			"path": "external:pinmame-review-artifacts/pharaoh-1981/harness/manifest.json",
			"quality": "observed",
			"repository": "pinmame-game-defs",
			"revision": BASE,
			"sha256": manifest,
		},
		"states": [],
		"switches": [],
		"version": 1,
	}


def check(review_root: Path, root: Path = ROOT) -> None:
	if (root / OUTPUT).read_bytes() != canonical_bytes(build(review_root, root)):
		raise RuntimeError(f"{OUTPUT.as_posix()} differs from the evidence its raw runs produce")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	parser.add_argument("--review-root", type=Path, default=os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"))
	args = parser.parse_args()
	if args.review_root is None:
		parser.error("--review-root or PINMAME_REVIEW_ARTIFACTS_ROOT is required")
	if args.write:
		(ROOT / OUTPUT).parent.mkdir(parents=True, exist_ok=True)
		(ROOT / OUTPUT).write_bytes(canonical_bytes(build(Path(args.review_root))))
	else:
		check(Path(args.review_root))
	print(f"{OUTPUT.as_posix()}: {'written' if args.write else 'verified'}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

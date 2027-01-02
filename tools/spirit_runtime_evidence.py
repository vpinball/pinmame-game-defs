"""Derive the compact Spirit (Gottlieb 1982) runtime evidence from its retained harness traces.

Every statement the definition makes about the ROM is asserted here against the traces, so a changed
or replaced run fails instead of quietly supporting an old claim.

Usage::

	python tools/spirit_runtime_evidence.py --runtime-root <working-root>/runtime-evidence --check
	python tools/spirit_runtime_evidence.py --runtime-root <working-root>/runtime-evidence --regenerate
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes

ROOT = Path(__file__).resolve().parents[1]
FACTS = ROOT / "tools/seeds/gottlieb/spirit-1982-evidence.json"
OUTPUT = ROOT / "evidence/runtime/gottlieb.spirit.1982.json"
EXCERPT = ROOT / "evidence/excerpts/gottlieb.spirit.1982/runtime-observations.txt"
PIN = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
MACHINE_ID = "gottlieb.spirit.1982"
# Segment words of the pinned core's CORE_SEG98F, CORE_SEG9 and CORE_SEG7S digits, comma bit removed.
GLYPHS = {0x3F: "0", 0x06: "1", 0x300: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x7C: "6", 0x07: "7", 0x7F: "8", 0x6F: "9", 0x67: "9", 0x00: " "}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def decode(segments: list[int]) -> str:
	return "".join(GLYPHS.get(word & ~0x80, "?") for word in segments)


class Run:
	"""One retained trace, indexed by its step labels."""

	def __init__(self, data: dict[str, Any]) -> None:
		self.data = data
		self.events = data["events"]
		self.times: dict[str, tuple[float, float]] = {}
		self.frames: dict[str, dict[int, str]] = {}
		before = 0.0
		for snapshot in data["snapshots"]:
			label, repeat = snapshot["label"], 1
			while label in self.times:
				repeat += 1
				label = f"{snapshot['label']} ({repeat})"
			self.times[label] = (before, snapshot["time_s"])
			self.frames[label] = {item["index"]: decode(item["segments"]) for item in snapshot["displays"] if "segments" in item}
			before = snapshot["time_s"]
		self.labels = [label for label in self.times if label != "booted"]
		if len(self.labels) != len(data["steps"]):
			raise RuntimeError("steps and snapshots disagree")
		self.steps = dict(zip(self.labels, data["steps"]))

	def display(self, time_s: float) -> dict[int, str]:
		state: dict[int, str] = {}
		for event in self.events:
			if event["time_s"] > time_s:
				break
			if event["event"] == "display" and "segments" in event:
				state[event["index"]] = decode(event["segments"])
		return state

	def changes(self, label: str, channel: str) -> list[tuple[int, int]]:
		"""State changes the harness attributed to one step, grouped by address."""
		return [(item["number"], state) for item in self.steps[label]["transitions"][channel + "s"] for state in item["states"]]

	def pulsed(self, label: str, channel: str) -> set[int]:
		return {number for number, state in self.changes(label, channel) if state}

	def rises(self, after: str, *watched: tuple[str, int]) -> list[tuple[str, int]]:
		"""Watched outputs in the order they first turn on after a step ends."""
		seen: list[tuple[str, int]] = []
		for event in self.events:
			key = (event["event"], event.get("number"))
			if event["time_s"] > self.times[after][1] and event.get("state") and key in watched and key not in seen:
				seen.append(key)
		return seen

	def score(self, label: str) -> int:
		text = self.frames[label].get(0, "").strip()
		if not text.isdigit():
			raise RuntimeError(f"score not settled at {label}: {text!r}")
		return int(text)


def check_claims(runs: dict[str, Run]) -> dict[str, Any]:
	def need(condition: bool, claim: str) -> None:
		if not condition:
			raise RuntimeError(f"retained traces do not support: {claim}")

	# Step 18 prints each closed matrix position; 07 and 57 leave the step and 47 blanks the number.
	printed = {}
	for strobe in range(8):
		run = runs[f"switch-test-strobe-{strobe}"]
		for ret in range(8):
			address = f"{strobe}{ret}"
			frame = run.frames[f"close {address}"]
			printed[address] = frame.get(6, " ") + frame.get(7, " ")
	need({a for a, shown in printed.items() if shown != a} == {"07", "47", "57"}, "Step 18 names 61 of the 64 matrix positions")
	# Step 17 numbers its pulses on the status digits.
	service = runs["solenoid-test"]
	begin = service.times["self-test button: Step 17"][0]
	step17 = []
	for event in service.events:
		if event["time_s"] <= begin or not event.get("state"):
			continue
		if (event["event"] == "solenoid" and event["number"] <= 9) or (event["event"] == "lamp" and event["number"] in (12, 13, 14, 15)):
			frame = service.display(event["time_s"] + 0.6)
			step17.append((event["event"], event["number"], (frame.get(6, "") + frame.get(7, "")).strip()))
	need([(kind, number) for kind, number, _ in step17] == [("solenoid", n) for n in range(1, 10)] + [("lamp", n) for n in (12, 13, 14, 15)], "Step 17 order")
	need([shown for _, _, shown in step17] == [str(n) for n in range(1, 14)], "Step 17 numbers 1-13")
	lamp_test = runs["lamp-driver-test"]
	start16 = lamp_test.times["Step 16 lamp test"][0]
	lit = {e["number"] for e in lamp_test.events if e["event"] == "lamp" and e["state"] and e["time_s"] > start16}
	need(lit == set(range(0, 12)) | set(range(16, 52)), "Step 16 lights every lamp driver except 12-15")
	# Playfield causality.
	r = runs["targets-and-lanes"]
	need((33, 1) in r.changes("lane 20 completes the lanes", "lamp"), "three lanes light 2X")
	need(r.score("bumper 42") - r.score("lane 20 completes the lanes") == 10000, "bumper 42 scores 10,000 while lamp 25 flashes")
	need((5, 1) in r.changes("outlane 40 with lamp 49 lit", "lamp"), "outlane 40 lights blue X")
	need((5, 0) in r.changes("switch 63 with lamp 5 lit", "lamp") and (34, 1) in r.changes("switch 63 with lamp 5 lit", "lamp"), "63 collects blue X and advances the multiplier")
	need((4, 1) in r.changes("spot target 33 completes the four", "lamp"), "1-2-3-4 lights green X")
	need((13, 1) in r.changes("rollover 62 with lamp 4 lit", "lamp") and not r.changes("rollover 62 with lamp 4 off", "solenoid"), "62 opens the Stargate only with green X lit")
	need(13 not in r.pulsed("rollover 62 with lamp 4 off", "lamp"), "62 leaves the Stargate shut with green X off")
	r = runs["ball-save-targets"]
	need(13 not in r.pulsed("target 60 with lamp 46 off", "lamp") and 13 in r.pulsed("target 61 with lamp 50 lit", "lamp"), "only the lit ball-save target opens the Stargate")
	need(r.score("target 60 with lamp 46 lit") - r.score("lamps swapped") == 4000 and r.score("target 60 with lamp 46 off") == 2000, "ball-save target scores 2,000 unlit and 4,000 lit")
	r = runs["drop-banks-and-special"]
	letters = [n for n, s in ((e["number"], e["state"]) for e in r.events if e["event"] == "lamp" and e["time_s"] > r.times["served ball leaves switch 44"][1]) if s and 38 <= n <= 43]
	need(letters[:6] == [38, 39, 40, 41, 42, 43], "completed banks light 38-43 in order")
	bank_resets = [e["number"] for e in r.events if e["event"] == "solenoid" and e["state"] and e["time_s"] > r.times["served ball leaves switch 44"][1]]
	need(bank_resets[:6] == [1, 5, 1, 5, 1, 5] and 8 in bank_resets, "left bank resets on 1, right bank on 5, special pulses 8")
	need(any(e["event"] == "lamp" and e["number"] == 44 and e["state"] and e["time_s"] > r.times["served ball leaves switch 44"][1] for e in r.events), "SPIRIT lights special lamp 44")
	r = runs["ball-targets-extra-ball"]
	need({n for n, _ in r.changes("target 32 #1", "lamp")} == {18, 19} and {n for n, _ in r.changes("target 06 #1", "lamp")} == {16, 17}, "32 drives 18/19 and 06 drives 16/17")
	need(8 in r.pulsed("target 06 #3", "solenoid"), "the finished BALL sequence pulses 8 at the emulator's default DIPs")
	r = runs["three-ball-capture"]
	for label in ("ball in 30 with lamp 24 lit", "ball in 02 with lamp 23 lit"):
		need(12 in r.pulsed(label, "lamp") and not r.pulsed(label, "solenoid"), f"{label}: ball kept, next one served by lamp driver 12")
	release = [("solenoid", 2), ("lamp", 15), ("lamp", 14)]
	for name in ("three-ball-capture", "multiball-top-center-hole"):
		need(runs[name].rises("ball in 31 with lamp 22 lit", *release) == release, f"{name}: 2, then L15, then L14 release the three balls")
	# The capture light skips a hole that holds a ball; with two held it stays on the last one.
	capture = {22, 23, 24}
	need({n for n, s in r.changes("sling 43 #1 (2)", "lamp") if n in capture} == {22, 23}, "with 30 held, 43 moves the light between 22 and 23")
	need(not any({n for n, _ in r.changes(f"sling 43 #{k}", "lamp")} & capture for k in ("1 (3)", "2 (2)", "3")), "with 30 and 02 held, 43 leaves lamp 22 lit")
	r = runs["multiball-top-center-hole"]
	need(("solenoid", 6) in r.rises("lamp driver 14 rises", ("solenoid", 6)) and 6 in r.pulsed("02 clear", "solenoid"), "solenoid 6 also pulses after L14 while 12 is open")
	need((13, 1) in r.changes("rollover 62 opens the Stargate", "lamp") and (13, 0) in r.changes("solenoid 2 fires", "lamp"), "starting multiball shuts an open Stargate")
	need(6 in r.pulsed("solenoid 6 fires", "solenoid") and r.times["solenoid 6 fires"][1] - r.times["02 clear"][1] < 1, "in multiball hole 12 ejects at once")
	need(r.score("12 clear") == r.score("02 clear") and not any(r.pulsed(label, "lamp") & {12, 13, 14, 15} for label in ("ball in 12 during three-ball multiball", "solenoid 6 fires", "12 clear")), "in multiball hole 12 pays nothing and restarts nothing")
	r = runs["stargate-during-multiball"]
	need(r.rises("ball in 31 with lamp 22 lit", *release) == release, "three captures start multiball in the run that tries the Stargate")
	openers = ("target 60 during multiball", "target 61 during multiball", "rollover 62 during multiball")
	need((4, 1) in r.changes("spot target 33 during multiball", "lamp") and (4, 0) in r.changes("rollover 62 during multiball", "lamp"), "1-2-3-4 lights green X in multiball too, and 62 collects it")
	need([r.score(b) - r.score(a) for a, b in (("02 clear", openers[0]), (openers[0], openers[1]), ("spot target 33 during multiball", openers[2]))] == [6000, 12000, 30000], "three balls triple the unlit and the lit ball-save target and the green X")
	need(not any(e["event"] == "lamp" and e["number"] == 13 and e["state"] and e["time_s"] > r.times["credit button: start a game"][1] for e in r.events), "nothing opens the Stargate during multiball")
	need(6 in r.pulsed("solenoid 6 fires", "solenoid") and r.score("12 clear") == r.score("rollover 62 during multiball"), "with the Stargate shut, hole 12 ejects and pays nothing in multiball")
	r = runs["stargate-multiball"]
	need(2 in r.pulsed("solenoid 2 fires", "solenoid") and 6 in r.pulsed("solenoid 6 fires", "solenoid") and (13, 0) in r.changes("solenoid 2 fires", "lamp"), "hole 12 shuts the Stargate and 6 releases it")
	r = runs["stargate-single-ball"]
	need(12 in r.pulsed("ball in 12 with none held", "lamp") and (13, 0) in r.changes("ball in 12 with none held", "lamp") and 6 in r.pulsed("solenoid 6 fires", "solenoid"), "single ball in 12 is held and another served")
	need(2 in runs["unlit-hole-30"].pulsed("ball in 30 with lamp 24 off", "solenoid"), "unlit 30 ejects on 2")
	need(14 in runs["unlit-hole-02"].pulsed("ball in 02 with lamp 23 off", "lamp"), "unlit 02 ejects on L14")
	need(15 in runs["unlit-hole-31"].pulsed("ball in 31 with lamp 22 off", "lamp"), "unlit 31 ejects on L15")
	r = runs["ball-end-and-tilt"]
	need(9 in r.pulsed("ball in outhole", "solenoid") and (10, 0) in r.changes("ball in outhole", "solenoid"), "outhole 34 fires 9")
	need({1, 5, 10} <= r.pulsed("trough full: next ball served", "solenoid") and 12 in r.pulsed("trough full: next ball served", "lamp"), "44 allows the serve")
	need(11 in r.pulsed("tilt 57", "solenoid") and (10, 0) in r.changes("tilt 57", "solenoid"), "tilt 57 raises 11 and drops 10")
	r = runs["switch-67"]
	need((10, 0) in r.changes("switch 67", "solenoid") and 9 not in r.pulsed("switch 67", "solenoid"), "67 ends the ball without 9")
	need((10, 0) in runs["slam"].changes("slam contact opens", "solenoid"), "slam ends the game")
	r = runs["lane-change-and-flippers"]
	need(set(r.changes("64 closed", "lamp")) == {(26, 1), (27, 0)}, "64 rotates the lane lamps")
	need(r.pulsed("right flipper 112", "solenoid") == {45, 46} and r.pulsed("left flipper 114", "solenoid") == {47, 48}, "112 and 114 drive the synthetic outputs")
	need(not any(r.changes(label, "lamp") for label in ("right flipper 112", "left flipper 114")), "112 and 114 do not rotate the lanes")
	r = runs["silent-switches"]
	for label in r.steps:
		if label.startswith("switch "):
			need(not r.changes(label, "solenoid") and not r.changes(label, "lamp"), f"{label} is silent")
	r = runs["coins-and-lockout"]
	need(not any(e["event"] == "solenoid" and e["number"] in (3, 4, 7) and e["state"] and e["time_s"] > r.times["boot from fresh NVRAM"][1] for e in r.events), "no coin pulses 3, 4 or 7")
	r = runs["trough-start"]
	need(12 not in r.pulsed("start with switch 44 open", "lamp") and 12 in r.pulsed("trough full", "lamp"), "no serve until 44 closes")
	lit_eight = [(name, e["time_s"]) for name, run in runs.items() for e in run.events if e["event"] == "lamp" and e["number"] == 8 and e["state"]]
	need(bool(lit_eight) and all(name == "lamp-driver-test" and time > start16 for name, time in lit_eight), "lamp 8 is seen only in Step 16")
	return {"step17": step17, "step16": sorted(lit)}


def load_runs(runtime_root: Path) -> tuple[dict[str, Any], dict[str, Run]]:
	facts = load_json(FACTS)
	if check_manifest(runtime_root / "spirit-1982", "spirit") != facts["runtime_manifest_sha256"]:
		raise RuntimeError("the retained runtime directory differs from its pinned manifest")
	for directory, pinned in facts["added_runtime_manifests"].items():
		if check_manifest(runtime_root / directory, "spirit") != pinned:
			raise RuntimeError(f"the retained runtime directory {directory} differs from its pinned manifest")
	runs = {}
	for info in facts["runs"]:
		path = runtime_root / info.get("directory", "spirit-1982") / info["name"] / "run.json"
		if not path.is_file() or sha(path) != info["run_sha256"]:
			raise RuntimeError(f"missing or changed raw trace: {path}")
		data = load_json(path)
		if data.get("failure") or data.get("game") != "spirit" or data.get("handle_mechanics") != 0 or data["library_sha256"] != facts["library_sha256"]:
			raise RuntimeError(f"failed or incompatible trace: {path}")
		scenario = ROOT / "tools/harness-scenarios/gts80/spirit-1982" / f"{info['name']}.json"
		if data["scenario"]["sha256"] != info["scenario_sha256"] or sha(scenario) != info["scenario_sha256"]:
			raise RuntimeError(f"scenario drift: {path}")
		runs[info["name"]] = Run(data)
	return facts, runs


def derive(runtime_root: Path) -> tuple[dict[str, Any], str]:
	facts, runs = load_runs(runtime_root)
	checked = check_claims(runs)
	raw, named, lines = [], [], []
	for info in facts["runs"]:
		run = runs[info["name"]]
		data = run.data
		raw.append({
			"name": info["name"], "sha256": info["run_sha256"],
			"self_test_pulses": sum(a.get("switch") == 7 and a["type"] == "pulse" for a in data["steps"]),
			"scenario_path": f"tools/harness-scenarios/gts80/spirit-1982/{info['name']}.json", "scenario_sha256": info["scenario_sha256"],
			"action_count": data["scenario"]["action_count"], "nvram_initialization": "New empty state directory for this run; no inherited NVRAM.",
			"initial_switches": data["initial_switches"], "watch_switches": data["watch_switches"], "snapshot_count": len(data["snapshots"]),
		})
		lines.append(f"== {info['name']}")
		lines.append(f"run {info['run_sha256']}")
		lines.append(f"scenario {info['scenario_sha256']}")
		ends = {time: snapshot["active_solenoids"] for snapshot in data["snapshots"] for time in [snapshot["time_s"]]}
		for label, step in run.steps.items():
			solenoids = run.changes(label, "solenoid")
			lamps = run.changes(label, "lamp")
			low: dict[int, str] = {}
			high: dict[int, str] = {}
			for number, state in lamps:
				target = low if number < 16 else high
				target[number] = target.get(number, "") + str(state)
			blinking = sum(len(v) > 1 for v in high.values())
			frame = run.frames[label]
			shown = f"{blinking} of lamps 16-51 change more than once" if blinking > 20 else " ".join(f"L{n}:{v if len(v) < 6 else 'flash'}" for n, v in sorted(high.items()) if n < 52)
			lines.append(f"{label} | " + " ".join(f"S{n}{'+' if s else '-'}" for n, s in solenoids if n <= 48) + " | " + " ".join(f"L{n}:{v if len(v) < 9 else 'flash'}" for n, v in sorted(low.items()))
				+ f" | {shown} | P1 '{frame.get(0, '').strip()}' credit '{frame.get(4, '')}{frame.get(5, '')}' ball '{frame.get(6, '')}{frame.get(7, '')}' bonus '{frame.get(8, '').strip()}'")
			if step["type"] in ("pulse", "set_switch"):
				moved = sorted({n for n, _ in solenoids})
				named.append({
					"label": f"{info['name']}: {label}", "input_kind": "switch", "input_address": step["switch"],
					"observed_switch_addresses": [], "host_stimulus_switch_addresses": [step["switch"]],
					"active_solenoid_addresses": sorted(ends[run.times[label][1]]), "transitioned_solenoid_addresses": moved,
					"result": "observed" if moved or lamps else "no_matching_transition",
				})
	everything = [e for run in runs.values() for e in run.events]
	document = {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "spirit_runtime_evidence.py", "version": 1},
		"source": {
			"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": PIN,
			"path": "runtime-evidence/spirit-1982/targets-and-lanes/run.json", "sha256": next(i["run_sha256"] for i in facts["runs"] if i["name"] == "targets-and-lanes"),
			"license": "Locally generated factual observations; ROMs and NVRAM not redistributed", "quality": "observed", "attribution": "PinMAME contributors and primary curator",
		},
		"driver_ids": ["spirit"], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": "spirit", "rom_archive_sha256": facts["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": facts["library_sha256"], "built_from_revision": PIN},
			"raw_runs": raw,
			"command_template": "python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game spirit --rom-path <authorized-read-only-ROM-root> --work-dir <new-empty-state> --scenario tools/harness-scenarios/gts80/spirit-1982/<name>.json --output <working-root>/runtime-evidence/spirit-1982/<name>/run.json",
			"observations": {
				"lamp_addresses_seen": sorted({e["number"] for e in everything if e["event"] == "lamp"}),
				"solenoid_addresses_seen": sorted({e["number"] for e in everything if e["event"] == "solenoid"}),
				"display_indices_seen": sorted({e["index"] for e in everything if e["event"] == "display" and "segments" in e}),
				"ordered_solenoid_on_sequence": [n for kind, n, _ in checked["step17"] if kind == "solenoid"],
				"physical_service_solenoid_to_public": {str(n): n for kind, n, _ in checked["step17"] if kind == "solenoid"},
				"named_action_observations": named,
			},
		},
	}
	header = [
		"Spirit (rev. 2, driver spirit) on pinned PinMAME " + PIN + ".",
		"Direct host switch writes, keyboard handling off, mechanics 0, new empty state directory per run, PinMAME default DIP settings.",
		"Generated from the retained traces by tools/spirit_runtime_evidence.py, which also asserts the claims the definition cites.",
		"Columns: step | solenoid changes (+ on, - off) | changes of lamp drivers 0-15 | changes of lamps 16-51 | displays at the end of the step.",
		"A display caught while the ROM blinks or redraws it is printed as captured and can be blank or incomplete; '?' is a word outside the digit set.",
		"Changes are grouped by address in ascending order, not by time.",
		"",
	]
	return document, "\n".join(header + lines) + "\n"


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	args = parser.parse_args()
	document, excerpt = derive(args.runtime_root)
	outputs = {OUTPUT: canonical_bytes(document), EXCERPT: excerpt.encode("utf-8")}
	for path, content in outputs.items():
		if args.regenerate:
			write_bytes(path, content)
		elif not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"runtime evidence drift: {path}")
	print("Spirit runtime evidence " + ("verified" if args.check else "regenerated"))
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

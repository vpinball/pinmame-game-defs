#!/usr/bin/env python3
"""Summarize the retained Centaur and Kiss runs of the flipper buttons, the thumper bumpers and the slingshots.

Each scenario holds both flipper buttons on PinMAME's own flipper column and closes every bumper and slingshot
switch in attract mode, in play and after a tilt. In play a button raises its pair of synthetic flipper outputs and
a bumper or slingshot switch makes the ROM fire its coil; in the other two states nothing answers. The raw traces
stay outside the repository.

    python tools/by35_flipper_and_kicker_summary.py --runs <review-artifacts> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA256 = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
RELAY, FLASHER_GATE = 19, 1
FLIPPERS = {82: ("right button", (45, 46)), 84: ("left button", (47, 48))}
STATES = ("in attract mode", "in play", "after the tilt")
GAMES = {
	"centaur": {
		"machine_id": "bally.centaur.1981", "folder": "centaur-1981",
		"rom_archive_sha256": "bd01d071981b9b2c4afd144e46d47a657e9fca5f73673bf6cc0a75399aead625",
		"runs": {"run-1": "ff8b822c977b5fff0b778419082cb9ab2a005c68b722b610c083ab7acfaf3040", "run-2": "ee43441e92d5181a6fe4804a40bf97a1d35c8c1a9540eec8d9385ab6c49c098c"},
		"kickers": {40: ("left thumper bumper", 10), 39: ("right thumper bumper", 11), 38: ("left slingshot", 12), 37: ("right slingshot", 13)},
		"tilt": ("tilt closure 2 (public 15)", 15),
	},
	"kiss": {
		"machine_id": "bally.kiss.1979", "folder": "kiss-1979",
		"rom_archive_sha256": "282a41bab4fcfae9dc6678f565a8d4ceca8007c7cd1d030e718423b2a400f83c",
		"runs": {"run-1": "b7c3889de8c49a630361cdcb720fbb03b149ce861e2b3b43d709bfc3749d7d3a", "run-2": "2ceaa06ecf8df8e4963d1311b09c282d7672085248184539db3b36ea75539c88"},
		"kickers": {38: ("top thumper bumper", 8), 40: ("left thumper bumper", 9), 39: ("right thumper bumper", 10), 37: ("bottom thumper bumper", 11), 36: ("left slingshot", 12), 35: ("right slingshot", 13)},
		"tilt": ("tilt closure 1 (public 7)", 7),
	},
}


def output_path(game: str) -> Path:
	return ROOT / "evidence" / "runtime" / "by35" / f"{GAMES[game]['folder']}-flippers-and-kickers.json"


def moves(step: dict, channel: str = "solenoids") -> dict[int, list[int]]:
	return {item["number"]: item["states"] for item in step["transitions"][channel]}


def readings(game: str, run: dict) -> list[dict]:
	"""One entry per held button and closed switch; raises when a run does not support the reading."""
	if run["failure"] is not None or run["game"] != game or run["library_sha256"] != LIBRARY_SHA256:
		raise ValueError("the run failed, or is not of this game and library")
	spec = GAMES[game]
	steps = {item["label"]: item for item in run["steps"]}
	snapshots = {item["label"]: item for item in run["snapshots"]}
	result = []

	def record(label: str, switch: int, fired: list[int], text: str) -> None:
		result.append({"label": text, "switch": switch, "fired": fired, "active": sorted(snapshots[label]["active_solenoids"])})

	for state in STATES:
		playing = state == "in play"
		for switch, (name, pair) in FLIPPERS.items():
			held, released = steps[f"{name} held {state}"], steps[f"{name} released {state}"]
			if held["switch"] != switch or moves(held) != ({n: [1] for n in pair} if playing else {}) or moves(released) != ({n: [0] for n in pair} if playing else {}):
				raise ValueError(f"{name} held {state}: outputs {moves(held)} then {moves(released)}")
			record(f"{name} held {state}", switch, sorted(moves(held)), f"{name} (public {switch}) held {state}: " + (f"{pair[0]} and {pair[1]} rise together and fall on release" if playing else "no output changes"))
		for switch, (name, coil) in spec["kickers"].items():
			label = f"{name} (public {switch}) {state}"
			if steps[label]["switch"] != switch or moves(steps[label]) != ({coil: [1, 0]} if playing else {}):
				raise ValueError(f"{label}: outputs {moves(steps[label])}")
			record(label, switch, sorted(moves(steps[label])), f"{name} switch (public {switch}) closed {state}: " + (f"the ROM pulses its coil, {coil}" if playing else "no output changes"))
	label, switch = spec["tilt"]
	if moves(steps[label]) != {RELAY: [0]}:
		raise ValueError(f"{label}: outputs {moves(steps[label])}")
	record(label, switch, [RELAY], f"tilt switch (public {switch}) closed in play" + (", for the second time" if game == "centaur" else "") + f": the ROM drops the flipper-enable relay, {RELAY}")
	if game == "centaur":
		quiet, attract = steps["control: no input"], steps["left button held in attract mode"]
		if FLASHER_GATE in moves(quiet, "lamps") or FLASHER_GATE not in snapshots["control: no input"]["active_lamps"] or len(moves(attract, "lamps").get(FLASHER_GATE, [])) < 4:
			raise ValueError("public lamp 1 is not steady in play, or does not blink in attract mode")
	else:
		pairs = [moves(steps[f"{name} (public {switch}) in play"], "lamps") for switch, (name, _) in spec["kickers"].items()]
		if any((pair.get(26), pair.get(42)) not in (([0], [1]), ([1], [0])) for pair in pairs):
			raise ValueError("a bumper or slingshot does not swap public lamps 26 and 42")
	return result


def build(game: str, runs: Path) -> dict:
	spec = GAMES[game]
	scenario_path = f"tools/harness-scenarios/by35/{game}-flippers-and-tilt.json"
	retained = f"external:pinmame-review-artifacts/{spec['folder']}/harness-flippers/{game}"
	loaded = {}
	for name, digest in spec["runs"].items():
		path = runs / spec["folder"] / "harness-flippers" / game / f"{name}.json"
		if file_sha256(path) != digest:
			raise ValueError(f"missing or changed run: {path}")
		loaded[name] = json.loads(path.read_text(encoding="utf-8"))
	found = {name: readings(game, run) for name, run in loaded.items()}
	first = found["run-1"]
	if any([(item["label"], item["fired"]) for item in other] != [(item["label"], item["fired"]) for item in first] for other in found.values()):
		raise ValueError("the runs disagree")
	observations = [{
		"label": item["label"], "input_kind": "switch", "input_address": item["switch"], "observed_switch_addresses": [], "host_stimulus_switch_addresses": [item["switch"]],
		"active_solenoid_addresses": item["active"], "transitioned_solenoid_addresses": item["fired"], "result": "observed",
	} for item in first]
	if game == "centaur":
		observations.append({
			"label": "left button held in attract mode: public lamp 1, which gates the playfield's general illumination, blinks several times a second whether or not the button is held; in play, eight seconds without an input, it stays on",
			"input_kind": "switch", "input_address": 84, "observed_switch_addresses": [], "host_stimulus_switch_addresses": [84], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed",
		})
	else:
		switches = list(spec["kickers"])
		observations.append({
			"label": "every thumper bumper and slingshot switch closed in play: exactly one of public lamps 26 and 42, the two bumper circuits, is lit, and each closure swaps them",
			"input_kind": "switch", "input_address": switches[-1], "observed_switch_addresses": [], "host_stimulus_switch_addresses": sorted(switches), "active_solenoid_addresses": [], "transitioned_solenoid_addresses": [], "result": "observed",
		})
	scenario = json.loads((ROOT / scenario_path).read_text(encoding="utf-8"))
	return {
		"format": "pinmame-machine-evidence", "version": 1, "driver_ids": [game], "machine_ids": [spec["machine_id"]],
		"extractor": {"id": "tools/by35_flipper_and_kicker_summary.py", "version": 1}, "mechanisms": [], "outputs": [], "recreation_notes": [], "states": [], "switches": [],
		"runtime": {
			"command_template": f"python tools/run_pinmame_harness.py --library <libpinmame> --game {game} --rom-path <vpinmame-roms> --work-dir <new-isolated-state> --scenario {scenario_path} --output <external-run.json>; handle-mechanics 0 and keyboard handling off. Every switch write is a host stimulus, never a ROM observation.",
			"emulator": {"binary": "pinmame64.dll", "built_from_revision": PINMAME_REVISION, "sha256": LIBRARY_SHA256},
			"game": game,
			"observations": {"named_action_observations": observations},
			"raw_runs": [{
				"name": name, "retained_from": f"{retained}/{name}.json", "sha256": spec["runs"][name], "scenario_path": scenario_path, "scenario_sha256": file_sha256(ROOT / scenario_path),
				"action_count": len(scenario["actions"]), "initial_switches": scenario["initial_switches"], "snapshot_count": len(run["snapshots"]), "self_test_pulses": 0,
				"nvram_initialization": "empty; the run created its own isolated PinMAME state directory", "watch_switches": sorted(item["number"] for item in run["snapshots"][0]["watched_switches"]),
			} for name, run in loaded.items()],
			"rom_archive_sha256": spec["rom_archive_sha256"],
		},
		"source": {
			"kind": "runtime_scenario", "path": retained, "repository": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "sha256": spec["runs"]["run-1"], "quality": "validated", "license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external.",
		},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runs", type=Path, required=True, help="the review-artifacts root")
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	drift = False
	for game in GAMES:
		payload, path = canonical_bytes(build(game, args.runs)), output_path(game)
		if not args.check:
			path.write_bytes(payload)
			print(f"wrote {path}")
		elif not path.is_file() or path.read_bytes() != payload:
			print(f"drift: {path}", file=sys.stderr)
			drift = True
	return 1 if drift else 0


if __name__ == "__main__":
	raise SystemExit(main())

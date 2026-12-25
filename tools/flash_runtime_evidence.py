"""Derive Flash's compact runtime evidence from its retained raw harness runs.

The raw runs of the three ROM sets stay outside Git. This module checks every claim that the definition and
the knowledge note rest on against them and rebuilds ``evidence/runtime/williams.flash.1979/<set>.json``. A run
from another library or scenario, an unfinished one, or one that shows something else stops it.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import check_manifest, sha256_file
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE = "williams.flash.1979"
HARNESS = Path(MACHINE) / "harness"
MANIFEST_SHA = "2e111bc08fdff2975d512b3cfba99bd2bead6542508405df8a09b768c8941116"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
LIBRARY_SHA = "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"
OUTPUT = Path("evidence/runtime") / MACHINE
SCENARIOS = Path("tools/harness-scenarios/system-6")
RUNS = {"init": "flash-nvram-init-boot.json", "solenoid-test": "flash-solenoid-test.json", "switch-test": "flash-switch-test.json",
	"gameplay": "flash-gameplay.json", "bonus-and-players": "flash-bonus-and-players.json"}
ROMS = {
	"flash_l1": "00bef0369f64f9724c48feb3540befa424a8340405fe08762917d6f167a0dc76",
	"flash_l2": "f42cd39d52f97a9651435f60e2c64ebf276f722b374942be73e160ee89f619e4",
	"flash_t1": "4028b9abba8fb6e05d267915c0e27e8691a0f2b92e974c309a3a33b0e2b857d4",
}
SETS = {"flash_l1": tuple(RUNS), "flash_l2": tuple(RUNS), "flash_t1": ("init", "solenoid-test", "switch-test", "gameplay")}
SEGMENTS = {0: " ", 6: "1", 7: "7", 63: "0", 79: "3", 91: "2", 102: "4", 109: "5", 111: "9", 125: "6", 127: "8"}
SOUND = set(range(9, 14))
# The arrows of the two banks step around while a ball is in play, and a player's lamp blinks until the first score,
# so no snapshot of them belongs to a switch.
MOVING = {*range(25, 33), *range(57, 61)}
# Scoring switch -> the special solenoid that PinMAME derives from it.
SPECIAL = {18: 18, 19: 17, 20: 19, 41: 21, 42: 20}
# The Yellow flipper ROMs of L-2 pulse the first two special lines in the printed order of the coils, the later sets in the order of the lines.
TEST_LINES = {"flash_l2": {17: 18, 18: 17}}
# Step at which the eject hole's 5,000 lamp, put out by the awards of step 119, is lit again.
EJECT_RELIT = {"flash_l1": 123, "flash_l2": 121, "flash_t1": 123}
# The unfitted lamp address that pulses while a front lane awards its bonus steps, by gameplay step: 27 and 28 the return lanes, the others the special lanes.
LANE_FLAG = {
	"flash_l1": {step: 47 for step in (27, 28, 29, 30, 121, 122)},
	"flash_l2": {27: 47, 28: 47, 29: 46, 30: 46, 121: 46, 122: 46},
	"flash_t1": {step: 47 for step in (27, 28, 29, 30, 121, 122)},
}

# Gameplay step -> (points, solenoids beyond the sound lines, lamps lit, lamps put out). The moving lamps are left out.
# The drop targets are checked apart, in GAMEPLAY_BANKS and BONUS_BANKS.
GAMEPLAY: dict[int, tuple[int, set[int], set[int], set[int]]] = {
	6: (100, {18}, set(), set()), 7: (100, {17}, set(), set()), 8: (100, {19}, set(), set()), 9: (10, {21}, set(), set()), 10: (10, {20}, set(), set()),
	11: (0, {45, 46}, set(), set()), 12: (0, {47, 48}, set(), set()), 13: (1000, set(), set(), set()), 14: (1000, set(), set(), set()),
	**{step: (10, set(), set(), set()) for step in range(15, 21)}, **{step: (100, set(), set(), set()) for step in range(21, 25)},
	25: (1000, set(), {40, 41, 42}, set()), 26: (1000, set(), {23, 24}, set()),
	27: (3000, set(), {3, 4, 5}, set()), 28: (3000, set(), {6, 7, 8}, set()), 29: (2000, set(), {9, 10}, set()), 30: (2000, set(), {12}, set(range(3, 11))),
	31: (1000, set(), {3, 36}, set()), 32: (2000, set(), {4, 37}, set()), 33: (3000, set(), {5, 14, 38}, set()), 34: (4000, set(), {6, 15, 39}, set()),
	41: (5000, {5}, set(), set()), 48: (0, {2, 3, 6}, {34, 43, 44, 45}, set()), 61: (0, {2, 3, 6}, {35}, set()), 74: (0, {2, 3, 6}, {21, 22}, set()),
	98: (1000, {4, 6}, {17}, set()), 106: (5000, {4, 6}, {18}, set()), 114: (10000, {4, 6}, {19}, set()),
	119: (0, {5}, {16, 63}, {33, 34, 35}), 121: (2000, {14}, {56}, set()), 122: (2000, {14}, set(), set()), 126: (0, {23}, {61}, set()), 130: (0, set(), set(), set()),
}
# First and last step of each completion of a bank -> targets, value of a lit target, award of the completion. Points are
# counted per completion, because the score rolls up in steps of 1,000 and a snapshot can fall into the count.
GAMEPLAY_BANKS = {(43, 48): (5, 5000, 0), (56, 61): (5, 5000, 0), (69, 74): (5, 5000, 0), (82, 87): (5, 5000, 0),
	(95, 98): (3, 3000, 1000), (103, 106): (3, 3000, 5000), (111, 114): (3, 3000, 10000)}
BONUS_BANKS = {(43, 46): (3, 3000, 1000), (51, 54): (3, 3000, 5000), (59, 62): (3, 3000, 10000), (67, 70): (3, 3000, 20000), (75, 78): (3, 3000, 50000)}
BONUS: dict[int, tuple[int, set[int], set[int], set[int]]] = {
	11: (4000, set(), {3, 39}, set()), 12: (3000, set(), {4, 38}, set()), 13: (2000, set(), {5, 37}, set()), 14: (1000, set(), {6, 14, 15, 36}, set()),
	46: (1000, {4, 6}, {17}, set()), 54: (5000, {4, 6}, {18}, set()), 62: (10000, {4, 6}, {19}, set()), 70: (20000, {4, 6}, {20}, set()), 78: (50000, {4, 6}, set(), {17, 18, 19, 20}),
	83: (15000, {1, 2, 3, 4}, set(), {3, 4, 5, 6, 14, 15, 36, 37, 38, 39}),
}


def text(snapshot: dict[str, Any], index: int) -> str:
	display = next(d for d in snapshot["displays"] if d["index"] == index)
	return "".join(SEGMENTS.get(segment, "?") for segment in display["segments"])


def solenoids(step: dict[str, Any]) -> set[int]:
	return {entry["number"] for entry in step["transitions"]["solenoids"]}


def pulsed(step: dict[str, Any]) -> set[int]:
	return {entry["number"] for entry in step["transitions"]["lamps"]}


def read_run(review: Path, root: Path, game: str, name: str) -> dict[str, Any]:
	data = load_json(review / HARNESS / game / f"{name}.json")
	scenario = root / SCENARIOS / RUNS[name]
	if data["game"] != game or data["library_sha256"] != LIBRARY_SHA or data["failure"] is not None or data["scenario"]["sha256"] != sha256_file(scenario):
		raise ValueError(f"{game}/{name}: another game, library or scenario, or an unfinished run")
	labels = [action.get("label") for action in load_json(scenario)["actions"]]
	held = sum(snapshot["label"].endswith("(held)") for snapshot in data["snapshots"])
	if [step["label"] for step in data["steps"]] != labels or len(data["snapshots"]) != len(labels) + 1 + held:
		raise ValueError(f"{game}/{name}: its steps do not line up with the scenario")
	return data


def expect(where: str, found: Any, wanted: Any) -> None:
	if found != wanted:
		raise ValueError(f"{where}: {found!r}, not {wanted!r}")


def check_play(game: str, name: str, data: dict[str, Any], table: dict[int, tuple[int, set[int], set[int], set[int]]], banks: dict[tuple[int, int], tuple[int, int, int]]) -> None:
	for (first, last), (targets, lit, award) in banks.items():
		points = int(text(data["snapshots"][last], 0)) - int(text(data["snapshots"][first - 1], 0)) - award
		if points not in ({1000 * (targets - hits) + lit * hits for hits in range(targets + 1)} if (first, targets) != (82, 5) else {targets * lit}):
			raise ValueError(f"{game}/{name}: the targets of steps {first} to {last} score {points}")
	for number, (points, coils, on, off) in table.items():
		step, before, after = data["steps"][number - 1], data["snapshots"][number - 1], data["snapshots"][number]
		where = f"{game}/{name} step {number} ({step['label']})"
		if number not in {last for _, last in banks}:
			expect(where + " points", int(text(after, 0)) - int(text(before, 0)), points)
		expect(where + " solenoids", solenoids(step) - SOUND, coils)
		lit, was = set(after["active_lamps"]) - MOVING, set(before["active_lamps"]) - MOVING
		if not on <= lit or not off <= was - lit or (name == "gameplay" and number != 119 and lit - was - {33} != on):
			raise ValueError(f"{where} lamps: {sorted(lit - was)} lit, {sorted(was - lit)} put out")


def check_claims(game: str, runs: dict[str, dict[str, Any]]) -> None:
	shown = {}
	for step, snapshot in zip(runs["solenoid-test"]["steps"], runs["solenoid-test"]["snapshots"][1:]):
		if text(snapshot, 4) == "02":
			shown.setdefault(int(text(snapshot, 5)), set()).update(solenoids(step))
	expect(f"{game}: solenoid test steps", sorted(shown), list(range(1, 23)))
	line = TEST_LINES.get(game, {})
	for number, seen in shown.items():
		if line.get(number, number) not in seen or not seen <= {line.get(n, n) for n in (number, number - 1 or 22)} | ({23} if number == 1 else set()):
			raise ValueError(f"{game}: step {number} of the solenoid test drives {sorted(seen)}")
	expect(f"{game}: switch test", switch_numbers(runs["switch-test"]), {n: f"{min(n, 48):02}" for n in (*range(1, 65), 82, 84)})
	play = runs["gameplay"]
	check_play(game, "gameplay", play, GAMEPLAY, GAMEPLAY_BANKS)
	expect(f"{game}: steps that switch lamp 33 after the serve", [n for n, step in enumerate(play["steps"], 1) if n > 4 and 33 in pulsed(step)], [119, EJECT_RELIT[game]])
	expect(f"{game}: steps in which lamp address 46 or 47 moves", {n: min(pulsed(step) & {46, 47}) for n, step in enumerate(play["steps"], 1) if pulsed(step) & {46, 47}}, LANE_FLAG[game])
	expect(f"{game}: steps in which lamp address 48 moves", [n for n, step in enumerate(play["steps"], 1) if 48 in pulsed(step)], [33, 34])
	for number in (30, 47, 73):
		if 11 not in pulsed(play["steps"][number - 1]):
			raise ValueError(f"{game}: lamp address 11 rests in step {number}")
	expect(f"{game}: lamp 11 at a full bonus", 11 in play["snapshots"][73]["active_lamps"], True)
	resting = {1, 46, 47, 49} - set(LANE_FLAG[game].values())
	for name in ("gameplay", "bonus-and-players"):
		if name not in runs:
			continue
		moving = {n for step in runs[name]["steps"] for n in pulsed(step)} | {n for snapshot in runs[name]["snapshots"] for n in snapshot["active_lamps"]}
		expect(f"{game}/{name}: unfitted lamp addresses in play", moving & resting, set())
	tested = {n for step in runs["solenoid-test"]["steps"] for n in pulsed(step)} | set(runs["solenoid-test"]["snapshots"][6]["active_lamps"])
	expect(f"{game}: lamp test", tested, set(range(1, 65)))
	if "bonus-and-players" in runs:
		check_play(game, "bonus-and-players", runs["bonus-and-players"], BONUS, BONUS_BANKS)


def switch_numbers(data: dict[str, Any]) -> dict[int, str]:
	"""The number that the switch test shows while each switch is held; an address it does not read leaves the last one standing."""
	found: dict[int, str] = {}
	for snapshot in data["snapshots"]:
		label = snapshot.get("label", "")
		if label.startswith("close public switch ") and label.endswith("(held)"):
			found[int(label.split()[3])] = text(snapshot, 5)
	return found


def observations(name: str, data: dict[str, Any]) -> dict[str, Any]:
	out: dict[str, Any] = {"solenoid_addresses_seen": sorted({n for step in data["steps"] for n in solenoids(step)})}
	if name in {"gameplay", "bonus-and-players"}:
		out["named_action_observations"] = [{
			"active_solenoid_addresses": sorted(n for n in solenoids(step) - SOUND if n in snapshot["active_solenoids"]),
			"display_responses": [{"snapshot_label": snapshot["label"], "display_index": 0, "segments": next(d["segments"] for d in snapshot["displays"] if d["index"] == 0),
				"decoded_segment_positions": list(range(6)), "interpreted_text": text(snapshot, 0)}],
			"host_stimulus_switch_addresses": [step["switch"]], "input_address": step["switch"], "input_kind": "switch", "label": f"Step {number}: {step['label']}",
			"observed_switch_addresses": [], "result": "observed", "transitioned_solenoid_addresses": sorted(solenoids(step) - SOUND),
		} for number, (step, snapshot) in enumerate(zip(data["steps"], data["snapshots"][1:]), 1) if "switch" in step]
	return out


def note(game: str, runs: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
	last = len(runs["gameplay"]["steps"])
	notes = [
		(1, last, f"Test 02 pulses the solenoid lines one after the other, each under its public number{', except that step 17 pulses 18 and step 18 pulses 17' if game == 'flash_l2' else ''}, and Test 03 names matrix switches 1-48; for 49-64 and the buttons 82 and 84 the last number stays on the display. "
			"The jet switches 18, 19 and 20 drive 18, 17 and 19, the kicker switches 41 and 42 drive 21 and 20, and the buttons 82 and 84 drive 45/46 and 47/48."),
		(27, 34, ("Lamp address 47 pulses while a return lane adds its bonus steps and 46 while a special lane does" if game == "flash_l2" else "Lamp address 47 pulses while a return or special lane adds its bonus steps") + ", and 48 while the third and the fourth of the 1-4 rollovers raise the multiplier. Both go out again at once."),
		(30, 73, "Lamp address 11 is the tenth step of the bonus ladder between 9000 at 10 and 10,000 at 12: it pulses when the count passes to 10,000 or 20,000 and stays lit at the full count of 30."),
		(43, 114, "A target scores 1,000, or the lit value of its bank, 5,000 or 3,000, while the moving arrow is at it; after the third completion of the 5-bank all five of its arrows stay lit and every target scores 5,000. Closing series switch 37 or 31 resets the bank, runs output 6 and gives the next award."),
		(119, EJECT_RELIT[game], f"The eject hole pays what is lit and puts out 33, 34 and 35. Lamp 33 is lit again in step {EJECT_RELIT[game]}."),
	]
	return [{"line_start": start, "line_end": end, "status": "candidate", "text": words} for start, end, words in notes]


def build(review: Path, root: Path, game: str) -> dict[str, Any]:
	if check_manifest(review / HARNESS, "flash_l1") != MANIFEST_SHA:
		raise ValueError("Flash harness manifest changed")
	runs = {name: read_run(review, root, game, name) for name in SETS[game]}
	check_claims(game, runs)
	nvram = sha256_file(review / HARNESS / game / "init-state" / "nvram" / f"{game}.nv")
	return {
		"driver_ids": [game], "extractor": {"id": "tools/run_pinmame_harness.py, then tools/flash_runtime_evidence.py", "version": 1},
		"format": "pinmame-machine-evidence", "machine_ids": [MACHINE], "mechanisms": [], "outputs": [], "recreation_notes": note(game, runs),
		"runtime": {
			"command_template": f"python -B tools/run_pinmame_harness.py --library <pinned-library> --game {game} --rom-path <authorized-rom-root> --work-dir <isolated-state> --scenario <scenario> --output <raw-trace>",
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "built_from_revision": REVISION, "sha256": LIBRARY_SHA},
			"game": game,
			"observations": {
				"lamp_addresses_driven_outside_self_test": sorted({n for name in ("gameplay", "bonus-and-players") if name in runs for step in runs[name]["steps"] for n in pulsed(step)}),
				"physical_service_solenoid_to_public": {str(n): TEST_LINES.get(game, {}).get(n, n) for n in range(1, 23)},
				"runs": {name: observations(name, data) for name, data in runs.items()},
			},
			"raw_runs": [{
				"action_count": data["scenario"]["action_count"], "name": name,
				"nvram_initialization": "Fresh empty CMOS" if name == "init" else f"Fresh state seeded only with the init run's {game}.nv, SHA-256 {nvram}",
				"scenario_path": f"repo:{(SCENARIOS / RUNS[name]).as_posix()}", "scenario_sha256": data["scenario"]["sha256"], "self_test_pulses": 0,
				"sha256": sha256_file(review / HARNESS / game / f"{name}.json"),
			} for name, data in runs.items()],
			"rom_archive_sha256": ROMS[game],
		},
		"source": {"attribution": "PinMAME game definition curator", "kind": "runtime_scenario", "license": "NOASSERTION",
			"manifest_algorithm": "tools/build_external_evidence_manifest.py, sorted POSIX paths with size and SHA-256, compact JSON and LF",
			"path": f"external:pinmame-review-artifacts/{HARNESS.as_posix()}/manifest.json", "quality": "observed", "repository": "pinmame-game-defs", "revision": REVISION, "sha256": MANIFEST_SHA},
		"states": [], "switches": [], "version": 1,
	}


def check(review: Path, root: Path = ROOT) -> None:
	"""Refuse a committed evidence file that differs from the one the raw runs produce."""
	for game in SETS:
		if (root / OUTPUT / f"{game}.json").read_bytes() != canonical_bytes(build(review, root, game)):
			raise ValueError(f"{game}: the committed evidence differs from the one its raw runs produce")


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
	parser.add_argument("--review-root", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	if args.check:
		check(args.review_root)
	else:
		for game in SETS:
			(ROOT / OUTPUT / f"{game}.json").write_bytes(canonical_bytes(build(args.review_root, ROOT, game)))

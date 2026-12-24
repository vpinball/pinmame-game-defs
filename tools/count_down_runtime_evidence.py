"""Derive the compact Count-Down (Gottlieb 1979) observations from the retained harness runs.

Every run is pinned by digest, and each claim the definition makes from them is checked here, so
the compact evidence cannot be rebuilt from runs that say something else.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from typing import Any

from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/gottlieb/count-down-1979-runs.json"
OUTPUT = ROOT / "evidence/runtime/gts1/count-down-1979.json"
MACHINE_ID = "gottlieb.count-down.1979"
SCENARIOS = "tools/harness-scenarios/gts1"
# Segment patterns of the pinned core's BCD tables; 1 has a centre-stroke form on the score displays.
GLYPHS = {0x00: " ", 0x3f: "0", 0x06: "1", 0x300: "1", 0x5b: "2", 0x4f: "3", 0x66: "4", 0x6d: "5", 0x7c: "6", 0x7d: "6", 0x07: "7", 0x7f: "8", 0x67: "9", 0x6f: "9"}
ASSIGNED_CELLS = {10 * column + row for column in range(8) for row in (0, 1, 3, 4)} - {0, 4, 54} | {2}
# Lamp that lights for each bonus multiplier; the flag at 37 stands for 1X.
MULTIPLIER_LAMPS = {1: 37, 2: 21, 3: 22, 4: 20, 5: 19}
MULTIPLIER_CHAIN = ("green", "yellow", "red", "blue")
# Price settings: the credits each coin in turn adds.
COINS_PER_SETTING = {0: (1,), 1: (9,), 2: (5,), 3: (0, 4), 4: (3,), 5: (0, 2), 6: (7,), 7: (1, 2), 8: (2,), 9: (0, 1), 10: (6,), 11: (0, 5), 12: (4,), 13: (0, 3), 14: (8,), 15: (0, 0, 1)}
# Awards with three balls a game: 5,000 for a completed bank, and each lane lights one bank earlier.
TARGET_SCORE, BANK_AWARD, LANE_LAMPS, SHOOT_AGAIN_LAMP = 500, 5000, {14, 16}, 4
FIVE_BALLS = "-s9-off"
CREDIT_LIMIT = 15
RESET_OUTPUTS = {("solenoid", 7), ("solenoid", 8), ("lamp", 17), ("lamp", 18)}


def digest(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def displays(snapshot: dict[str, Any]) -> list[str]:
	"""Player 1-4 scores, ball in play and credits; a display the ROM has not written yet reads empty."""
	written = {entry["index"]: "".join(GLYPHS[value] for value in entry["segments"]) for entry in snapshot["displays"] if "segments" in entry}
	return [written.get(index, "") for index in range(6)]


def title(label: str) -> str:
	head, _, rest = label.partition(" ")
	return rest if head.isdigit() else label


def snapshots(run: dict[str, Any]) -> dict[str, dict[str, Any]]:
	return {title(entry["label"]): entry for entry in run["snapshots"]}


def require(condition: bool, message: str) -> None:
	if not condition:
		raise RuntimeError(message)


def describe(run: dict[str, Any]) -> str:
	"""One line per scenario step: the changed lamps and solenoids, then the lit displays."""
	seen = {entry["label"]: entry for entry in run["snapshots"]}
	lines = []
	for step in run["steps"]:
		name = title(step["label"])
		parts = []
		for word, key in (("lamps", "lamps"), ("solenoids", "solenoids")):
			changes = [f"{entry['number']} {'on' if entry['states'][-1] else ('pulsed' if any(entry['states']) else 'off')}" for entry in step["transitions"][key]]
			if changes:
				parts.append(f"{word} {', '.join(changes)}")
		if step["label"] in seen:
			shown = displays(seen[step["label"]])
			parts.append("displays " + " / ".join(value.strip() or "-" for value in shown))
		lines.append(f"{name}: {'; '.join(parts) or 'no output change'}")
	return " | ".join(lines)


def check_switch_test(name: str, run: dict[str, Any]) -> tuple[str, set[int]]:
	named, missed = set(), []
	for label, snapshot in snapshots(run).items():
		if label.startswith("cell ") and label.endswith(" closed"):
			cell = int(label.split()[1])
			shown = displays(snapshot)
			if shown[4].strip() == str(cell) and shown[5].strip() == "13":
				named.add(cell)
			else:
				missed.append(cell)
	note = f"The ROM's switch test (step 13) displays each closed cell by its own number: {', '.join(f'{cell:02}' for cell in sorted(named))}." if named else ""
	if missed:
		note = (note + " " if note else "") + f"Not displayed: {', '.join(f'{cell:02}' for cell in sorted(missed))}; the test ended before it showed a number, so this run says nothing about those cells."
	return note, named


def describe_price(added: tuple[int, ...]) -> str:
	"""The price in words, from the credits the coins add."""
	if len(added) == 1:
		return str(added[0])
	if not any(added[:-1]):
		return f"{added[-1]} on {'every second' if len(added) == 2 else 'the third'} coin"
	return f"{added[0]} on the first coin and {added[1]} on the second, in turn"


def first_player(snapshot: dict[str, Any]) -> int:
	return int(displays(snapshot)[0].strip() or 0)


def check_five_ball_scores(three: dict[str, Any], five: dict[str, Any]) -> str:
	"""Play the same shots with three and with five balls a game: only the bank award may differ."""
	banks, compared = 0, 0
	for first, second in zip(three["snapshots"], five["snapshots"], strict=True):
		label = title(first["label"])
		require(first["label"] == second["label"], f"steps differ: {first['label']}")
		if label.endswith(("target 4 completes bank", "target 4 drops")):
			banks += 1
		elif not label.endswith((" drops", "target 1 raised", "target 2 raised", "target 3 raised")):
			# Score and bonus are still counting up while targets drop and just after a bank.
			difference = first_player(first) - first_player(second)
			require(difference == banks * BANK_AWARD, f"{label}: {difference} points apart after {banks} completed banks")
			lamps = set(first["active_lamps"]) ^ set(second["active_lamps"])
			require(lamps <= LANE_LAMPS | {SHOOT_AGAIN_LAMP}, f"{label}: lamps {sorted(lamps)} differ")
			compared += 1
	require(banks > 0, "no bank was completed")
	return f" Against the same shots with three balls a game, the settled score is lower by {BANK_AWARD} for each of the {banks} completed banks and by nothing else ({compared} snapshots compared)."


def check_order(name: str, run: dict[str, Any]) -> str:
	seen = snapshots(run)
	order = [bank for bank in name.removeprefix("order-").removesuffix(FIVE_BALLS).split("-")]
	steps, done = [], set()
	for bank in order:
		lamps = seen[f"{bank} target 4 completes bank"]["active_lamps"]
		done.add(bank)
		expected = 1
		for link in MULTIPLIER_CHAIN:
			if link not in done:
				break
			expected += 1
		shown = [value for value, lamp in MULTIPLIER_LAMPS.items() if lamp in lamps]
		require(shown == [expected], f"{name}: {bank} shows {shown}, expected {expected}X")
		first, second = (2, 3) if name.endswith(FIVE_BALLS) else (1, 2)
		score = first_player(seen[f"{bank} target 4 raised"])
		award = 0 if name.endswith(FIVE_BALLS) else BANK_AWARD
		require(score == len(done) * (4 * TARGET_SCORE + award), f"{name}: {score} points after {len(done)} banks")
		require((16 in lamps) == (len(done) >= first), f"{name}: extra ball lamp after {len(done)} banks")
		require((14 in lamps) == (len(done) >= second), f"{name}: special lamp after {len(done)} banks")
		steps.append(f"{bank} {score} points, {expected}X{' extra-ball lamp' if 16 in lamps else ''}{' special lamp' if 14 in lamps else ''}")
	return "Score and lamps after each completed bank: " + "; ".join(steps) + "."


def credits_after_coins(run: dict[str, Any]) -> list[int]:
	return [int(displays(entry)[5]) for label, entry in snapshots(run).items() if label.startswith("chute")]


def expected_credits(added: tuple[int, ...]) -> list[int]:
	total, result = 0, []
	for coin in range(4):
		total = min(CREDIT_LIMIT, total + added[coin % len(added)])
		result.append(total)
	return result


def check_high_score_award(finals: dict[str, int]) -> None:
	"""The award for beating the high score needs both S21 and S22."""
	for name, credit in {"option-flags-default": 3, "option-flags-s21-off": 0, "option-flags-s22-off": 0}.items():
		require(finals[name] == credit, f"{name}: {finals[name]} credits after beating the high score")


def tilt_release(events: list[dict[str, Any]]) -> str:
	"""T has to stay on while the kicker works on the tilted ball and let go once the outhole opens."""
	def times(kind: str, number: int, state: int) -> list[float]:
		return [event["time_s"] for event in events if event["event"] == kind and event["number"] == number and event["state"] == state]

	tilt = times("switch", 4, 1)[0]
	closed = next(time for time in times("switch", 66, 1) if time > tilt)
	require(any(tilt < time < closed for time in times("lamp", 2, 1)), "lamp 2 does not come on with the tilt")
	opened = next(time for time in times("switch", 66, 0) if time > closed)
	released = next(time for time in times("lamp", 2, 0) if time > tilt)
	raised = next(time for time in times("solenoid", 8, 1) if time > tilt)
	require(opened < released < raised, "lamp 2 does not go off between the outhole opening and the first bank reset")
	kicks = [time for time in times("solenoid", 1, 1) if closed < time < released]
	require(bool(kicks), "the outhole kicker does not fire while lamp 2 is on")
	return f" Lamp 2 stays on through {len(kicks)} pulses of solenoid 1 and goes off {released - opened:.2f} s after switch 66 opens, {raised - released:.2f} s before the first bank reset."


def tilt_ends_game(events: list[dict[str, Any]]) -> str:
	"""With S12 off both relays drop at once and the ball is left in the outhole."""
	later = [event for event in events if event["event"] in ("switch", "lamp", "solenoid")]
	tilt = next(event["time_s"] for event in later if event["event"] == "switch" and event["number"] == 4 and event["state"] == 1)
	after = [(event["event"], event["number"], event["state"], event["time_s"]) for event in later if event["time_s"] > tilt]
	pulled = next((time for kind, number, state, time in after if kind == "lamp" and number == 2 and state), None)
	require(pulled is not None, "lamp 2 does not come on with the tilt")
	relays = {number: next(time for kind, lamp, state, time in after if kind == "lamp" and lamp == number and not state) for number in (1, 2)}
	closed = next(time for kind, number, state, time in after if kind == "switch" and number == 66 and state)
	require(pulled < relays[2], "lamp 2 goes off before it comes on")
	require(max(relays.values()) < closed, "a relay holds until the outhole closes although the tilt ends the game")
	require(not any(kind == "solenoid" and number == 1 and state for kind, number, state, _ in after), "the outhole kicker fires after a tilt that ends the game")
	return f" Lamp 2 comes on {pulled - tilt:.2f} s after the tilt and lamps 1 and 2 are both off {max(relays.values()) - tilt:.2f} s after it, before switch 66 closes, and solenoid 1 does not fire again."


def slam(events: list[dict[str, Any]]) -> str:
	"""An open slam contact ends the game, after a few knocks."""
	later = [event for event in events if event["event"] in ("switch", "lamp", "solenoid")]
	opened = next(event["time_s"] for event in later if event["event"] == "switch" and event["number"] == 76 and event["state"])
	ended = next(event["time_s"] for event in later if event["event"] == "lamp" and event["number"] == 1 and not event["state"] and event["time_s"] > opened)
	knocks = sum(1 for event in later if event["event"] == "solenoid" and event["number"] == 2 and event["state"] and opened < event["time_s"] < ended)
	require(knocks == 4 and abs(ended - opened - 1.5) <= 0.05, "the slam does not end the game with four knocks and after 1.5 s")
	return f" After the slam contact opens, solenoid 2 pulses {knocks} times and lamp 1 goes off {ended - opened:.2f} s later."


def preset_nvram(option_bytes: list[int]) -> bytes:
	return bytes(296) + bytes(option_bytes) + bytes(3)


def reset_pulses(name: str, events: list[dict[str, Any]]) -> int:
	"""Counts the bank resets. Their supply passes the contacts of T and Q, so each has to come and go with lamp 1 on and lamp 2 off."""
	on: set[tuple[str, int]] = set()
	count = 0
	for event in events:
		if event["event"] not in ("lamp", "solenoid"):
			continue
		output = (event["event"], event["number"])
		(on.add if event["state"] else on.discard)(output)
		count += output in RESET_OUTPUTS and bool(event["state"])
		require(not on & RESET_OUTPUTS or ("lamp", 1) in on and ("lamp", 2) not in on, f"{name}: a bank is reset without power")
	return count


def derive(runtime_root: Path) -> dict[str, Any]:
	seed = load_json(SEED)
	require(check_manifest(runtime_root, "countdwn") == seed["manifest_sha256"], "retained run folder differs from its pinned manifest")
	raw, loaded, observed, named_cells, coin_tables = [], {}, {}, set(), {1: {}, 2: {}}
	lamps_seen, displays_seen, service_sequence, finals = set(), set(), [], {}
	for name, info in seed["runs"].items():
		path = runtime_root / name / "run.json"
		require(path.is_file() and digest(path) == info["sha256"], f"missing or changed run: {path}")
		run = loaded[name] = load_json(path)
		scenario = ROOT / SCENARIOS / f"countdwn-{info['scenario']}.json"
		require(run["failure"] is None and run["game"] == "countdwn" and run["handle_mechanics"] == 0, f"unusable run: {name}")
		require(run["library_sha256"] == seed["emulator"]["sha256"], f"wrong emulator: {name}")
		require(run["scenario"]["sha256"] == digest(scenario), f"scenario drift: {name}")
		initial = "New empty state directory; no inherited NVRAM, so the emulator's default option switches apply."
		if "option_bytes" in info:
			state = (runtime_root / name / "state/nvram/countdwn.nv").read_bytes()
			require(len(state) == 302 and list(state[-6:-3]) == info["option_bytes"], f"option switches were not applied: {name}")
			initial = f"New state directory with a preset NVRAM file made by this recipe, whose 302 bytes have the SHA-256 {hashlib.sha256(preset_nvram(info['option_bytes'])).hexdigest()}: zeros, with the option switches {info['option_bytes']} at offset 296 (S1-S8 in printed order 4,3,2,1,8,7,6,5; then S9-S16; then S17-S24). No copy of the file was kept from before the launch; the one the run left behind holds these option bytes."
		raw.append({"name": name, "sha256": info["sha256"], "self_test_pulses": sum(1 for step in run["steps"] if step.get("switch") == 0 and step["type"] in ("pulse", "pulse_until_output")),
			"scenario_path": f"{SCENARIOS}/{scenario.name}", "scenario_sha256": run["scenario"]["sha256"], "action_count": run["scenario"]["action_count"],
			"nvram_initialization": initial, "initial_switches": run["initial_switches"], "watch_switches": run["watch_switches"], "snapshot_count": len(run["snapshots"])})
		lamps_seen |= {event["number"] for event in run["events"] if event["event"] == "lamp" and event["state"]}
		displays_seen |= {event["index"] for event in run["events"] if event["event"] == "display_available" and event["type"] in (3, 6)}
		if name.startswith("switch-test-"):
			note, cells = check_switch_test(name, run)
			named_cells |= cells
		elif name.startswith("order-"):
			note = check_order(name, run)
		elif name.startswith("option-coins-"):
			credit = credits_after_coins(run)
			require(len(credit) == 4, f"{name}: coin snapshots")
			if name.startswith("option-coins-chute-"):
				chute, setting = int(name.split("-")[3]), int(name.split("-")[4])
				coin_tables[chute][setting] = credit
			note = f"Credits after each of four coins: {', '.join(map(str, credit))} (the display stops at the credit limit of 15)."
		else:
			note = describe(run)
			if name == "tilt-and-slam":
				note += tilt_release(run["events"]) + slam(run["events"])
			if name == "option-game-s12-off":
				note += tilt_ends_game(run["events"])
			if name.startswith("option-flags-"):
				finals[name] = int(displays(snapshots(run)["game over"])[5].strip() or 0)
		if name.endswith(FIVE_BALLS) and name.removesuffix(FIVE_BALLS) in loaded:
			note += check_five_ball_scores(loaded[name.removesuffix(FIVE_BALLS)], run)
		observed[name] = {"note": note}
		if name == "service":
			start = snapshots(run)["lamp test"]["time_s"]
			service_sequence = [event["number"] for event in run["events"] if event["event"] == "solenoid" and event["state"] and event["number"] <= 16 and event["time_s"] > start]
			observed[name]["ordered_solenoid_on_sequence"] = service_sequence
	require(ASSIGNED_CELLS <= named_cells, f"cells the switch test never named: {sorted(ASSIGNED_CELLS - named_cells)}")
	require(service_sequence == list(range(1, 13)), f"service solenoid order: {service_sequence}")
	require(set(coin_tables[1]) == set(range(16)) and coin_tables[1] == coin_tables[2], "the two chutes price differently")
	for setting, added in COINS_PER_SETTING.items():
		require(coin_tables[1][setting] == expected_credits(added), f"price setting {setting} does not give {describe_price(added)}: {coin_tables[1][setting]}")
	check_high_score_award(finals)
	resets = sum(reset_pulses(name, run["events"]) for name, run in loaded.items())
	require(resets > 0, "no bank reset is seen")
	return {
		"format": "pinmame-machine-evidence", "version": 1,
		"extractor": {"id": Path(__file__).name, "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": seed["emulator"]["revision"],
			"path": f"runtime-evidence/{MACHINE_ID}/manifest.json", "sha256": seed["manifest_sha256"],
			"license": "Locally generated factual observations; ROM and NVRAM files are not redistributed", "quality": "observed", "attribution": "PinMAME contributors and the curator"},
		"driver_ids": ["countdwn"], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [],
		"recreation_notes": [{"line_start": 1, "line_end": 1, "status": "candidate", "text": text} for text in (
			seed["rom_note"],
			"Credits per coin by the option value S1 + 2*S2 + 4*S3 + 8*S4 for chute 1 and S5 + 2*S6 + 4*S7 + 8*S8 for chute 2: " + "; ".join(f"{value}: {describe_price(added)}" for value, added in COINS_PER_SETTING.items()) + ".",
			f"The four bank resets, solenoids 7 and 8 and lamp outputs 17 and 18, come on {resets} times in the {len(loaded)} runs, every time with lamp 1 on and lamp 2 off for as long as they are recorded on.",
			"Host-written switch states are stimulus. Only the lamps, solenoids and displays that changed afterwards are ROM output.",
		)],
		"runtime": {"game": "countdwn", "rom_archive_sha256": seed["rom_archive_sha256"],
			"emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": seed["emulator"]["sha256"], "built_from_revision": seed["emulator"]["revision"]},
			"raw_runs": raw,
			"command_template": f"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game countdwn --rom-path <working-root>/roms/{MACHINE_ID} --work-dir <new-state-directory> --scenario {SCENARIOS}/countdwn-<scenario>.json --output <working-root>/runtime-evidence/{MACHINE_ID}/<run>/run.json",
			"observations": {"lamp_addresses_seen": sorted(lamps_seen), "display_indices_seen": sorted(displays_seen), "ordered_solenoid_on_sequence": service_sequence,
				"physical_service_solenoid_to_public": {str(number): number for number in service_sequence if number <= 8}, "runs": observed}},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--runtime-root", type=Path, required=True, help="Folder holding one subfolder per retained run")
	parser.add_argument("--check", action="store_true")
	arguments = parser.parse_args()
	payload = canonical_bytes(derive(arguments.runtime_root))
	if arguments.check:
		require(OUTPUT.is_file() and OUTPUT.read_bytes() == payload, "Count-Down compact runtime evidence drift")
	else:
		OUTPUT.parent.mkdir(parents=True, exist_ok=True)
		OUTPUT.write_bytes(payload)
	print("Count-Down runtime evidence verified" if arguments.check else OUTPUT.relative_to(ROOT).as_posix())
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

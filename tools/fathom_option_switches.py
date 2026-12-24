#!/usr/bin/env python3
"""Show that Fathom's program does not use the option switches S14, S15 and S21, which its manual does not name.

The start-up copies the four option-switch banks into RAM at $47 (S1-S8), $48 (S9-S16), $49 (S17-S24) and
$4A (S25-S32). Two independent looks at the two middle bytes, which hold the three switches:

* ``roms``: every instruction of the three ROM sets that names $48 or $49, found by decoding the program at every byte
  alignment, with the bits the following instructions keep (``kept_bits`` of ``frontier_option_switches.py``). Two
  places need more: at $129F the byte pair is the end of a branch, and the coin routine at $19DB saves the
  byte on the stack while it works with the five bits of S9-S13. Both are pinned below.
* ``runs``: one whole three-ball game per option-switch setting, played with ``frontier_dip_harness.py``. A run agrees
  with the reference when each step fires the same solenoids equally often and ends with the same lamps, and player 1's
  display shows the same score. The seven lamps of the auxiliary board's chase are left out: a repeat of the reference
  run catches them at other steps too. So are five that the game starts with as the attract flash left them, and a blank
  or half drawn zero score counts as zero. The runs with the documented switches S16 and S24 turned on are the
  controls: the comparison has to notice them.

An instruction that reached the two bytes through the index register would not be in the first list; the runs cover it for
what the scenario plays. The result is ``tools/seeds/bally/fathom-1981-option-switches.json``. No ROM byte is stored there.

    python tools/fathom_option_switches.py --roms <vpinmame roms> --runs <retained runs> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import by35_auxiliary_lamp_scan as program_roms  # noqa: E402
from frontier_option_switches import DIGITS, LOAD, differences, kept_bits  # noqa: E402

GAME = "fathom-1981"
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / f"{GAME}-option-switches.json"
BANKS = {0x48: 9, 0x49: 17}
IDLE = (14, 15, 21)
# The start-up's copy of the switches: LDAA #$20, LDX #$0047, STAA $88. The first strobe goes out on PIA U10 port A.
COPY_LOOP, COPY_AT = bytes((0x86, 0x20, 0xCE, 0x00, 0x47, 0x97, 0x88)), 0x5BAE
# $129B JSR $1201 and $129E BNE $1274: the pair $D4 $48 at $129F is the branch's operand and the next instruction, ASLA.
BRANCH_AT, BRANCH = 0x129B, bytes((0xBD, 0x12, 0x01, 0x26, 0xD4, 0x48))
# $19D2 LDAA $48, STX $28, LDX $5086, JMP 0,X with $5086 pointing at $19DB: the credits-per-coin routine.
COIN_AT, COIN = 0x19D2, bytes((0x96, 0x48, 0xDF, 0x28, 0xFE, 0x50, 0x86, 0x6E, 0x00))
COIN_ROUTINE = (0x19DB, 0x1A38)
# It pushes the byte, masks the register with $1F and pulls the whole byte again only to leave or to start over.
COIN_ROUTINE_SHA256 = "b7a6568b2390cf74d73945c100d75c243bf005bc91a823db44c8968739f89b25"
COIN_MASK = 0x1F
# The chase of the auxiliary lamp driver runs on its own timer, so two equal runs catch it at different lamps.
CHASE = {65, 66, 81, 82, 97, 98, 113}
# The first ball starts with these as the attract flash left them, on or off; runs with equal switches show both.
LEFT_OVER = {15, 31, 47, 59, 63}
REFERENCE = "none"
CONTROLS = {"control-s16": {16}, "control-s24": {24}}
DEFAULTS = {20, 21}
# Run -> the switches it sets against the defaults of pinned PinMAME (S20 and S21 on, all others off).
RUNS = {"none-again": set(), "s14": {14}, "s15": {15}, "s21": {21}, "s14-s15-s21": {14, 15, 21}}


def load_rom(roms: Path, driver: str) -> tuple[bytearray, list[tuple[int, int]]]:
	memory, ranges = bytearray(0x10000), []
	for start, block in sorted(program_roms.program(roms / f"{driver}.zip", program_roms.GAMES[GAME][driver]).items()):
		memory[start:start + len(block)] = block
		ranges.append((start, start + len(block)))
	return memory, ranges


def reads(memory: bytearray, ranges: list[tuple[int, int]]) -> list[dict]:
	begin, end = COIN_ROUTINE
	if any(bytes(memory[at:at + len(code)]) != code for at, code in ((COPY_AT, COPY_LOOP), (BRANCH_AT, BRANCH), (COIN_AT, COIN))) or memory[0x5086] << 8 | memory[0x5087] != begin:
		raise SystemExit("the start-up copy loop, the branch at $129E or the coin routine is not where this ROM has it")
	if hashlib.sha256(memory[begin:end]).hexdigest() != COIN_ROUTINE_SHA256:
		raise SystemExit("the coin routine differs from the one that was read")
	found = []
	for begin, end in ranges:
		for pc in range(begin, end - 1):
			opcode, operand = memory[pc], memory[pc + 1]
			direct, extended = opcode >> 4 in (9, 0xD), opcode >> 4 in (7, 0xB, 0xF)
			wide = opcode & 15 in (0xC, 0xE) and opcode >= 0x90  # the 16-bit loads and compares read the next byte too
			named = operand if direct else memory[pc + 2] if extended and operand == 0 and pc + 2 < end else None
			if named is None or not (named in BANKS or wide and named + 1 in BANKS) or pc == BRANCH_AT + 4:
				continue
			if not direct or opcode not in LOAD:
				raise SystemExit(f"${pc:04X}: opcode ${opcode:02X} reaches ${named:02X} in a way this tool does not read")
			mask, first = COIN_MASK if pc == COIN_AT else kept_bits(memory, pc + 2, LOAD[opcode]), BANKS[named]
			found.append({"address": f"${pc:04X}", "bank_byte": f"${named:02X}", "mask": f"0x{mask:02X}", "switches": [first + bit for bit in range(8) if mask >> bit & 1]})
	return found


def read_run(path: Path) -> dict:
	content = path.read_bytes()
	run = json.loads(content)
	if run["failure"]:
		raise SystemExit(f"{path}: the run failed")
	steps = [
		{
			"label": step["label"],
			"solenoids": {item["number"]: item["states"] for item in step["transitions"]["solenoids"]},
			"lamps": set(snapshot["active_lamps"]) - CHASE - LEFT_OVER,
			"cycling": {item["number"] for item in step["transitions"]["lamps"] if len(item["states"]) > 2},
		}
		for step, snapshot in zip(run["steps"], run["snapshots"][1:], strict=True)
	]
	# The score blinks and is redrawn while it counts, so a step's score is the number player 1's display held longest in it.
	shown = [(event["time_s"], "".join(DIGITS.get(value & 0x7F, " ") for value in event["segments"]).strip()) for event in run["events"] if event["event"] == "display" and event["index"] == 0]
	for step, before, after in zip(steps, run["snapshots"], run["snapshots"][1:]):
		held: dict[str, float] = {}
		for (start, text), (end, _) in zip(shown, [*shown[1:], (after["time_s"], "")]):
			if text.isdigit():
				held[text] = held.get(text, 0.0) + max(0.0, min(end, after["time_s"]) - max(start, before["time_s"]))
		step["score"] = (max(held, key=held.get) if any(held.values()) else "").lstrip("0") or "0"
	banks = run["option_switch_banks"]["set"]
	return {
		"sha256": hashlib.sha256(content).hexdigest(), "steps": steps,
		"on": {8 * int(bank) + bit + 1 for bank, value in banks.items() for bit in range(8) if value >> bit & 1},
	}


def build(roms: Path, runs: Path) -> dict:
	programs = {}
	for driver in program_roms.GAMES[GAME]:
		found = reads(*load_rom(roms, driver))
		tested = sorted({number for item in found for number in item["switches"]})
		programs[driver] = {"reads": found, "tested": tested, "never_tested": [n for n in range(9, 25) if n not in tested]}
		if not set(IDLE) <= set(programs[driver]["never_tested"]):
			raise SystemExit(f"{driver}: the program tests one of the switches {IDLE}")
	changes = {REFERENCE: set(), **RUNS, **CONTROLS}
	loaded = {name: read_run(runs / name / "run.json") for name in changes}
	summary = {}
	for name, run in loaded.items():
		if run["on"] != DEFAULTS ^ changes[name]:
			raise SystemExit(f"{name}: the switches on were {sorted(run['on'])}")
		entry = {"run_sha256": run["sha256"], "switches_on": sorted(run["on"]), "final_score": run["steps"][-1]["score"]}
		if name != REFERENCE:
			entry["differences"] = differences(loaded[REFERENCE], run)
			if any(entry["differences"].values()) != (name in CONTROLS):
				raise SystemExit(f"{name}: {entry['differences']}")
		summary[name] = entry
	return {"format": "pinmame-option-switch-use", "machine_id": "bally.fathom.1981", "roms": programs, "runs": summary, "version": 1}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--roms", type=Path, required=True)
	parser.add_argument("--runs", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	payload = (json.dumps(build(args.roms, args.runs), indent=1, sort_keys=True) + "\n").encode("utf-8")
	if args.check:
		if not SEED_PATH.exists() or SEED_PATH.read_bytes() != payload:
			print("option-switch evidence drifts", file=sys.stderr)
			return 1
		print("option-switch evidence matches the ROM archives and the retained runs")
		return 0
	SEED_PATH.write_bytes(payload)
	print(f"wrote {SEED_PATH.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

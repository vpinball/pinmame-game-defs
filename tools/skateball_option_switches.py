#!/usr/bin/env python3
"""Show that Skateball's program does not use the option switches S6, S21, S22 and S29, which its manual does not name.

The start-up copies the four option-switch banks into RAM at $44 (S1-S8), $45 (S9-S16), $46 (S17-S24) and
$47 (S25-S32). Two independent looks at those bytes:

* ``roms``: every instruction of the three ROM sets that names one of the four bytes, found by decoding the program at
  every byte alignment, with the bits the following instructions keep (``kept_bits`` of ``frontier_option_switches.py``).
  Four places need more than that function follows. They were read by hand and are pinned below, with the
  code around them: the test of S7 at $1568, the test of S8 at $5786, the coin routine that takes the low five
  bits of $44 and $45, and a byte pair at $5CA9 that belongs to two other instructions.
* ``runs``: whole three-ball games played with ``frontier_dip_harness.py``, which sets the switches before the
  program reads them, all with ``tools/harness-scenarios/by35/skatebll-option-switches.json``. A run is compared
  with the reference when each step fires the same solenoids equally often and ends with the same lamps, and player 1's
  display shows the same score. The awards of the top and middle banks depend on the lamp that flashes when the target
  falls, so the scenario waits for a named lamp before those hits. Those nine lamps move on by a timer, so two runs
  with equal switches catch them at different places; they are left out of the comparison. The runs with the documented switches S7, S24 and
  S30 turned on are the controls: the comparison has to notice them.

The first look does not cover a read through an index register or the stack, and the second covers only what the
scenario plays. The result is ``tools/seeds/bally/skateball-1980-option-switches.json``. No ROM byte is stored there.

    python tools/skateball_option_switches.py --roms <vpinmame roms> --runs <retained runs> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from frontier_option_switches import DIGITS, LOAD, differences, kept_bits  # noqa: E402

SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "skateball-1980-option-switches.json"
# driver -> (archive SHA-256, ((member, CRC32, ((file offset, CPU address, length), ...)), ...)), as pinned by35.h maps them.
ROMS = {
	"skatebll": ("c6ff7304c36a862b2974860645435b2a9785038e8b297e70a546aa85af45b4f5", (
		("823-24_1.716", 0x46E797D1, ((0, 0x1000, 0x800),)),
		("823-25_2.716", 0x960CB8C3, ((0, 0x5000, 0x800),)),
		("720-40_6.732", 0xD7AAAA03, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
	"skatebla": ("7c76b6b5362574ea88f04998bb9739769b3cb4663bc31750496bfb2724744760", (
		("skat2732.u2", 0x448BF439, ((0, 0x1000, 0x800), (0x800, 0x5000, 0x800))),
		("7406fn.u6", 0x43A5F459, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
	"skateblb": ("b6fa35d9b27d94de00c6171fad705827f36b1afc67bb1a4dad15dbe596e47fb3", (
		("skate02.u2", 0x91607E8A, ((0, 0x1000, 0x800), (0x800, 0x5000, 0x800))),
		("skate02.u6", 0xB93E27C7, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
}
BANKS = {0x44: 1, 0x45: 9, 0x46: 17, 0x47: 25}
IDLE = (6, 21, 22, 29)
# The start-up's copy of the switches: LDAA #$20, LDX #$0044, STAA $88. The first strobe goes out on PIA U10 port A.
COPY_LOOP = bytes.fromhex("8620CE00449788")
# Read address -> (mask, ((address, code), ...)). A mask of None marks a byte pair that is no instruction.
READ_BY_HAND = {
	# LDAA $44, ASLA, BPL to an RTS, else JMP $5187, which loads the register. Both callers load it after the call.
	0x1568: (0x40, ((0x1567, "399644482AFA7E5187"), (0x5187, "9656"), (0x1501, "8D65B60274"), (0x1587, "8DDF9649"))),
	# LDAB $44, BPL. Nothing uses the register again before the return, and the caller clears it.
	0x5786: (0x80, ((0x5786, "D6442A057A005220028A80"), (0x5791, "B70209A603B70206A604B70205A6059754A606B70277A6078A40B7020EA60884C09755A60985102608F60204C47FF70204B702024444444439"), (0x109B, "BD57755F"))),
	# LDAA $44, BRA; LDAA $45; STX $28, LDX $5075, JMP 0,X with $5075 pointing at $18A0: the credits-per-coin routine.
	0x188B: (0x1F, ((0x188B, "9644200A"), (0x1897, "9645DF28FE50756E00"), (0x5075, "18A0"))),
	0x1897: (0x1F, ((0x1897, "9645DF28FE50756E00"), (0x5075, "18A0"))),
	# LDAA 0,X, BSR $5C40, LSRA: the pair is the branch's operand and the next instruction.
	0x5CA9: (None, ((0x5CA4, "C608A6008D9644"),)),
}
# The coin routine pushes the byte, masks the register with $1F and pulls the whole byte again only to leave or to start over.
COIN_ROUTINE, COIN_ROUTINE_SHA256 = (0x18A0, 0x18FB), "3f31ed03c2b25828f107db166c5a35ce5cf159a97f8e66d663915751a4db2917"
# The top bank's arrows and the middle bank's arrows and values: one or two of them are lit and move on by a timer all the time.
ROVING = {10, 26, 42, 30, 31, 46, 47, 62, 63}
REFERENCE = "none"
CONTROLS = {"control-s7": {7}, "control-s24": {24}, "control-s30": {30}}
DEFAULTS = {20, 21}
# Run -> the switches it sets against the defaults of pinned PinMAME (S20 and S21 on, all others off).
RUNS = {"none-again": set(), "s6": {6}, "s21": {21}, "s22": {22}, "s29": {29}, "s6-s21-s22-s29": {6, 21, 22, 29}}


def load_rom(roms: Path, driver: str) -> tuple[bytearray, list[tuple[int, int]]]:
	archive_sha, members = ROMS[driver]
	path = roms / f"{driver}.zip"
	if hashlib.sha256(path.read_bytes()).hexdigest() != archive_sha:
		raise SystemExit(f"{path} is not the pinned archive")
	memory, ranges = bytearray(0x10000), []
	with zipfile.ZipFile(path) as archive:
		for name, crc, parts in members:
			if archive.getinfo(name).CRC != crc:
				raise SystemExit(f"{driver}: {name} has another CRC than the driver loads")
			data = archive.read(name)
			for offset, address, length in parts:
				memory[address:address + length] = data[offset:offset + length]
				ranges.append((address, address + length))
	return memory, ranges


def reads(memory: bytearray, ranges: list[tuple[int, int]]) -> list[dict]:
	if sum(memory[begin:end].count(COPY_LOOP) for begin, end in ranges) != 1:
		raise SystemExit("the start-up copy loop is not in this ROM once")
	begin, end = COIN_ROUTINE
	if hashlib.sha256(memory[begin:end]).hexdigest() != COIN_ROUTINE_SHA256:
		raise SystemExit("the coin routine differs from the one that was read")
	for _, pinned in READ_BY_HAND.values():
		for at, code in pinned:
			if bytes(memory[at:at + len(code) // 2]) != bytes.fromhex(code):
				raise SystemExit(f"${at:04X}: the code differs from the one that was read")
	found = []
	for begin, end in ranges:
		for pc in range(begin, end - 1):
			opcode, operand = memory[pc], memory[pc + 1]
			direct, extended = opcode >> 4 in (9, 0xD), opcode >> 4 in (7, 0xB, 0xF)
			wide = opcode & 15 in (0xC, 0xE) and opcode >= 0x90  # the 16-bit loads and compares read the next byte too
			named = operand if direct else memory[pc + 2] if extended and operand == 0 and pc + 2 < end else None
			if named is None or not (named in BANKS or wide and named + 1 in BANKS):
				continue
			mask = READ_BY_HAND[pc][0] if pc in READ_BY_HAND else -1
			if mask is None:
				continue
			if not direct or opcode not in LOAD:
				raise SystemExit(f"${pc:04X}: opcode ${opcode:02X} reaches ${named:02X} in a way this tool does not read")
			if mask < 0:
				mask = kept_bits(memory, pc + 2, LOAD[opcode])
			found.append({"address": f"${pc:04X}", "bank_byte": f"${named:02X}", "mask": f"0x{mask:02X}", "switches": [BANKS[named] + bit for bit in range(8) if mask >> bit & 1]})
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
			"lamps": set(snapshot["active_lamps"]) - ROVING,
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
	for driver in ROMS:
		found = reads(*load_rom(roms, driver))
		tested = sorted({number for item in found for number in item["switches"]})
		programs[driver] = {"archive_sha256": ROMS[driver][0], "reads": found, "tested": tested, "never_tested": [n for n in range(1, 33) if n not in tested]}
		if programs[driver]["never_tested"] != list(IDLE):
			raise SystemExit(f"{driver}: the program does not test {programs[driver]['never_tested']}, expected {IDLE}")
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
	return {"format": "pinmame-option-switch-use", "machine_id": "bally.skateball.1980", "roms": programs, "runs": summary, "version": 1}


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

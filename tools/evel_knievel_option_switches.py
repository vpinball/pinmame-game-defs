#!/usr/bin/env python3
"""Find every option-switch bit Evel Knievel's ROMs test, from the authorized ROM archives.

The manual describes no function for S7. The program settles it: ``eight_ball_option_switches.py`` explains
the method, and its functions do the work here, because Evel Knievel shares its U6 ROM with Eight Ball in
both sets. Two things differ in this game's U2, and both are given below: the jump tables of its awards, and
the way it tests one loaded byte bit by bit. ``kept_bits`` therefore follows a load through both sides of
every branch until the register is loaded again.

The result is ``tools/seeds/bally/evel-knievel-1977-option-switch-reads.json``. No ROM byte is stored there.

    python tools/evel_knievel_option_switches.py --roms <vpinmame roms> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import eight_ball_option_switches as program  # noqa: E402

SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "evel-knievel-1977-option-switch-reads.json"
# driver -> (archive SHA-256, ((member, CRC32, ((file offset, CPU address, length), ...)), ...)), as pinned by35.h maps them.
ROMS = {
	"evelknie": ("966f0209859f1ed095c8f9b15b126adc3d816c41e8e9e6e2fadde595cb2c18fe", (
		("722-17_2.716", 0xB6D9A3FA, ((0, 0x1000, 0x800),)),
		("720-20_6.716", 0x0C17AA4D, ((0, 0x1800, 0x800),)),
	)),
	"evelknib": ("4bb41947e4f7ec46cf93ebc3aa623a00f636fab55b7b5131c695ef6eabe39ed5", (
		("evel2732.u2", 0xD17B6869, ((0, 0x1000, 0x800), (0x800, 0x5000, 0x800))),
		("72132fn.u6", 0xDAD6FDF1, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
}
# $1537 shifts an award setting down to 0-3, steps the index register two bytes for each and loads the entry at $154A.
# Its five callers point it at five tables of four entries each.
AWARD_LOAD = 0x154A
AWARD_TABLES = tuple((base, 4) for base in range(0x14EA, 0x1512, 8))
# How the next instructions treat a register that holds an option byte, by opcode.
LEFT, RIGHT, SIGN, MASKED = {0x48: "A", 0x58: "B"}, {0x44: "A", 0x54: "B"}, {0x2A, 0x2B}, {0x84: "A", 0xC4: "B"}
# Loads and clears that put another value into the register, and instructions that touch neither register's value.
REPLACED = {"A": {0x86, 0x96, 0xA6, 0xB6, 0x4F, 0x32, 0x17}, "B": {0xC6, 0xD6, 0xE6, 0xF6, 0x5F, 0x33, 0x16}}
NEUTRAL = {0x01, 0x08, 0x09, 0x0C, 0x0D, 0x0E, 0x0F, 0xCE, 0xDE, 0xEE, 0xFE, 0xDF, 0xFF, 0x7F, 0x6F}
BRA, JMP, BSR, JSR, RTS, TEST = 0x20, 0x7E, 0x8D, 0xBD, 0x39, {0x4D: "A", 0x5D: "B"}


def kept_bits(memory: bytearray, pc: int, register: str) -> int | None:
	"""Every bit of the loaded byte a path keeps or tests before the register is loaded again, or None when a path does something else with it.

	A sign test keeps one bit and leaves the rest in the register, so both branches are followed on; a mask or a test for zero ends a path.
	"""
	kept, seen, work = 0, set(), [(pc, 0, ())]
	while work:
		state = pc, shift, calls = work.pop()
		if state in seen:
			continue
		seen.add(state)
		opcode, operand = memory[pc], memory[pc + 1]
		following, relative = pc + program.IndexRange.length(opcode), pc + 2 + (operand - 256 if operand > 127 else operand)
		extended = operand << 8 | memory[pc + 2]
		left = 0xFF << -shift & 0xFF if shift < 0 else 0xFF >> shift  # the bits still in the register
		if opcode in REPLACED[register]:
			continue
		if LEFT.get(opcode) == register or RIGHT.get(opcode) == register:
			# The chute decoder reads the bit a right shift drops from the carry.
			if RIGHT.get(opcode) == register and shift == 0 and MASKED.get(memory[following]) == register:
				kept |= 1
			work.append((following, shift + (1 if LEFT.get(opcode) == register else -1), calls))
		elif opcode in SIGN:
			kept |= 0x80 >> shift if shift >= 0 else 0
			work += [(relative, shift, calls), (following, shift, calls)]
		elif MASKED.get(opcode) == register:
			kept |= (operand << -shift if shift < 0 else operand >> shift) & left
		elif TEST.get(opcode) == register:
			kept |= left
		elif opcode in (BRA, JMP):
			work.append((relative if opcode == BRA else extended, shift, calls))
		elif opcode in (BSR, JSR) and len(calls) < 8:
			work.append((relative if opcode == BSR else extended, shift, (*calls, following)))
		elif opcode == RTS and calls:
			work.append((calls[-1], shift, calls[:-1]))
		elif opcode in NEUTRAL or opcode in REPLACED["B" if register == "A" else "A"] - {0x16, 0x17}:
			work.append((following, shift, calls))
		else:
			return None
	return kept


def build(roms: Path) -> dict:
	held = program.ROMS, program.TABLES, program.kept_bits
	# $1AF4 is in the shared U6; the other table in the Eight Ball tool belongs to that game's U2.
	program.ROMS, program.TABLES, program.kept_bits = ROMS, {0x1AF4: held[1][0x1AF4], AWARD_LOAD: AWARD_TABLES}, kept_bits
	try:
		result = {}
		for driver in ROMS:
			memory, ranges = program.load_rom(roms, driver)
			found = program.reads(memory, ranges)
			tested = sorted({number for item in found for number in item["switches"]})
			result[driver] = {
				"archive_sha256": ROMS[driver][0], "indexed": program.indexed_reads(memory, ranges), "reads": found,
				"tested": tested, "never_tested": [n for n in range(1, 33) if n not in tested],
			}
	finally:
		program.ROMS, program.TABLES, program.kept_bits = held
	return {
		"format": "pinmame-option-switch-reads",
		"machine_id": "bally.evel-knievel.1977",
		"note": (
			"Every load of the four RAM bytes the ROM's start-up copies the option-switch banks into, found by decoding the program at every byte alignment, with the bits the following instructions keep. "
			"No other instruction names those bytes. Under indexed, every path from the vectors was followed with the index register bounded: apart from the self-test's check of the memory, which runs before the copy, no indexed read reaches those bytes. "
			"The listed ranges are the indexed reads below $0100 and include both bytes of a 16-bit read. "
			"One call leaves the program for an address where no ROM is fitted, and only when S33 is pressed during the first four self-tests. The manual uses S33 only in the bookkeeping entries, so this is no documented operation of the machine, and nothing is claimed about what a processor does from there."
		),
		"roms": result,
		"version": 1,
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--roms", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	payload = (json.dumps(build(args.roms), indent=1, sort_keys=True) + "\n").encode("utf-8")
	if args.check:
		if not SEED_PATH.exists() or SEED_PATH.read_bytes() != payload:
			print("option-switch reads drift", file=sys.stderr)
			return 1
		print("option-switch reads match the ROM archives")
		return 0
	SEED_PATH.write_bytes(payload)
	print(f"wrote {SEED_PATH.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

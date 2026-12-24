#!/usr/bin/env python3
"""Find every option-switch bit Mata Hari's factory program tests, from the authorized ROM archives.

The manual describes no function for S22. ``eight_ball_option_switches.py`` explains the method, and its
functions do the work here, because the factory set and Oliver's credit-floor set carry the U6 program that
Eight Ball shares. Only the jump table of this game's U2 is given below. The three later programs replace U6
as well and cannot be decoded by that method, so they are left to their reviewed read paths and to the runs.

The result is ``tools/seeds/bally/mata-hari-1977-option-switch-reads.json``. No ROM byte is stored there.

    python tools/mata_hari_option_switches.py --roms <vpinmame roms> [--check]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import eight_ball_option_switches as program  # noqa: E402

SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "mata-hari-1977-option-switch-reads.json"
# driver -> (archive SHA-256, ((member, CRC32, ((file offset, CPU address, length), ...)), ...)), as pinned by35.h maps them.
ROMS = {
	"matahari": ("93c96382262c7624bbde461f5f3f59d5be9c876f9f0804a0fb7ee2d139259f8d", (
		("725-21_2.716", 0x63ACD9B0, ((0, 0x1000, 0x800),)),
		("720-20_6.716", 0x0C17AA4D, ((0, 0x1800, 0x800),)),
	)),
	"mataharb": ("3f287eb0b89055537f8689a780d87fc9d34dd47cbfd9bc1faf1451725f1d52ad", (
		("mata2732.u2", 0x8D2DB062, ((0, 0x1000, 0x800), (0x800, 0x5000, 0x800))),
		("72132fn.u6", 0xDAD6FDF1, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
}
# $159A shifts an award setting down to 0-3, steps the index register two bytes for each and loads the entry at $15AC.
# Its four callers point it at four tables of four entries each.
AWARD_LOAD = 0x15AC
AWARD_TABLES = ((0x12F2, 4), (0x1300, 4), (0x1308, 4), (0x13CC, 4))


def build(roms: Path) -> dict:
	held = program.ROMS, program.TABLES
	program.ROMS, program.TABLES = ROMS, {0x1AF4: held[1][0x1AF4], AWARD_LOAD: AWARD_TABLES}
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
		program.ROMS, program.TABLES = held
	return {
		"format": "pinmame-option-switch-reads",
		"machine_id": "bally.mata-hari.1977",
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

"""What drives public solenoids 35 and 36 on GoldenEye: the ROM's stores to the I/O board's aux. output latch and strobe port.

The record lists every place in the CPU ROM that stores to $2006, the latch behind the aux. outputs, or to $200B, the port with its
strobes, and says what the code there does. It holds file offsets only, never ROM bytes.

	python tools/goldeneye_aux_latch.py <PinMAME ROM directory> --write
	python tools/goldeneye_aux_latch.py <PinMAME ROM directory> --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "tools/seeds/sega/goldeneye-1996-aux-latch.json"
MEMBER, SHA256 = "bondcpu.404", "20b66e6fa8434f9ed3873299fa8890252e05a0049c4b76bf18cb605bde2c4768"
LATCH, STROBES = 0x2006, 0x200B
# 6809 opcodes that store to, or modify, an extended address, and those that load an index register with a constant.
STORES = {0xB7: "STA", 0xF7: "STB", 0xBF: "STX", 0xFF: "STU", 0xFD: "STD", 0x7F: "CLR", 0x73: "COM", 0x7C: "INC", 0x7A: "DEC", 0x70: "NEG", 0x74: "LSR", 0x76: "ROR", 0x77: "ASR", 0x78: "ASL", 0x79: "ROL"}
POINTER_LOADS = {0x8E: "LDX", 0xCE: "LDU"}
WORD_STORES = {0xBF: "STX", 0xFF: "STU", 0xFD: "STD"}
REACH = 0x20
READING = {
	"0x07409": "the routine that prints: it waits until bit 0 of $2007 is clear, puts one character on the latch and pulses bit 3 of $200B",
	"0x193a3": "start-up: it puts 0 on the latch",
	"0x1a56b": "the periodic update: it starts from 0, adds 2 while the timer at $0121 runs and 1 while the timer at $0120 runs, so bits 2 to 7 are always 0",
}
# Constants near $2006 that an index register load would hold, if these places are such loads at all.
POINTER_READING = {
	"0x1913f": "start-up: $2000 only counts a delay",
	"0x19177": "start-up: $1FFE is the end of the RAM that it clears",
	"0x1a81f": "inside a table",
	"0x1be1b": "no load: the end of a call and a branch",
	"0x1cda9": "no load: the end of a call and a branch",
}
STROBE_READING = {
	"the routine that prints pulses bit 7 once when it starts, and bit 3 for every character": ["0x073d1", "0x073d6", "0x0740e", "0x07413"],
	"start-up, the periodic update and the G.I. relay code write bit 7 as 1": ["0x18ddf", "0x193ab", "0x1a2b8", "0x1a54d", "0x1a572", "0x1f1fe", "0x1f5e9", "0x1f5fd"],
	"no code calls or jumps to the short routine at this place": ["0x1f602"],
}


def find(data: bytes, opcodes: dict[int, str], low: int, high: int) -> list[str]:
	return [f"{at:#07x}" for at in range(len(data) - 2) if data[at] in opcodes and low <= int.from_bytes(data[at + 1:at + 3], "big") <= high]


def build(roms: Path) -> dict[str, object]:
	with zipfile.ZipFile(roms / "gldneye.zip") as archive:
		data = archive.read(MEMBER)
	if hashlib.sha256(data).hexdigest() != SHA256:
		raise ValueError(f"{MEMBER} is not the image that was read")
	pointers = find(data, POINTER_LOADS, LATCH - REACH, LATCH + REACH)
	latch, strobes = find(data, STORES, LATCH, LATCH), find(data, STORES, STROBES, STROBES)
	if latch != sorted(READING) or strobes != sorted(at for places in STROBE_READING.values() for at in places):
		raise ValueError(f"the stores differ from those that were read: {latch}, {strobes}")
	if pointers != sorted(POINTER_READING) or find(data, WORD_STORES, LATCH - 1, LATCH - 1):
		raise ValueError(f"another way to the latch turned up: {pointers}")
	return {
		"format": "goldeneye-aux-latch", "version": 1, "driver": "gldneye", "member": MEMBER, "sha256": SHA256, "offsets": "of the file",
		"latch_stores": READING, "strobe_port_stores": STROBE_READING,
		"word_stores_to_2005": [], "pointer_loads_near_2006": POINTER_READING,
	}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("roms", type=Path)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	arguments = parser.parse_args()
	payload = (json.dumps(build(arguments.roms), indent=2, sort_keys=True) + "\n").encode()
	if arguments.write:
		OUTPUT.write_bytes(payload)
	elif OUTPUT.read_bytes() != payload:
		raise SystemExit("GoldenEye aux. latch record drifted from the ROM")
	print("GoldenEye aux. latch record matches the ROM.")


if __name__ == "__main__":
	main()

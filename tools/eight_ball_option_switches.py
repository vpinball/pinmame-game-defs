#!/usr/bin/env python3
"""Find every option-switch bit Eight Ball's ROMs test, from the authorized ROM archives.

The manual describes no function for S14, S15 or S29. The game ROM settles them: its start-up copies
the four option-switch banks into RAM at $4D (S1-S8), $4E (S9-S16), $4F (S17-S24) and $50 (S25-S32),
and the program can consult a switch in two ways, both covered here:

* An instruction that names one of those bytes. The tool decodes the 6800 code at every byte
  alignment, so no jump table can hide one, and lists each with the bits the following instructions keep.
* A load through the index register. The tool follows every path from the reset, interrupt and
  self-test vectors, with every call in its own context, and bounds the index register at each indexed
  instruction, counting both bytes of the 16-bit loads and compares. It refuses a jump it cannot resolve
  and an indexed read that could reach the four bytes after the start-up has filled them.

One call leaves the program: ``EXTERNAL_CALLS`` says when. The claim covers the machine's documented operation;
it does not cover what a processor does after that call.

The result is ``tools/seeds/bally/eight-ball-1977-option-switch-reads.json``. No ROM byte is stored there.

    python tools/eight_ball_option_switches.py --roms <vpinmame roms> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "eight-ball-1977-option-switch-reads.json"
# driver -> (archive SHA-256, ((member, CRC32, ((file offset, CPU address, length), ...)), ...)), as pinned by35.h maps them.
ROMS = {
	"eightbll": ("740047c1c30b9f65a69b60137a1841372c3677e9332f05033bc2bf7bf42810ac", (
		("723-20_2.716", 0x33559E7B, ((0, 0x1000, 0x800),)),
		("720-20_6.716", 0x0C17AA4D, ((0, 0x1800, 0x800),)),
	)),
	"eightblb": ("9f9bd645b8bb34d22326eb12dc6919df7b671d2947ca07b961e469cd91068bb6", (
		("8bal2732.u2", 0xDA2DA9A5, ((0, 0x1000, 0x800), (0x800, 0x5000, 0x800))),
		("72132fn.u6", 0xDAD6FDF1, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
}
BANKS = {0x4D: 1, 0x4E: 9, 0x4F: 17, 0x50: 25}
# The instructions the two landmarks below are written in: opcode and operand length.
INSTRUCTIONS = {"LDAA #": (0x86, 1), "LDAA": (0x96, 1), "STAA": (0x97, 1), "LDX #": (0xCE, 2), "LDX": (0xDE, 1), "BEQ +": (0x27, 1), "JSR X+": (0xAD, 1)}


def assembled(*program: tuple[str, int]) -> bytes:
	return b"".join(bytes([INSTRUCTIONS[name][0]]) + operand.to_bytes(INSTRUCTIONS[name][1], "big") for name, operand in program)


# The start-up's copy of the option switches: strobe $20 first, the first bank's byte as the target, the strobe out on PIA 0 port A.
COPY_LOOP = assembled(("LDAA #", 0x20), ("LDX #", min(BANKS)), ("STAA", 0x88))
LOAD = {0x96: "A", 0xD6: "B"}
AND = {0x84: "A", 0xC4: "B"}
SHIFT_LEFT = {0x48: "A", 0x58: "B"}
SHIFT_RIGHT = {0x44: "A", 0x54: "B"}
# Every other instruction that could reach a direct-page byte: arithmetic, compares, stores, bit tests.
OTHER_DIRECT = {o for o in range(0x90, 0xE0) if (o >> 4) in (0x9, 0xD)} - set(LOAD)
# The 16-bit loads and compares (CPX, LDS, LDX) also read the byte after the one they name.
WIDE_DIRECT, WIDE_EXTENDED, WIDE_INDEXED = {0x9C, 0x9E, 0xDE}, {0xBC, 0xBE, 0xFE}, {0xAC, 0xAE, 0xAF, 0xEE, 0xEF}
EXTENDED = {o for o in range(0x70, 0x80)} | {o for o in range(0xB0, 0xC0)} | {o for o in range(0xF0, 0x100)}


def load_rom(roms: Path, driver: str) -> tuple[bytearray, list[tuple[int, int]]]:
	archive_sha, members = ROMS[driver]
	path = roms / f"{driver}.zip"
	if hashlib.sha256(path.read_bytes()).hexdigest() != archive_sha:
		raise SystemExit(f"{path} is not the pinned archive")
	memory, ranges = bytearray(0x8000), []
	with zipfile.ZipFile(path) as archive:
		for name, crc, parts in members:
			if archive.getinfo(name).CRC != crc:
				raise SystemExit(f"{driver}: {name} has another CRC than the driver loads")
			data = archive.read(name)
			for offset, address, length in parts:
				memory[address:address + length] = data[offset:offset + length]
				ranges.append((address, address + length))
	return memory, ranges


def kept_bits(memory: bytearray, pc: int, register: str) -> int | None:
	"""The bits of the loaded byte the next instructions keep, or None when the pattern is not one this reads."""
	shift = 0
	for _ in range(6):
		opcode, operand = memory[pc], memory[pc + 1]
		if opcode == 0x20:  # BRA
			pc += 2 + (operand - 256 if operand > 127 else operand)
		elif opcode in (0xC6, 0x86) and register != ("B" if opcode == 0xC6 else "A"):  # an immediate into the other register
			pc += 2
		elif SHIFT_LEFT.get(opcode) == register:
			shift += 1
			pc += 1
		elif SHIFT_RIGHT.get(opcode) == register:
			shift -= 1
			pc += 1
		elif opcode in (0x2A, 0x2B):  # BPL, BMI: the sign bit
			return 0x80 >> shift
		elif AND.get(opcode) == register:
			mask = operand << -shift if shift < 0 else operand >> shift
			# After LSR the dropped bit 0 is in the carry, which AND leaves alone for the chute decoder.
			return mask | (1 if shift < 0 else 0)
		else:
			return None
	return None


def reads(memory: bytearray, ranges: list[tuple[int, int]]) -> list[dict]:
	found, copies = [], []
	for begin, end in ranges:
		for pc in range(begin, end - 1):
			opcode, operand = memory[pc], memory[pc + 1]
			if bytes(memory[pc:pc + len(COPY_LOOP)]) == COPY_LOOP:
				copies.append(pc)
			if operand in BANKS and opcode in LOAD:
				mask = kept_bits(memory, pc + 2, LOAD[opcode])
				if mask is None:
					raise SystemExit(f"${pc:04X}: a load of ${operand:02X} whose use this tool cannot read")
				first = BANKS[operand]
				found.append({"address": f"${pc:04X}", "bank_byte": f"${operand:02X}", "mask": f"0x{mask:02X}", "switches": [first + bit for bit in range(8) if mask >> bit & 1]})
			elif operand in BANKS and opcode in OTHER_DIRECT:
				raise SystemExit(f"${pc:04X}: another direct access to ${operand:02X}")
			elif opcode in WIDE_DIRECT and operand + 1 in BANKS:
				raise SystemExit(f"${pc:04X}: a 16-bit access to ${operand:02X} and ${operand + 1:02X}")
			elif opcode in WIDE_EXTENDED and pc + 2 < end and operand == 0 and memory[pc + 2] + 1 in BANKS:
				raise SystemExit(f"${pc:04X}: an extended 16-bit access to ${memory[pc + 2]:02X} and ${memory[pc + 2] + 1:02X}")
			elif opcode in EXTENDED and pc + 2 < end and operand == 0 and memory[pc + 2] in BANKS:
				raise SystemExit(f"${pc:04X}: an extended access to ${memory[pc + 2]:02X}")
	# The free play U2 repeats part of the program in its upper half, the loop included.
	if 0x1A81 not in copies:
		raise SystemExit("the start-up copy loop is not where this ROM has it")
	return found


VECTORS = {"interrupt": 0x1FF8, "software interrupt": 0x1FFA, "S33 button": 0x1FFC, "reset": 0x1FFE}
# Loops that walk a pointer table, at the instruction that loads the entry: (first entry, entries).
# $1AF4 shifts a non-zero byte left until a bit falls out, so it steps at most seven times past each column's first entry.
# $136E steps by $12, which $1301 keeps at 6 or less, or by the two bits $1543 masks and $135C shifts down.
TABLES = {0x1AF4: tuple((base, 8) for base in range(0x1401, 0x1451, 0x10)), 0x136E: ((0x1310, 7), (0x17F3, 4))}
RAM_CLEARED = 0x1A7D  # the first instruction after the loop that clears $01-$7F
# The self-test reads page zero back before the start-up copies the switches into it.
BEFORE_COPY = {0x19B6}
# The button S33 on the MPU raises the non-maskable interrupt, which sets the flag $27; the wait loop at $1B80 then calls the routine
# $2B points to. In the bookkeeping entries that is $1C53, which clears the entry. In the lamp, display, solenoid and switch tests
# before them it is $2000, one byte past the ROM, where neither set has a program: pressing S33 there, which the manual never asks for,
# ends the program. The pinned PinMAME steps over blank bytes to the next ROM and enters the interrupt routine, whose return finds no
# interrupt on the stack, or the free play U2's upper half; neither is an operation of the machine, so neither is followed. The ROM
# instructions after the call are followed all the same.
EXTERNAL_CALLS = {0x1B88: 0x2000}
S33_GATE = 0x1B82, assembled(("LDAA", 0x27), ("BEQ +", 4), ("LDX", 0x2B), ("JSR X+", 0))  # the flag, past the call when clear, the pointer, the call
ANY = (0, 0xFFFF)


def join(a, b):
	"""The union of two index values: a set while it stays small, then the enclosing range."""
	if a is None or b is None:
		return b if a is None else a
	if isinstance(a, frozenset) and isinstance(b, frozenset) and len(a | b) <= 40:
		return a | b
	(low_a, high_a), (low_b, high_b) = span(a), span(b)
	return min(low_a, low_b), max(high_a, high_b)


def span(value) -> tuple[int, int]:
	return (min(value), max(value)) if isinstance(value, frozenset) else value


def moved(value, offset: int):
	if isinstance(value, frozenset):
		return frozenset((item + offset) & 0xFFFF for item in value)
	return value if value == ANY else (max(value[0] + offset, 0), min(value[1] + offset, 0xFFFF))


def split(value, constant: int):
	"""The part of a value that differs from a constant and the part that equals it, None where there is none."""
	low, high = span(value)
	if isinstance(value, frozenset):
		return value - {constant} or None, frozenset({constant}) if constant in value else None
	unequal = None if low == high == constant else (low + (low == constant), high - (high == constant))
	return unequal, frozenset({constant}) if low <= constant <= high else None


class IndexRange:
	"""Bounds the index register at every indexed instruction the program can reach.

	Ranges only widen, to the constants the program compares the register with, and otherwise to the end of memory, so a bound
	is never too small. An increasing pointer is taken not to wrap past $FFFF. Pointers saved in page zero are followed too.
	"""

	def __init__(self, memory: bytearray, ranges: list[tuple[int, int]]):
		self.memory, self.ranges = memory, ranges
		words = [(pc, memory[pc + 1] << 8 | memory[pc + 2]) for begin, end in ranges for pc in range(begin, end - 2)]
		self.bounds = sorted({0, 0xFFFF} | {near for pc, word in words if memory[pc] == 0x8C for near in (max(word - 1, 0), word, min(word + 1, 0xFFFF))})
		self.cells = {memory[pc + 1] for pc, _ in words if memory[pc] == 0xDE}
		self.known, self.active, self.reached = {}, [], set()
		self.accesses: dict[int, tuple[str, object]] = {}
		self.direct_stores: set[int] = set()
		self.left: set[int] = set()  # calls that leave the program

	def inside(self, address: int) -> bool:
		return any(begin <= address < end for begin, end in self.ranges)

	def word(self, address: int) -> int:
		return self.memory[address] << 8 | self.memory[address + 1]

	def pointer(self, addresses, cells: dict):
		if not isinstance(addresses, frozenset):
			return ANY
		result = None
		for address in addresses:
			result = join(result, frozenset({self.word(address)}) if self.inside(address) and self.inside(address + 1) else cells.get(address, ANY))
		return result

	@staticmethod
	def length(opcode: int) -> int:
		high, low = opcode >> 4, opcode & 15
		if high in (0, 1, 3, 4, 5):
			return 1
		if high in (7, 0xB, 0xF) or (high in (8, 0xC) and low in (0xC, 0xE)):
			return 3
		return 2

	def widen(self, old, new):
		(old_low, old_high), (low, high) = span(old), span(new)
		return max(b for b in self.bounds if b <= low) if low < old_low else low, min(b for b in self.bounds if b >= high) if high > old_high else high

	def follow(self, entry: int, index, cells: tuple) -> list[tuple]:
		"""Follow one routine from its entry and return the index register and saved pointers at each of its returns."""
		key = (entry, index, cells)
		if key in self.known:
			return self.known[key]
		if entry in self.active:
			raise SystemExit(f"${entry:04X}: a recursive routine")
		self.active.append(entry)
		states, visits, work, exits = {entry: (index, cells, None)}, {}, [entry], []

		def push(pc: int, index, cells: tuple, compared) -> None:
			if index is None:
				return
			if not self.inside(pc):
				raise SystemExit(f"${pc:04X}: the program leaves the ROM")
			if pc in states:
				old, old_cells, old_compared = states[pc]
				merged = join(old, index)
				visits[pc] = visits.get(pc, 0) + 1
				if visits[pc] > 8 and merged != old:
					merged = self.widen(old, merged)
				there = dict(cells)
				state = merged, tuple((cell, join(value, there[cell])) for cell, value in old_cells if cell in there), old_compared if old_compared == compared else None
				if state == states[pc]:
					return
				states[pc] = state
			else:
				states[pc] = index, cells, compared
			if pc not in work:
				work.append(pc)

		while work:
			pc = work.pop()
			index, cells, compared = states[pc]
			self.reached.add(pc)
			opcode, operand, extended = self.memory[pc], self.memory[pc + 1], self.word(pc + 1)
			high, low, following = opcode >> 4, opcode & 15, pc + self.length(opcode)
			saved = dict(cells)
			if pc == RAM_CLEARED:
				saved = dict.fromkeys(self.cells, frozenset({0}))
			if pc in TABLES:
				bottom, top = span(index)
				index = frozenset(a for base, count in TABLES[pc] for a in range(base, base + 2 * count, 2) if bottom <= a <= top)
			relative = pc + 2 + (operand - 256 if operand > 127 else operand)
			if opcode in (0x02, 0x03, 0x04, 0x05, 0x30, 0x35) or (opcode in (0x31, 0x34)):
				raise SystemExit(f"${pc:04X}: an instruction this tool does not follow")
			indexed = high in (6, 0xA, 0xE) and opcode not in (0x6E, 0xAD)
			stored = None
			if indexed:
				kind = "store" if opcode in (0x6F, 0xA7, 0xE7, 0xAF, 0xEF) else "load" if high != 6 or low == 0xD else "both"
				reached = moved(index, operand)
				if opcode in WIDE_INDEXED:
					reached = join(reached, moved(index, operand + 1))
				self.accesses[pc] = kind, join(self.accesses.get(pc, (kind, None))[1], reached)
				if kind != "load":
					stored = span(reached)
			elif high in (9, 0xD) and low in (7, 0xF):
				stored = operand, operand + (low == 0xF)
			elif (high in (0xB, 0xF) and low in (7, 0xF)) or (high == 7 and low not in (0xD, 0xE)):
				stored = extended, extended + (low == 0xF and high != 7)
			if stored:
				saved = {cell: value for cell, value in saved.items() if stored[1] < cell or stored[0] > cell + 1}
				if not indexed:
					self.direct_stores.update(range(stored[0], stored[1] + 1))
			if opcode in (0x97, 0xD7) and operand in self.cells and pc - 2 in states and self.memory[pc - 2] == (0x86 if opcode == 0x97 else 0xC6):
				saved[operand] = self.memory[pc - 1] << 8, self.memory[pc - 1] << 8 | 0xFF  # a constant page over any low byte
			if opcode in (0xDF, 0xFF) and (operand if opcode == 0xDF else extended) in self.cells:
				saved[operand if opcode == 0xDF else extended] = index
			cells = tuple(sorted(saved.items(), key=lambda item: item[0]))
			if high == 2:
				taken = fallen = index
				if low == 0:
					push(relative, index, cells, compared)
					continue
				if compared is not None and low in (6, 7):
					unequal, equal = split(index, compared)
					taken, fallen = (unequal, equal) if low == 6 else (equal, unequal)
				push(relative, taken, cells, compared)
				push(following, fallen, cells, compared)
			elif opcode == 0x7E:
				push(extended, index, cells, None)
			elif opcode == 0x9D:  # the MC6800 has no direct call, but the pinned CPU core runs this opcode as one
				raise SystemExit(f"${pc:04X}: opcode $9D, which this tool does not follow")
			elif opcode in (0x6E, 0xAD, 0xBD, 0x8D):
				if opcode in (0x6E, 0xAD) and not isinstance(index, frozenset):
					raise SystemExit(f"${pc:04X}: a jump this tool cannot resolve")
				targets = [(item + operand, frozenset({item})) for item in sorted(index)] if opcode in (0x6E, 0xAD) else [(extended if opcode == 0xBD else relative, index)]
				for target, at_entry in targets:
					if opcode == 0x6E:
						push(target, at_entry, cells, None)
					elif target == EXTERNAL_CALLS.get(pc):
						self.left.add(pc)
						push(following, index, cells, None)
					else:
						if not self.inside(target):
							raise SystemExit(f"${pc:04X}: a call to ${target:04X}, outside the ROM")
						for left, left_cells in self.follow(target, at_entry, cells):
							push(following, left, left_cells, None)
			elif opcode in (0x39, 0x3B):
				exits.append((index, cells))
			elif opcode != 0x3F:  # SWI starts over at its vector, which is followed by itself
				after = None
				if opcode in (0x08, 0x09):
					index, after = moved(index, 1 if opcode == 0x08 else -1), 0
				elif opcode == 0xCE:
					index, after = frozenset({extended}), 0
				elif opcode in (0xDE, 0xFE, 0xEE):
					index = self.pointer(moved(index, operand) if opcode == 0xEE else frozenset({operand if opcode == 0xDE else extended}), saved)
				elif opcode == 0x8C:
					after = extended
				push(following, index, cells, after)
		self.active.pop()
		self.known[key] = list(dict.fromkeys(exits))
		return self.known[key]


def indexed_reads(memory: bytearray, ranges: list[tuple[int, int]]) -> dict:
	"""Bound every indexed access and refuse one that could read an option byte once the start-up has filled it."""
	program = IndexRange(memory, ranges)
	for name in ("interrupt", "S33 button"):
		program.follow(program.word(VECTORS[name]), ANY, ())
	# An interrupt can change a pointer between any two instructions, so the ones it stores to count as unknown throughout.
	program.cells -= {cell for cell in program.cells if program.direct_stores & {cell, cell + 1}}
	program.known.clear()
	for name in ("software interrupt", "reset"):
		program.follow(program.word(VECTORS[name]), ANY, ())
	if program.left:
		begin, gate = S33_GATE
		if program.left != {begin + 6} or bytes(memory[begin:begin + len(gate)]) != gate:
			raise SystemExit("a call leaves the program without the S33 flag being set")
	low = []
	for pc, (kind, value) in sorted(program.accesses.items()):
		first, last = span(value)
		reaches = first <= max(BANKS) and last >= min(BANKS)
		if kind != "store" and reaches and pc not in BEFORE_COPY:
			raise SystemExit(f"${pc:04X}: an indexed read of ${first:04X}-${last:04X} could reach an option byte")
		if kind != "store" and first < 0x100:
			low.append({"address": f"${pc:04X}", "reads": f"${first:04X}-${last:04X}"} | ({"when": "self-test, before the start-up copies the switches"} if reaches else {}))
	return {"instructions_followed": len(program.reached), "indexed_accesses": len(program.accesses), "page_zero_reads": low, "calls_leaving_the_program": [
		{"address": f"${pc:04X}", "target": f"${EXTERNAL_CALLS[pc]:04X}", "when": "S33 on the MPU is pressed during the lamp, display, solenoid or switch test"} for pc in sorted(program.left)
	]}


def build(roms: Path) -> dict:
	result = {}
	for driver in ROMS:
		memory, ranges = load_rom(roms, driver)
		found = reads(memory, ranges)
		tested = sorted({number for item in found for number in item["switches"]})
		result[driver] = {"archive_sha256": ROMS[driver][0], "indexed": indexed_reads(memory, ranges), "reads": found, "tested": tested, "never_tested": [n for n in range(1, 33) if n not in tested]}
	return {
		"format": "pinmame-option-switch-reads",
		"machine_id": "bally.eight-ball.1977",
		"note": (
			"Every load of the four RAM bytes the ROM's start-up copies the option-switch banks into, found by decoding the program at every byte alignment, with the bits the following instructions keep. "
			"No other instruction names those bytes. Under indexed, every path from the vectors was followed with the index register bounded: apart from the self-test's check of the memory, which runs before the copy, no indexed read reaches those bytes. "
			"The listed ranges are the indexed reads below $0100 and include both bytes of a 16-bit read. "
			"One call leaves the program for an address where no ROM is fitted, and only when S33 is pressed during the first four self-tests. The manual uses S33 only in the bookkeeping entries, so this is no documented operation of the machine, and nothing is claimed about what a processor does from there."
		),
		"roms": result,
		"version": 3,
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

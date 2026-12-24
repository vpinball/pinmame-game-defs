#!/usr/bin/env python3
"""Show that Frontier's program does not use the option switches S21, S22 and S29, which no document names.

The start-up copies the four option-switch banks into RAM at $44 (S1-S8), $45 (S9-S16), $46 (S17-S24) and
$47 (S25-S32). Two independent looks at the last two bytes, which hold the three switches:

* ``roms``: every instruction of both ROM sets that names $46 or $47, found by decoding the program at every byte
  alignment, with the bits the following instructions keep. The register is followed through both sides of every
  branch and into every call until it is loaded again.
* ``runs``: one whole three-ball game per option-switch setting, played with ``frontier_dip_harness.py``. A run agrees
  with the reference when each step fires the same solenoids the same number of times and ends with the same lamps, and
  player 1's display holds the same score. Runs with a documented switch turned on are the controls:
  the comparison has to notice them.

An instruction that reached the two bytes through the index register would not be in the first list; the runs cover it for
what the scenario plays.

The result is ``tools/seeds/bally/frontier-1980-option-switches.json``. No ROM byte is stored there.

    python tools/frontier_option_switches.py --roms <vpinmame roms> --runs <retained runs> [--check]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = ROOT / "tools" / "seeds" / "bally" / "frontier-1980-option-switches.json"
# driver -> (archive SHA-256, ((member, CRC32, ((file offset, CPU address, length), ...)), ...)), as pinned by35.h maps them.
ROMS = {
	"frontier": ("6c8b4de20bb7a2d923f2dada33c6452001a2d78c9e48c35b91d3e370641f8606", (
		("819-08_1.716", 0xE2F8CE9D, ((0, 0x1000, 0x800),)),
		("819-07_2.716", 0xAF023A85, ((0, 0x5000, 0x800),)),
		("720-40_6.732", 0xD7AAAA03, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
	"frontiea": ("65c890dabfc3a818ce850a16b10041d10372223aefedbc497a2a1dad6efc8e80", (
		("frnt2732.u2", 0xD866B2DA, ((0, 0x1000, 0x800), (0x800, 0x5000, 0x800))),
		("7406fn.u6", 0x43A5F459, ((0, 0x1800, 0x800), (0x800, 0x5800, 0x800))),
	)),
}
BANKS = {0x46: 17, 0x47: 25}
# The start-up's copy of the switches: LDAA #$20, LDX #$0044, STAA $88. The first strobe goes out on PIA U10 port A.
COPY_LOOP, COPY_AT = bytes((0x86, 0x20, 0xCE, 0x00, 0x44, 0x97, 0x88)), 0x5B36
LOAD = {0x96: "A", 0xD6: "B"}
REFERENCE = "none"
CONTROLS = {"control-s24": 24, "control-s30": 30}
RUNS = {"s21": [21], "s22": [22], "s29": [29], "s21-s22-s29": [21, 22, 29]}
# The gate arrow flashes while the gate is open, so the end of a step catches it on or off.
FLASHING_LAMP = 15
DIGITS = {0x3F: "0", 0x06: "1", 0x5B: "2", 0x4F: "3", 0x66: "4", 0x6D: "5", 0x7D: "6", 0x07: "7", 0x7F: "8", 0x6F: "9"}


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


def length(opcode: int) -> int:
	high, low = opcode >> 4, opcode & 15
	if high in (0, 1, 3, 4, 5):
		return 1
	return 3 if high in (7, 0xB, 0xF) or (high in (8, 0xC) and low in (0xC, 0xE)) else 2


def effect(opcode: int, register: str) -> str:
	"""What an instruction does with one accumulator: load, keep (leaves it alone) or use."""
	high, low = opcode >> 4, opcode & 15
	if high >= 8:
		if low in (0xC, 0xD, 0xE, 0xF):  # CPX, BSR/JSR, LDS/LDX, STS/STX
			return "keep"
		return "keep" if (high < 0xC) != (register == "A") else "load" if low == 6 else "use"
	if high in (4, 5):
		return "keep" if (high == 4) != (register == "A") else "load" if low == 0xF else "use"
	if high == 1:
		return "load" if opcode == (0x17 if register == "A" else 0x16) else "keep" if opcode == 0x19 and register == "B" else "use"
	if high == 3:
		return "load" if opcode == (0x32 if register == "A" else 0x33) else "use" if opcode == (0x36 if register == "A" else 0x37) else "keep"
	return "use" if opcode in (0x06, 0x07) else "keep"


def kept_bits(memory: bytearray, start: int, register: str) -> int:
	"""Every bit of the loaded byte that any path tests or keeps before the register is loaded again."""
	left, right, masks, test = (0x48, 0x44, (0x84, 0x85), 0x4D) if register == "A" else (0x58, 0x54, (0xC4, 0xC5), 0x5D)
	kept, seen, work = 0, set(), [(start, 0, ())]
	while work:
		state = pc, shift, calls = work.pop()
		if state in seen:
			continue
		seen.add(state)
		opcode, operand, following = memory[pc], memory[pc + 1], pc + length(memory[pc])
		relative, extended = pc + 2 + (operand - 256 if operand > 127 else operand), operand << 8 | memory[pc + 2]
		original = lambda bits: (bits >> shift if shift >= 0 else bits << -shift) & 0xFF
		if opcode in (0x2A, 0x2B):  # BPL, BMI: the sign of the last result, which may be the register's
			kept |= original(0x80)
			work += [(relative, shift, calls), (following, shift, calls)]
		elif opcode >> 4 == 2:
			work += [(relative, shift, calls)] + ([(following, shift, calls)] if opcode != 0x20 else [])
		elif opcode in (0x7E, 0xBD, 0x8D):
			if opcode != 0x7E and len(calls) >= 6:
				raise SystemExit(f"${pc:04X}: calls nested too deep to follow")
			work.append((relative if opcode == 0x8D else extended, shift, calls if opcode == 0x7E else (*calls, following)))
		elif opcode == 0x39:
			if not calls:
				raise SystemExit(f"${pc:04X}: the routine returns with the option byte still in the register")
			work.append((calls[-1], shift, calls[:-1]))
		elif opcode in (0x6E, 0xAD, 0x3B, 0x3E, 0x3F):
			raise SystemExit(f"${pc:04X}: a jump this tool does not follow with an option byte in the register")
		elif opcode in (left, right):
			work.append((following, shift + (1 if opcode == left else -1), calls))
		elif opcode in masks:
			kept |= original(operand)
			if opcode == masks[1]:  # BIT leaves the register as it is
				work.append((following, shift, calls))
		elif opcode == test and memory[following] in (0x2A, 0x2B):
			work.append((following, shift, calls))
		elif (what := effect(opcode, register)) == "keep":
			work.append((following, shift, calls))
		elif what == "use":
			raise SystemExit(f"${pc:04X}: opcode ${opcode:02X} uses the option byte in a way this tool does not read")
	return kept


def reads(memory: bytearray, ranges: list[tuple[int, int]]) -> list[dict]:
	found = []
	if bytes(memory[COPY_AT:COPY_AT + len(COPY_LOOP)]) != COPY_LOOP:
		raise SystemExit("the start-up copy loop is not where this ROM has it")
	for begin, end in ranges:
		for pc in range(begin, end - 1):
			opcode, operand = memory[pc], memory[pc + 1]
			direct, extended = opcode >> 4 in (9, 0xD), opcode >> 4 in (7, 0xB, 0xF)
			wide = opcode & 15 in (0xC, 0xE) and opcode >= 0x90  # the 16-bit loads and compares read the next byte too
			named = operand if direct else memory[pc + 2] if extended and operand == 0 and pc + 2 < end else None
			if named is None or not (named in BANKS or wide and named + 1 in BANKS):
				continue
			if not direct or opcode not in LOAD:
				raise SystemExit(f"${pc:04X}: opcode ${opcode:02X} reaches ${named:02X} in a way this tool does not read")
			mask, first = kept_bits(memory, pc + 2, LOAD[opcode]), BANKS[named]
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
			"lamps": set(snapshot["active_lamps"]) - {FLASHING_LAMP},
			"cycling": {item["number"] for item in step["transitions"]["lamps"] if len(item["states"]) > 2},
		}
		for step, snapshot in zip(run["steps"], run["snapshots"][1:], strict=True)
	]
	# The score blinks and is redrawn digit by digit while it counts, so a step's score is the number player 1's display held longest in it.
	shown = [(event["time_s"], "".join(DIGITS.get(value & 0x7F, " ") for value in event["segments"]).strip()) for event in run["events"] if event["event"] == "display" and event["index"] == 0]
	for step, before, after in zip(steps, run["snapshots"], run["snapshots"][1:]):
		held: dict[str, float] = {}
		for (start, text), (end, _) in zip(shown, [*shown[1:], (after["time_s"], "")]):
			if text.isdigit():
				held[text] = held.get(text, 0.0) + max(0.0, min(end, after["time_s"]) - max(start, before["time_s"]))
		step["score"] = max(held, key=held.get) if any(held.values()) else ""
	banks = run["option_switch_banks"]["set"]
	return {
		"sha256": hashlib.sha256(content).hexdigest(), "steps": steps,
		"on": [8 * int(bank) + bit + 1 for bank, value in sorted(banks.items()) for bit in range(8) if value >> bit & 1],
	}


def differences(reference: dict, run: dict) -> dict:
	result = {"solenoids": [], "lamps": [], "scores": []}
	for a, b in zip(reference["steps"], run["steps"], strict=True):
		if a["solenoids"] != b["solenoids"]:
			result["solenoids"].append(a["label"])
		if a["score"] != b["score"]:
			result["scores"].append({"step": a["label"], "scores": [a["score"], b["score"]]})
		if lamps := sorted((a["lamps"] ^ b["lamps"]) - a["cycling"] - b["cycling"]):
			result["lamps"].append({"step": a["label"], "lamps": lamps})
	return result


def build(roms: Path, runs: Path) -> dict:
	programs = {}
	for driver in ROMS:
		found = reads(*load_rom(roms, driver))
		tested = sorted({number for item in found for number in item["switches"]})
		programs[driver] = {"archive_sha256": ROMS[driver][0], "reads": found, "tested": tested, "never_tested": [n for n in range(17, 33) if n not in tested]}
	loaded = {name: read_run(runs / name / "run.json") for name in (REFERENCE, *RUNS, *CONTROLS)}
	summary = {}
	for name, run in loaded.items():
		expected = {20, *RUNS.get(name, []), *([CONTROLS[name]] if name in CONTROLS else [])}
		if set(run["on"]) != expected:
			raise SystemExit(f"{name}: the switches on were {run['on']}, not {sorted(expected)}")
		entry = {"run_sha256": run["sha256"], "switches_on": run["on"], "final_score": run["steps"][-1]["score"]}
		if name != REFERENCE:
			entry["differences"] = differences(loaded[REFERENCE], run)
		summary[name] = entry
	return {
		"format": "pinmame-option-switch-use",
		"machine_id": "bally.frontier.1980",
		"roms": programs,
		"runs": summary,
		"version": 1,
	}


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

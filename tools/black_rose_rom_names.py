"""Compare the name tables of the four Black Rose game ROMs that the comparison of the prototype set rests on.

A WPC name table is a 16-bit count, the entry size 2 and that many big-endian pointers into the same 16 KiB bank, each to a
zero-terminated string. The tool finds the English coil, flasher, general-illumination, switch and lamp tables of the U6 ROMs by the
name of a known entry, and writes one table of every entry whose text is not the same in all four sets, with the full L-4 lists.
"""

from __future__ import annotations

import argparse
import hashlib
import struct
import zipfile
from pathlib import Path

from pinmame_game_defs.jsonio import write_text

ROOT = Path(__file__).resolve().parents[1]
EXCERPT_PATH = ROOT / "evidence/excerpts/bally.black-rose.1992/rom-name-tables.md"
BANK = 0x4000
# driver -> (archive SHA-256, U6 member)
SETS = {
	"br_l4": ("8b66e2656562c39590033f51253bb630220178457b1c1c6e09ac023fc1a540a3", "brose_l4.rom"),
	"br_l3": ("29dd78974b58500e49c6aecbc51318f2e6c2b5b1d5d005aee276bf416413435e", "u6-l3.rom"),
	"br_l1": ("51a429987446bca5db0fef0b025b8e4c0704e2e798e5913fd4996b9c6f5c5754", "u6-l1.rom"),
	"br_p17": ("8b8d1ed248229dc2e56dceadbe4a38a9fc71c92ec68d05a2ba643243edb70386", "u6-p17.rom"),
}
# table -> (known entry, its index)
TABLES = {
	"Coils (T.4)": (b"BALL POPPER", 1),
	"Flashers (T.5)": (b"LEFT BOTTOM", 1),
	"General illumination (T.6)": (b"JETS & BACK RAMP", 1),
	"Switches": (b"INVALID SW. NUMBER", 0),
	"Lamps": (b"SPECIAL", 1),
}


def _text(rom: bytes, offset: int) -> str:
	return rom[offset:rom.index(b"\0", offset)].decode("latin-1")


def name_table(rom: bytes, known: bytes, index: int) -> list[str]:
	"""The first pointer table whose entry ``index`` is the string ``known``."""
	found = rom.find(known + b"\0")
	while found >= 0:
		bank = found - found % BANK
		pointer = struct.pack(">H", BANK + found - bank)
		at = rom.find(pointer, bank, bank + BANK)
		while at >= 0:
			start = at - 2 * index - 3
			count = struct.unpack(">H", rom[start:start + 2])[0]
			if rom[start + 2] == 2 and index < count < 120:
				pointers = struct.unpack(f">{count}H", rom[start + 3:start + 3 + 2 * count])
				if all(BANK <= item < 2 * BANK for item in pointers):
					return [_text(rom, bank + item - BANK) for item in pointers]
			at = rom.find(pointer, at + 1, bank + BANK)
		found = rom.find(known + b"\0", found + 1)
	raise ValueError(f"no name table holds {known!r}")


def read(rom_directory: Path) -> dict[str, dict[str, object]]:
	sets: dict[str, dict[str, object]] = {}
	for driver, (archive_sha256, member) in SETS.items():
		archive = rom_directory / f"{driver}.zip"
		if hashlib.sha256(archive.read_bytes()).hexdigest() != archive_sha256:
			raise ValueError(f"unexpected ROM archive: {archive}")
		with zipfile.ZipFile(archive) as stream:
			rom = stream.read(member)
		sets[driver] = {
			"member": member,
			"sha256": hashlib.sha256(rom).hexdigest(),
			"tables": {title: name_table(rom, known, index) for title, (known, index) in TABLES.items()},
		}
	return sets


def render(sets: dict[str, dict[str, object]]) -> str:
	lines = [
		"# Black Rose: name tables of the four game ROMs",
		"",
		"Decoded by `tools/black_rose_rom_names.py` from the user-authorized local ROM archives; no ROM bytes are reproduced. Each table is",
		"a counted list of pointers to zero-terminated strings; the first English table of each kind is read.",
		"",
		"| Set | ROM archive SHA-256 | U6 member | Member SHA-256 |",
		"| --- | --- | --- | --- |",
	]
	lines += [f"| {driver} | `{SETS[driver][0]}` | {item['member']} | `{item['sha256']}` |" for driver, item in sets.items()]
	reference = sets["br_l4"]["tables"]
	for title, names in reference.items():
		tables = {driver: item["tables"][title] for driver, item in sets.items()}
		if {len(item) for item in tables.values()} != {len(names)}:
			raise ValueError(f"{title}: the sets have tables of different length")
		lines += ["", f"## {title}", "", f"{len(names)} entries in every set. The L-4 text, by entry:", ""]
		lines.append("; ".join(f"{index} {name}" for index, name in enumerate(names)))
		differing = [index for index in range(len(names)) if len({item[index] for item in tables.values()}) > 1]
		if differing:
			lines += ["", "Entries whose text differs:", "", "| Entry | " + " | ".join(sets) + " |", "| --- |" + " --- |" * len(sets)]
			lines += [f"| {index} | " + " | ".join(tables[driver][index] for driver in sets) + " |" for index in differing]
		else:
			lines += ["", "No entry differs between the sets."]
	return "\n".join(lines) + "\n"


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--rom-path", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	text = render(read(args.rom_path))
	if not args.check:
		write_text(EXCERPT_PATH, text)
	elif EXCERPT_PATH.read_text(encoding="utf-8") != text:
		raise SystemExit(f"drift: {EXCERPT_PATH}")


if __name__ == "__main__":
	main()

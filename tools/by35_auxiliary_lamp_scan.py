#!/usr/bin/env python3
"""Find the auxiliary lamp loop in AS-2518-35 game ROMs and the selectors it can strobe.

The auxiliary lamp driver AS-2518-52 hangs on the PIA lines of the lamp driver A5 with its own strobe,
CA2 of the second PIA (control register $0091). Its decoders take three selector bits, but PinMAME keeps
the fourth, so it could publish the outputs of selectors 0-6 a second time as 8-14. The older AS-2518-43 of
Centaur, Future Spa and Kiss takes two selector bits, so there selectors 4-14 repeat 0-3. The interrupt routine
decides which selectors are ever strobed: it counts B up from $F0 and writes it to $0088 before each strobe.

The scan accepts only the exact loops below, one per set, and lists every other store to $0091. ``--check``
compares a committed result with the ROM archives and never writes. ROM bytes stay outside the repository.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pinmame_game_defs.jsonio import canonical_bytes, write_bytes  # noqa: E402

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
# game -> driver -> the program ROMs with the CRC32 values of src/wpc/by35games.c. LAYOUTS says where the 2 KB
# blocks of each go, by the ROMs' sizes in blocks: BY35_ROMSTARTx00, BY35_ROMSTART880 and BY35_ROMSTART888.
LAYOUTS = {
	(2, 2): ((0x1000, 0x5000), (0x1800, 0x5800)),
	(1, 1, 2): ((0x1000,), (0x5000,), (0x1800, 0x5800)),
	(1, 1, 1): ((0x1000,), (0x5000,), (0x5800,)),
}
GAMES = {
	"kiss-1979": {
		"kiss": (("746-11_1.716", 0x78EC7FAD), ("746-14_2.716", 0x0FC8922D), ("720-30_6.716", 0x4BE8AAB0)),
		"kissb": (("kiss2732.u2", 0x716ADCFD), ("3032d7.bin", 0xC0FC5342)),
		"kissc": (("kiss2732.u2", 0x716ADCFD), ("strekc.u6", 0x0EE0D6AC)),
		"kissd": (("kiss2732.u2", 0x716ADCFD), ("strekd.u6", 0x03344105)),
	},
	"future-spa-1979": {
		"futurspa": (("781-07_1.716", 0x4C716A6A), ("781-09_2.716", 0x316617ED), ("720-35_6.716", 0x78D6D289)),
	},
	"centaur-1981": {
		"centaur": (("848-08_2.732", 0x8BDCD32B), ("720-53_6.732", 0xC2E92F80)),
		"centaura": (("848-08_2.732", 0x8BDCD32B), ("7536fn.u6", 0x5C892AF6)),
		"centaurb": (("cent2un.u2", 0x047D08C5), ("cent2un.u6", 0xCFB1EBCC)),
	},
	"eight-ball-deluxe-1981": {
		"eballdlx": (("838-15_2.732", 0x68D92ACC), ("720-52_6.732", 0x2A43D9FB)),
		"eballd14": (("838-14_2.732", 0x27EEABDE), ("720-52_6.732", 0x2A43D9FB)),
		"eballdla": (("838-15_2.732", 0x68D92ACC), ("7526fn.u6", 0x00258A56)),
		"eballdlc": (("8bdhun.u2", 0x12F5F247), ("8bdhun.u6", 0xA4916EB8)),
	},
	"medusa-1981": {
		"medusa": (("845-16_2.732", 0xB0FBD1AC), ("720-53_6.732", 0xC2E92F80)),
		"medusaa": (("845-16_2.732", 0xB0FBD1AC), ("7536fn.u6", 0x5C892AF6)),
	},
	"xenon-1980": {
		"xenon": (("811-40_1.716", 0x0FBA871B), ("811-41_2.716", 0x1EA0D891), ("720-40_6.732", 0xD7AAAA03)),
		"xenona": (("xeno2732.u2", 0x94830CD9), ("7406fn.u6", 0x43A5F459)),
		"xenonf": (("811-40_1.716", 0x0FBA871B), ("811-41_2.716", 0x1EA0D891), ("720-40_6.732", 0xD7AAAA03)),
		"xenonfa": (("xeno2732.u2", 0x94830CD9), ("7406fn.u6", 0x43A5F459)),
	},
	"flash-gordon-1980": {
		"flashgdn": (("834-23_2.732", 0x0C7A0D91), ("720-52_6.732", 0x2A43D9FB)),
		"flashgda": (("834-23_2.732", 0x0C7A0D91), ("7526fn.u6", 0x00258A56)),
		"flashgdf": (("834-23_2.732", 0x0C7A0D91), ("720-52_6.732", 0x2A43D9FB)),
		"flashgdv": (("834-23_2.732", 0x0C7A0D91), ("720-52_6.732", 0x2A43D9FB)),
		"flashgfa": (("834-23_2.732", 0x0C7A0D91), ("7526fn.u6", 0x00258A56)),
		"flashgva": (("834-23_2.732", 0x0C7A0D91), ("7526fn.u6", 0x00258A56)),
	},
	"embryon-1981": {
		"embryon": (("841-06_2.732", 0x80AB18E7), ("720-52_6.732", 0x2A43D9FB)),
		"embryona": (("841-06_2.732", 0x80AB18E7), ("7526fn.u6", 0x00258A56)),
		"embryonb": (("embd71u2.bin", 0x8A25D7E9), ("embd71u6.bin", 0x20A3B3CE)),
		"embryonc": (("embd78u2.bin", 0x7B399975), ("embd78u6.bin", 0xAA623412)),
		"embryond": (("embd78u2.bin", 0x7B399975), ("embd79u6.bin", 0x5742794C)),
	},
	"fathom-1981": {
		"fathom": (("842-08_2.732", 0x1180F284), ("720-53_6.732", 0xC2E92F80)),
		"fathoma": (("842-08_2.732", 0x1180F284), ("7536fn.u6", 0x5C892AF6)),
		"fathomb": (("fathomu2.732", 0xE964AF0D), ("fathomu6.732", 0x0C169A11)),
	},
	"elektra-1981": {
		"elektra": (("857-04_2.732", 0xD2476720), ("720-53_6.732", 0xC2E92F80)),
		"elektraa": (("857-04_2.732", 0xD2476720), ("7536fn.u6", 0x5C892AF6)),
	},
	"vector-1981": {
		"vector": (("858-11_2.732", 0x323E286B), ("720-53_6.732", 0xC2E92F80)),
		"vectora": (("858-11_2.732", 0x323E286B), ("7536fn.u6", 0x5C892AF6)),
		# the archive names them as rev. 4 does, but they carry the CRC32 values of rev. 5
		"vectorb": (("vectoru2.732", 0x6B2CBD42), ("vectoru6.732", 0xFE504D05)),
	},
	"mr-mrs-pac-man-1982": {
		"m_mpac": (("872-04_2.732", 0x5E542882), ("720-53_6.732", 0xC2E92F80)),
		"m_mpaca": (("872-04_2.732", 0x5E542882), ("7536fn.u6", 0x5C892AF6)),
	},
	"spy-hunter-1984": {
		"spyhuntr": (("spy-2732.u2", 0x9E930F2D), ("720-5332.u6", 0xC2E92F80)),
		"spyhunta": (("spy-2732.u2", 0x9E930F2D), ("7536fn.u6", 0x5C892AF6)),
	},
}
# Other revisions that a ROM archive holds under a driver's name: game -> name in the result -> (archive, members with their
# own CRC32). They say nothing certain about the pinned set; they show whether its author kept the loop.
NEIGHBOURS = {
	"eight-ball-deluxe-1981": {
		"modified rules rev. 24": ("eballdlb", (("8bd24.u2", 0x9ECA22AE), ("8bd24.u6", 0xBEDB8C64))),
	},
}
# An archive may leave out a ROM that it shares with its parent's; PinMAME then takes it from there.
PARENTS = {"spyhunta": "spyhuntr"}
# LDX #table; LDAB #first; loop: STAB $88; LDAA #$3D; SEI; STAA $91; LDAA #$35; STAA $91 (the falling strobe latches the
# selector); LDAA 0,X; STAA $88 (the lamp data); CLI; INX; INCB; CMPB end; BNE loop. The end is an operand of the
# loop or, with the later operating system ROM, a constant that the game ROM holds at a fixed address.
LOOP = re.compile(rb"\xce(..)\xc6(.)\xd7\x88\x86\x3d\x0f\x97\x91\x86\x35\x97\x91\xa6\x00\x97\x88\x0e\x08\x5c(?:\xc1(.)\x26\xea|\xf1(..)\x26\xe9)", re.DOTALL)
# The 1979 form of the same loop keeps the interrupts off until after its last pass, so its CLI stands before the
# first store and behind the branch.
EARLY_LOOP = re.compile(rb"\xce(..)\xc6(.)\x0e\xd7\x88\x86\x3d\x0f\x97\x91\x86\x35\x97\x91\xa6\x00\x97\x88\x08\x5c\xc1(.)\x26\xea\x0e()", re.DOTALL)
# each form and the offsets of its two stores to $91, counted from its LDX
LOOPS = ((LOOP, (10, 14)), (EARLY_LOOP, (11, 15)))
STORES = (b"\x97\x91", b"\xd7\x91", b"\xb7\x00\x91", b"\xf7\x00\x91")  # STAA and STAB, direct and extended


def program(archive: Path, members: tuple[tuple[str, int], ...]) -> dict[int, bytes]:
	"""CPU address -> 2 KB block of the program ROMs, after their CRC32 matched."""
	blocks = {}
	contents = []
	parent = archive.with_name(f"{PARENTS.get(archive.stem, archive.stem)}.zip")
	with zipfile.ZipFile(archive) as own, zipfile.ZipFile(parent) as shared:
		for name, crc in members:
			data = (own if name in own.namelist() else shared).read(name)
			if zlib.crc32(data) != crc:
				raise ValueError(f"{archive.name}: {name} is not the pinned ROM")
			contents.append(data)
	sizes = tuple(len(data) // 0x800 for data in contents)
	if sizes not in LAYOUTS:
		raise ValueError(f"{archive.name}: unknown ROM sizes {sizes}")
	for data, bases in zip(contents, LAYOUTS[sizes], strict=True):
		blocks |= {base: data[0x800 * index:0x800 * (index + 1)] for index, base in enumerate(bases)}
	return blocks


def byte_at(blocks: dict[int, bytes], address: int) -> int:
	for base, block in blocks.items():
		if base <= address < base + len(block):
			return block[address - base]
	raise ValueError(f"No program ROM at 0x{address:04x}")


def scan(blocks: dict[int, bytes]) -> dict:
	loops = [(base, match, offsets) for base, block in blocks.items() for form, offsets in LOOPS for match in form.finditer(block)]
	if len(loops) != 1:
		raise ValueError(f"{len(loops)} auxiliary lamp loops")
	base, match, offsets = loops[0]
	start = base + match.start()
	first = match[2][0]
	constant = int.from_bytes(match[4], "big") if match[4] else None
	end = match[3][0] if constant is None else byte_at(blocks, constant)
	stores = {base + match.start() for base, block in blocks.items() for code in STORES for match in re.finditer(re.escape(code), block)}
	strobes = {start + offset for offset in offsets}
	if not strobes <= stores or not 0xF0 <= first < end <= 0xFF:
		raise ValueError("The auxiliary lamp loop differs")
	return {
		"loop_address": f"0x{start:04x}", "lamp_table": f"0x{int.from_bytes(match[1], 'big'):04x}", "selectors": [value & 0x0F for value in range(first, end)],
		**({"end_constant_address": f"0x{constant:04x}"} if constant is not None else {}),
		"other_stores_to_0091": [f"0x{address:04x}" for address in sorted(stores - strobes)],
	}


def entry(archive: Path, members: tuple[tuple[str, int], ...]) -> dict:
	return {"roms": [{"name": name, "crc32": f"{crc:08x}"} for name, crc in members], **scan(program(archive, members))}


def build(game: str, roms: Path) -> dict:
	return {
		"format": "pinmame-by35-auxiliary-lamp-scan", "version": 1, "tool": "tools/by35_auxiliary_lamp_scan.py", "game": game, "pinmame_revision": REVISION,
		"drivers": {
			driver: entry(roms / f"{driver}.zip", members)
			for driver, members in GAMES[game].items()
		},
		"neighbours": {name: entry(roms / f"{archive}.zip", members) for name, (archive, members) in NEIGHBOURS.get(game, {}).items()},
	}


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("game", choices=sorted(GAMES))
	parser.add_argument("--roms", type=Path, required=True, help="folder with the ROM archives")
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	target = ROOT / "tools" / "seeds" / "bally" / f"{args.game}-auxiliary-lamp-scan.json"
	content = canonical_bytes(build(args.game, args.roms))
	if args.check:
		if not target.exists() or target.read_bytes() != content:
			raise SystemExit("The committed scan differs from the ROMs")
		print("The committed scan matches the ROMs.")
	else:
		write_bytes(target, content)
		print(f"wrote {target}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

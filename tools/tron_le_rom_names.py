"""Read the switch, lamp and output names that the TRON: Legacy Limited Edition ROMs use in their own tests.

The image is mapped at 0x04000000. Names stand in records of six words, one record per address, whose first
word points to the English name. A second table describes each output in records of seven words: its fourth
word points to the name record and its last holds the output number and, above it, the bulb or coil count.
Both tables are found by a name whose address the service manual, both ROMs and every table script agree on.
"""

from __future__ import annotations

import argparse
import hashlib
import struct
import sys
import zipfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pinmame_game_defs.jsonio import canonical_bytes  # noqa: E402

SEED = Path("tools/seeds/stern/tron-legacy-limited-edition-2011-rom-names.json")
ROMS = {"trn_174h": "1dca2c2bac9d89ed4a176e1797c986e54b9e8f6ee5dbf3756857503ae991ee2d", "trn_140h": "294c58b6a595872fa3d19d134b237bd0e46514b870afa373fac1c5a09ca74c83"}
BASE = 0x04000000
NAME_RECORD, OUTPUT_RECORD = 24, 28
# kind -> (name that finds the table, its address, addresses to read)
TABLES = {"switches": ("TROUGH JAM", 22, 64), "lamps": ("TOURNAMENT START BUTTON", 66, 80), "outputs": ("TROUGH UP-KICKER", 1, 32)}


def rom_image(library: Path, game: str) -> bytes:
	with zipfile.ZipFile(library / f"{game}.zip") as archive:
		data = max((archive.read(member) for member in archive.namelist()), key=len)
	if hashlib.sha256(data).hexdigest() != ROMS[game]:
		raise ValueError(f"{game}: not the image that the names were read from")
	return data


def _name(rom: bytes, record: int) -> str | None:
	start = struct.unpack_from("<I", rom, record)[0] - BASE
	if not 0 <= start < len(rom):
		return None
	raw = rom[start:rom.index(b"\0", start)]
	return raw.decode("ascii") if raw and all(32 <= byte < 127 for byte in raw) else None


def _table(rom: bytes, anchor: str, address: int, count: int) -> int:
	"""Where record 0 of the table lies whose record ``address`` is called ``anchor``."""
	found, text = set(), -1
	while (text := rom.find(b"\0" + anchor.encode() + b"\0", text + 1)) >= 0:
		pointer, record = struct.pack("<I", text + 1 + BASE), -1
		while (record := rom.find(pointer, record + 1)) >= 0:
			start = record - NAME_RECORD * address
			if start >= 0 and all(_name(rom, start + NAME_RECORD * n) for n in range(1, count + 1)):
				found.add(start)
	if len(found) != 1:
		raise ValueError(f"{anchor}: {len(found)} tables")
	return found.pop()


def read(rom: bytes) -> dict[str, dict[str, Any]]:
	out: dict[str, dict[str, Any]] = {}
	for kind, (anchor, address, count) in TABLES.items():
		start = _table(rom, anchor, address, count)
		out[kind] = {str(n): _name(rom, start + NAME_RECORD * n) for n in range(1, count + 1)}
		if kind == "outputs":
			link = rom.index(struct.pack("<I", BASE + start + NAME_RECORD)) - 12 - OUTPUT_RECORD
			quantities = {}
			for n in range(1, count + 1):
				words = struct.unpack_from("<7I", rom, link + OUTPUT_RECORD * n)
				if words[3] != BASE + start + NAME_RECORD * n or words[6] & 0xFF != n:
					raise ValueError(f"output {n}: its record does not belong to it")
				quantities[str(n)] = words[6] >> 8
			out["output_quantities"] = quantities
	return out


def build(library: Path) -> dict[str, Any]:
	return {"format": "tron-limited-edition-rom-names", "version": 1, "roms": {game: {"rom_sha256": digest, **read(rom_image(library, game))} for game, digest in ROMS.items()}}


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--rom-library", type=Path, required=True)
	parser.add_argument("--check", action="store_true")
	args = parser.parse_args()
	data = canonical_bytes(build(args.rom_library))
	if not args.check:
		(ROOT / SEED).write_bytes(data)
	elif (ROOT / SEED).read_bytes() != data:
		raise SystemExit("the committed names differ from the ROMs")
	print(f"{SEED.as_posix()} {'is current' if args.check else 'written'}")

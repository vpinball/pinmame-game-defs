"""Read the switch and output names that the X-Men Pro V1.51 ROM uses in its own service tests.

The image is mapped at 0x04000000. Names stand in records of five language pointers and one more word,
one record per address. A second table describes each output: a flag word, a handler, its name record and
a word with the output number and the bulb or coil count. The coil test steps over every output whose
flag word is ``NO_DEVICE``, and those outputs carry the placeholder name "COIL #n" in every language.
"""

from __future__ import annotations

import argparse
import hashlib
import struct
import sys
import zipfile
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pinmame_game_defs.jsonio import write_json  # noqa: E402

ROM_SHA256 = "022cdc942c8f98425be3d951f6e198fd65172464caeccb9c2e8a41639728ece0"
ARCHIVES = ("xmn_151.zip", "xmen_151.zip")
BASE = 0x04000000
OUTPUT_NAMES, NAME_RECORD = 0xD8320, 24
OUTPUTS, OUTPUT_RECORD = 0xD8680, 28
SWITCH_NAMES = 0xEBF14
NO_DEVICE = 0x1A00


def rom_image(library: Path) -> bytes:
	"""The V1.51 image from a ROM library, whatever its archive calls it."""
	for name in ARCHIVES:
		if (library / name).is_file():
			with zipfile.ZipFile(library / name) as archive:
				for member in archive.namelist():
					data = archive.read(member)
					if hashlib.sha256(data).hexdigest() == ROM_SHA256:
						return data
	raise ValueError(f"no X-Men Pro V1.51 image in {library}")


def _names(rom: bytes, record: int) -> list[str]:
	out = []
	for pointer in struct.unpack_from("<5I", rom, record):
		start = pointer - BASE
		if not 0 <= start < len(rom):
			raise ValueError(f"name record {record:#x} points outside the image")
		out.append(rom[start:rom.index(b"\0", start)].decode("latin-1"))
	return out


def read(rom: bytes) -> dict[str, Any]:
	if hashlib.sha256(rom).hexdigest() != ROM_SHA256:
		raise ValueError("not the X-Men Pro V1.51 image")
	outputs = []
	for number in range(1, 33):
		words = struct.unpack_from("<7I", rom, OUTPUTS + OUTPUT_RECORD * number)
		names, count = _names(rom, OUTPUT_NAMES + NAME_RECORD * number), words[6]
		if words[3] != BASE + OUTPUT_NAMES + NAME_RECORD * number or count & 0xFF != number:
			raise ValueError(f"output {number}: its record does not belong to it")
		placeholder = set(names) == {f"COIL #{number}"}
		if placeholder != (words[0] == NO_DEVICE):
			raise ValueError(f"output {number}: its name and its flag word disagree")
		outputs.append({"address": number, "name": names[0], "quantity": count >> 8, "flags": f"{words[0]:#06x}", "device": not placeholder})
	switches = [{"address": number, "name": _names(rom, SWITCH_NAMES + NAME_RECORD * number)[0]} for number in range(1, 65)]
	return {"format": "x-men-pro-rom-names", "version": 1, "game": "xmn_151", "rom_sha256": ROM_SHA256, "outputs": outputs, "switches": switches}


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--rom-library", type=Path, required=True)
	parser.add_argument("--output", type=Path, required=True)
	args = parser.parse_args()
	write_json(args.output, read(rom_image(args.rom_library)))

"""Read the switch, lamp and output names that the X-Men Limited Edition V1.51 ROM uses in its own service tests.

The tables have the layout that ``xmen_pro_rom_names`` describes, at other offsets. Outputs 41 to 48 are the
eight transistors of the auxiliary board, which PinMAME publishes as 51 to 58.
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
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinmame_game_defs.jsonio import write_json  # noqa: E402
from xmen_pro_rom_names import BASE, NAME_RECORD, NO_DEVICE, OUTPUT_RECORD, _names  # noqa: E402

ROM_SHA256 = "413fb96a8c02c42c840b17785147a3d67c41cd2939f5467ad95203228a7a3953"
ARCHIVE = "xmn_151h.zip"
# Each address is that of record 0; the first name stands in record 1.
OUTPUT_NAMES = 0xDD638
OUTPUTS = 0xDDAD0
LAMP_NAMES = 0xDFD08
SWITCH_NAMES = 0xF15C0


def rom_image(library: Path) -> bytes:
	with zipfile.ZipFile(library / ARCHIVE) as archive:
		for member in archive.namelist():
			data = archive.read(member)
			if hashlib.sha256(data).hexdigest() == ROM_SHA256:
				return data
	raise ValueError(f"no X-Men Limited Edition V1.51 image in {library}")


def read(rom: bytes) -> dict[str, Any]:
	if hashlib.sha256(rom).hexdigest() != ROM_SHA256:
		raise ValueError("not the X-Men Limited Edition V1.51 image")
	outputs = []
	for number in range(1, 49):
		words = struct.unpack_from("<7I", rom, OUTPUTS + OUTPUT_RECORD * number)
		names, count = _names(rom, OUTPUT_NAMES + NAME_RECORD * number), words[6]
		if words[3] != BASE + OUTPUT_NAMES + NAME_RECORD * number or count & 0xFF != number:
			raise ValueError(f"output {number}: its record does not belong to it")
		outputs.append({"address": number, "name": names[0], "quantity": count >> 8, "device": words[0] != NO_DEVICE})
	tables = {key: [{"address": n, "name": _names(rom, start + NAME_RECORD * n)[0]} for n in range(1, last + 1)] for key, start, last in (("lamps", LAMP_NAMES, 80), ("switches", SWITCH_NAMES, 64))}
	return {"format": "x-men-le-rom-names", "version": 1, "game": "xmn_151h", "rom_sha256": ROM_SHA256, "outputs": outputs, **tables}


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--rom-library", type=Path, required=True)
	parser.add_argument("--output", type=Path, required=True)
	args = parser.parse_args()
	write_json(args.output, read(rom_image(args.rom_library)))

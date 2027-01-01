"""The WPC service-menu reader: it spells committed glyphs back and refuses what it does not know."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import wpc_dmd_text as reader

HEADER = b"P5\n128 32\n255\n"


def frame(lines: dict[int, list[str]], glyphs: dict[str, str]) -> bytes:
	"""Draw the glyphs of each line from the committed table, at the font's pitch of eight dots."""
	patterns = {text: key for key, text in glyphs.items()}
	raster = bytearray(reader.WIDTH * reader.HEIGHT)
	for row, letters in lines.items():
		for place, letter in enumerate(letters):
			if letter == " ":
				continue
			width, bits = patterns[letter].split(":")
			count = int(width) * reader.LINE_HEIGHT
			packed = bin(int(bits, 16))[2:].zfill(count)
			for index, dot in enumerate(packed):
				if dot == "1":
					raster[(row + index // int(width)) * reader.WIDTH + 8 * place + 1 + index % int(width)] = 255
	return HEADER + bytes(raster)


class WpcDmdTextTests(unittest.TestCase):
	def setUp(self) -> None:
		self.glyphs = reader.load_glyphs()

	def test_lines_read_back(self) -> None:
		data = frame({1: list("LEFT BANK"), 12: list("VIO-RED")}, self.glyphs)
		self.assertEqual(("LEFT BANK", "VIO-RED", ""), tuple(reader.read_lines(data, self.glyphs)))

	def test_unknown_glyph_is_an_error(self) -> None:
		data = frame({1: list("LEFT")}, self.glyphs)
		known = {key: text for key, text in self.glyphs.items() if text != "F"}
		with self.assertRaises(ValueError):
			reader.read_lines(data, known)

	def test_other_pictures_are_refused(self) -> None:
		for data in (b"P5\n64 32\n255\n" + bytes(2048), HEADER + bytes(100)):
			with self.assertRaises(ValueError):
				reader.pixels(data)


if __name__ == "__main__":
	unittest.main()

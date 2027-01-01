"""Read the text of a WPC service-menu DMD frame that the runtime harness saved as a PGM.

The dot-matrix WPC ROMs draw their operator menus in one 5x7 font, at a pitch of eight dots on the full
width of the display and of six dots beside the switch grid of the switch tests. The text stands on three
fixed lines that start on rows 1, 12 and 23; each line is eight rows high, because a period or a comma
hangs one row below the letters. Any lit dot is ink, so a name that the ROM is fading in or out reads the
same as a bright one. A line is split into glyphs at its blank columns, and each glyph is looked up by its
exact bit pattern in a committed table; a gap of six or more blank columns is a space. A pattern that the
table does not hold is an error, never a guess. The font draws O and 0 alike; the letter reads as a zero in
a run that holds a digit, and where a word is made of nothing else.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

GLYPH_TABLE_PATH = Path(__file__).resolve().parent / "seeds" / "williams" / "wpc-dmd-glyphs.json"
WIDTH, HEIGHT = 128, 32
LINE_ROWS = (1, 12, 23)
LINE_HEIGHT = 8
SPACE_GAP = 6
# The switch grid of the switch tests fills the first 31 columns.
SWITCH_GRID_COLUMNS = 31


def load_glyphs(path: Path = GLYPH_TABLE_PATH) -> dict[str, str]:
	return json.loads(path.read_text(encoding="utf-8"))["glyphs"]


def pixels(data: bytes) -> bytes:
	"""The raster of a 128x32 binary PGM, the only size the harness writes for these games."""
	header = b"P5\n128 32\n"
	if not data.startswith(header):
		raise ValueError("not a 128x32 binary PGM")
	raster = data[len(data) - WIDTH * HEIGHT:]
	if len(data) < len(header) + WIDTH * HEIGHT:
		raise ValueError("truncated PGM raster")
	return raster


def has_switch_grid(raster: bytes) -> bool:
	"""The frame of the switch grid: a solid line of dots on rows 4 and 29, columns 1 to 30."""
	return all(raster[row * WIDTH + column] for row in (4, 29) for column in range(1, SWITCH_GRID_COLUMNS))


def line_glyphs(raster: bytes, row: int, first_column: int) -> list[tuple[int, int, str]]:
	"""The glyphs of one line: first column, end column and a key that spells out the bit pattern."""
	inked = [any(raster[(row + y) * WIDTH + x] for y in range(LINE_HEIGHT)) for x in range(WIDTH)]
	found = []
	x = first_column
	while x < WIDTH:
		if not inked[x]:
			x += 1
			continue
		end = x
		while end < WIDTH and inked[end]:
			end += 1
		bits = "".join("1" if raster[(row + y) * WIDTH + column] else "0" for y in range(LINE_HEIGHT) for column in range(x, end))
		found.append((x, end, f"{end - x}:{int(bits, 2):x}"))
		x = end
	return found


def read_lines(data: bytes, glyphs: dict[str, str] | None = None) -> tuple[str, str, str]:
	"""The three text lines of a service-menu frame; an empty line reads as an empty string."""
	table = load_glyphs() if glyphs is None else glyphs
	raster = pixels(data)
	first = SWITCH_GRID_COLUMNS if has_switch_grid(raster) else 0
	lines = []
	for row in LINE_ROWS:
		text = ""
		previous = None
		for start, end, key in line_glyphs(raster, row, first):
			if key not in table:
				raise ValueError(f"unknown glyph {key} at column {start} of the line on row {row}")
			if previous is not None and start - previous >= SPACE_GAP:
				text += " "
			text += table[key]
			previous = end
		lines.append(re.sub(r"[O0-9]*[0-9][O0-9]*|\bOO+\b", lambda match: match[0].replace("O", "0"), text))
	return lines[0], lines[1], lines[2]


def read_text(data: bytes, glyphs: dict[str, str] | None = None) -> str:
	return " / ".join(line for line in read_lines(data, glyphs) if line)

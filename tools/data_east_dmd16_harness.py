"""The harness for Data East games with a 128x16 dot-matrix display, whose service screens it reads as text.

The generic harness reads segment displays only, so that ``pulse_until_display`` would never find a service
test of these games. The service screens have two rows of eight pixels, each with one line of a proportional font.
``data_east_dmd16_font.json`` has the columns of every glyph that was read by eye from a retained frame. A glyph that
is not in the font gives ``?``, so that an unknown screen ends the run and is never guessed. The letter O and the digit 0
have the same pixels; both read as O. Everything else of the harness is unchanged.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Sequence

import run_pinmame_harness as harness

WIDTH, HEIGHT = 128, 16
FONT: dict[str, str] = json.loads(Path(__file__).with_name("data_east_dmd16_font.json").read_text(encoding="utf-8"))
WORD_GAP = 3


def read_rows(pixels: Sequence[int], highest: int) -> tuple[str, str]:
	"""The text of the upper and of the lower half of a frame; a pixel is lit from half the highest level."""
	if len(pixels) != WIDTH * HEIGHT:
		raise ValueError("not a 128x16 frame")
	rows = []
	for top in (0, HEIGHT // 2):
		columns = ["".join("1" if pixels[(top + y) * WIDTH + x] * 2 > highest else "0" for y in range(HEIGHT // 2)) for x in range(WIDTH)]
		text, glyph, end = "", [], None
		for x, column in enumerate([*columns, "0" * 8]):
			if "1" in column:
				if not glyph and end is not None and x - end >= WORD_GAP:
					text += " "
				glyph.append(f"{int(column, 2):02x}")
			elif glyph:
				text, glyph, end = text + FONT.get(",".join(glyph), "?"), [], x
		rows.append(text)
	return rows[0], rows[1]


def dmd_text(recorder: harness.Recorder) -> str:
	with recorder.lock:
		shown = [(list(frame), recorder.display_layouts[index]) for index, frame in recorder.display_frames.items() if (recorder.display_layouts.get(index, {}).get("type", -1) & 31) == 14]
	return " ".join(" ".join(read_rows(frame, (1 << max(layout.get("depth", 1), 1)) - 1)) for frame, layout in shown if (layout["width"], layout["height"]) == (WIDTH, HEIGHT))


def main() -> int:
	harness.Recorder.current_display_text = dmd_text
	return harness.main()


if __name__ == "__main__":
	sys.exit(main())

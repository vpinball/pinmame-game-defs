"""The harness of ``data_east_dmd16_harness`` with the two fonts of Checkpoint's and Batman's service screens.

Batman's ROM draws two characters in another way than the one glyph table that ``data_east_dmd16_font.json`` holds, and
Checkpoint's has a thinner font. ``data_east_dmd16_1991_font.json`` has the columns of every one of these glyphs that
was read by eye from a retained frame. No pattern means one character in one font and another one in the other.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import data_east_dmd16_harness as base

ADDED: dict[str, str] = json.loads(Path(__file__).with_name("data_east_dmd16_1991_font.json").read_text(encoding="utf-8"))
if any(base.FONT.get(columns, character) != character for columns, character in ADDED.items()):
	raise ValueError("the fonts contradict each other")
base.FONT.update(ADDED)

if __name__ == "__main__":
	sys.exit(base.main())

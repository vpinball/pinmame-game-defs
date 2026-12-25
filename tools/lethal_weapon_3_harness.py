"""Exact DMD title checkpoints for Lethal Weapon 3, CPU 2.08 / display A2.06.

The matcher is the Star Wars one, with the title masks of this game's own visually read frames
(``tools/lethal_weapon_3_header_templates.json``). A frame that matches no mask returns no title, so
navigation fails instead of guessing a page.
"""
from __future__ import annotations

import json
from pathlib import Path

import run_pinmame_harness as harness
import star_wars_harness as titles

GAME = "lw3_208"
TEMPLATES = json.loads(Path(__file__).with_name("lethal_weapon_3_header_templates.json").read_text(encoding="utf-8"))


def main() -> int:
	args = harness.build_parser().parse_args()
	if args.game != GAME:
		raise ValueError(f"Title templates are only verified on {GAME}")
	titles.TEMPLATES = TEMPLATES
	if args.scenario:
		titles.check_targets(json.loads(args.scenario.read_text(encoding="utf-8")))
	harness.Recorder.current_display_text = titles.dmd_text
	return harness.main()


if __name__ == "__main__":
	raise SystemExit(main())

#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Star Trek (1979) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.star-trek.1979",
    name="Star Trek",
    slug="star-trek-1979",
    manufacturer="bally",
    year=1979,
    root_driver="startrek",
    register_seed_sha256="a884c95eb0375fc84e607480c4d16e07b725bba16eb31b8266ebdc26fbaef081",
    page_sources={
        "table-picture": "vpx-table.star-trek.rothbauerw-1.4.2",
        "bare-board-face": "photo.star-trek.bare-board-face",
        "bare-board-reverse": "photo.star-trek.bare-board-reverse",
        "stripped-board": "photo.star-trek.stripped-board",
        "two-bare-boards": "photo.star-trek.two-bare-boards",
        "bare-reproduction-board": "photo.star-trek.bare-reproduction-board",
        "stripped-machine": "photo.star-trek.stripped-machine",
        "assembled-top": "photo.star-trek.assembled-top",
        "wired-underside-a": "photo.star-trek.wired-underside-a",
        "wired-underside-b": "photo.star-trek.wired-underside-b",
    },
    lighting_note="20 sockets at holes of the panel, one in the slot of the top left target, one beside each of the two star buttons and one in each thumper bumper.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

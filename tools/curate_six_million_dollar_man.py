#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Six Million Dollar Man (1978) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.six-million-dollar-man.1977",
    name="Six Million Dollar Man",
    slug="six-million-dollar-man-1977",
    manufacturer="bally",
    year=1978,
    root_driver="smman",
    register_seed_sha256="1d7d9c049d52f58ac69a1be8a09b1f2ed69043beeaabc6b678f129ac734bec2b",
    page_sources={
        "table-picture": "vpx-table.six-million-dollar-man.xenonph-2.1",
        "bare-board": "photo.six-million-dollar-man.bare-board",
        "stripped-board": "photo.six-million-dollar-man.stripped-board",
        "half-stripped-top": "photo.six-million-dollar-man.half-stripped-top",
        "assembled-top": "photo.six-million-dollar-man.assembled-top",
        "assembled-rear": "photo.six-million-dollar-man.assembled-rear",
        "wired-underside-a": "photo.six-million-dollar-man.wired-underside-a",
        "wired-underside-b": "photo.six-million-dollar-man.wired-underside-b",
        "wired-underside-c": "photo.six-million-dollar-man.wired-underside-c",
        "wired-underside-d": "photo.six-million-dollar-man.wired-underside-d",
    },
    lighting_note="27 sockets at holes of the panel, one beside each of the three star buttons and one in each thumper bumper.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

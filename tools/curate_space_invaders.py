#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Space Invaders (1980) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.space-invaders.1980",
    name="Space Invaders",
    slug="space-invaders-1980",
    manufacturer="bally",
    year=1980,
    root_driver="spaceinv",
    register_seed_sha256="14b63196d3e6571111fb644cf374d9f93dfdb9cfab1317c097b957e292e008d0",
    page_sources={
        "table-picture": "vpx-table.space-invaders.arconovum",
        "first-board-top": "photo.space-invaders.first-board-top",
        "second-board-underside": "photo.space-invaders.second-board-underside",
        "second-board-top": "photo.space-invaders.second-board-top",
    },
    lighting_note="27 sockets at openings of the panel and one in each of the seven bumpers.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

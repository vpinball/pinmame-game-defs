#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Silverball Mania (1980) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.silverball-mania.1978",
    name="Silverball Mania",
    slug="silverball-mania-1978",
    manufacturer="bally",
    year=1980,
    root_driver="slbmania",
    register_seed_sha256="be9ea509d8adca7bc025ceb8c8568af19ff2a9930b1618cec17012280db2a8dc",
    page_sources={
        "table-picture": "vpx-table.silverball-mania.unsigned",
        "reproduction-underside": "photo.silverball-mania.reproduction-underside",
        "worn-original": "photo.silverball-mania.worn-original",
        "original-underside": "photo.silverball-mania.original-underside",
        "ipdb-underside": "photo.silverball-mania.ipdb-underside",
    },
    lighting_note="20 sockets at holes of the panel, one in each of the four passive top bumpers and one in each of the three thumper bumpers.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

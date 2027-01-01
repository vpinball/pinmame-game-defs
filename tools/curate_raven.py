#!/usr/bin/env python3
"""Deterministically materialize the author-ready Gottlieb Raven (1986) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="gottlieb.raven.1986",
    name="Raven",
    slug="raven-1986",
    manufacturer="gottlieb",
    year=1986,
    root_driver="raven",
    register_seed_sha256="089209604e79f593ccf66095daa78f54d6617f0a1ddc6598db58efb8f21d3aba",
    page_sources={
        "table-picture": "vpx-table.raven.tom-bord",
        "rear-underside": "photo.raven.rear-underside",
        "front-underside": "photo.raven.front-underside",
        "stripped-top": "photo.raven.stripped-top",
        "second-underside": "photo.raven.second-underside",
    },
    lighting_note="Fourteen bulbs in holes of their own and four in the pop bumpers.",
    lighting_devices=("gi.playboard-illumination",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

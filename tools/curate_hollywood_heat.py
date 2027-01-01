#!/usr/bin/env python3
"""Deterministically materialize the author-ready Gottlieb Hollywood Heat (1986) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="gottlieb.hollywood-heat.1986",
    name="Hollywood Heat",
    slug="hollywood-heat-1986",
    manufacturer="gottlieb",
    year=1986,
    root_driver="hlywoodh",
    register_seed_sha256="b2cea7cbbb4258bcabbbbb9ab10111caf50a127192db3f8db6e3a881e138cf13",
    page_sources={
        "table-picture": "vpx-table.hollywood-heat.borgdog",
        "stripped-underside": "photo.hollywood-heat.stripped-underside",
        "stripped-top": "photo.hollywood-heat.stripped-top",
        "wired-underside": "photo.hollywood-heat.wired-underside",
    },
    lighting_note="Eleven bulbs in holes of their own, one over the edge of the left hole and one in the pop bumper.",
    lighting_devices=("gi.playboard-illumination",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

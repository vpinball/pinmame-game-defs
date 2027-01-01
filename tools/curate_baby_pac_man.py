#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Baby Pac-Man (1982) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.baby-pac-man.1982",
    name="Baby Pac-Man",
    slug="baby-pac-man-1982",
    manufacturer="bally",
    year=1982,
    root_driver="babypac",
    register_seed_sha256="e63e2c42e676132faffef1289b71650f7dd2b71a6f8965cfe6b7b18052d41a4c",
    page_sources={
        "table-picture": "vpx-table.baby-pac-man.32assassin-1.1",
        "top": "photo.baby-pac-man.stripped-top",
        "rear-left": "photo.baby-pac-man.rear-left",
        "rear-right": "photo.baby-pac-man.rear-right",
        "underside": "photo.baby-pac-man.underside",
        "underside-2": "photo.baby-pac-man.underside-stripped",
        "underside-b": "photo.baby-pac-man.underside-machine-b",
        "underside-c": "photo.baby-pac-man.underside-machine-c",
        "panel-drawing": "manual.bally.baby-pac-man.1982",
    },
    lighting_note="One uncontrolled string of 17 sockets in holes of the panel.",
    lighting_devices=("gi.playfield",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

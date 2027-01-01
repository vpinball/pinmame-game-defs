#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Mr. & Mrs. Pac-Man (1982) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.mr-mrs-pac-man.1982",
    name="Mr. & Mrs. Pac-Man",
    slug="mr-mrs-pac-man-1982",
    manufacturer="bally",
    year=1982,
    root_driver="m_mpac",
    register_seed_sha256="8302f81247b0ea54fc93466abffcfaa535cb5ef438787d82b3264daf8602fd4c",
    page_sources={
        "table-picture": "vpx-table.mr-mrs-pac-man.32assassin-1.0",
        "bare-underside-a": "photo.mr-mrs-pac-man.bare-underside",
        "bare-top-b": "photo.mr-mrs-pac-man.bare-top-b",
        "bare-top-c": "photo.mr-mrs-pac-man.bare-top-c",
        "harness-underside": "photo.mr-mrs-pac-man.harness-underside",
        "complete-top": "photo.mr-mrs-pac-man.complete-top",
        "complete-top-2": "photo.mr-mrs-pac-man.complete-top-2",
        "right-targets": "photo.mr-mrs-pac-man.right-targets",
        "left-targets": "photo.mr-mrs-pac-man.left-targets",
        "rear-targets": "photo.mr-mrs-pac-man.rear-targets",
        "wired-underside": "photo.mr-mrs-pac-man.wired-underside",
    },
    lighting_note="One switched string: 24 sockets in holes of the panel, one under the roll-over button and one in each thumper bumper.",
    lighting_devices=("gi.playfield",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

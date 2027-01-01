#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Spy Hunter (1984) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.spy-hunter.1984",
    name="Spy Hunter",
    slug="spy-hunter-1984",
    manufacturer="bally",
    year=1984,
    root_driver="spyhuntr",
    register_seed_sha256="d84ef198f46447229ff987d20a5ca8b240242645cab23dd1964130ade18d04d9",
    page_sources={
        "table-picture": "vpx-table.spy-hunter.local",
        "bare-top": "photo.spy-hunter.bare-top",
        "underside-b": "photo.spy-hunter.underside-b",
        "underside-b-wood": "photo.spy-hunter.underside-b",
        "underside-c": "photo.spy-hunter.underside-c",
        "underside-d": "photo.spy-hunter.underside-d",
        "top-b-rear": "photo.spy-hunter.top-b-rear",
        "top-b-front": "photo.spy-hunter.top-b-front",
        "top-c": "photo.spy-hunter.top-c",
        "top-d": "photo.spy-hunter.top-d",
        "top-e": "photo.spy-hunter.top-e",
    },
    lighting_note="One switched string: 16 sockets in holes of the panel and one in the thumper bumper.",
    lighting_devices=("gi.playfield",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

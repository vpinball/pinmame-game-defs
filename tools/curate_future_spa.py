#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Future Spa (1979) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.future-spa.1979",
    name="Future Spa",
    slug="future-spa-1979",
    manufacturer="bally",
    year=1979,
    root_driver="futurspa",
    register_seed_sha256="7a7cea8b1c680f43d5ce407e6da2578958681e9a2ae5cc8353779a200b269c2e",
    page_sources={
        "table-picture": "vpx-table.future-spa.jpsalas-1.0.1",
        "new-board-underside": "photo.future-spa.new-board-underside",
        "new-board-top": "photo.future-spa.new-board-top",
        "original-board-underside": "photo.future-spa.original-board-underside",
        "original-board-top": "photo.future-spa.original-board-top",
        "wired-underside-a": "photo.future-spa.wired-underside-a",
        "wired-underside-b": "photo.future-spa.wired-underside-b",
        "stripped-top": "photo.future-spa.stripped-top",
    },
    lighting_note="30 sockets at holes of the panel and one in each thumper bumper except the bottom left one, whose bulb is the matrix lamp 56.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Dolly Parton (1979) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.dolly-parton.1978",
    name="Dolly Parton",
    slug="dolly-parton-1978",
    manufacturer="bally",
    year=1979,
    root_driver="dollyptn",
    register_seed_sha256="e859886010b227044f348d8fd6f1e30eb034347e825eac8b3cefc93c7a9beadb",
    page_sources={
        "table-picture": "vpx-table.dolly-parton.jpsalas-1.0.1",
        "new-board-underside": "photo.dolly-parton.new-board-underside",
        "new-board-top": "photo.dolly-parton.new-board-top",
        "second-board-top": "photo.dolly-parton.second-board-top",
        "third-board-top": "photo.dolly-parton.third-board-top",
        "wired-underside-a": "photo.dolly-parton.wired-underside-a",
        "wired-underside-b": "photo.dolly-parton.wired-underside-b",
    },
    lighting_note="23 sockets at holes of the panel and one in each of the three thumper bumpers.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

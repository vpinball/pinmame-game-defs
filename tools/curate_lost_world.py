#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Lost World (1978) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.lost-world.1978",
    name="Lost World",
    slug="lost-world-1978",
    manufacturer="bally",
    year=1978,
    root_driver="lostwrld",
    register_seed_sha256="ebaefeaa6ea130fd77f1fbb86c347d62fb52d7d1bdb33b46353c58773ce84c4d",
    page_sources={
        "table-picture": "vpx-table.lost-world.jpsalas-1.0.1",
        "first-board-top": "photo.lost-world.first-board-top",
        "first-board-underside": "photo.lost-world.first-board-underside",
        "third-board-underside": "photo.lost-world.third-board-underside",
        "fourth-board-underside": "photo.lost-world.fourth-board-underside",
        "fourth-board-top": "photo.lost-world.fourth-board-top",
        "wired-underside": "photo.lost-world.wired-underside",
    },
    lighting_note="24 sockets at openings of the panel and one in each of the three thumper bumpers.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Bobby Orr's Power Play (1978) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = RegisterCurator(
    machine_id="bally.bobby-orr-s-power-play.1977",
    name="Bobby Orr's Power Play",
    slug="bobby-orr-s-power-play-1977",
    manufacturer="bally",
    year=1978,
    root_driver="pwerplay",
    register_seed_sha256="86dd0930ce91916d0e4014470ffe3a26ba81b759a770327d41141554acaffae1",
    page_sources={
        "table-picture": "vpx-table.bobby-orr-s-power-play.bord-1.01",
        "bare-reproduction-board": "photo.bobby-orr-s-power-play.bare-reproduction-board",
        "stripped-top": "photo.bobby-orr-s-power-play.stripped-top",
        "stripped-rear": "photo.bobby-orr-s-power-play.stripped-rear",
        "stripped-middle": "photo.bobby-orr-s-power-play.stripped-middle",
        "assembled-top": "photo.bobby-orr-s-power-play.assembled-top",
        "wired-underside-a": "photo.bobby-orr-s-power-play.wired-underside-a",
        "wired-underside-b": "photo.bobby-orr-s-power-play.wired-underside-b",
        "wired-underside-c": "photo.bobby-orr-s-power-play.wired-underside-c",
    },
    lighting_note="21 sockets at holes of the panel and one bulb under the top rollover button, the center rollover button and each of the two post-down buttons.",
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

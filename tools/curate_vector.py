#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Vector (1982) artifacts."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from register_curator import RegisterCurator  # noqa: E402

# The register names each picture by its retained file; these are the sources that describe the pictures.
# The picture of the bare underside is fitted twice, for its rear and for its front part.
CURATOR = RegisterCurator(
    machine_id="bally.vector.1981",
    name="Vector",
    slug="vector-1981",
    manufacturer="bally",
    year=1982,
    root_driver="vector",
    register_seed_sha256="f18b1c2dd0a4f8cc5248046dacca9411ec39aca5287799e8083325d51fdafad8",
    page_sources={
        "table-picture": "vpx-table.vector.sindbad-1.1",
        "new-board-underside-rear": "photo.vector.new-board-underside",
        "new-board-underside-front": "photo.vector.new-board-underside",
        "new-board-top-rear": "photo.vector.new-board-top-rear",
        "new-board-top-front": "photo.vector.new-board-top-front",
        "new-board-whole-top": "photo.vector.new-board-whole-top",
        "new-board-hype-top": "photo.vector.new-board-hype-top",
        "new-board-wired-underside": "photo.vector.new-board-wired-underside",
        "assembled-new-board-top": "photo.vector.assembled-new-board-top",
        "apron-off-b": "photo.vector.apron-off-b",
        "trough-c": "photo.vector.trough-c",
        "trough-d": "photo.vector.trough-d",
        "rear-e": "photo.vector.rear-e",
        "rear-f": "photo.vector.rear-f",
        "right-side-h": "photo.vector.right-side-h",
        "original-underside-rear": "photo.vector.original-underside-rear",
        "original-underside-upper": "photo.vector.original-underside-upper",
        "original-underside-lower": "photo.vector.original-underside-lower",
        "lit-display": "photo.vector.lit-display",
    },
    lighting_note="Seven sockets on each of the two switched strings, one for the lower and one for the top panel.",
    lighting_devices=("gi.lower-panel", "gi.top-panel"),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

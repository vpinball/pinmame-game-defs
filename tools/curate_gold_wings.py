#!/usr/bin/env python3
"""Deterministically materialize the author-ready Gottlieb Gold Wings (1986) artifacts.

The register places everything that lies on the board. The three domes stand on plastics: they are read on the
manual's location drawing, which is one of the register's pages, and photographs solved as cameras check them.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import file_sha256, load_json  # noqa: E402
from register_curator import CuratorError, RegisterCurator, _require  # noqa: E402

DRAWING = "manual-drawing"
DOMES = ("dome-red-left", "dome-red-right", "dome-blue")


@dataclass(frozen=True)
class DomeCurator(RegisterCurator):
    """A register curator whose domes are placed by the drawing and checked by cameras."""

    camera_seed_sha256: str = ""

    @property
    def camera_seed(self) -> Path:
        return self._seed("-photo-cameras.json")

    def load_cameras(self) -> dict[str, Any]:
        _require(self.camera_seed.is_file(), f"photo camera seed is missing: {self.camera_seed}")
        _require(file_sha256(self.camera_seed) == self.camera_seed_sha256, "photo camera seed differs from its reviewed digest")
        return load_json(self.camera_seed)

    def drawn_domes(self, seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
        """The domes' places on the drawing, each inside the drawing's controls and fitted without the nearest ones."""
        pairs = {DRAWING: playfield_register._pairs(seed, DRAWING, objects)}
        places = {}
        for name in DOMES:
            (rough,), _ = playfield_register._locate(seed, pairs, DRAWING, [name], (9.0, 9.0))
            (places[name],), enclosed = playfield_register._locate(seed, pairs, DRAWING, [name], rough)
            _require(enclosed, f"{name} lies outside the controls of the drawing")
        return places

    @staticmethod
    def camera_objects(cameras: dict[str, Any], domes: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
        return {**{name: tuple(point) for name, point in cameras["artwork"].items()}, **domes}

    def evaluate_register(self, seed: dict[str, Any], spatial_seed: dict[str, Any], cameras: dict[str, Any] | None = None) -> dict[str, Any]:
        cameras = self.load_cameras() if cameras is None else cameras
        _require(set(seed.get("pages", {})) | set(cameras["photos"]) == set(self.page_sources), "photo register and camera pages differ from the named sources")
        objects = {item["name"]: (item["x"], item["y"]) for item in spatial_seed["objects"]}
        try:
            result = playfield_register.evaluate(seed, objects)
            domes = self.drawn_domes(seed, objects)
            located = photo_cameras.evaluate(cameras, self.camera_objects(cameras, domes))
        except (KeyError, ValueError) as error:
            raise CuratorError(f"photo register does not hold: {error}") from error
        for name, (x, y) in domes.items():
            views = {key: entry for key, entry in located["parts"].items() if entry["object"] == name}
            _require(bool(views), f"no photograph checks {name}")
            result["positions"][name] = {
                "x": round(x, 3), "y": round(y, 3), "page": DRAWING, "read": name, "enclosed": True,
                "checks": [{"page": photo, "offset": entry["offset"]} for key, entry in views.items() for photo in cameras["parts"][key]["reads"]],
            }
        for key in cameras["photos"]:
            result["pages"].setdefault(key, {"controls": 0})
        result["cameras"] = located
        return result

    def build_report(self, definition: dict[str, Any]) -> tuple[dict[str, Any], str]:
        report, markdown = super().build_report(definition)
        spatial_seed = self.load_spatial_seed()
        cameras = self.load_cameras()
        register = self.load_register(spatial_seed)
        objects = {item["name"]: (item["x"], item["y"]) for item in spatial_seed["objects"]}
        domes = self.drawn_domes(load_json(self.register_seed), objects)
        spreads = photo_camera_stability.spreads(cameras, self.camera_objects(cameras, domes))
        report["coordinate_evidence"]["photo_camera_seed_sha256"] = self.camera_seed_sha256
        report["photo_cameras"] = {"limit": register["cameras"]["limit"], "photos": register["cameras"]["photos"], "parts": register["cameras"]["parts"], "stability": spreads}
        old = report["promotion_decision"]
        report["promotion_decision"] = (
            "Promoted: a photograph measures or confirms every placement on the board inside its controls, the manual's drawing places the three domes and "
            "photographs solved as cameras confirm them, and no used playfield device is unplaced."
        )
        rows = [
            "## Domes",
            "",
            f"The three domes stand on plastics, so the fits of the board do not place them. Their places are those of the manual's location drawing. Each check solves two photographs of one machine as cameras and must lie within {register['cameras']['limit']} of the drawing. {photo_camera_stability.describe_spreads()}",
            "",
            f"| Dome and machine | Measured | Height | From the drawing | {photo_camera_stability.SPREAD_COLUMNS} |",
            "| --- | --- | ---: | ---: | ---: | ---: |",
        ]
        for key, entry in register["cameras"]["parts"].items():
            spread = spreads["parts"][key]
            rows.append(f"| {key} | ({entry['x']}, {entry['y']}) | {entry['height']} | {entry['offset']} | {spread['worst']} | {spread['mixed']} |")
        rows += ["", photo_camera_stability.describe_ranges(spreads["lenses"]), "", "## General illumination"]
        return report, markdown.replace(old, report["promotion_decision"]).replace("## General illumination", "\n".join(rows), 1)


# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = DomeCurator(
    machine_id="gottlieb.gold-wings.1986",
    name="Gold Wings",
    slug="gold-wings-1986",
    manufacturer="gottlieb",
    year=1986,
    root_driver="goldwing",
    register_seed_sha256="97f5fd4fb53fff1d7a465b00fcfdd77707df2068cc6f3a8ffdf2c0d61c03606c",
    camera_seed_sha256="d494182d1ded7608f91d2c43689b157c47004e4527448d10d5f34cabc7d80e35",
    page_sources={
        "table-picture": "vpx-table.gold-wings.versins77",
        DRAWING: "manual.gottlieb.gold-wings.1986",
        **{
            name: f"photo.gold-wings.{name}"
            for name in (
                "stripped-top-1", "stripped-top-2", "bare-board", "assembled-top-1", "assembled-top-2", "assembled-top-3", "assembled-top-4",
                "rear-1", "rear-2", "rear-3", "underside-1", "underside-2", "underside-3", "underside-4", "underside-5",
            )
        },
    },
    lighting_note="Eight bulbs in holes of their own and one in each pop bumper.",
    lighting_devices=("gi.playboard-illumination",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

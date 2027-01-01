#!/usr/bin/env python3
"""Deterministically materialize the author-ready Bally Strange Science (1986) artifacts.

The photo register measures what lies on the playfield. The camera seed adds what does not: the letters and switches on
the upright back panel, the targets, and the two switches of the atom smasher. It also names the parts under the front
arch, which no picture encloses and which the callouts of the factory drawing confirm.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from math import dist
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from register_curator import CuratorError, RegisterCurator, _read_json, _require, file_sha256  # noqa: E402

CAMERA_SEED_SHA256 = "1b6bbab189d7cbfbc62214721a48589aafd4f210b639a5e62aee9c2731902320"
# The drawing prints a number beside its part, so a drawn target and a target in the photographs differ less than this.
DRAWN_LIMIT = 0.02


@dataclass(frozen=True)
class StrangeScienceCurator(RegisterCurator):
    def load_cameras(self) -> dict[str, Any]:
        path = self._seed("-cameras.json")
        _require(path.is_file() and file_sha256(path) == CAMERA_SEED_SHA256, "camera seed differs from its reviewed digest")
        return _read_json(path, "camera seed")

    def evaluate_register(self, seed: dict[str, Any], spatial_seed: dict[str, Any]) -> dict[str, Any]:
        cameras = self.load_cameras()
        _require(set(seed.get("pages", {})) | set(cameras["photos"]) | {"panel-photograph"} == set(self.page_sources), "the seeds' pictures differ from the named sources")
        objects = {item["name"]: (item["x"], item["y"]) for item in spatial_seed["objects"]}
        try:
            result = playfield_register.evaluate(seed, objects)
            result["raised"] = self.raised(seed, cameras, objects)
        except (KeyError, ValueError) as error:
            raise CuratorError(f"photo register does not hold: {error}") from error
        for name, entry in result["raised"]["parts"].items():
            _require(name not in result["positions"], f"{name} is measured twice")
            result["positions"][name] = entry
        return result

    def raised(self, seed: dict[str, Any], cameras: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
        """Place the raised parts and the parts under the front arch."""
        picture = seed["pages"]["table-picture"]
        size = picture["image"]["width"], picture["image"]["height"]
        marks = {name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in picture["reads"].items()}
        located = photo_cameras.evaluate(cameras, {**objects, **marks})
        bounds = tuple(cameras["bounds"])
        parts: dict[str, dict[str, Any]] = {}

        def on_page(key: str, read: str) -> tuple[float, float]:
            page = seed["pages"][key]
            transform = playfield_register.homography([(tuple(c["pixel"]), marks[c["read"]]) for c in page["controls"]])
            return playfield_register.project(transform, tuple(page["reads"][read]["pixel"]))

        def check(here: tuple[float, float], page: str, seen: tuple[float, float], limit: float) -> dict[str, Any]:
            offset = round(dist(here, seen), 4)
            if offset > limit:
                raise ValueError(f"{page} shows a part {offset} from its place, more than {limit}")
            return {"page": page, "offset": offset}

        def solved(photo: str) -> tuple[list[float], tuple[int, int]]:
            entry = cameras["photos"][photo]
            image = entry["image"]["width"], entry["image"]["height"]
            controls = [(tuple(entry["reads"][read]), [marks[name][0] * bounds[0], marks[name][1] * bounds[1], 0.0]) for read, name in entry["controls"].items()]
            return photo_cameras.solve_camera(entry["start"], image, controls), image

        # The factory photograph shows the panel alone, square on: its two ends give the scale.
        panel = cameras["panel_photograph"]
        left, right = (edge[0] for edge in panel["edges"])
        along = {name: (pixel[0] - left) / (right - left) for name, pixel in panel["reads"].items()}

        for name, part in cameras["parts"].items():
            entry = located["parts"][name]
            here = entry["x"], entry["y"]
            photos = list(part["reads"])
            checks = [{"page": photo, "pixels": entry["largest_pixels"]} for photo in photos[1:]]
            if part.get("panel"):
                checks.append(check((here[0], 0.0), "panel-photograph", (along[name], 0.0), cameras["limit"]))
            if "object" in part:
                checks.append({"object": part["object"], "offset": entry["offset"]})
            if name in cameras["drawn"]:
                checks.append(check(here, "drawing", on_page("drawing", cameras["drawn"][name]), DRAWN_LIMIT))
            parts[name] = {"x": here[0], "y": here[1], "height": entry["height"], "page": photos[0], "read": name, "checks": checks, "enclosed": True}

        # The lens in the emblem shows on one photograph. The panel's other parts give the depth of its face.
        lens = cameras["panel_lens"]
        face = sum(located["parts"][name]["located_y"] for name in lens["level_with"]) / len(lens["level_with"])
        camera, image = solved(lens["photo"])
        pixel = tuple(cameras["photos"][lens["photo"]]["reads"][lens["read"]])
        low, high = 0.0, 1000.0
        for _ in range(40):  # the ray climbs towards the rear edge
            height = (low + high) / 2
            place = photo_cameras.locate_level(camera, image, pixel, height, bounds)
            low, high = (height, high) if place[1] < face else (low, height)
        parts["emblem-lens"] = {"x": round(place[0], 3), "y": 0.0, "height": round(height), "page": lens["photo"], "read": lens["read"],
                                "checks": [check((place[0], 0.0), "panel-photograph", (along[lens["read"]], 0.0), cameras["limit"])], "enclosed": True}

        # The unload switch is loose on the photographs that show the load switch. One photograph shows it in its place.
        for name, view in cameras["single_view"].items():
            camera, image = solved(view["photo"])
            pixel = tuple(cameras["photos"][view["photo"]]["reads"][view["read"]])
            level = located["parts"][view["height_of"]]["height"]
            places = [photo_cameras.locate_level(camera, image, pixel, height, bounds) for height in (level, *view["heights"])]
            here = round(places[0][0], 3), round(places[0][1], 3)
            parts[name] = {"x": here[0], "y": here[1], "height": level, "page": view["photo"], "read": view["read"],
                           "at_other_heights": {str(height): [round(place[0], 3), round(place[1], 3)] for height, place in zip(view["heights"], places[1:])},
                           "checks": [check(here, "drawing", on_page("drawing", cameras["drawn"][name]), cameras["callout_limit"])], "enclosed": True}

        for name, entry in cameras["callouts"].items():
            here = objects[entry["object"]]
            checks = [check(here, "drawing", on_page("drawing", entry["read"]), cameras["callout_limit"]), {"object": entry["object"], "offset": 0.0}]
            if "slot" in entry:
                checks.append(check(here, "factory-top", on_page("factory-top", entry["slot"]), cameras["callout_limit"]))
            parts[name] = {"x": here[0], "y": here[1], "page": "table-picture", "read": entry["object"], "checks": checks, "enclosed": True}
        return {"photos": located["photos"], "parts": parts}

    def build_report(self, definition: dict[str, Any]) -> tuple[dict[str, Any], str]:
        report, markdown = super().build_report(definition)
        cameras = self.load_cameras()
        register = self.load_register(self.load_spatial_seed())
        raised = register["raised"]["parts"]
        limits = {"cameras": cameras["limit"], "callouts": cameras["callout_limit"], "drawn_targets": DRAWN_LIMIT}
        for name in raised:
            del report["photo_register"]["positions"][name]
        report["raised_parts"] = {"limits": limits, "photos": register["raised"]["photos"], "positions": raised}
        report["promotion_decision"] = report["promotion_decision"].replace("a photograph measures or confirms every placement", "a photograph or a callout of the factory drawing measures or confirms every placement")
        lines = [
            "## Back panel, targets, atom smasher and trough",
            "",
            f"Cameras fitted to the inserts place the raised parts (limit {limits['cameras']}). A part of the upright back panel stands at y = 0. Its second source is the factory photograph of the panel in the parts manual. Every callout lies within {limits['callouts']} and every drawn target within {limits['drawn_targets']}.",
            "",
            "| Part | x | y | Measured on | Other sources, distance |",
            "| --- | ---: | ---: | --- | --- |",
        ]
        for name, entry in raised.items():
            others = "; ".join(f"{c.get('page') or 'table object ' + c['object']} {c['offset']}" if "offset" in c else f"{c['page']}, reads within {c['pixels']} pixels" for c in entry["checks"] if c.get("object") != entry["read"])
            source = f"table object {entry['read']}" if entry["page"] == "table-picture" else entry["page"]
            lines.append(f"| {name} | {entry['x']} | {entry['y']} | {source} | {others} |")
        unload = raised["unload-switch"]
        heights = " and ".join(f"({x}, {y}) at height {height}" for height, (x, y) in unload["at_other_heights"].items())
        lines += ["", f"One photograph shows the unload switch in its place. Its position takes the height of the load switch, {unload['height']} table units. It would be {heights}.", ""]
        markdown = markdown.replace("## General illumination", "\n".join(lines) + "\n## General illumination", 1).replace("a photograph measures or confirms every placement", "a photograph or a callout of the factory drawing measures or confirms every placement")
        return report, markdown


# The register names each picture by its retained file; these are the sources that describe the pictures.
OPERATING, PARTS = "manual.bally.strange-science.1986.operating", "manual.bally.strange-science.1986.parts"
STRIPPED, MACHINE_B, MACHINE_C = "photo.strange-science.playfield-in-restoration", "photo.strange-science.underside-b", "photo.strange-science.underside-c"
CURATOR = StrangeScienceCurator(
    machine_id="bally.strange-science.1986",
    name="Strange Science",
    slug="strange-science-1986",
    manufacturer="bally",
    year=1986,
    root_driver="strngscc",
    register_seed_sha256="c6ee7ad1cc51f4ce4ba6f34c71aae58e84d2580d367640be646754be47bf0699",
    page_sources={
        "table-picture": "vpx-table.strange-science.1.1.0",
        "top-full": STRIPPED,
        "top-rear": STRIPPED,
        "top-front": STRIPPED,
        "front-close": STRIPPED,
        "panel-close": STRIPPED,
        "runway": STRIPPED,
        "white-back": "photo.strange-science.whitewood",
        "under-a": MACHINE_B,
        "under-b-rear": MACHINE_C,
        "under-b-middle": MACHINE_C,
        "under-b-front": MACHINE_C,
        "drawing": OPERATING,
        "factory-top": PARTS,
        "panel-photograph": PARTS,
    },
    lighting_note="One uncontrolled string: 29 sockets in the playfield and one behind the lens of the emblem on the back panel.",
    lighting_devices=("gi.playfield",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

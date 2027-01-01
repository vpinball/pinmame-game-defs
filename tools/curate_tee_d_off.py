#!/usr/bin/env python3
"""Deterministically materialize the partial Gottlieb Tee'd Off (1993) artifacts.

The register places everything that lies on the board. Parts above or below the board are added to it here:

- the billboard's golf balls and the letters of the two cardholders, read on the manual's lamp drawing and checked by
  photographs solved as cameras;
- the round spot targets and the four lamps of the gopher wheel, placed by such photographs.

One used part, the optical switch of the right ramp, has no confirmed place. It keeps the table's as ``observed``, so the
record stays partial, and the curator refuses to write anything else until a source settles it.
"""

from __future__ import annotations

import copy
import hashlib
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
import register_curator  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json  # noqa: E402
from pinmame_game_defs.validation import SPATIAL_BLOCKERS_FORMAT, validate_machine  # noqa: E402
from register_curator import CuratorError, RegisterCurator, _require  # noqa: E402

DRAWING = "manual-lamp-drawing"
# Parts that the drawing shows themselves, not only their numbers.
DRAWN = tuple(f"golf-ball-{number}" for number in range(1, 6)) + tuple(f"led-{number}" for number in (*range(2, 8), *range(12, 18)))
# The table's object for each round spot target; the cameras measure the target and the placement takes the object's place.
TARGETS = {
    "left-target-green": "sw91",
    "left-target-yellow": "sw101",
    "left-target-blue": "sw111",
    "center-target-front": "sw92",
    "center-target-middle": "sw102",
    "center-target-rear": "sw112",
}
WHEEL_LAMPS = ("wheel-lamp-front-left", "wheel-lamp-rear-left", "wheel-lamp-rear-right", "wheel-lamp-front-right")
UNSETTLED_SOURCES = ("vpx-table.tee-d-off.rothbauerw", "vpx-script.tee-d-off.rothbauerw", "manual.gottlieb.tee-d-off.1993")


@dataclass(frozen=True)
class TeedOffCurator(RegisterCurator):
    """A register curator with camera-placed parts and one placement that no source settles."""

    camera_seed_sha256: str = ""

    # The record is partial: it belongs in machines/partial, and an author-ready file of the same name may not exist.
    @property
    def author_ready_path(self) -> Path:
        return ROOT / "machines" / "partial" / self.manufacturer / f"{self.slug}.json"

    @property
    def partial_path(self) -> Path:
        return ROOT / "machines" / "author-ready" / self.manufacturer / f"{self.slug}.json"

    @property
    def camera_seed(self) -> Path:
        return self._seed("-photo-cameras.json")

    def load_cameras(self) -> dict[str, Any]:
        _require(self.camera_seed.is_file(), f"photo camera seed is missing: {self.camera_seed}")
        _require(file_sha256(self.camera_seed) == self.camera_seed_sha256, "photo camera seed differs from its reviewed digest")
        return load_json(self.camera_seed)

    def _validate_definition(self, definition: dict[str, Any]) -> None:
        register_curator._validate_schema(definition)
        machine = definition["machine"]
        _require((machine["id"], machine["year"]) == (self.machine_id, self.year), f"machine must be {self.machine_id} of {self.year}")
        coverage = definition["coverage"]
        _require((coverage["status"], coverage["missing"]) == ("partial", ["spatial_placement"]),
                 f"{self.name} stays partial for spatial_placement alone while the right ramp's optical switch has no confirmed place")
        root_driver = next((driver for driver in definition["drivers"] if driver["id"] == self.root_driver), None)
        _require(root_driver is not None and root_driver["year"] == str(self.year), f"definition seed requires root driver {self.root_driver} of {self.year}")
        register_curator._validate_sources_and_excerpts(definition)
        errors = validate_machine(definition, ROOT)
        _require(not errors, "definition seed failed repository validation: " + "; ".join(errors[:8]))

    @staticmethod
    def drawn_parts(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
        """The places of the drawn parts, each inside the drawing's controls and fitted without the nearest ones."""
        pairs = {DRAWING: playfield_register._pairs(seed, DRAWING, objects)}
        places = {}
        for name in DRAWN:
            (rough,), _ = playfield_register._locate(seed, pairs, DRAWING, [name], (9.0, 9.0))
            (places[name],), enclosed = playfield_register._locate(seed, pairs, DRAWING, [name], rough)
            _require(enclosed, f"{name} lies outside the controls of the drawing")
        return places

    @staticmethod
    def camera_objects(cameras: dict[str, Any], objects: dict[str, tuple[float, float]], drawn: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
        targets = {name: objects[item] for name, item in TARGETS.items()}
        return {**{name: tuple(point) for name, point in cameras["artwork"].items()}, **targets, **drawn}

    def evaluate_register(self, seed: dict[str, Any], spatial_seed: dict[str, Any], cameras: dict[str, Any] | None = None) -> dict[str, Any]:
        cameras = self.load_cameras() if cameras is None else cameras
        _require(set(seed.get("pages", {})) | set(cameras["photos"]) == set(self.page_sources), "photo register and camera pages differ from the named sources")
        _require(set(cameras["parts"]) == {*DRAWN, *TARGETS, *WHEEL_LAMPS}, "the camera seed holds other parts than the curator places")
        objects = {item["name"]: (item["x"], item["y"]) for item in spatial_seed["objects"]}
        try:
            result = playfield_register.evaluate(seed, objects)
            drawn = self.drawn_parts(seed, objects)
            located = photo_cameras.evaluate(cameras, self.camera_objects(cameras, objects, drawn))
        except (KeyError, ValueError) as error:
            raise CuratorError(f"photo register does not hold: {error}") from error
        for name, entry in located["parts"].items():
            photos = list(cameras["parts"][name]["reads"])
            if name in drawn:
                x, y = drawn[name]
                position = {"page": DRAWING, "checks": [{"page": photo, "offset": entry["offset"]} for photo in photos]}
            else:
                x, y = entry["x"], entry["y"]
                position = {"page": photos[0], "checks": [{"page": photo} for photo in photos[1:]]}
                if name in TARGETS:
                    position["checks"].append({"object": TARGETS[name], "offset": entry["offset"]})
            _require(name not in result["positions"], f"{name} is placed twice")
            result["positions"][name] = {"x": round(x, 3), "y": round(y, 3), "read": name, "enclosed": True, **position}
        for key in cameras["photos"]:
            result["pages"].setdefault(key, {"controls": 0})
        result["cameras"] = located
        return result

    @staticmethod
    def _without_unsettled(definition: dict[str, Any], spatial_seed: dict[str, Any]) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
        """A copy of the definition without the devices whose only placement is unsettled, and these placements."""
        unsettled = spatial_seed["unsettled_placements"]
        rest = copy.deepcopy(definition)
        found = {}
        for collection in ("inputs", "outputs"):
            kept = []
            for device in rest[collection]:
                placements = device["spatial"].get("placements", [])
                if any(placement["id"] in unsettled for placement in placements):
                    _require(len(placements) == 1 and device["spatial"]["status"] == "observed", f"{device['id']} may hold one observed placement only")
                    found[placements[0]["id"]] = placements[0]
                else:
                    kept.append(device)
            rest[collection] = kept
        _require(set(found) == set(unsettled), "the definition and the spatial seed name other unsettled placements")
        return rest, found

    def validate_placements(self, definition: dict[str, Any], spatial_seed: dict[str, Any], register: dict[str, Any]) -> None:
        rest, unsettled = self._without_unsettled(definition, spatial_seed)
        objects = {item["name"]: item for item in spatial_seed["objects"]}
        for identifier, placement in unsettled.items():
            item = objects[spatial_seed["unsettled_placements"][identifier]["object"]]
            _require((placement["x"], placement["y"]) == (item["x"], item["y"]), f"{identifier} must keep the place of the table's {item['name']}")
            _require(placement["provenance"] == {"source_refs": list(UNSETTLED_SOURCES), "status": "observed"}, f"{identifier} must stay observed")
        super().validate_placements(rest, spatial_seed, register)

    def build_report(self, definition: dict[str, Any]) -> tuple[dict[str, Any], str]:
        spatial_seed = self.load_spatial_seed()
        cameras = self.load_cameras()
        register = self.load_register(spatial_seed)
        rest, unsettled = self._without_unsettled(definition, spatial_seed)
        report, markdown = super().build_report(rest)
        placed = report["placement_status_counts"]["validated"]
        report["format"] = SPATIAL_BLOCKERS_FORMAT
        report["definition_sha256"] = hashlib.sha256(canonical_bytes(definition)).hexdigest()
        report["placement_status_counts"] = {"observed": len(unsettled), "validated": placed}
        report["unvalidated_placements"] = sorted(unsettled)
        report["unsettled_placements"] = copy.deepcopy(spatial_seed["unsettled_placements"])
        old = report["promotion_decision"]
        report["promotion_decision"] = "Not promoted: " + " ".join(entry["reason"] for entry in spatial_seed["unsettled_placements"].values()) + " Every other placement is validated, and no used playfield device is unplaced."
        objects = {item["name"]: (item["x"], item["y"]) for item in spatial_seed["objects"]}
        drawn = self.drawn_parts(load_json(self.register_seed), objects)
        spreads = photo_camera_stability.spreads(cameras, self.camera_objects(cameras, objects, drawn))
        limit = register["cameras"]["limit"]
        for name in (*TARGETS, *WHEEL_LAMPS):
            _require(spreads["parts"][name]["mixed"] <= limit, f"{name} can lie more than {limit} from its measured place")
        report["coordinate_evidence"]["photo_camera_seed_sha256"] = self.camera_seed_sha256
        report["photo_cameras"] = {"limit": limit, "photos": register["cameras"]["photos"], "parts": register["cameras"]["parts"], "stability": spreads}
        rows = [
            "## Parts above and below the board",
            "",
            f"Thirteen photographs are solved as cameras. They place the six round spot targets, which the table's objects confirm, and the four lamps of the gopher wheel. {photo_camera_stability.describe_spreads()} These ten parts stay within {limit} with the readers' own points.",
            "",
            "The golf balls and the cardholder letters are placed by the manual's lamp drawing, which draws them. The photographs agree with it within the limit, but for the five golf balls and the letter of lamp 2 the lenses alone leave more room than that, so these rest on the drawing.",
            "",
            f"| Part | Measured | Height | From table or drawing | {photo_camera_stability.SPREAD_COLUMNS} |",
            "| --- | --- | ---: | ---: | ---: | ---: |",
        ]
        for name, entry in register["cameras"]["parts"].items():
            spread = spreads["parts"][name]
            rows.append(f"| {name} | ({entry['x']}, {entry['y']}) | {entry['height']} | {entry.get('offset', '')} | {spread['worst']} | {spread['mixed']} |")
        rows += ["", photo_camera_stability.describe_ranges(spreads["lenses"]), "", "## Unsettled placements", ""]
        rows += [f"- `{identifier}` at ({unsettled[identifier]['x']}, {unsettled[identifier]['y']}), the place of the table's `{entry['object']}`. {entry['reason']}" for identifier, entry in spatial_seed["unsettled_placements"].items()]
        rows += ["", "## General illumination"]
        counts = f"The definition holds {placed} validated placements"
        for wanted in (old, counts, "## General illumination"):
            _require(markdown.count(wanted) == 1, f"the report's wording changed: {wanted}")
        markdown = markdown.replace(old, report["promotion_decision"]).replace(counts, f"{counts}, {len(unsettled)} observed placement")
        return report, markdown.replace("## General illumination", "\n".join(rows))


# The register names each picture by its retained file; these are the sources that describe the pictures.
CURATOR = TeedOffCurator(
    machine_id="gottlieb.tee-d-off.1993",
    name="Tee'd Off",
    slug="tee-d-off-1993",
    manufacturer="gottlieb",
    year=1993,
    root_driver="teedoff",
    register_seed_sha256="94aa27c142e42385ba3ff9daa13563193629d080aa37a5ccbde779fe8889c6f8",
    camera_seed_sha256="5c70b2d1d0055b74dbc8a9f8cf67040ab6cb007cb9c795975964269f79ac496d",
    page_sources={
        "table-picture": "vpx-table.tee-d-off.rothbauerw",
        DRAWING: "manual.gottlieb.tee-d-off.1993",
        "manual-switch-drawing": "manual.gottlieb.tee-d-off.1993",
        "manual-parts-drawing": "manual.gottlieb.tee-d-off.1993",
        **{
            name: f"photo.tee-d-off.{name}"
            for name in (
                "bare-playfield", "overhead-1", "overhead-2", "overhead-3", "overhead-4", "front-view-1", "front-view-2", "rear-left-1",
                "left-targets-1", "left-targets-2", "center-targets-1", "center-targets-2", "center-targets-3", "right-lane-1", "right-lane-2",
                "underside-1", "underside-2",
            )
        },
    },
    lighting_note="Each stands in a hole of its own; the lightbox has 42 more, on relay A.",
    lighting_devices=("device.tilt-relay-t",),
)


if __name__ == "__main__":
    raise SystemExit(CURATOR.main())

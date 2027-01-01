#!/usr/bin/env python3
"""Build a machine's artifacts from reviewed seeds and a photo register.

A game's curator script configures one ``RegisterCurator`` and calls its ``main``.
The definition and the recreation note are reviewed seeds: they are copied and
validated, never reinterpreted.  Every playfield placement is recomputed from the
photo register and the table objects that the spatial seed names for it.  One that
no photograph encloses stops the build, unless the register accepts it as an
extrapolation and the device's note states its figures.  ``--check`` is read-only;
``--regenerate`` never deletes a definition and never overwrites an author-ready
one that differs from the build.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import re
import sys
from collections import Counter
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from jsonschema import Draft202012Validator  # noqa: E402

import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes  # noqa: E402
from pinmame_game_defs.validation import validate_machine  # noqa: E402

SCHEMA_PATH = ROOT / "schemas" / "machine.schema.json"
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
EXTERNAL_ROOTS = {"vpx_sources", "manuals", "review_artifacts"}


class CuratorError(RuntimeError):
    """An incomplete seed or unsafe output condition."""


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CuratorError(message)


def _read_json(path: Path, label: str) -> Any:
    try:
        return load_json(path)
    except FileNotFoundError as error:
        raise CuratorError(f"{label} is missing: {path}") from error
    except json.JSONDecodeError as error:
        raise CuratorError(f"{label} is not valid JSON: {path}: {error}") from error


def _repository_file(relative: str, label: str) -> Path:
    _require("\\" not in relative, f"{label} must use a repository-relative POSIX path: {relative!r}")
    pure = PurePosixPath(relative)
    _require(not pure.is_absolute() and ".." not in pure.parts, f"{label} leaves the repository: {relative!r}")
    candidate = ROOT.joinpath(*pure.parts)
    try:
        candidate.resolve().relative_to(ROOT.resolve())
    except ValueError as error:
        raise CuratorError(f"{label} leaves the repository: {relative!r}") from error
    return candidate


def _walk_source_refs(value: Any, path: str = "$") -> Iterator[tuple[str, list[Any]]]:
    if isinstance(value, Mapping):
        if "source_refs" in value:
            refs = value["source_refs"]
            yield f"{path}.source_refs", refs if isinstance(refs, list) else []
            if not isinstance(refs, list):
                raise CuratorError(f"{path}.source_refs must be a list")
        for key, child in value.items():
            yield from _walk_source_refs(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _walk_source_refs(child, f"{path}[{index}]")


def _validate_schema(definition: dict[str, Any]) -> None:
    schema = _read_json(SCHEMA_PATH, "machine schema")
    _require(isinstance(schema, dict), "machine schema must be a JSON object")
    errors = sorted(Draft202012Validator(schema).iter_errors(definition), key=lambda error: list(error.absolute_path))
    if errors:
        rendered = "; ".join(f"{'/'.join(str(part) for part in error.absolute_path) or '$'}: {error.message}" for error in errors[:5])
        raise CuratorError(f"definition seed does not satisfy schema v2: {rendered}")


def _validate_sources_and_excerpts(definition: dict[str, Any]) -> None:
    sources = definition.get("sources")
    _require(isinstance(sources, list) and sources, "definition seed requires sources")
    source_ids: set[str] = set()
    for index, source in enumerate(sources):
        _require(isinstance(source, dict), f"sources[{index}] must be an object")
        source_id = source.get("id")
        _require(isinstance(source_id, str) and source_id, f"sources[{index}].id is required")
        _require(source_id not in source_ids, f"duplicate source id: {source_id}")
        source_ids.add(source_id)
        excerpts = source.get("excerpts", [])
        _require(isinstance(excerpts, list), f"source {source_id}.excerpts must be a list")
        for excerpt_index, excerpt in enumerate(excerpts):
            prefix = f"source {source_id}.excerpts[{excerpt_index}]"
            _require(isinstance(excerpt, dict), f"{prefix} must be an object")
            path = excerpt.get("path")
            digest = excerpt.get("sha256")
            _require(isinstance(path, str) and path, f"{prefix}.path is required")
            _require(isinstance(digest, str) and SHA256.fullmatch(digest) is not None, f"{prefix}.sha256 must be a SHA-256")
            excerpt_path = _repository_file(path, f"{prefix}.path")
            _require(excerpt_path.is_file(), f"{prefix} file is missing: {path}")
            _require(file_sha256(excerpt_path) == digest, f"{prefix} hash mismatch: {path}")
            if "image" in excerpt:
                image = excerpt["image"]
                image_digest = excerpt.get("image_sha256")
                _require(isinstance(image, str) and image, f"{prefix}.image must be a path")
                _require(isinstance(image_digest, str) and SHA256.fullmatch(image_digest) is not None, f"{prefix}.image_sha256 must be a SHA-256")
                image_path = _repository_file(image, f"{prefix}.image")
                _require(image_path.is_file(), f"{prefix} image is missing: {image}")
                _require(file_sha256(image_path) == image_digest, f"{prefix} image hash mismatch: {image}")
    for path, refs in _walk_source_refs(definition):
        _require(refs, f"{path} must name at least one source")
        unknown = sorted({ref for ref in refs if not isinstance(ref, str) or ref not in source_ids})
        _require(not unknown, f"{path} contains unknown source reference(s): {unknown}")


def _validate_spatial_seed(seed: Any) -> dict[str, Any]:
    _require(isinstance(seed, dict), "spatial seed must be a JSON object")
    required = {
        "bounds",
        "table_sha256",
        "extraction_manifest_sha256",
        "extraction_inventory",
        "objects",
        "evidence_artifacts",
        "placement_map",
        "projection_disclosures",
        "transformation",
    }
    _require(required <= set(seed), f"spatial seed is incomplete; missing {sorted(required - set(seed))}")
    bounds = seed["bounds"]
    _require(isinstance(bounds, dict) and set(bounds) == {"left", "top", "right", "bottom"}, "spatial seed bounds must contain exactly left, top, right and bottom")
    for name, value in bounds.items():
        _require(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value), f"spatial seed bounds.{name} must be finite")
    _require(bounds["right"] > bounds["left"] and bounds["bottom"] > bounds["top"], "spatial seed bounds must have positive width and height")
    for key in ("table_sha256", "extraction_manifest_sha256"):
        _require(isinstance(seed[key], str) and SHA256.fullmatch(seed[key]) is not None, f"spatial seed {key} must be a SHA-256")
    inventory = seed["extraction_inventory"]
    _require(isinstance(inventory, dict), "spatial seed extraction_inventory must be an object")
    for key in ("file_count", "total_bytes", "raw_gameitem_count"):
        value = inventory.get(key)
        _require(isinstance(value, int) and not isinstance(value, bool) and value > 0, f"spatial seed extraction_inventory.{key} must be a positive integer")
    objects = seed["objects"]
    _require(isinstance(objects, list) and objects, "spatial seed objects must be a non-empty list")
    names: set[str] = set()
    for index, item in enumerate(objects):
        prefix = f"spatial seed objects[{index}]"
        _require(isinstance(item, dict), f"{prefix} must be an object")
        _require(set(("name", "path", "raw_x", "raw_y", "x", "y")) <= set(item), f"{prefix} is incomplete")
        name = item["name"]
        _require(isinstance(name, str) and name and name not in names, f"{prefix}.name must be unique")
        names.add(name)
        _require(isinstance(item["path"], str) and item["path"], f"{prefix}.path must be a non-empty relative path")
        path = PurePosixPath(item["path"])
        _require(not path.is_absolute() and ".." not in path.parts and "\\" not in item["path"], f"{prefix}.path must stay relative")
        for coordinate in ("raw_x", "raw_y", "x", "y"):
            value = item[coordinate]
            _require(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value), f"{prefix}.{coordinate} must be finite")
        _require(0 <= item["x"] <= 1 and 0 <= item["y"] <= 1, f"{prefix} normalized coordinates must be in range")
    artifacts = seed["evidence_artifacts"]
    _require(isinstance(artifacts, list) and artifacts, "spatial seed evidence_artifacts must be a non-empty list")
    for index, artifact in enumerate(artifacts):
        prefix = f"spatial seed evidence_artifacts[{index}]"
        _require(isinstance(artifact, dict) and set(artifact) == {"root", "path", "sha256"}, f"{prefix} must contain exactly root, path and sha256")
        _require(artifact["root"] in EXTERNAL_ROOTS, f"{prefix}.root is not an approved external root")
        _require(isinstance(artifact["path"], str) and artifact["path"], f"{prefix}.path is required")
        path = PurePosixPath(artifact["path"])
        _require(not path.is_absolute() and ".." not in path.parts and "\\" not in artifact["path"], f"{prefix}.path must stay relative")
        _require(isinstance(artifact["sha256"], str) and SHA256.fullmatch(artifact["sha256"]) is not None, f"{prefix}.sha256 must be a SHA-256")
    vpx_paths = [artifact["path"] for artifact in artifacts if artifact["root"] == "vpx_sources"]
    _require(any("/extracted/" in path for path in vpx_paths), "spatial seed must pin the table extraction")
    values = seed["projection_disclosures"]
    _require(isinstance(values, list) and all(isinstance(value, str) and value.strip() for value in values), "spatial seed projection_disclosures must be a list of non-blank strings")
    placement_map = seed["placement_map"]
    _require(isinstance(placement_map, dict) and placement_map, "spatial seed placement_map must be a non-empty object")
    for identifier, entry in placement_map.items():
        _require(isinstance(entry, dict) and set(entry) in ({"positions"}, {"positions", "objects"}), f"spatial seed placement_map {identifier} must hold positions and optional objects")
        for key, names_used in entry.items():
            _require(isinstance(names_used, list) and names_used and all(isinstance(name, str) for name in names_used), f"spatial seed placement_map {identifier}.{key} must be a list of names")
        _require(set(entry.get("objects", [])) <= names, f"spatial seed placement_map {identifier} names an unknown table object")
    _require(isinstance(seed["transformation"], str) and seed["transformation"].strip(), "spatial seed transformation must be a non-blank string")
    return seed


def _devices(definition: dict[str, Any]) -> Iterator[tuple[str, dict[str, Any]]]:
    for collection_name in ("inputs", "outputs"):
        for device in definition.get(collection_name, []):
            if isinstance(device, dict):
                yield collection_name[:-1], device
    # A display is a device of the playfield only where it has a place there.
    for display in definition.get("displays", []):
        if isinstance(display, dict) and display.get("spatial", {}).get("placements"):
            yield "display", display


def _is_used_physical_playfield_candidate(device: dict[str, Any]) -> bool:
    if device.get("availability") != "used" or not isinstance(device.get("physical"), dict):
        return False
    spatial = device.get("spatial")
    return not (isinstance(spatial, dict) and spatial.get("status") == "not_applicable")


def _source_hashes(definition: dict[str, Any]) -> dict[str, str]:
    return {
        source["id"]: source["sha256"]
        for source in definition["sources"]
        if isinstance(source, dict) and isinstance(source.get("id"), str) and isinstance(source.get("sha256"), str)
    }


def _extrapolated(identifier: str, spatial_seed: dict[str, Any], register: dict[str, Any]) -> str:
    """The figures of a placement that lies outside the controls of its photographs, or an empty string."""
    claims = [register["positions"][name].get("extrapolation") for name in spatial_seed["placement_map"][identifier]["positions"]]
    return "; ".join(f"{claim['disagreement']} apart; {playfield_register.extrapolation_figures(claim)}" for claim in claims if claim)


def _display(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(path)


@dataclass(frozen=True)
class RegisterCurator:
    machine_id: str
    name: str
    slug: str
    manufacturer: str
    year: int
    root_driver: str
    register_seed_sha256: str
    page_sources: Mapping[str, str]
    lighting_note: str
    # Devices whose lamps make up the general illumination of the playfield.
    lighting_devices: tuple[str, ...] = ("gi.general-illumination",)

    def _seed(self, suffix: str) -> Path:
        return ROOT / "tools" / "seeds" / self.manufacturer / f"{self.slug}{suffix}"

    @property
    def definition_seed(self) -> Path:
        return self._seed(".json")

    @property
    def knowledge_seed(self) -> Path:
        return self._seed("-knowledge.md")

    @property
    def spatial_seed(self) -> Path:
        return self._seed("-spatial.json")

    @property
    def register_seed(self) -> Path:
        return self._seed("-photo-register.json")

    @property
    def partial_path(self) -> Path:
        return ROOT / "machines" / "partial" / self.manufacturer / f"{self.slug}.json"

    @property
    def author_ready_path(self) -> Path:
        return ROOT / "machines" / "author-ready" / self.manufacturer / f"{self.slug}.json"

    @property
    def knowledge_path(self) -> Path:
        return ROOT / "knowledge" / self.manufacturer / f"{self.slug}.md"

    @property
    def report_json_path(self) -> Path:
        return ROOT / "reports" / "spatial" / self.manufacturer / f"{self.slug}.json"

    @property
    def report_md_path(self) -> Path:
        return ROOT / "reports" / "spatial" / self.manufacturer / f"{self.slug}.md"

    def _validate_definition(self, definition: dict[str, Any]) -> None:
        _require(isinstance(definition, dict), "definition seed must be a JSON object")
        _validate_schema(definition)
        _require(definition.get("schema_version") == 2, "definition seed must be schema_version 2")
        machine = definition.get("machine")
        _require(isinstance(machine, dict), "definition seed requires machine")
        _require(machine.get("id") == self.machine_id, f"machine.id must be {self.machine_id}")
        _require(machine.get("year") == self.year, f"machine.year must be physical release year {self.year}")
        coverage = definition.get("coverage")
        _require(isinstance(coverage, dict) and coverage.get("status") == "author_ready" and coverage.get("missing") == [], f"refusing to demote the author-ready {self.name} definition")
        drivers = definition.get("drivers")
        _require(isinstance(drivers, list), "definition seed requires drivers")
        root_driver = next((driver for driver in drivers if isinstance(driver, dict) and driver.get("id") == self.root_driver), None)
        _require(root_driver is not None, f"definition seed requires root driver {self.root_driver}")
        _require(root_driver.get("year") == str(self.year), f"root driver {self.root_driver} must carry the release year {self.year}")
        _validate_sources_and_excerpts(definition)
        errors = validate_machine(definition, ROOT)
        _require(not errors, "definition seed failed repository validation: " + "; ".join(errors[:8]))

    def load_register(self, spatial_seed: dict[str, Any]) -> dict[str, Any]:
        """Evaluate the pinned photo register against the retained table objects."""
        _require(self.register_seed.is_file(), f"photo register seed is missing: {self.register_seed}")
        _require(file_sha256(self.register_seed) == self.register_seed_sha256, "photo register seed differs from its reviewed digest")
        return self.evaluate_register(_read_json(self.register_seed, "photo register seed"), spatial_seed)

    def evaluate_register(self, seed: dict[str, Any], spatial_seed: dict[str, Any]) -> dict[str, Any]:
        _require(set(seed.get("pages", {})) == set(self.page_sources), "photo register pages differ from the named sources")
        try:
            return playfield_register.evaluate(seed, {item["name"]: (item["x"], item["y"]) for item in spatial_seed["objects"]})
        except (KeyError, ValueError) as error:
            raise CuratorError(f"photo register does not hold: {error}") from error

    def expected_placement(self, identifier: str, spatial_seed: dict[str, Any], register: dict[str, Any]) -> tuple[float, float, list[str]]:
        """The coordinate and the sources that the register supports for one placement.

        A placement either takes the mean of table objects, each confirmed by its own
        register position, or the measurement of a single position.
        """
        entry = spatial_seed["placement_map"].get(identifier)
        _require(entry is not None, f"{identifier} has no measured position")
        sources = [self.page_sources["table-picture"]]
        for name in entry["positions"]:
            position = register["positions"].get(name)
            _require(position is not None, f"{identifier} names an unknown register position: {name}")
            _require(position["enclosed"] or "extrapolation" in position, f"{identifier} rests on {name}, which no photograph encloses")
            for page in [position["page"]] + [check["page"] for check in position["checks"] if "page" in check]:
                if self.page_sources[page] not in sources:
                    sources.append(self.page_sources[page])
        names = entry.get("objects")
        if names is None:
            _require(len(entry["positions"]) == 1, f"{identifier} needs exactly one measured position")
            position = register["positions"][entry["positions"][0]]
            return position["x"], position["y"], sources
        _require(len(names) == len(entry["positions"]), f"{identifier} needs one register position per table object")
        objects = {item["name"]: item for item in spatial_seed["objects"]}
        for position_name, name in zip(entry["positions"], names):
            _require(any(check.get("object") == name for check in register["positions"][position_name]["checks"]),
                     f"{identifier} uses {name}, which the register does not check at {position_name}")
        return (round(sum(objects[name]["x"] for name in names) / len(names), 6),
                round(sum(objects[name]["y"] for name in names) / len(names), 6), sources)

    def validate_placements(self, definition: dict[str, Any], spatial_seed: dict[str, Any], register: dict[str, Any]) -> None:
        seen: set[str] = set()
        for collection, device in _devices(definition):
            placements = device["spatial"].get("placements", [])
            _require(bool(placements) or not _is_used_physical_playfield_candidate(device), f"{device['id']} is used on the playfield but has no placement")
            for number, placement in enumerate(placements, 1):
                identifier = placement["id"]
                x, y, sources = self.expected_placement(identifier, spatial_seed, register)
                if collection == "display":  # a located display also names the sources of its digits
                    sources = sources + [source for source in device["provenance"]["source_refs"] if source not in sources]
                _require((placement["x"], placement["y"]) == (x, y), f"{identifier} is recorded at ({placement['x']}, {placement['y']}) but measured at ({x}, {y})")
                _require(placement["provenance"] == {"source_refs": sources, "status": "validated"}, f"{identifier} must cite exactly the pictures that measure it")
                figures = _extrapolated(identifier, spatial_seed, register)
                _require(not figures or f"placement {number} ({figures})" in device["physical"].get("notes", ""), f"{device['id']} does not state how far placement {number} lies outside the controls ({figures})")
                seen.add(identifier)
        _require(seen == set(spatial_seed["placement_map"]), f"placement map and definition differ: {sorted(seen ^ set(spatial_seed['placement_map']))}")
        used = {name for entry in spatial_seed["placement_map"].values() for name in entry["positions"]}
        _require(used == set(register["positions"]), f"register positions without a placement: {sorted(set(register['positions']) - used)}")

    def build_definition(self) -> dict[str, Any]:
        """Load a fresh deep copy so callers can never mutate the parsed seed."""
        seed = _read_json(self.definition_seed, "definition seed")
        definition = copy.deepcopy(seed)
        self._validate_definition(definition)
        spatial_seed = self.load_spatial_seed()
        self.validate_placements(definition, spatial_seed, self.load_register(spatial_seed))
        return definition

    def build_knowledge(self) -> bytes:
        try:
            knowledge = self.knowledge_seed.read_bytes()
        except FileNotFoundError as error:
            raise CuratorError(f"knowledge seed is missing: {self.knowledge_seed}") from error
        _require(knowledge, "knowledge seed must not be empty")
        try:
            decoded = knowledge.decode("utf-8")
        except UnicodeDecodeError as error:
            raise CuratorError("knowledge seed must be UTF-8") from error
        _require(decoded.strip(), "knowledge seed must not be blank")
        return knowledge

    def load_spatial_seed(self) -> dict[str, Any]:
        return _validate_spatial_seed(copy.deepcopy(_read_json(self.spatial_seed, "spatial seed")))

    def build_report(self, definition: dict[str, Any]) -> tuple[dict[str, Any], str]:
        spatial_seed = self.load_spatial_seed()
        register = self.load_register(spatial_seed)
        devices = [device for _, device in _devices(definition)]
        placements = [placement for device in devices for placement in device["spatial"].get("placements", [])]
        not_applicable = [device for device in devices if device["spatial"]["status"] == "not_applicable"]
        unplaced = [device["id"] for device in devices if _is_used_physical_playfield_candidate(device) and not device["spatial"].get("placements")]
        lighting = [next(device for device in devices if device["id"] == identifier) for identifier in self.lighting_devices]
        beyond = {placement["id"]: figures for placement in placements if (figures := _extrapolated(placement["id"], spatial_seed, register))}
        object_offsets = [check["offset"] for position in register["positions"].values() for check in position["checks"] if "object" in check]
        report = {
            "format": "pinmame-spatial-audit",
            "version": 1,
            "machine_id": definition["machine"]["id"],
            "definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
            "coverage": {key: copy.deepcopy(definition["coverage"][key]) for key in ("status", "missing")},
            "coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
            "transformation": spatial_seed["transformation"],
            "coordinate_evidence": {
                "bounds": copy.deepcopy(spatial_seed["bounds"]),
                "table_sha256": spatial_seed["table_sha256"],
                "extraction_manifest_sha256": spatial_seed["extraction_manifest_sha256"],
                "spatial_seed_sha256": hashlib.sha256(canonical_bytes(spatial_seed)).hexdigest(),
                "photo_register_seed_sha256": self.register_seed_sha256,
                "object_count": len(spatial_seed["objects"]),
                "extraction_inventory": copy.deepcopy(spatial_seed["extraction_inventory"]),
            },
            "evidence_artifacts": copy.deepcopy(spatial_seed["evidence_artifacts"]),
            "source_hashes": _source_hashes(definition),
            "placement_status_counts": dict(sorted(Counter(placement["provenance"]["status"] for placement in placements).items())),
            "not_applicable_counts": dict(sorted(Counter(device["spatial"]["reason"] for device in not_applicable).items())),
            "unvalidated_placements": [placement["id"] for placement in placements if placement["provenance"]["status"] != "validated"],
            "unplaced_physical_devices": unplaced,
            "photo_register": {
                "method": f"Openings and parts read on each picture. Each photograph is fitted to the table's playfield picture by a homography. Every check must lie within {register['limit']}, and the fit leaves out the controls within {playfield_register.HOLD_OUT} of the position it measures or checks.",
                "sources": dict(self.page_sources),
                "pages": register["pages"],
                "positions": register["positions"],
                "open_holes": register["open_holes"],
            },
            "general_illumination": {
                "device": ", ".join(device["id"] for device in lighting),
                "bulbs": sum(device["physical"]["quantity"] for device in lighting),
                "note": self.lighting_note,
            },
            "projection_disclosures": list(spatial_seed["projection_disclosures"]),
            "promotion_decision": "Promoted: a photograph measures or confirms every placement inside its controls, and no used playfield device is unplaced.",
        }
        if beyond:
            report["extrapolated_placements"] = beyond
            report["promotion_decision"] = f"Promoted: a photograph measures or confirms every placement inside its controls, except {len(beyond)} that photographs of two boards extrapolate, and no used playfield device is unplaced."
        if "unplaced_part" in spatial_seed:
            report["promotion_decision"] = f"{report['promotion_decision'][:-1]} but {spatial_seed['unplaced_part']}."
        machine = definition["machine"]
        lines = [
            f"# {machine['name']} ({machine['manufacturer']} {machine['year']}) spatial audit",
            "",
            f"Coverage is **{definition['coverage']['status'].replace('_', ' ')}**. {report['promotion_decision']}",
            "",
            f"The definition holds {len(placements)} validated placements and {len(not_applicable)} controlled not-applicable records.",
            "",
            "## Frame and method",
            "",
            f"The frame is the retained table: {spatial_seed['bounds']['right']} × {spatial_seed['bounds']['bottom']} units, SHA-256 `{spatial_seed['table_sha256']}`, extraction manifest `{spatial_seed['extraction_manifest_sha256']}` over {spatial_seed['extraction_inventory']['file_count']} files. {spatial_seed['transformation']}",
            f"[Pictures, reads and fits](../../../evidence/excerpts/{self.machine_id}/photo-register.md)",
            "",
            "| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |",
            "| --- | --- | ---: | ---: | ---: |",
        ]
        lines += [f"| {name} | `{self.page_sources[name]}` | {row['controls']} | {row['residual_max']} | {row['leave_one_out_max']} |" for name, row in register["pages"].items() if row["controls"]]
        lines += [
            "",
            f"The table objects used lie at most {max(object_offsets)} from the measured parts. Every check stays within {register['limit']}.",
        ]
        if beyond:
            lines += ["", "These placements lie outside the controls of their photographs. The photographs of two boards agree on each:", ""]
            lines += [f"- `{identifier}`: {figures}." for identifier, figures in beyond.items()]
        lines += [
            "",
            "## General illumination",
            "",
            f"{report['general_illumination']['bulbs']} bulbs: {self.lighting_note} [Count and wiring](../../../evidence/excerpts/{self.machine_id}/general-illumination.md)",
            "",
            "## Projection disclosures",
            "",
        ]
        lines += [f"- {item}" for item in report["projection_disclosures"]]
        lines.append("")
        return report, "\n".join(lines)

    def build_artifacts(self) -> tuple[bytes, bytes, bytes, bytes]:
        definition = self.build_definition()
        report, report_markdown = self.build_report(definition)
        return canonical_bytes(definition), self.build_knowledge(), canonical_bytes(report), report_markdown.encode("utf-8")

    def _refuse_unsafe_outputs(self, outputs: tuple[tuple[Path, bytes], ...], explicit_definition: bool, writing: bool) -> None:
        """Refuse a surviving partial, a test copy aimed at a real definition, and any changed author-ready file."""
        _require(not self.partial_path.exists(), f"a partial definition still exists: {self.partial_path}; remove it by hand")
        paths = [path.resolve() for path, _ in outputs]
        _require(len(set(paths)) == len(paths), "refusing outputs that share a path")
        target = outputs[0][0]
        _require(self.partial_path.resolve() not in paths, f"refusing to write the retired partial definition: {self.partial_path}")
        _require(not explicit_definition or target.resolve() != self.author_ready_path.resolve(), f"--definition must name a copy, not {self.author_ready_path}")
        _require(self.author_ready_path.resolve() not in paths[1:], f"refusing to write a note or report over {self.author_ready_path}")
        if not writing:
            return
        for path, content in outputs:
            if not path.is_file() or path.suffix != ".json" or path.read_bytes() == content:
                continue
            try:
                existing = load_json(path)
            except json.JSONDecodeError:
                continue
            if isinstance(existing, dict) and existing.get("format") == "pinmame-machine-definition" and existing.get("coverage", {}).get("status") == "author_ready":
                raise CuratorError(f"refusing to overwrite a changed author-ready definition: {path}")

    def write_artifacts(self, outputs: tuple[tuple[Path, bytes], ...], explicit_definition: bool = False) -> None:
        self._refuse_unsafe_outputs(outputs, explicit_definition, writing=True)
        for path, content in outputs:
            write_bytes(path, content)

    def main(self) -> int:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("--definition", type=Path, default=None, help="definition target override for tests")
        parser.add_argument("--knowledge", type=Path, default=self.knowledge_path, help="knowledge target override for tests")
        parser.add_argument("--report-json", type=Path, default=self.report_json_path, help="spatial JSON target override for tests")
        parser.add_argument("--report-md", type=Path, default=self.report_md_path, help="spatial Markdown target override for tests")
        mode = parser.add_mutually_exclusive_group(required=True)
        mode.add_argument("--check", action="store_true", help="fail on any drift and never write")
        mode.add_argument("--regenerate", action="store_true", help="write only the four requested targets")
        args = parser.parse_args()
        try:
            definition, knowledge, report_json, report_md = self.build_artifacts()
            outputs = ((args.definition or self.author_ready_path, definition), (args.knowledge, knowledge), (args.report_json, report_json), (args.report_md, report_md))
            self._refuse_unsafe_outputs(outputs, args.definition is not None, writing=args.regenerate)
            if args.check:
                drifted = False
                for path, wanted in outputs:
                    if not path.is_file() or path.read_bytes() != wanted:
                        print(f"canonical content mismatch: {_display(path)}", file=sys.stderr)
                        drifted = True
                if drifted:
                    return 1
                print(f"{self.name}: definition, knowledge note and spatial audit match the deterministic curator.")
                return 0
            self.write_artifacts(outputs, args.definition is not None)
            for path, _ in outputs:
                print(f"wrote {_display(path)}")
            return 0
        except (CuratorError, OSError) as error:
            print(str(error), file=sys.stderr)
            return 1

"""Materialize the seed-owned Williams Taxi (1988) definition deterministically.

The complete canonical machine JSON and literal recreation knowledge are curator-owned inputs:
this tool never reconstructs source facts, updates a catalog, or writes coverage reports.  It only
checks and materializes the Taxi paths derived from those inputs.  ``--check`` is the default and
fails closed on malformed or non-canonical inputs, stale artifacts, repository-excerpt drift, and
an opposing-status definition.  ``--verify-retained`` separately verifies the external evidence
binding register against caller-provided read-only roots.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path, PurePosixPath
from typing import Any, Mapping

from pinmame_game_defs.jsonio import canonical_bytes, write_json, write_text
from pinmame_game_defs.schema_validation import validate_against_schema
from pinmame_game_defs.validation import validate_machine
import drawing_callouts
import photo_camera_stability
import photo_cameras
import playfield_register
from build_external_evidence_manifest import check_manifest


ROOT = Path(__file__).resolve().parents[1]

MACHINE_ID = "williams.taxi.1988"
SEED_RELATIVE_PATH = Path("tools/seeds/williams/taxi-1988.json")
KNOWLEDGE_SEED_RELATIVE_PATH = Path("tools/seeds/williams/taxi-1988.md")
EVIDENCE_BINDING_RELATIVE_PATH = Path("tools/seeds/williams/taxi-1988-evidence.json")
REGISTER_SEED_RELATIVE_PATH = Path("tools/seeds/williams/taxi-1988-photo-register.json")
CAMERA_SEED_RELATIVE_PATH = Path("tools/seeds/williams/taxi-1988-photo-cameras.json")
CALLOUT_SEED_RELATIVE_PATH = Path("tools/seeds/williams/taxi-1988-callouts.json")
KNOWLEDGE_RELATIVE_PATH = Path("knowledge/williams/taxi-1988.md")
SPATIAL_REPORT_RELATIVE_PATH = Path("reports/spatial/williams/taxi-1988.json")
SPATIAL_REPORT_MARKDOWN_RELATIVE_PATH = Path("reports/spatial/williams/taxi-1988.md")
PARTIAL_RELATIVE_PATH = Path("machines/partial/williams/taxi-1988.json")
AUTHOR_READY_RELATIVE_PATH = Path("machines/author-ready/williams/taxi-1988.json")

SWITCH_GROUP = "pinmame.input.switch"
DIP_GROUP = "pinmame.input.dip"
SOLENOID_GROUP = "pinmame.output.solenoid"
LAMP_GROUP = "pinmame.output.lamp"

DRIVER_IDS = frozenset({"taxi_l4", "taxi_l5c", "taxi_l5cm", "taxi_l3", "taxi_lu1", "taxi_lg1", "taxi_p5"})
EXPECTED_SWITCH_BINDINGS = frozenset(range(-7, -3)) | frozenset(range(1, 65)) | frozenset(range(81, 89))
EXPECTED_SOLENOID_BINDINGS = frozenset(range(1, 51))
EXPECTED_LAMP_BINDINGS = frozenset(range(1, 65))
SHA256_PATTERN = re.compile(r"[0-9a-f]{64}\Z")


def _path(root: Path, relative_path: Path) -> Path:
	return root / relative_path


def _read_json(path: Path, label: str) -> tuple[dict[str, Any], bytes]:
	if not path.is_file():
		raise RuntimeError(f"Taxi {label} is missing: {path}")
	try:
		raw = path.read_bytes()
		value = json.loads(raw.decode("utf-8"))
	except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
		raise RuntimeError(f"Taxi {label} is malformed: {path}: {error}") from error
	if not isinstance(value, dict):
		raise RuntimeError(f"Taxi {label} must be a JSON object: {path}")
	return value, raw


def _canonical_json(path: Path, label: str) -> dict[str, Any]:
	value, raw = _read_json(path, label)
	if raw != canonical_bytes(value):
		raise RuntimeError(f"Taxi {label} is not canonical UTF-8 JSON: {path}")
	return value


def _seed_path(root: Path) -> Path:
	return _path(root, SEED_RELATIVE_PATH)


def _knowledge_seed_path(root: Path) -> Path:
	return _path(root, KNOWLEDGE_SEED_RELATIVE_PATH)


def _definition_paths(definition: Mapping[str, Any], root: Path) -> tuple[Path, Path]:
	coverage = definition.get("coverage")
	status = coverage.get("status") if isinstance(coverage, Mapping) else None
	if status == "partial":
		return _path(root, PARTIAL_RELATIVE_PATH), _path(root, AUTHOR_READY_RELATIVE_PATH)
	if status == "author_ready":
		return _path(root, AUTHOR_READY_RELATIVE_PATH), _path(root, PARTIAL_RELATIVE_PATH)
	raise RuntimeError(f"Taxi seed has unsupported coverage status {status!r}; only partial or author_ready can be materialized")


def _validation_errors(definition: dict[str, Any]) -> list[str]:
	errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", "Taxi seed")
	errors.extend(validate_machine(definition))
	return errors


def _binding_index(definition: Mapping[str, Any], collection_name: str) -> dict[tuple[str, int], dict[str, Any]]:
	collection = definition.get(collection_name)
	if not isinstance(collection, list):
		raise RuntimeError(f"Taxi seed {collection_name} must be an array")
	indexed: dict[tuple[str, int], dict[str, Any]] = {}
	for index, item in enumerate(collection):
		if not isinstance(item, dict):
			raise RuntimeError(f"Taxi seed {collection_name}[{index}] must be an object")
		binding = item.get("binding")
		if not isinstance(binding, dict) or not isinstance(binding.get("group"), str) or not isinstance(binding.get("device"), int):
			raise RuntimeError(f"Taxi seed {collection_name}[{index}] has no numeric controller binding")
		key = (binding["group"], binding["device"])
		if key in indexed:
			raise RuntimeError(f"Taxi seed duplicates {collection_name} binding {key}")
		indexed[key] = item
	return indexed


def _assert_exact_taxi_contract(definition: dict[str, Any]) -> None:
	"""Check only the settled controller topology, never semantic source content."""
	errors: list[str] = []
	machine = definition.get("machine")
	if not isinstance(machine, dict) or machine.get("id") != MACHINE_ID:
		errors.append(f"machine.id must be {MACHINE_ID!r}")

	drivers = definition.get("drivers")
	driver_ids = {driver.get("id") for driver in drivers if isinstance(driver, dict)} if isinstance(drivers, list) else set()
	if driver_ids != DRIVER_IDS or not isinstance(drivers, list) or len(drivers) != len(DRIVER_IDS):
		errors.append(f"drivers must be exactly {sorted(DRIVER_IDS)!r}")

	controller = definition.get("controller")
	if not isinstance(controller, dict) or controller.get("platform") != "pinmame.system-11":
		errors.append("controller.platform must be pinmame.system-11 for the pinned GEN_S11B Taxi driver")

	inputs = _binding_index(definition, "inputs")
	expected_inputs = {(SWITCH_GROUP, address) for address in EXPECTED_SWITCH_BINDINGS} | {(DIP_GROUP, 0)}
	if set(inputs) != expected_inputs or len(inputs) != 77:
		errors.append("inputs must be exactly diagnostics -7..-4, matrix 1..64, flipper column 81..88, and country DIP 0 (77 total)")
	for address in set(range(1, 65)) - {2}:
		if inputs.get((SWITCH_GROUP, address), {}).get("kind") != "switch":
			errors.append(f"matrix switch {address} must remain a switch input")
	matrix_two = inputs.get((SWITCH_GROUP, 2))
	if not matrix_two or matrix_two.get("kind") != "virtual":
		errors.append("matrix switch 2 must remain a virtual mux-feedback input")
	elif "physical" in matrix_two:
		errors.append("matrix switch 2 virtual mux-feedback input must not carry physical metadata")
	if inputs.get((DIP_GROUP, 0), {}).get("kind") != "dip_switch":
		errors.append("country DIP 0 must be a dip_switch input")

	outputs = _binding_index(definition, "outputs")
	expected_outputs = {(SOLENOID_GROUP, address) for address in EXPECTED_SOLENOID_BINDINGS} | {(LAMP_GROUP, address) for address in EXPECTED_LAMP_BINDINGS}
	if set(outputs) != expected_outputs or len(outputs) != 114:
		errors.append("outputs must be exactly solenoids 1..50 and lamps 1..64 (114 total)")
	for address in range(45, 49):
		if outputs.get((SOLENOID_GROUP, address), {}).get("kind") != "virtual":
			errors.append(f"solenoid {address} must remain a synthetic virtual flipper state")

	for source_address, matrix_address in ((82, 57), (84, 58)):
		source = inputs.get((SWITCH_GROUP, source_address))
		destination = inputs.get((SWITCH_GROUP, matrix_address))
		if not source or source.get("availability") != "used":
			errors.append(f"flipper-column switch {source_address} must be used")
			continue
		if not destination:
			errors.append(f"Taxi matrix switch {matrix_address} is missing")
			continue
		relationships = definition.get("relationships")
		pairs = {
			(item.get("source"), item.get("destination"))
			for item in relationships
			if isinstance(item, dict) and item.get("kind") == "direct"
		} if isinstance(relationships, list) else set()
		if (source.get("id"), destination.get("id")) not in pairs:
			errors.append(f"flipper-column switch {source_address} must directly copy to matrix switch {matrix_address}")

	displays = definition.get("displays")
	if not isinstance(displays, list) or len(displays) != 3 or any(not isinstance(display, dict) or display.get("kind") != "segment" for display in displays):
		errors.append("Taxi must enumerate exactly three segment displays")
	else:
		widths = sorted(display.get("width") for display in displays)
		if widths != [7, 16, 16]:
			errors.append("Taxi displays must be two 16-character score displays and one seven-digit Jackpot/Meter display")

	if errors:
		raise RuntimeError("Taxi seed violates its settled controller contract:\n- " + "\n- ".join(errors))


# These effects are projected onto the place of the switch that their coil's ball or target bank works.
SHARED_PLACES = {
	"placement.solenoid-1.outhole": "placement.switch-10.outhole",
	"placement.solenoid-4.sw28": "placement.switch-28.sw28",
}
# These two inserts keep the table light's coordinates, which the register compares with the photographs.
TABLE_INSERTS = ("placement.lamp-37.l37", "placement.lamp-44.l44")


def locate_beyond(seed: Mapping[str, Any], objects: Mapping[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Locate the raised parts under ``beyond``, which no control encloses. This measures them and confirms nothing."""
	bounds = tuple(seed["bounds"])
	cameras, ground = {}, []
	for key, photo in seed["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		points = [(tuple(photo["reads"][read]), tuple(objects[target])) for read, target in photo["controls"].items()]
		cameras[key] = (photo_cameras.solve_camera(photo["start"], size, [(pixel, [x * bounds[0], y * bounds[1], 0.0]) for pixel, (x, y) in points]), size)
		ground += [target for _, target in points]
	corners = playfield_register.hull(ground)
	result: dict[str, dict[str, Any]] = {}
	for name, part in seed["beyond"].items():
		views = [(*cameras[key], tuple(seed["photos"][key]["reads"][read])) for key, read in part["reads"].items()]
		if "level_with" in part:
			[view] = views
			place, spread = photo_cameras.locate_level(*view, result[part["level_with"]]["height"], bounds), 0.0
		else:
			place, spread = photo_cameras.locate(views, bounds)
		if spread > seed["pixel_limit"]:
			raise ValueError(f"{name}: its reads disagree by {spread:.1f} pixels")
		distance = playfield_register.beyond((place[0], place[1]), corners)
		if not distance:
			raise ValueError(f"{name}: the controls enclose it, so it belongs to the parts that the photographs confirm")
		result[name] = {"x": round(place[0], 3), "y": round(place[1], 3), "height": round(place[2]), "photos": len(views), "largest_pixels": round(spread, 1), "beyond_hull": round(distance, 3)}
	return result


def raised_spreads(seed: Mapping[str, Any], objects: Mapping[str, tuple[float, float]], offsets: Mapping[str, float]) -> dict[str, Any]:
	"""How far each raised part can lie from its place over every lens that the controls allow. A part that settles a placement needs
	two readers and has to stay within the limit, from the table's anchor too where the record keeps that."""
	spreads = photo_camera_stability.spreads({**seed, "parts": {**seed["parts"], **seed["beyond"]}}, dict(objects))
	for name in seed["parts"]:
		item = spreads["parts"][name]
		if not item["read_twice"]:
			raise RuntimeError(f"{name}: only one reader has read it")
		reach = item["mixed"] + offsets[name]
		if reach > seed["limit"]:
			raise RuntimeError(f"{name}: over the lenses that the controls allow it can lie {reach:.3f} from its place")
	return spreads


def measure(definition: Mapping[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""Recompute the photograph and drawing measurements and require the seed's placements to state them."""
	register_path, camera_path, callout_path = (_path(root, path) for path in (REGISTER_SEED_RELATIVE_PATH, CAMERA_SEED_RELATIVE_PATH, CALLOUT_SEED_RELATIVE_PATH))
	register_seed, _ = _read_json(register_path, "photo register seed")
	camera_seed, _ = _read_json(camera_path, "photo camera seed")
	callout_seed, _ = _read_json(callout_path, "drawing callout seed")
	placements = drawing_callouts.placements_of(definition)
	states = {
		placement["id"]: placement["provenance"]["status"]
		for collection in ("inputs", "outputs")
		for device in definition[collection]
		for placement in (device.get("spatial") or {}).get("placements") or []
	}
	# The scan is fitted to the table's own playfield picture; the undersides and cameras are fitted to the scan.
	scan = register_seed["pages"]["scan"]
	transform = playfield_register.homography(playfield_register._pairs(register_seed, "scan", {}))
	objects = {f"scan.{name}": playfield_register.project(transform, tuple(read["pixel"])) for name, read in scan["reads"].items()}
	for placement_id in TABLE_INSERTS:
		objects[f"lamp-insert.{placement_id.rpartition('.l')[2]}"] = placements[placement_id]

	errors: list[str] = []
	confirmed = set()
	register = playfield_register.evaluate(register_seed, objects)
	for name, item in register["positions"].items():
		point = (item["x"], item["y"])
		if name not in TABLE_INSERTS and point != tuple(placements[name]):
			errors.append(f"{name} must be published at {point}")
		if item["enclosed"] or "extrapolation" in item:
			confirmed.add(name)
	cameras = photo_cameras.evaluate(camera_seed, objects)
	offsets = photo_cameras.check_placements(camera_seed, cameras, placements)
	beyond = locate_beyond(camera_seed, objects)
	for name, part in (camera_seed["parts"] | camera_seed["beyond"]).items():
		placement_id = part.get("placement")
		if placement_id is None:
			continue
		item = beyond.get(name) or cameras["parts"][name]
		if name not in beyond:
			confirmed.add(placement_id)
		point = (item["x"], item["y"])
		# The switches of the gates and ramps keep their table anchors, which check_placements compares.
		if (name in beyond or not placement_id.startswith("placement.switch-")) and point != tuple(placements[placement_id]):
			errors.append(f"{placement_id} must be published at {point}")
	callouts = drawing_callouts.evaluate(callout_seed, placements, callout_seed["limit"])
	confirmed.update(name for name, item in callouts["placements"].items() if item["agrees"])
	for effect, switch in SHARED_PLACES.items():
		if placements[effect] == placements[switch] and switch in confirmed:
			confirmed.add(effect)
	for name, state in states.items():
		if (state == "validated") != (name in confirmed):
			errors.append(f"{name} is {state}, but the measurements {'confirm' if name in confirmed else 'do not confirm'} it")
	if errors:
		raise RuntimeError("Taxi placements disagree with their measurements:\n- " + "\n- ".join(errors))
	return {
		"callout_check": drawing_callouts.summary(callout_seed, callouts, CALLOUT_SEED_RELATIVE_PATH.as_posix(), hashlib.sha256(callout_path.read_bytes()).hexdigest()),
		"photo_measurement": {
			"register_seed": REGISTER_SEED_RELATIVE_PATH.as_posix(), "register_seed_sha256": hashlib.sha256(register_path.read_bytes()).hexdigest(),
			"register": register, "not_used_as_checks": register_seed["not_used_as_checks"],
			"camera_seed": CAMERA_SEED_RELATIVE_PATH.as_posix(), "camera_seed_sha256": hashlib.sha256(camera_path.read_bytes()).hexdigest(),
			"cameras": cameras, "beyond_controls": beyond, "camera_placement_offsets": offsets, "spreads": raised_spreads(camera_seed, objects, offsets),
		},
	}


def build(root: Path = ROOT) -> dict[str, Any]:
	"""Read and validate the canonical Taxi machine seed without modifying it."""
	definition = _canonical_json(_seed_path(root), "machine seed")
	errors = _validation_errors(definition)
	if errors:
		raise RuntimeError("Taxi machine seed is malformed:\n- " + "\n- ".join(errors))
	_assert_exact_taxi_contract(definition)
	_binding_register(root)
	return definition


def knowledge_text(root: Path = ROOT) -> str:
	"""Return the literal, seed-owned Taxi knowledge note unchanged."""
	path = _knowledge_seed_path(root)
	if not path.is_file():
		raise RuntimeError(f"Taxi knowledge seed is missing: {path}")
	try:
		# Decode bytes directly rather than using text-mode newline translation: this is a literal
		# source, so even its line endings must survive materialization unchanged.
		return path.read_bytes().decode("utf-8")
	except (OSError, UnicodeDecodeError) as error:
		raise RuntimeError(f"Taxi knowledge seed is malformed UTF-8: {path}: {error}") from error


def _safe_repository_path(root: Path, relative: str, label: str) -> Path:
	if not isinstance(relative, str):
		raise RuntimeError(f"Taxi {label} path must be a string")
	parts = PurePosixPath(relative).parts
	if not parts or PurePosixPath(relative).is_absolute() or ".." in parts or "\\" in relative or any(":" in part for part in parts):
		raise RuntimeError(f"Taxi {label} path must be a safe repository-relative POSIX path: {relative!r}")
	candidate = root.joinpath(*parts)
	try:
		candidate.resolve().relative_to(root.resolve())
	except ValueError as error:
		raise RuntimeError(f"Taxi {label} path escapes the repository root: {relative!r}") from error
	return candidate


def _verify_file_digest(path: Path, expected_size: int | None, expected_sha256: str, label: str) -> None:
	if not path.is_file():
		raise RuntimeError(f"Taxi {label} is missing: {path}")
	if expected_size is not None and path.stat().st_size != expected_size:
		raise RuntimeError(f"Taxi {label} size drifted: {path}")
	actual = hashlib.sha256(path.read_bytes()).hexdigest()
	if actual != expected_sha256:
		raise RuntimeError(f"Taxi {label} SHA-256 drifted: {path}")


def _verify_repository_excerpts(definition: Mapping[str, Any], root: Path) -> None:
	sources = definition.get("sources")
	if not isinstance(sources, list):
		raise RuntimeError("Taxi seed sources must be an array")
	for source in sources:
		if not isinstance(source, dict):
			continue
		for excerpt in source.get("excerpts", []):
			if not isinstance(excerpt, dict):
				raise RuntimeError("Taxi seed contains a malformed source excerpt")
			path_text = excerpt.get("path")
			if not isinstance(path_text, str) or not path_text.startswith("evidence/excerpts/"):
				raise RuntimeError(f"Taxi excerpt must remain under evidence/excerpts/: {path_text!r}")
			sha256 = excerpt.get("sha256")
			if not isinstance(sha256, str) or not SHA256_PATTERN.fullmatch(sha256):
				raise RuntimeError(f"Taxi excerpt has an invalid SHA-256: {path_text!r}")
			_verify_file_digest(_safe_repository_path(root, path_text, "excerpt"), None, sha256, "repository excerpt")
			if "image" in excerpt:
				image = excerpt.get("image")
				image_sha256 = excerpt.get("image_sha256")
				if not isinstance(image, str) or not isinstance(image_sha256, str) or not SHA256_PATTERN.fullmatch(image_sha256):
					raise RuntimeError(f"Taxi excerpt image is malformed: {path_text!r}")
				_verify_file_digest(_safe_repository_path(root, image, "excerpt image"), None, image_sha256, "repository excerpt image")


def _report_device_record(device: Mapping[str, Any]) -> dict[str, Any]:
	return {
		"id": device.get("id"),
		"label": device.get("label"),
		"binding": device.get("binding"),
		"kind": device.get("kind"),
		"physical": device.get("physical"),
		"provenance": device.get("provenance"),
	}


def build_spatial_report(definition: dict[str, Any], measurements: Mapping[str, Any] | None = None) -> dict[str, Any]:
	"""Project the spatial and source facts of the canonical seed and the measurements behind them."""
	coverage = definition["coverage"]
	status = coverage["status"]
	located: list[dict[str, Any]] = []
	not_applicable: list[dict[str, Any]] = []
	unplaced_physical: list[dict[str, Any]] = []
	projection_disclosures: list[dict[str, Any]] = []

	for collection_name in ("inputs", "outputs"):
		for device in definition[collection_name]:
			spatial = device.get("spatial")
			if isinstance(spatial, dict) and spatial.get("status") == "not_applicable":
				record = _report_device_record(device)
				record["reason"] = spatial.get("reason")
				record["spatial_provenance"] = spatial.get("provenance")
				not_applicable.append(record)
				continue
			if isinstance(spatial, dict) and isinstance(spatial.get("placements"), list):
				record = _report_device_record(device)
				record["spatial"] = spatial
				located.append(record)
				physical = device.get("physical")
				if isinstance(physical, dict) and isinstance(physical.get("notes"), str) and "project" in physical["notes"].casefold():
					projection_disclosures.append(record)
				continue
			if isinstance(device.get("physical"), dict):
				unplaced_physical.append(_report_device_record(device))

	source_hashes = []
	for source in definition["sources"]:
		source_hashes.append({
			"id": source.get("id"),
			"kind": source.get("kind"),
			"uri": source.get("uri"),
			"locator": source.get("locator"),
			"sha256": source.get("sha256"),
			"excerpts": [
				{
					"id": excerpt.get("id"),
					"path": excerpt.get("path"),
					"sha256": excerpt.get("sha256"),
					"image": excerpt.get("image"),
					"image_sha256": excerpt.get("image_sha256"),
				}
				for excerpt in source.get("excerpts", [])
			],
		})

	promotion = {
		"seed_status": status,
		"missing": coverage["missing"],
		"decision": "author_ready as declared by the canonical seed" if status == "author_ready" else "partial; promotion is not declared while coverage.missing is non-empty",
	}
	return {
		"format": "pinmame-spatial-audit" if status == "author_ready" else "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": definition["machine"]["id"],
		"coordinate_convention": {
			"space": "playfield",
			"x": "0=left, 1=right in player view",
			"y": "0=rear/backglass end, 1=apron end in player view",
		},
		"definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
		"source_hashes": source_hashes,
		"located_devices": located,
		"projection_disclosures": projection_disclosures,
		"unplaced_physical_devices": unplaced_physical,
		"not_applicable_devices": not_applicable,
		"coverage": {"status": status, "missing": coverage["missing"]},
		"promotion_decision": promotion,
		"emitter_policy": "Each emitted placement is reproduced as its own seed placement. Glow sprites and render helpers are not physical socket proof unless the canonical seed records a physical placement and provenance.",
		**(measurements or {}),
	}


def _measurements(definition: Mapping[str, Any], root: Path) -> dict[str, Any]:
	"""Measure whenever a placement has something to be measured against; a record without placements needs no seeds."""
	placed = drawing_callouts.placements_of(definition)
	return measure(definition, root) if placed else {}


def _binding_text(record: Mapping[str, Any]) -> str:
	binding = record.get("binding")
	if not isinstance(binding, Mapping):
		return "unbound"
	return f"{binding.get('group')} {binding.get('device')}"


def render_spatial_report(report: dict[str, Any]) -> str:
	"""Render the machine-specific report without reading non-seed evidence."""
	lines = [
		f"# Spatial report — {report['machine_id']}",
		"",
		f"Format: `{report['format']}` v{report['version']}",
		f"Definition SHA-256: `{report['definition_sha256']}`",
		"",
		"## Coordinate convention",
		"",
		f"- `{report['coordinate_convention']['x']}`",
		f"- `{report['coordinate_convention']['y']}`",
		"",
		"## Coverage and promotion decision",
		"",
		f"- Seed status: `{report['coverage']['status']}`",
		f"- Missing coverage: `{json.dumps(report['coverage']['missing'], ensure_ascii=False)}`",
		f"- Decision: {report['promotion_decision']['decision']}",
		"",
		"## Source hashes and repository excerpts",
		"",
	]
	for source in report["source_hashes"]:
		lines.append(f"- `{source['id']}` ({source['kind']}): `{source['sha256']}`")
		lines.append(f"  - {source['uri']} — {source['locator']}")
		for excerpt in source["excerpts"]:
			lines.append(f"  - `{excerpt['id']}` — `{excerpt['path']}` SHA-256 `{excerpt['sha256']}`")
			if excerpt.get("image") is not None:
				lines.append(f"    - image `{excerpt['image']}` SHA-256 `{excerpt['image_sha256']}`")

	lines.extend(["", "## Exact seeded placements", ""])
	if report["located_devices"]:
		for device in report["located_devices"]:
			lines.append(f"- `{device['id']}` ({_binding_text(device)}): `{device['spatial']['status']}`")
			for placement in device["spatial"]["placements"]:
				lines.append(f"  - `{placement['id']}` — {placement['role']} at ({placement['x']}, {placement['y']}); sources `{', '.join(placement['provenance']['source_refs'])}`")
	else:
		lines.append("- None recorded by the canonical seed.")

	lines.extend(["", "## Projection disclosures", ""])
	if report["projection_disclosures"]:
		for device in report["projection_disclosures"]:
			lines.append(f"- `{device['id']}` ({_binding_text(device)}): {device['physical']['notes']}")
	else:
		lines.append("- No placement notes explicitly disclose a projection.")

	lines.extend(["", "## Unplaced physical devices", ""])
	if report["unplaced_physical_devices"]:
		for device in report["unplaced_physical_devices"]:
			lines.append(f"- `{device['id']}` ({_binding_text(device)})")
	else:
		lines.append("- None recorded by the canonical seed.")

	lines.extend(["", "## Controlled not-applicable spatial records", ""])
	if report["not_applicable_devices"]:
		for device in report["not_applicable_devices"]:
			lines.append(f"- `{device['id']}` ({_binding_text(device)}): `{device['reason']}`")
	else:
		lines.append("- None recorded by the canonical seed.")

	if "photo_measurement" in report:
		measured = report["photo_measurement"]
		callouts = report["callout_check"]
		lines.extend(["", "## Measurements", ""])
		lines.append(f"- Photograph register `{measured['register_seed']}` SHA-256 `{measured['register_seed_sha256']}`: {len(measured['register']['positions'])} positions.")
		lines.append(f"- Photograph cameras `{measured['camera_seed']}` SHA-256 `{measured['camera_seed_sha256']}`: {len(measured['cameras']['parts'])} parts.")
		lines.append(f"- Drawing callouts `{CALLOUT_SEED_RELATIVE_PATH.as_posix()}` SHA-256 `{callouts['seed_sha256']}`.")
		for name, item in measured["register"]["positions"].items():
			checks = "; ".join(f"{check.get('page') or check['object']} {check['offset']}" for check in item["checks"])
			line = f"  - `{name}` at ({item['x']}, {item['y']}): {checks}"
			if "extrapolation" in item:
				line += f"; outside the controls, the two photographs {item['extrapolation']['disagreement']} apart ({playfield_register.extrapolation_figures(item['extrapolation'])})"
			lines.append(line)
		for name, item in measured["cameras"]["parts"].items():
			lines.append(f"  - {name} at ({item['x']}, {item['y']}), height {item['height']}, {item['photos']} photographs")
		for name, item in measured["beyond_controls"].items():
			lines.append(f"  - {name} at ({item['x']}, {item['y']}), {item['beyond_hull']} beyond the controls: measured, not confirmed")
		lines += ["", "How firm the raised parts are:", "", f"| Part | Reading difference, pixels | {photo_camera_stability.SPREAD_COLUMNS} | Read twice |", "| --- | ---: | ---: | ---: | --- |"]
		for name, item in measured["spreads"]["parts"].items():
			lines.append(f"| {name} | {item['read_error_pixels']} | {item['worst']} | {item['mixed']} | {'yes' if item['read_twice'] else 'no'} |")
		lines += ["", f"{photo_camera_stability.describe_spreads()} The second decides. With the distance to the table's anchor of a switch added, it has to stay within {measured['cameras']['limit']} for every part inside the controls. The parts beyond them stay unconfirmed whatever it is.", "", photo_camera_stability.describe_ranges(measured["spreads"]["lenses"])]

	lines.extend(["", "## Emitter policy", "", report["emitter_policy"], ""])
	return "\n".join(lines)


def _verify_generated_artifacts(definition: dict[str, Any], root: Path, expected_knowledge: str) -> None:
	definition_path, opposing_path = _definition_paths(definition, root)
	if opposing_path.exists():
		raise RuntimeError(f"Taxi has a stale opposing-status artifact: {opposing_path}")
	expected_definition = canonical_bytes(definition)
	if not definition_path.is_file() or definition_path.read_bytes() != expected_definition:
		raise RuntimeError(f"Taxi generated definition drifted from the canonical seed: {definition_path}")

	knowledge_path = _path(root, KNOWLEDGE_RELATIVE_PATH)
	if not knowledge_path.is_file() or knowledge_path.read_bytes() != expected_knowledge.encode("utf-8"):
		raise RuntimeError(f"Taxi generated knowledge note drifted from its literal seed: {knowledge_path}")

	report = build_spatial_report(definition, _measurements(definition, root))
	report_path = _path(root, SPATIAL_REPORT_RELATIVE_PATH)
	if not report_path.is_file() or report_path.read_bytes() != canonical_bytes(report):
		raise RuntimeError(f"Taxi spatial report drifted from the canonical seed: {report_path}")
	markdown_path = _path(root, SPATIAL_REPORT_MARKDOWN_RELATIVE_PATH)
	if not markdown_path.is_file() or markdown_path.read_text(encoding="utf-8") != render_spatial_report(report):
		raise RuntimeError(f"Taxi spatial report Markdown drifted from the canonical seed: {markdown_path}")


def generate(root: Path = ROOT) -> Path:
	"""Write only Taxi-derived artifacts, never the seed, catalog, or coverage reports."""
	definition = build(root)
	knowledge = knowledge_text(root)
	_verify_repository_excerpts(definition, root)
	definition_path, opposing_path = _definition_paths(definition, root)
	if opposing_path.exists():
		if definition["coverage"]["status"] == "partial" and opposing_path == _path(root, AUTHOR_READY_RELATIVE_PATH):
			raise RuntimeError(f"Refusing to overwrite an existing author-ready Taxi artifact with a partial seed: {opposing_path}")
		raise RuntimeError(f"Refusing to generate Taxi while a stale opposing-status artifact exists: {opposing_path}")

	write_json(definition_path, definition)
	write_text(_path(root, KNOWLEDGE_RELATIVE_PATH), knowledge)
	report = build_spatial_report(definition, _measurements(definition, root))
	write_json(_path(root, SPATIAL_REPORT_RELATIVE_PATH), report)
	write_text(_path(root, SPATIAL_REPORT_MARKDOWN_RELATIVE_PATH), render_spatial_report(report))
	return definition_path


def check(root: Path = ROOT) -> None:
	"""Fail closed when a Taxi input, repository excerpt, or generated artifact drifts."""
	definition = build(root)
	knowledge = knowledge_text(root)
	_definition_path, opposing_path = _definition_paths(definition, root)
	if opposing_path.exists():
		raise RuntimeError(f"Taxi has a stale opposing-status artifact: {opposing_path}")
	knowledge_path = definition.get("knowledge", {}).get("path") if isinstance(definition.get("knowledge"), dict) else None
	if knowledge_path != KNOWLEDGE_RELATIVE_PATH.as_posix():
		raise RuntimeError(f"Taxi seed must reference {KNOWLEDGE_RELATIVE_PATH.as_posix()!r}, not {knowledge_path!r}")
	semantic_errors = validate_machine(definition, root)
	if semantic_errors:
		raise RuntimeError("Taxi seed has invalid repository references:\n- " + "\n- ".join(semantic_errors))
	_verify_repository_excerpts(definition, root)
	_verify_generated_artifacts(definition, root, knowledge)
	print("Taxi definition, literal knowledge note, spatial report, and repository excerpts match the canonical seed.")


def _register_entry(entry: Any, label: str) -> tuple[str, str, int, str, dict[str, Any] | None]:
	if not isinstance(entry, dict):
		raise RuntimeError(f"Taxi evidence binding {label} must be an object")
	allowed = {"root", "path", "size", "sha256", "extraction_manifest"}
	unknown = set(entry) - allowed
	if unknown:
		raise RuntimeError(f"Taxi evidence binding {label} has unsupported fields: {sorted(unknown)!r}")
	if set(entry) - {"extraction_manifest"} != {"root", "path", "size", "sha256"}:
		raise RuntimeError(f"Taxi evidence binding {label} must contain root, path, size, and sha256")
	root = entry["root"]
	path = entry["path"]
	size = entry["size"]
	sha256 = entry["sha256"]
	if root not in {"vpx", "manuals", "review"} or not isinstance(path, str) or not isinstance(size, int) or isinstance(size, bool) or size < 0 or not isinstance(sha256, str) or not SHA256_PATTERN.fullmatch(sha256):
		raise RuntimeError(f"Taxi evidence binding {label} is malformed")
	manifest = entry.get("extraction_manifest")
	if manifest is not None and not isinstance(manifest, dict):
		raise RuntimeError(f"Taxi evidence binding {label} extraction_manifest must be an object")
	return root, path, size, sha256, manifest


def _external_file(root: Path, relative: str, label: str) -> Path:
	parts = PurePosixPath(relative).parts
	if not parts or PurePosixPath(relative).is_absolute() or ".." in parts or "\\" in relative or any(":" in part for part in parts):
		raise RuntimeError(f"Taxi {label} must use a safe relative POSIX path: {relative!r}")
	candidate = root.joinpath(*parts)
	try:
		candidate.resolve().relative_to(root.resolve())
	except ValueError as error:
		raise RuntimeError(f"Taxi {label} escapes its configured source root: {relative!r}") from error
	return candidate


def _verify_manifest_binding(manifest: dict[str, Any], default_root: str, roots: Mapping[str, Path | None], label: str) -> None:
	allowed = {"root", "path", "size", "sha256"}
	if set(manifest) != {"path", "size", "sha256"} and set(manifest) != allowed:
		raise RuntimeError(f"Taxi {label} extraction_manifest must contain path, size, sha256, and optional root")
	root_name = manifest.get("root", default_root)
	path = manifest.get("path")
	size = manifest.get("size")
	sha256 = manifest.get("sha256")
	if root_name not in roots or not isinstance(path, str) or not isinstance(size, int) or isinstance(size, bool) or size < 0 or not isinstance(sha256, str) or not SHA256_PATTERN.fullmatch(sha256):
		raise RuntimeError(f"Taxi {label} extraction_manifest is malformed")
	external_root = roots[root_name]
	if external_root is None or not external_root.is_dir():
		raise RuntimeError(f"Taxi {label} requires a readable {root_name} source root")
	manifest_path = _external_file(external_root, path, f"{label} extraction manifest")
	_verify_file_digest(manifest_path, size, sha256, f"{label} extraction manifest")
	if manifest_path.name == "manifest.json":
		try:
			check_manifest(manifest_path.parent, "taxi_l4")
		except (ValueError, OSError) as error:
			raise RuntimeError(f"Taxi extraction content drifted: {error}") from error


def _binding_register(root: Path) -> dict[str, Any]:
	"""Validate the third authored input even without external evidence roots."""
	register = _canonical_json(_path(root, EVIDENCE_BINDING_RELATIVE_PATH), "external evidence binding register")
	if set(register) - {"format", "version", "files"} or not isinstance(register.get("files"), list) or not register["files"]:
		raise RuntimeError("Taxi external evidence binding register must be a simple non-empty files list")
	if register.get("format") != "taxi-retained-evidence-bindings" or register.get("version") != 1:
		raise RuntimeError("Taxi external evidence binding register has the wrong format or version")
	seen: set[tuple[str, str]] = set()
	for index, entry in enumerate(register["files"]):
		root_name, relative, _size, _sha, manifest = _register_entry(entry, f"files[{index}]")
		_safe_repository_path(root, relative, "retained evidence")
		key = (root_name, relative)
		if key in seen:
			raise RuntimeError(f"Taxi evidence binding register duplicates {root_name}:{relative}")
		seen.add(key)
		if manifest is not None:
			_manifest_root, manifest_path, _size, _sha, _ = _register_entry(
				{"root": root_name, **manifest}, f"files[{index}] extraction_manifest")
			_safe_repository_path(root, manifest_path, "extraction manifest")
	return register


def verify_retained(
	vpx_root: Path | str | None,
	manuals_root: Path | str | None,
	review_root: Path | str | None,
	*,
	root: Path = ROOT,
) -> None:
	"""Verify all read-only external files pinned by Taxi's binding register."""
	register = _binding_register(root)
	roots: dict[str, Path | None] = {
		"vpx": Path(vpx_root) if vpx_root is not None else None,
		"manuals": Path(manuals_root) if manuals_root is not None else None,
		"review": Path(review_root) if review_root is not None else None,
	}
	seen: set[tuple[str, str]] = set()
	for index, entry in enumerate(register["files"]):
		root_name, relative_path, size, sha256, manifest = _register_entry(entry, f"files[{index}]")
		key = (root_name, relative_path)
		if key in seen:
			raise RuntimeError(f"Taxi evidence binding register duplicates {root_name}:{relative_path}")
		seen.add(key)
		external_root = roots[root_name]
		if external_root is None or not external_root.is_dir():
			raise RuntimeError(f"Taxi evidence binding files[{index}] requires a readable {root_name} source root")
		_verify_file_digest(_external_file(external_root, relative_path, f"evidence binding files[{index}]"), size, sha256, f"retained {root_name} evidence")
		if manifest is not None:
			_verify_manifest_binding(manifest, root_name, roots, f"evidence binding files[{index}]")


def _configured_root(name: str) -> Path | None:
	value = os.environ.get(name)
	return Path(value) if value else None


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group()
	mode.add_argument("--check", action="store_true", help="Check Taxi seed-owned artifacts; this is the default")
	mode.add_argument("--regenerate", action="store_true", help="Materialize only Taxi definition, knowledge, and spatial-report paths")
	mode.add_argument("--verify-retained", action="store_true", help="Verify the optional external evidence binding register")
	parser.add_argument("--vpx-root", type=Path, help="Override PINMAME_VPX_SOURCES_ROOT for --verify-retained")
	parser.add_argument("--manuals-root", type=Path, help="Override PINMAME_MANUALS_ROOT for --verify-retained")
	parser.add_argument("--review-root", type=Path, help="Override PINMAME_REVIEW_ARTIFACTS_ROOT for --verify-retained")
	args = parser.parse_args()
	if args.regenerate:
		print(f"Wrote {generate(ROOT)}")
	elif args.verify_retained:
		verify_retained(
			args.vpx_root or _configured_root("PINMAME_VPX_SOURCES_ROOT"),
			args.manuals_root or _configured_root("PINMAME_MANUALS_ROOT"),
			args.review_root or _configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT"),
		)
		print("Taxi retained external evidence matches its binding register.")
	else:
		check(ROOT)


if __name__ == "__main__":
	main()

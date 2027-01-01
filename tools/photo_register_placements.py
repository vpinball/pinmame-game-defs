"""Placements measured by a photo register (tools/playfield_register.py) over one retained table's playfield picture.

A machine's spatial module describes its game with a ``Game``: the two seeds, the retained table, who supplied
each picture, and the plan that names a position for every placed device. This module turns that into
placements, a spatial report and the check of the retained files.

A position that bears a table object's name takes the object's coordinate, and only when the register checks
that object. Every other position is the register's own measurement. A placement is ``validated`` when the
position was measured on the table's playfield picture or inside a page's controls, and a page whose controls
enclose the recorded coordinate confirms that coordinate within the seed's limit, or when the register accepts
it as extrapolated from two boards' photographs; otherwise it is ``observed``. A placement of the second kind
says so in the device's notes and in the report. A recorded coordinate farther than the limit from any page's
read of the part stops the build.
"""
from __future__ import annotations

import hashlib
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import build_manifest, canonical_bytes, check_manifest
import playfield_register as register
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.spatial import _item_point

GROUPS = {"switch": "pinmame.input.switch", "lamp": "pinmame.output.lamp", "solenoid": "pinmame.output.solenoid"}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "effect"}
GEOMETRY_FORMAT = "pinmame-table-geometry"
MANIFEST_ALGORITHM = ("tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; "
	"exclude only manifest.json/manifest.sha256")

Key = tuple[str, int]


@dataclass(frozen=True)
class Table:
	"""One retained table: its folder under the VPX root, its file, and the pins of its extraction."""
	source: str
	folder: Path
	filename: str
	sha256: str
	size: int
	manifest_sha256: str
	file_count: int
	byte_count: int
	script_sha256: str
	extracted: str = "extracted-vpxtool"

	@property
	def extraction(self) -> Path:
		return self.folder / self.extracted


@dataclass(frozen=True)
class Game:
	machine_id: str
	title: str
	driver: str
	definition: Path
	geometry: Path
	geometry_sha256: str
	register: Path
	register_sha256: str
	table: Table
	# Part of a picture's path -> the source record it belongs to; exactly one part must match each picture.
	page_sources: dict[str, str]
	# Retained picture folders: (root variable, directory, manifest digest).
	picture_folders: tuple[tuple[str, Path, str], ...]
	# Every placed device -> its position name, or the names of the bulbs that a relay switches.
	plan: dict[Key, str | tuple[str, ...]]
	# What the table's playfield picture is.
	frame_picture: str = "a scan of a real board that the table draws edge to edge"
	# What a position means where the device itself is not the measured part.
	projections: dict[Key, str] = field(default_factory=dict)
	# Sources beyond the pictures that a placement rests on.
	extra_sources: dict[Key, tuple[str, ...]] = field(default_factory=dict)
	# A placement role that differs from the group's usual one.
	roles: dict[Key, str] = field(default_factory=dict)
	# A placement that the register cannot confirm -> why; the machine then stays partial.
	unsettled: dict[Key, str] = field(default_factory=dict)
	# The machine's published placement ids name the device and the role, as in ``switch.10.sensor-1``.
	role_ids: bool = False
	# What stands between the role and the number in such an id.
	id_separator: str = "-"
	# Ids of devices whose published placements follow neither form, one for each planned position.
	published_ids: dict[Key, tuple[str, ...]] = field(default_factory=dict)


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(game: Game, root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	for path, digest in ((game.geometry, game.geometry_sha256), (game.register, game.register_sha256)):
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
	geometry, seed = load_json(root / game.geometry), load_json(root / game.register)
	if geometry["format"] != GEOMETRY_FORMAT or {geometry["machine_id"], seed["machine_id"]} != {game.machine_id}:
		raise RuntimeError("spatial seeds belong to another machine or format")
	if (geometry["table_sha256"], geometry["extraction_manifest_sha256"]) != (game.table.sha256, game.table.manifest_sha256):
		raise RuntimeError("the geometry seed was read from another table")
	return geometry, seed


def page_source(game: Game, page: dict[str, Any]) -> str:
	matches = [source for part, source in game.page_sources.items() if part in page["image"]["path"]]
	if len(matches) != 1:
		raise RuntimeError(f"no single source for {page['image']['path']}")
	return matches[0]


def controls_of(seed: dict[str, Any], objects: dict[str, register.Point]) -> dict[str, list[tuple[register.Point, register.Point]]]:
	"""Every photograph's controls, as pairs of a pixel and its place."""
	return {key: register._pairs(seed, key, objects) for key, page in seed["pages"].items() if page.get("frame") != "table"}


def confirmed_inside(seed: dict[str, Any], objects: dict[str, register.Point], name: str, checks: list[dict[str, Any]], point: register.Point,
	pairs: dict[str, list[tuple[register.Point, register.Point]]] | None = None) -> bool:
	"""Whether a page whose controls enclose ``point``, the recorded coordinate, confirms it; controls at the point are held out.

	Every page's own read of the part must lie within the limit of ``point``. A check through ``like`` measures a
	shift against other positions, so it confirms only a coordinate that is the measurement itself.
	"""
	item, confirmed = seed["positions"][name], False
	pairs = pairs or controls_of(seed, objects)
	(measured,), _ = register._locate(seed, pairs, item["page"], [item["read"]], point)
	if register.distance(measured, point) > seed["limit"]:
		raise RuntimeError(f"{name}: the recorded coordinate lies {register.distance(measured, point):.4f} from its measurement")
	for entry, check in zip(item["checks"], checks, strict=True):
		if "page" not in entry:
			continue
		if "like" in entry:
			near = name not in objects
		else:
			(seen,), _ = register._locate(seed, pairs, entry["page"], [entry["read"]], point)
			if register.distance(seen, point) > seed["limit"]:
				raise RuntimeError(f"{name}: the recorded coordinate lies {register.distance(seen, point):.4f} from {entry['page']}'s read of it")
			near = True
		if near and check["enclosed"]:
			controls = [target for _, target in pairs.get(entry["page"], ()) if register.distance(target, point) >= register.HOLD_OUT]
			confirmed |= not controls or register.inside(point, register.hull(controls))
	return confirmed


def positions(game: Game, root: Path) -> dict[str, Any]:
	"""``{"register": ..., "positions": ...}``: every named position with its coordinate, basis, status, checks and sources."""
	geometry, seed = read_seeds(game, root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	measured, pairs = register.evaluate(seed, objects), controls_of(seed, objects)
	out: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		pages = {item["page"], *(c["page"] for c in item["checks"] if "page" in c)}
		refs = {page_source(game, seed["pages"][p]) for p in pages}
		if name in objects:
			if not any(c.get("object") == name for c in item["checks"]):
				raise RuntimeError(f"{name}: the register does not check the table object")
			x, y, basis = *objects[name], "table object, confirmed by the photo register"
		else:
			x, y, basis = item["x"], item["y"], "measured in the photo register"
		# Asked for every position: it also stops the build when a page's read lies too far from the coordinate.
		confirmed = confirmed_inside(seed, objects, name, item["checks"], (x, y), pairs)
		enclosed = item["enclosed"] and confirmed
		out[name] = {"x": x, "y": y, "basis": basis, "status": "validated" if enclosed or "extrapolation" in item else "observed", "measured": {"page": item["page"], "x": item["x"], "y": item["y"]},
			"checks": item["checks"], "sources": [game.table.source, *sorted(refs - {game.table.source})]}
		if "extrapolation" in item:
			out[name]["extrapolation"] = item["extrapolation"]
	return {"register": measured, "positions": out}


def extrapolation_note(data: dict[str, Any]) -> str:
	return f"extrapolated from photographs of two boards that agree within {data['disagreement']} ({register.extrapolation_figures(data)})"


def devices_by_key(definition: dict[str, Any]) -> dict[Key, dict[str, Any]]:
	inverse = {v: k for k, v in GROUPS.items()}
	return {(inverse[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in inverse}


def placement_id(game: Game, device_id: str, key: Key, role: str, number: int) -> str:
	if key in game.published_ids:
		ids = game.published_ids[key]
		if len(ids) != (1 if isinstance(game.plan[key], str) else len(game.plan[key])):
			raise RuntimeError(f"{device_id}: {len(ids)} published ids for another number of positions")
		return ids[number - 1]
	if game.role_ids:
		return f"{device_id}.{role}{game.id_separator}{number}"
	return f"placement.{key[0]}-{key[1]}" + ("" if isinstance(game.plan[key], str) else f"-{number}")


def rows(game: Game, definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	known, devices, out = positions(game, root)["positions"], devices_by_key(definition), []
	for (group, address), planned in sorted(game.plan.items()):
		names = (planned,) if isinstance(planned, str) else planned
		if not names or len(set(names)) != len(names):
			raise RuntimeError(f"{group} {address}: the plan names no position, or one twice")
		for number, name in enumerate(names, 1):
			position = known[name]
			extra = [r for r in game.extra_sources.get((group, address), ()) if r not in position["sources"]]
			device_id, role = devices[group, address]["id"], game.roles.get((group, address), ROLES[group])
			row = {"group": group, "address": address, "device_id": device_id, "placement_id": placement_id(game, device_id, (group, address), role, number),
				"position": name, "role": role, "x": position["x"], "y": position["y"], "status": position["status"], "basis": position["basis"],
				"source_refs": [*position["sources"], *extra]}
			if (group, address) in game.projections:
				row["projection"] = game.projections[group, address]
			if "extrapolation" in position:
				row["extrapolation"] = position["extrapolation"]
			out.append(row)
	return out


def apply(game: Game, definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""Write every placement into ``definition``; a device left without a spatial disposition is an error."""
	devices = devices_by_key(definition)
	placed: set[Key] = set()
	for row in rows(game, definition, root):
		key, device = (row["group"], row["address"]), devices[row["group"], row["address"]]
		if key not in placed and "spatial" in device:
			raise RuntimeError(f"{device['id']} already carries a spatial disposition")
		spatial = device.setdefault("spatial", {"status": row["status"], "placements": []})
		spatial["placements"].append({"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"],
			"provenance": {"status": row["status"], "source_refs": row["source_refs"]}})
		if row["status"] != "validated":
			spatial["status"] = row["status"]
		if "projection" in row and key not in placed:
			physical = device.setdefault("physical", {})
			physical["notes"] = (physical.get("notes", "") + f" Position: {row['projection']}.").strip()
		if key in game.unsettled and key not in placed:
			physical = device.setdefault("physical", {})
			physical["notes"] = (physical.get("notes", "") + f" Position not confirmed: {game.unsettled[key]}.").strip()
		if "extrapolation" in row:
			physical = device.setdefault("physical", {})
			physical["notes"] = (physical.get("notes", "") + f" Position {extrapolation_note(row['extrapolation'])}.").strip()
		placed.add(key)
	missing = [d["id"] for kind in ("inputs", "outputs") for d in definition[kind] if "spatial" not in d]
	if missing:
		raise RuntimeError(f"devices without a spatial disposition: {missing}")
	bounds = read_seeds(game, root)[0]["bounds"]
	definition["machine"]["playfield"] = {"width": bounds["right"] - bounds["left"], "height": bounds["bottom"] - bounds["top"], "units": "vpx",
		"provenance": {"status": "validated", "source_refs": [game.table.source]}}
	return definition


def report(game: Game, definition: dict[str, Any], root: Path) -> dict[str, Any]:
	"""The audit of a machine. A placement that is not ``validated`` stops it unless ``unsettled`` names it, and so does a confirmed one that ``unsettled`` still names."""
	geometry, seed = read_seeds(game, root)
	known, placed = positions(game, root), rows(game, definition, root)
	open_rows = [((r["group"], r["address"]), r["placement_id"]) for r in placed if r["status"] != "validated"]
	unnamed, settled = [name for key, name in open_rows if key not in game.unsettled], set(game.unsettled) - {key for key, _ in open_rows}
	if unnamed:
		raise RuntimeError(f"placements without an enclosed confirmation: {unnamed}")
	if settled:
		raise RuntimeError(f"placements named as unsettled are confirmed or unknown: {sorted(settled)}")
	if open_rows and definition["coverage"]["status"] != "partial":
		raise RuntimeError(f"{game.machine_id} is {definition['coverage']['status']} with unsettled placements")
	table = game.table
	extrapolated = [{"placement_id": r["placement_id"], **r["extrapolation"]} for r in placed if "extrapolation" in r]
	return {
		"format": "pinmame-spatial-blockers" if open_rows else "pinmame-spatial-audit", "version": 1, "machine_id": game.machine_id, "status": f"partial at {game.definition.as_posix()}" if open_rows else f"validated and promoted to {game.definition.as_posix()}",
		"coordinate_convention": {"space": "playfield", "source_bounds": geometry["bounds"], "x": f"x/{geometry['bounds']['right']}; 0=left, 1=right",
			"y": f"y/{geometry['bounds']['bottom']}; 0=rear/backglass, 1=apron/player", "precision": "table objects six decimals, register measurements three"},
		"table": {"path": (table.folder / table.filename).as_posix(), "sha256": table.sha256, "size": table.size, "transformation": geometry["transformation"]},
		"extraction": {"path": table.extraction.as_posix(), "manifest_algorithm": MANIFEST_ALGORITHM, "manifest_sha256": table.manifest_sha256, "file_count": table.file_count,
			"byte_count": table.byte_count},
		"seeds": {game.geometry.as_posix(): game.geometry_sha256, game.register.as_posix(): game.register_sha256},
		"picture_folders": {directory.as_posix(): digest for _, directory, digest in game.picture_folders},
		"read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"],
		"register": {"limit": seed["limit"], "pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], "locator": seed["pages"][key]["locator"],
			**values} for key, values in known["register"]["pages"].items()}},
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())},
		"counts": dict(sorted(Counter(group for group, _ in game.plan).items())), "placement_count": len(placed), "placements": placed,
		"projections": [{"placement_id": r["placement_id"], "projection": r["projection"]} for r in placed if "projection" in r],
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind] if d["spatial"]["status"] == "not_applicable"},
		"unresolved": [{"placement_id": name, "reason": game.unsettled[key]} for key, name in open_rows],
		**({"extrapolations": extrapolated} if extrapolated else {}),
	}


def report_markdown(game: Game, data: dict[str, Any]) -> str:
	counts = data["counts"]
	several = sorted({r["device_id"]: sum(q["device_id"] == r["device_id"] for q in data["placements"]) for r in data["placements"] if not isinstance(game.plan[r["group"], r["address"]], str)}.items())
	each = "have one placement each" + (", except " + " and ".join(f"`{device}` with {number}" for device, number in several) if several else "")
	still_open = data["unresolved"]
	settled = "every one is `validated`" if not still_open else "every one is `validated` except " + ", ".join(f"`{p['placement_id']}`" for p in still_open) + (", which is" if len(still_open) == 1 else ", which are") + " `observed`"
	lines = [f"# {game.title} spatial audit", "",
		f"{counts['switch']} switches, {counts['lamp']} lamps and {counts['solenoid']} coils {each}, {data['placement_count']} in all, and {settled}. "
		"The JSON report lists every position with its checks.", "", "## Method", "",
		"The frame is the retained table's own playfield picture, " + game.frame_picture + ", so a pixel divided by the picture's size is a table coordinate. "
		"Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; "
		f"generation fails when a check lies more than {data['register']['limit']} away. A table object supplies a coordinate only when the register confirms it. "
		"A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than "
		f"{register.HOLD_OUT} left out of the fit.", "", data["read_by"]["method"], "", data["read_by"]["verification"], "",
		"| Page | Picture | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |"]
	for key, page in data["register"]["pages"].items():
		lines.append(f"| `{key}` | {page['locator']} | {page['controls'] or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |")
	lines += ["", "## Projections", "", *(f"- `{p['placement_id']}`: {p['projection']}." for p in data["projections"]), ""]
	if "extrapolations" in data:
		lines += ["## Extrapolated placements", "", *(f"- `{p['placement_id']}`: {extrapolation_note(p)}." for p in data["extrapolations"]), ""]
	if still_open:
		lines += ["## Unresolved", "", *(f"- `{p['placement_id']}`: {p['reason']}." for p in still_open), ""]
	return "\n".join(lines)


def verify_external(game: Game, root: Path, configured_root: Callable[[str], Path | None]) -> None:
	"""Check the retained table, extraction, pictures and reads under every configured root."""
	geometry, seed = read_seeds(game, root)
	variables = {"vpx-sources": "PINMAME_VPX_SOURCES_ROOT", "manuals": "PINMAME_MANUALS_ROOT", "review-artifacts": "PINMAME_REVIEW_ARTIFACTS_ROOT"}

	def manifest(directory: Path, digest: str) -> None:
		try:
			found = check_manifest(directory, game.driver)
		except (OSError, ValueError) as exc:
			raise RuntimeError(f"spatial evidence manifest absent or changed: {directory}: {exc}") from exc
		if found != digest:
			raise RuntimeError(f"spatial evidence manifest absent or changed: {directory}")

	if (review := configured_root(variables["review-artifacts"])) is not None:
		manifest(review / seed["retained_artifacts"]["directory"], seed["retained_artifacts"]["manifest_sha256"])
	for variable, directory, digest in game.picture_folders:
		if (base := configured_root(variable)) is not None:
			manifest(base / directory, digest)
	table = game.table
	if (vpx := configured_root(variables["vpx-sources"])) is not None:
		source = vpx / table.folder / table.filename
		if not source.is_file() or source.stat().st_size != table.size or sha(source) != table.sha256:
			raise RuntimeError("retained spatial VPX absent or changed")
		extracted = vpx / table.extraction
		if (extracted / "manifest.json").is_file():
			manifest(extracted, table.manifest_sha256)
			files = load_json(extracted / "manifest.json")["files"]
		else:
			# An older extraction whose manifest is pinned but not kept in its folder: recompute it.
			record = build_manifest(extracted, game.driver)
			if hashlib.sha256(canonical_bytes(record) + b"\n").hexdigest() != table.manifest_sha256:
				raise RuntimeError(f"spatial evidence manifest absent or changed: {extracted}")
			files = record["files"]
		if (len(files), sum(f["size"] for f in files)) != (table.file_count, table.byte_count) or sha(extracted / "script.vbs") != table.script_sha256:
			raise RuntimeError("table extraction totals or script changed")
		data, bounds = load_json(extracted / "gamedata.json"), geometry["bounds"]
		if {k: data[k] for k in bounds} != bounds:
			raise RuntimeError("table bounds changed")
		for name, item in geometry["objects"].items():
			path = extracted / item["file"]
			if sha(path) != item["file_sha256"]:
				raise RuntimeError(f"table object changed: {name}")
			(kind, value), = load_json(path).items()
			x, y, method = _item_point(kind, value)
			if (kind, value["name"], method) != (item["type"], name, item["method"]) or (round(x, 4), round(y, 4)) != (item["raw_x"], item["raw_y"]) \
					or (item["x"], item["y"]) != (round(x / bounds["right"], 6), round(y / bounds["bottom"], 6)):
				raise RuntimeError(f"table object disagrees with the seed: {name}")
	for page in seed["pages"].values():
		base = configured_root(variables[page["image"]["root"]])
		if base is not None:
			path = base / page["image"]["path"]
			if not path.is_file() or sha(path) != page["image"]["sha256"]:
				raise RuntimeError(f"register picture absent or changed: {page['image']['path']}")

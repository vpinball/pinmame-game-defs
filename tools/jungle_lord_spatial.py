"""Jungle Lord (1981) placements from the photo register and the retained table.

A table object supplies a coordinate only when the photo register confirms it. Everything else is
the register's own measurement, or an estimate whose readings are listed one by one.
"""
from __future__ import annotations

import hashlib
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from build_external_evidence_manifest import check_manifest
import playfield_register as register
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.spatial import _item_point

MACHINE_ID = "williams.jungle-lord.1981"
GAME = "jngld_l2"
GEOMETRY = Path("tools/seeds/williams/jungle-lord-1981-spatial.json")
GEOMETRY_SHA = "6d09822a5b7eb68e22074fddc5230332b70e4c67aee2e98cbacdc7f5cff2ead3"
REGISTER = Path("tools/seeds/williams/jungle-lord-1981-photo-register.json")
REGISTER_SHA = "0e7a4d40bb742efbbbbc4f96f6ded123c4547bf3b9c7c622600179a6e0cf9a7c"
TABLE_FOLDER = Path("williams/jungle-lord-1981/tony-the-wrench-1.05")
TABLE_FILE = "Jungle Lord (Williams 1981)-VPX-v1.05.vpx"
TABLE_SHA = "4e38e28560a1dc331a56318901e389f790d6084cd704f0735f55852da5440d7e"
TABLE_SIZE = 38363136
TABLE_ACQUIRED = "2026-12-24T00:00:00Z"
EXTRACTION = TABLE_FOLDER / "extracted-vpxtool"
EXTRACTION_SHA = "43a7355f5b41e752904c5c5f4e96386334b326e2dbcc377d6abc99c8f31181ae"
EXTRACTION_FILES = 636
EXTRACTION_BYTES = 43763580
SCRIPT_SHA = "4872ee2e53af7879bb2d342cd0fa509fa0725ff46195f1474fd4a155a9222f6f"

TABLE = "geometry.jungle-lord-1-05"
EMBEDDED = "script.jungle-lord-1-05-embedded"
PHOTOS = "photos.jungle-lord-pinside"
IPDB_IMAGES = "photos.jungle-lord-ipdb"
PARTS = "manual.jungle-lord-parts"
MANUAL = "manual.jungle-lord"
# Whose photographs a register page comes from.
PAGE_SOURCES = {"pinside-gallery": PHOTOS, "ipdb-images": IPDB_IMAGES, "ps-": PARTS, "hb-": MANUAL, "Jungle_Lord_PF": TABLE}
GROUPS = {"switch": "pinmame.input.switch", "lamp": "pinmame.output.lamp", "solenoid": "pinmame.output.solenoid"}
ROLES = {"switch": "sensor", "lamp": "emitter", "solenoid": "effect"}

MINI_FIELD = {32: (1,), 38: (3,), 47: (4,), 48: (6,), 24: (2, 5)}
GI_LOWER = [*(f"gi{n}" for n in range(1, 13)), "gi26", "gi.ramp-front"]
GI_UPPER = [*(f"gi{n}" for n in (13, 14, 15, 16, 17, 19, 20, 22, 23, 24)), "gi.left-side-rear", "gi.left-side-front", "gi.left-triangle-front", "gi.right-wall-middle", "gi.right-wall-rear"]


def plan() -> dict[tuple[str, int], list[tuple[str, str]]]:
	"""Every placed device: its group and address, and for each placement a suffix and its position name."""
	out: dict[tuple[str, int], list[tuple[str, str]]] = {}
	for n in [*range(13, 28), *range(29, 38), 43, 44]:
		out["switch", n] = [("", f"sw{n}")]
	out["switch", 9], out["switch", 10] = [("", "ramp-exit")], [("", "ramp-second")]
	out["switch", 38], out["switch", 39] = [("", "Kicker2")], [("", "Kicker1")]
	out["switch", 41], out["switch", 42] = [("", "playfield-tilt")], [("", "outhole")]
	for n in (45, 46, 47):
		out["switch", n] = [("", f"switch.{n}")]
	for n in (12, 28, 40):
		out["switch", n] = [(end, f"switch.{n}.{end}") for end in ("front", "rear")]
	for n in range(8, 65):
		if n not in MINI_FIELD and n != 45:
			out["lamp", n] = [("", f"Light{n}")]
	out["lamp", 45] = [("front", "Light45"), ("rear", "Light45a")]
	for n, sockets in MINI_FIELD.items():
		out["lamp", n] = [("" if len(sockets) == 1 else f"socket-{s}", f"mini-field.{s}") for s in sockets]
	coils = {1: "outhole", 2: "ramp-exit", 4: "sw30", 5: "sw26", 6: "buzzer", 7: "Kicker1", 8: "Kicker2", 14: "sw37", 17: "SLING2", 18: "SLING1", 19: "SLING3", 20: "Kicker3", 21: "Trigger50", 22: "Trigger49"}
	coils.update({n: f"sw{n + 24}" for n in range(9, 14)})
	for n, name in coils.items():
		out["solenoid", n] = [("", name)]
	out["solenoid", 3] = [(f"{board}-{name.removeprefix('gi.').removeprefix('gi')}", name) for board, names in (("lower", GI_LOWER), ("upper", GI_UPPER)) for name in names]
	return out


PROJECTED = {
	("solenoid", 1): "the outhole switch above it", ("solenoid", 2): "the ramp switch beside it",
	("solenoid", 4): "the centre target of the bank it raises", ("solenoid", 5): "the centre target of the bank it raises",
	**{("solenoid", n): "the target it raises" for n in range(9, 14)}, ("solenoid", 14): "the right target of the bank it drops; the coil stands just beyond that end",
	("solenoid", 7): "the eject hole", ("solenoid", 8): "the eject hole", ("solenoid", 20): "the mini-ball's place in front of the kicker",
	**{("solenoid", n): "the slot of the kicker arm that it drives" for n in (17, 18, 19)},
	("solenoid", 21): "the left magnet, which the relay switches", ("solenoid", 22): "the right magnet, which the relay switches",
}

# The parts supplement's assembly pages show where these coils stand against their targets.
ASSEMBLY_DRAWN = {4, 5, *range(9, 15)}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> tuple[dict[str, Any], dict[str, Any]]:
	for path, digest in ((GEOMETRY, GEOMETRY_SHA), (REGISTER, REGISTER_SHA)):
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
	return load_json(root / GEOMETRY), load_json(root / REGISTER)


def page_source(page: dict[str, Any]) -> str:
	matches = [source for part, source in PAGE_SOURCES.items() if part in page["image"]["path"]]
	if len(matches) != 1:
		raise RuntimeError(f"no single source for {page['image']['path']}")
	return matches[0]


def estimates(seed: dict[str, Any], objects: dict[str, register.Point]) -> dict[str, dict[str, Any]]:
	out = {}
	for name, item in seed["estimates"].items():
		here, readings = (item["x"], item["y"]), []
		for reading in item["readings"]:
			if "object" in reading:
				seen = objects[reading["object"]]
			else:
				page = seed["pages"][reading["page"]]
				seen = register.project(register.homography(register._pairs(seed, reading["page"], objects)), tuple(page["reads"][reading["read"]]["pixel"]))
			offset = round(register.distance(here, seen), 4)
			if offset > seed["estimates_limit"]:
				raise ValueError(f"{name}: reading {reading} lies {offset} from the estimate")
			readings.append({**reading, "x": round(seen[0], 3), "y": round(seen[1], 3), "offset": offset})
		out[name] = {"x": item["x"], "y": item["y"], "part": item["part"], "readings": readings}
	return out


def confirmed_inside(seed: dict[str, Any], objects: dict[str, register.Point], checks: list[dict[str, Any]], point: register.Point) -> bool:
	"""Whether ``point`` itself lies inside the controls of a page that confirms it; controls at the point are held out."""
	for check in checks:
		if check.get("enclosed"):
			controls = [target for _, target in register._pairs(seed, check["page"], objects) if register.distance(target, point) >= register.HOLD_OUT]
			if register.inside(point, register.hull(controls)):
				return True
	return False


def positions(root: Path) -> dict[str, Any]:
	"""Every named position with its coordinate, basis, status, checks and sources."""
	geometry, seed = read_seeds(root)
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	measured = register.evaluate(seed, objects)
	out: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		pages = {item["page"], *(c["page"] for c in item["checks"] if "page" in c)}
		refs = sorted({page_source(seed["pages"][p]) for p in pages})
		if name in objects:
			if not any(c.get("object") == name for c in item["checks"]):
				raise RuntimeError(f"{name}: the register does not check the table object")
			x, y, basis = *objects[name], "table object, confirmed by the photo register"
		else:
			x, y, basis = item["x"], item["y"], "measured in the photo register"
		enclosed = item["enclosed"] and confirmed_inside(seed, objects, item["checks"], (x, y))
		out[name] = {"x": x, "y": y, "basis": basis, "status": "validated" if enclosed else "observed", "measured": [item["x"], item["y"]], "enclosed": enclosed, "checks": item["checks"], "sources": [TABLE, *(r for r in refs if r != TABLE)]}
	for name, item in estimates(seed, objects).items():
		refs = sorted({page_source(seed["pages"][r["page"]]) for r in item["readings"] if "page" in r})
		out[name] = {"x": item["x"], "y": item["y"], "basis": "estimate from several readings" if len(item["readings"]) > 1 else "estimate from one reading",
			"status": "observed", "readings": item["readings"], "sources": [TABLE, *(r for r in refs if r != TABLE)]}
	x, y = objects["sw43"]
	shooter = {"x": x, "y": y, "part": "switch 43, shooter lane", "readings": [{"page": "figure-3", "read": "lower-sw-43"}]}
	out["sw43"] = {"x": x, "y": y, "basis": "table object, compared with one callout outside its page's controls", "status": "observed",
		"readings": estimates({**seed, "estimates": {"sw43": shooter}}, objects)["sw43"]["readings"], "sources": [TABLE, EMBEDDED, page_source(seed["pages"]["figure-3"])]}
	return {"register": measured, "positions": out}


def devices_by_key(definition: dict[str, Any]) -> dict[tuple[str, int], dict[str, Any]]:
	inverse = {v: k for k, v in GROUPS.items()}
	return {(inverse[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in inverse}


def rows(definition: dict[str, Any], root: Path) -> list[dict[str, Any]]:
	known, devices, out = positions(root)["positions"], devices_by_key(definition), []
	for (group, address), items in sorted(plan().items()):
		device = devices[group, address]
		for suffix, name in items:
			position = known[name]
			status = "candidate" if group == "lamp" and address in MINI_FIELD else position["status"]
			row = {"group": group, "address": address, "device_id": device["id"], "placement_id": f"{device['id']}.{suffix or ROLES[group]}", "position": name,
				"role": "emitter" if (group, address) == ("solenoid", 3) else ROLES[group], "x": position["x"], "y": position["y"], "status": status, "basis": position["basis"], "source_refs": position["sources"]}
			if (group, address) in PROJECTED:
				row["projection"] = f"projected onto {PROJECTED[group, address]}"
				if address in ASSEMBLY_DRAWN:
					row["source_refs"] = [*row["source_refs"], *(r for r in (PARTS,) if r not in row["source_refs"])]
			out.append(row)
	return out


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices = devices_by_key(definition)
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in rows(definition, root):
		placed.setdefault((row["group"], row["address"]), []).append(row)
	order = ["candidate", "observed", "validated"]
	for key, items in placed.items():
		device = devices[key]
		if "spatial" in device:
			raise RuntimeError(f"{device['id']} already carries a spatial disposition")
		device["spatial"] = {"status": min((r["status"] for r in items), key=order.index), "placements": [
			{"id": r["placement_id"], "role": r["role"], "space": "playfield", "x": r["x"], "y": r["y"], "provenance": {"status": r["status"], "source_refs": r["source_refs"]}} for r in items]}
		# Solenoid 3 also feeds the backbox and coin door, whose bulbs no source counts.
		if len(items) > 1 and key != ("solenoid", 3) and device["physical"].get("quantity") != len(items):
			raise RuntimeError(f"{device['id']}: quantity and placements differ")
		if "projection" in items[0]:
			device["physical"]["notes"] += f" Position {items[0]['projection']}."
	missing = [d["id"] for kind in ("inputs", "outputs") for d in definition[kind] if "spatial" not in d]
	if missing:
		raise RuntimeError(f"devices without a spatial disposition: {missing}")
	definition["machine"]["playfield"] = {"width": 1000.0, "height": 2000.0, "units": "vpx", "provenance": {"status": "observed", "source_refs": [TABLE]}}
	return definition


EXCLUDED = {
	"gi18": "stands on the wire hole of a rear-wall socket; no photograph shows a bulb there",
	"gi21": "stands on a hole in the rear left corner that is dark in 56cabb6476c3.jpg, where the bulbs around it are lit",
	"gi25": "stands .04 from the bulb the photographs show; the estimate gi.left-side-rear replaces it",
}
BLOCKERS = [
	"Lamps 24, 32, 38, 47 and 48 light the six sockets of the mini-field row, 24 having two bulbs. The six sockets are measured, but no source shows which lamp number feeds which socket, so the five lamps' placements are `candidate`. "
	"The factory ROMs switch all five together, so the choice cannot be seen with them. The New Tricks ROM of 2013 lights 38, 47 and 48 on their own. "
	"The wire colours on each socket settle it: 24 YEL-ORN and RED-GRY, 32 YEL-BLK and RED-GRY, 38 YEL-GRN and RED-BLU, 47 YEL-BLU and RED-VIO, 48 YEL-BLU and RED-GRY.",
	"The other `observed` placements lie outside the controls of the pages that confirm them, although every reading agrees with them within the register's limit. A photograph with parts visible on all sides of them would settle them.",
	"Switches 9, 10, 41 and 42 with coils 1 and 2, and buzzer 6 are hidden below the board or the apron. They are estimates from the readings listed below, and `observed`.",
	"Switch 43 is placed on the table's own trigger. The callout of the booklet's Figure 3 ends .03 from it, outside that figure's controls.",
]


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	geometry, seed = read_seeds(root)
	known, placed = positions(root), rows(definition, root)
	used = {r["position"] for r in placed}
	return {
		"format": "pinmame-spatial-blockers", "version": 2, "machine_id": MACHINE_ID, "decision": "partial",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the table's own bounds, rounded to six decimals; register measurements carry three",
		"table_geometry": {"path": (TABLE_FOLDER / TABLE_FILE).as_posix(), "sha256": TABLE_SHA, "size": TABLE_SIZE, "bounds": geometry["bounds"], "transformation": geometry["transformation"]},
		"extraction_manifest": {"algorithm": "tools/build_external_evidence_manifest.py canonical sorted POSIX path/size/SHA256 entries, compact sorted-key JSON plus LF; exclude only manifest.json/manifest.sha256",
			"path": EXTRACTION.as_posix(), "sha256": EXTRACTION_SHA, "file_count": EXTRACTION_FILES, "byte_count": EXTRACTION_BYTES},
		"seeds": {GEOMETRY.as_posix(): GEOMETRY_SHA, REGISTER.as_posix(): REGISTER_SHA},
		"read_by": seed["read_by"], "retained_reads": seed["retained_artifacts"],
		"register": {"limit": seed["limit"], "estimates_limit": seed["estimates_limit"], "pages": {key: {"image": seed["pages"][key]["image"]["path"], "sha256": seed["pages"][key]["image"]["sha256"], **values} for key, values in known["register"]["pages"].items()}},
		"positions": {name: {k: v for k, v in item.items() if k != "sources"} for name, item in sorted(known["positions"].items())},
		"counts": {"devices": dict(sorted(Counter(group for group, _ in plan()).items())), "placements": dict(sorted(Counter(r["status"] for r in placed).items()))},
		"placements": placed,
		"extrapolated": sorted({r["position"] for r in placed if not known["positions"][r["position"]].get("enclosed", True)}),
		"supplementary_positions": {
			"note": "Positions that belong to no public address of their own. The four flipper shafts follow the cabinet buttons. The mount entries are the screw holes that confirm the sideways illumination sockets. rear-left-hole is an opening of unknown purpose with no bulb in it.",
			"names": sorted(set(known["positions"]) - used - set(EXCLUDED))},
		"excluded_table_objects": EXCLUDED,
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in definition[kind] if d["spatial"]["status"] == "not_applicable"},
		"blockers": BLOCKERS,
	}


def report_markdown(data: dict[str, Any]) -> str:
	counts = data["counts"]
	lines = ["# Jungle Lord (Williams 1981) spatial blockers", "", "Coverage remains **partial**.", "", *(f"- {b}" for b in data["blockers"]), "",
		f"{counts['devices']['switch']} switches, {counts['devices']['lamp']} lamps and {counts['devices']['solenoid']} solenoids have {sum(counts['placements'].values())} placements: "
		+ ", ".join(f"{n} {status}" for status, n in counts["placements"].items()) + ".", "",
		"## Method", "",
		"The frame is the retained table's two playfield pictures, which it draws edge to edge. They are redrawn from the real boards and keep every drilled hole, slot and post. "
		"Each photograph or factory picture is fitted to them through parts visible in both. A position is measured on one page and checked on another; "
		f"generation fails when a check lies more than {data['register']['limit']} away. A table object supplies the coordinate only when the register confirms it. "
		"A position is `validated` only when it was measured on the frame or inside a page's controls and a page whose controls enclose the recorded coordinate confirms it.", "",
		data["read_by"]["method"], "", f"Read by the curator: {data['read_by']['curator_reads'][0].lower()}{data['read_by']['curator_reads'][1:]}", "",
		"| Page | Picture | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |"]
	for key, page in data["register"]["pages"].items():
		lines.append(f"| `{key}` | `{page['image'].rsplit('/', 1)[-1]}` | {page['controls'] or 'frame'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |")
	lines += ["", "## Estimates of hidden parts, and switch 43", "", "| Position | x | y | Readings and their offsets |", "| --- | ---: | ---: | --- |"]
	for name, item in data["positions"].items():
		if "readings" in item:
			lines.append(f"| `{name}` | {item['x']} | {item['y']} | " + ", ".join(f"{r.get('page') or 'table ' + r['object']} {r['offset']}" for r in item["readings"]) + " |")
	lines += ["", "## General illumination", "", f"The {len(GI_LOWER) + len(GI_UPPER)} playfield bulbs that the photographs show are emitters of solenoid 3, whose relay cuts them. No factory source prints a count. "
		"Bulbs clipped sideways to the rear wall and the plastics' posts lie up to about .04 outside some photographs' controls. The screw holes of their brackets confirm them.", "",
		"| Bulb | x | y | Status | Basis | Largest offset |", "| --- | ---: | ---: | --- | --- | ---: |"]
	for row in data["placements"]:
		if (row["group"], row["address"]) == ("solenoid", 3):
			item = data["positions"][row["position"]]
			lines.append(f"| `{row['position']}` | {row['x']} | {row['y']} | {row['status']} | {row['basis']} | {max(c['offset'] for c in item.get('checks', item.get('readings')))} |")
	lines += ["", "Left out: " + "; ".join(f"`{name}` {why}" for name, why in data["excluded_table_objects"].items()) + ".", ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	geometry, seed = read_seeds(root)
	roots = {"vpx-sources": configured_root("PINMAME_VPX_SOURCES_ROOT"), "manuals": configured_root("PINMAME_MANUALS_ROOT"), "review-artifacts": configured_root("PINMAME_REVIEW_ARTIFACTS_ROOT")}
	for page in seed["pages"].values():
		base = roots[page["image"]["root"]]
		if base is not None and sha(base / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"register picture changed: {page['image']['path']}")
	if (review := roots["review-artifacts"]) is not None:
		if check_manifest(review / seed["retained_artifacts"]["directory"], GAME) != seed["retained_artifacts"]["manifest_sha256"]:
			raise RuntimeError("retained photo reads changed")
	if (vpx := roots["vpx-sources"]) is None:
		return
	table = vpx / TABLE_FOLDER / TABLE_FILE
	if table.stat().st_size != TABLE_SIZE or sha(table) != TABLE_SHA:
		raise RuntimeError("retained table changed")
	if check_manifest(vpx / EXTRACTION, GAME) != EXTRACTION_SHA or geometry["extraction_manifest_sha256"] != EXTRACTION_SHA or geometry["table_sha256"] != TABLE_SHA:
		raise RuntimeError("table extraction changed")
	files = load_json(vpx / EXTRACTION / "manifest.json")["files"]
	if (len(files), sum(f["size"] for f in files)) != (EXTRACTION_FILES, EXTRACTION_BYTES) or sha(vpx / EXTRACTION / "script.vbs") != SCRIPT_SHA:
		raise RuntimeError("table extraction totals or script changed")
	data = load_json(vpx / EXTRACTION / "gamedata.json")
	if {k: data[k] for k in geometry["bounds"]} != geometry["bounds"]:
		raise RuntimeError("table bounds changed")
	for name, item in geometry["objects"].items():
		path = vpx / EXTRACTION / item["file"]
		if sha(path) != item["file_sha256"]:
			raise RuntimeError(f"table object changed: {name}")
		(kind, value), = load_json(path).items()
		x, y, _ = _item_point(kind, value)
		if kind != item["type"] or abs(x - item["raw_x"]) > 1e-4 or abs(y - item["raw_y"]) > 1e-4 or (item["x"], item["y"]) != (round(x / 1000, 6), round(y / 2000, 6)):
			raise RuntimeError(f"table object disagrees with the seed: {name}")

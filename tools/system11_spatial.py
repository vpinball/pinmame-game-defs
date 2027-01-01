"""Measured positions of a Williams System 11 record, from one pinned seed per game.

``tools/seeds/williams/<game>-spatial.json`` holds everything that was read for a game's playfield placements:

- ``objects``: the retained table's objects, with their files and coordinates, and ``matched``: printed features of the
  playfield artwork whose place the table's flat picture gives;
- ``register``: holes, slots and sockets on that picture, on a bare board and on photographs of undersides (``playfield_register``);
- ``callouts``: the numbered callouts of the manual's location drawings (``drawing_callouts``);
- ``cameras``: parts above the board on photographs taken at an angle (``photo_cameras``). ``plate`` is a second set whose
  ground level is the clear plate of an upper playfield, and ``plate_reads`` are parts read on those photographs that lie
  outside its controls, so that they need their callout to hold them;
- ``placements``: for each placement ID, which of these settle it.

``resolve`` evaluates all of it. A table object's coordinate is recorded when the measurement lies within ``TABLE_AGREEMENT`` of
it, otherwise the measurement. A placement is ``validated`` when a register position enclosed by its controls or extrapolated by the
register's own rule, a camera part, or
an agreeing callout holds it; a camera part compared with a drawing needs the callout where other lenses would move it too far.
A placement that names a reason in ``unsettled`` stays ``observed`` at its table ``object`` or at the point ``at``.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import photo_camera_stability
import photo_cameras as cameras
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json
from pinmame_game_defs.spatial import _item_point

FORMAT = "pinmame-system11-spatial"
TABLE_AGREEMENT = 0.02


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seed(root: Path, path: str, digest: str, machine_id: str) -> dict[str, Any]:
	if not (root / path).is_file() or sha(root / path) != digest:
		raise RuntimeError(f"spatial evidence absent or changed: {path}")
	seed = load_json(root / path)
	if seed["format"] != FORMAT or seed["machine_id"] != machine_id:
		raise RuntimeError("the spatial seed belongs to another machine")
	return seed


def object_points(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	width, height = seed["table"]["bounds"]
	points = {name: (item["x"] / width, item["y"] / height) for name, item in seed["objects"].items()}
	points.update({name: tuple(point) for name, point in seed["matched"].items()})
	points.update({f"drawing {name}": drawing.measured(seed["callouts"], name) for name in seed["callouts"]["measurements"]})
	return points


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def order(identifier: str) -> tuple[str, int]:
	tail = identifier.rsplit(".", 1)[1]
	return split(identifier)[0], int(tail) if tail.isdigit() else 1


def stability(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, float]]:
	"""How far each camera part moves with any lens that fits its photographs' controls: over every mixture of the two readers'
	reads (``mixed``, which decides) and with all reads off the worst way at once (``worst``). A part read once is refused."""
	found = photo_camera_stability.measure(seed, objects, list(seed["parts"]), lens_range="controls")
	return {name: {key: item[key] for key in ("mixed", "worst", "read_error_pixels")} for name, item in found.items()}


def located_reads(seed: dict[str, Any], objects: dict[str, tuple[float, float]], reads: dict[str, str]) -> dict[str, Any]:
	"""A part read on ``seed``'s photographs, located without the rule that its controls enclose it."""
	views = []
	for key, name in reads.items():
		photo = seed["photos"][key]
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [
			(tuple(photo["reads"][control]), [objects[target][0] * seed["bounds"][0], objects[target][1] * seed["bounds"][1], 0.0])
			for control, target in photo["controls"].items()
		]
		views.append((cameras.solve_camera(photo["start"], size, controls), size, tuple(photo["reads"][name])))
	point, spread = cameras.locate(views, seed["bounds"])
	if spread > seed["pixel_limit"]:
		raise ValueError("the reads of a part differ too much")
	return {"x": round(point[0], 6), "y": round(point[1], 6), "height": round(point[2], 1), "photos": len(views), "spread": round(spread, 2)}


def resolve(seed: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every placement with what settled it, and the results of the checks."""
	objects = object_points(seed)
	results: dict[str, Any] = {"register": register.evaluate(seed["register"], objects)}
	for name in ("cameras", "plate"):
		if name in seed:
			results[name] = cameras.evaluate(seed[name], objects)
			for part, reach in stability(seed[name], objects).items():
				results[name]["parts"][part].update(reach)
			results[name]["lenses"] = photo_camera_stability.lens_ranges(seed[name], objects)
	results["plate_reads"] = {name: located_reads(seed["plate"], objects, reads) for name, reads in seed.get("plate_reads", {}).items()}
	rows: dict[str, dict[str, Any]] = {}
	measured = results["register"]["positions"]
	if set(measured) - set(seed["placements"]):
		raise ValueError("a measured position belongs to no placement")
	for name, source in seed["placements"].items():
		if "follows" in source:
			continue
		if "unsettled" in source:
			if name in measured or name in seed["callouts"]["checks"] or set(source) - {"at", "object", "part", "unsettled"}:
				raise ValueError(f"{name}: an unsettled placement has no measurement")
			at = objects[source["object"]] if "object" in source else source["at"]
			rows[name] = {"x": round(at[0], 6), "y": round(at[1], 6), "unsettled": source["unsettled"]}
			if "object" in source:
				rows[name].update(object=source["object"], object_offset=None)
			continue
		row: dict[str, Any] = {}
		if name in measured:
			row["measurement"] = measured[name]
		for group in ("cameras", "plate"):
			if group in source:
				if seed[group]["parts"][source[group]]["placement"] != name:
					raise ValueError(f"{name}: the camera part belongs to another placement")
				row[group] = results[group]["parts"][source[group]]
		if "plate_read" in source:
			row["plate_read"] = results["plate_reads"][source["plate_read"]]
		found = next((row[key] for key in ("measurement", "cameras", "plate", "plate_read") if key in row), None)
		if "object" in source:
			at = objects[source["object"]]
			offset = round(register.distance((found["x"], found["y"]), at), 4) if found else None
			row["object"], row["object_offset"] = source["object"], offset
			if offset is None or offset <= TABLE_AGREEMENT:
				row.update(x=round(at[0], 6), y=round(at[1], 6), from_object=True)
		if "x" not in row:
			if found is None:
				raise ValueError(f"{name}: nothing settles this placement")
			row.update(x=found["x"], y=found["y"])
		rows[name] = row
	for name, source in seed["placements"].items():
		if "follows" in source:
			other = rows[source["follows"]]
			rows[name] = {"x": other["x"], "y": other["y"], "follows": source["follows"]}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	results["callouts"] = drawing.evaluate(seed["callouts"], places)
	for name, item in results["callouts"]["placements"].items():
		if item["read"] is None:
			raise ValueError(f"{name}: no callout {item['label']} is left for it: {item.get('reason')}")
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees")}
	for group in ("cameras", "plate"):
		if group in seed:
			cameras.check_placements(seed[group], results[group], places)
	for name, row in rows.items():
		agrees = row.get("callout", {}).get("agrees", False)
		held = row.get("measurement", {}).get("enclosed", False) or "extrapolation" in row.get("measurement", {})
		held = held or any(group in row and row[group]["mixed"] <= seed[group]["limit"] for group in ("cameras", "plate"))
		row["status"] = "validated" if held or agrees else "observed"
	for name, row in rows.items():
		if "follows" in row and rows[row["follows"]]["status"] == "validated":
			row["status"] = "validated"
	return rows, results


def references(row: dict[str, Any], sources: dict[str, str]) -> list[str]:
	refs = []
	if {"measurement", "cameras", "plate", "plate_read", "follows"} & set(row) or "unsettled" in row and "object" not in row:
		refs.append("photos")
	if "object" in row or "measurement" in row or "plate" in row or "cameras" in row:
		refs += ["table", "extraction"]
	if row.get("callout", {}).get("agrees"):
		refs.append("manual")
	return [sources[name] for name in refs]


def title(seed: dict[str, Any], page: str) -> str:
	return seed["callouts"]["pages"][page]["locator"].split("), ")[1]


def sentence(name: str, row: dict[str, Any], seed: dict[str, Any], labels: dict[str, str]) -> str:
	"""How one placement was settled, for its device note."""
	source = seed["placements"][name]
	what, parts = source.get("part"), []
	if "unsettled" in row:
		return f"{what}, " + (f"recorded at the table's {row['object']}" if "object" in row else "estimated on photographs") + f" and not settled: {row['unsettled']}"
	if "follows" in row:
		parts.append(f"the same point as {labels[split(row['follows'])[0]]}" + ("" if ".emitter" in name else ", where the part meets the ball"))
	elif "measurement" in row:
		item = row["measurement"]
		seen = [check for check in item["checks"] if "page" in check]
		first = "the table's picture of the playfield" if item["page"] == "picture" else f"the photograph of {item['page']}"
		others = ", ".join(dict.fromkeys(check["page"] for check in seen))
		parts.append(f"{what}, measured on {first} and found within {max(check['offset'] for check in seen)} of it on {others}"
			+ (f", beyond the controls of both pictures, which their held-out controls allow ({register.extrapolation_figures(item['extrapolation'])})" if "extrapolation" in item else ""))
	elif "cameras" in row or "plate" in row:
		item = row.get("cameras") or row["plate"]
		parts.append(f"{what}, located on {item['photos']} photographs taken at an angle; other lenses that fit them as well and a second reader's points move it by at most {item['mixed']}")
	elif "plate_read" in row:
		parts.append(f"{what}, located on {row['plate_read']['photos']} photographs taken at an angle, but outside the printed features they were matched with, so its callout has to hold it")
	if "object" in row:
		if row["object_offset"] is None:
			parts.append(f"the table's {row['object']}")
		elif row.get("from_object"):
			parts.append(f"the table's {row['object']} lies {row['object_offset']} away and gives the coordinate")
		else:
			parts.append(f"the table's {row['object']} lies {row['object_offset']} away, so the measurement is recorded instead")
	if "callout" in row:
		callout = row["callout"]
		ends = max(callout["control_offset"], callout["callout_offset"])
		parts.append(
			f"callout {callout['label']} of the manual's {title(seed, callout['page'])} ends {ends} away"
			+ ("" if callout["agrees"] else f", more than the limit of {seed['callouts']['limit']}, so it does not count")
		)
	if "note" in source:
		parts.append(source["note"])
	return "; ".join(parts)


def strings(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The G.I. strings by their device: ``gi`` is one string or a list of them. A string whose ``open`` names bulbs that no
	picture places keeps its device ``observed`` and gets no quantity."""
	items = seed["gi"] if isinstance(seed["gi"], list) else [seed["gi"]]
	return {item["device"]: item for item in items}


def sockets(names: list[str], rows: dict[str, dict[str, Any]], string: dict[str, Any], seed: dict[str, Any], labels: dict[str, str]) -> str:
	"""How the sockets of a G.I. string were settled."""
	offsets, seen, unseen = [], [], []
	unsettled = [name for name in names if "unsettled" in rows[name]]
	others = [name for name in names if name not in unsettled and "measurement" not in rows[name]]
	for name in names:
		if name in unsettled or name in others:
			continue
		checks = rows[name]["measurement"]["checks"]
		offsets += [check["offset"] for check in checks if "page" in check]
		(seen if any("underside" in check.get("page", "") for check in checks) else unseen).append(name.rsplit(".", 1)[1])
	return (
		f"{len(names)} {'of its ' if 'open' in string else ''}bulbs, each at its hole as {string['holes']} it, found within {max(offsets)} of each other. "
		if not unsettled and not others else
		f"{len(names)} bulbs. {len(names) - len(unsettled) - len(others)} are placed at their holes as {string['holes']} them, found within {max(offsets)} of each other; "
		+ "".join(f"bulb {name.rsplit('.', 1)[1]}: {sentence(name, rows[name], seed, labels)}; " for name in others)
		+ (f"bulbs {', '.join(name.rsplit('.', 1)[1] for name in unsettled)} are not settled. " if unsettled else "the others are settled as well. ")
	) + (
		f"Sockets {', '.join(seen)} were also read on photographed undersides. " + string["note"] + (f" Not placed: {string['open']}" if "open" in string else "")
	)


def apply(definition: dict[str, Any], seed: dict[str, Any], sources: dict[str, str]) -> dict[str, dict[str, Any]]:
	"""Give every playfield device its settled placements and return them."""
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	labels = {identifier: device["label"] for identifier, device in devices.items()}
	rows, _ = resolve(seed)
	lighting = strings(seed)
	placed: dict[str, list[str]] = {}
	for name in sorted(rows, key=order):
		placed.setdefault(split(name)[0], []).append(name)
	for identifier, names in placed.items():
		device = devices[identifier]
		if "spatial" in device:
			raise RuntimeError(f"{identifier} is not a playfield device")
		placements = [{
			"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name], sources)},
		} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		if identifier in lighting:
			text = sockets(names, rows, lighting[identifier], seed, labels)
			if "open" in lighting[identifier]:
				device["spatial"]["status"] = "observed"
			else:
				device["physical"]["quantity"] = len(names)
		else:
			text = ". ".join(f"{f'Placement {index}: ' if len(names) > 1 else ''}{sentence(name, rows[name], seed, labels)}" for index, name in enumerate(names, 1))
		device["physical"]["notes"] += (" Position (see the spatial report): " + text).rstrip(".") + "."
	return rows


def summary(seed: dict[str, Any], path: str, digest: str) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements."""
	_, results = resolve(seed)
	pictures = lambda group, key: {
		name: {**value, "locator": seed[group][key][name]["locator"], "image_sha256": seed[group][key][name]["image"]["sha256"]}
		for name, value in results[group][key].items()
	}
	report: dict[str, Any] = {
		"seed": path, "sha256": digest,
		"photo_register": {
			"read_by": seed["register"]["read_by"], "limit": seed["register"]["limit"], "pages": pictures("register", "pages"),
			"positions": results["register"]["positions"],
		},
		"drawing_callouts": {
			"read_by": seed["callouts"]["read_by"], "limit": seed["callouts"]["limit"], "excluded": seed["callouts"]["excluded"],
			"measurements": seed["callouts"]["measurements"], "pages": pictures("callouts", "pages"), "placements": results["callouts"]["placements"],
		},
		"placements": seed["placements"], "gi": seed["gi"],
		"retained_folders": {f"{seed['machine_id']}/{name}": value for name, value in seed["folders"].items()},
	}
	for group in ("cameras", "plate"):
		if group in seed:
			report[f"photo_{group}"] = {
				"read_by": seed[group]["read_by"], "limit": seed[group]["limit"], "pixel_limit": seed[group]["pixel_limit"],
				"photos": pictures(group, "photos"), "parts": results[group]["parts"], "lenses": results[group]["lenses"],
			}
	if results["plate_reads"]:
		report["plate_reads"] = results["plate_reads"]
	return report


def verify_external(seed: dict[str, Any], game: str, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seed with the retained files it was read from."""
	roots = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts}
	if review_artifacts is not None:
		for name, digest in seed["folders"].items():
			if check_manifest(review_artifacts / seed["machine_id"] / name, game) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	for group, key in (("register", "pages"), ("callouts", "pages"), ("cameras", "photos"), ("plate", "photos")):
		for page in seed.get(group, {}).get(key, {}).values():
			base = roots[page["image"].get("root", "review-artifacts")]
			if base is not None and sha(base / page["image"]["path"]) != page["image"]["sha256"]:
				raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	if vpx_sources is None:
		return
	table = seed["table"]
	if check_manifest(vpx_sources / table["extraction"], game) != table["manifest_sha256"]:
		raise RuntimeError("the table extraction changed")
	for name, item in seed["objects"].items():
		path = vpx_sources / table["extraction"] / item["file"]
		if sha(path) != item["file_sha256"]:
			raise RuntimeError(f"table object changed: {name}")
		kind, body = next(iter(load_json(path).items()))
		x, y, method = _item_point(kind, body)
		if (kind, method, x, y) != (item["type"], item["method"], item["x"], item["y"]):
			raise RuntimeError(f"table object read differently: {name}")

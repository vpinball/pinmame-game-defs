"""Measured positions of the Rollergames record.

Three pinned seeds carry the evidence. The photo register compares insert openings, lamp sockets, bumper openings and lane slots on the
table's flat picture of the playfield with photographs of the undersides of three boards. The callout seed fits the numbered
callouts, the drawn domes and four drawn parts of the manual's three location drawings. The third seed holds what stays
open: three gates on the ramps, read on one photograph of the ramps from above, and two parts that two boards show too far apart.

``apply`` settles the table placements that the curator builds, moves those that a measurement contradicts, retires table
lights without a socket and adds the placements the table has no usable object for; ``summary`` reports how each was settled.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "williams.rollergames.1990"
GAME = "rollr_l2"
SEEDS = {
	"register": (Path("tools/seeds/williams/rollergames-1990-photo-register.json"), "e6a17df3218d1fe4b403db3f737caa97f877e310a00034251d20031ebaa7b473"),
	"callouts": (Path("tools/seeds/williams/rollergames-1990-callouts.json"), "66e1d19849db256ce99c367133bf78106431d49347dcafb4cf832593ea1b8524"),
	"open": (Path("tools/seeds/williams/rollergames-1990-open-places.json"), "a6b02ff7406d6d2ebbbfc11302ac487d15d718a5f1fae341fa566034fa232273"),
}
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photos": "28c4e012c5743d6cb88991ee94d558af77ad808d6cb4a568a393ef79e2bfddc3",
	"placement-reads": "27c5993c631843e046489b13a4f90e006e7ab4fb0bde5270dc164f20041797c8",
}
EXTRACTION = Path("williams/rollergames-1990/extracted")
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02

GI = "device.playfield-g-i-relay"
# Table lights that stand at a bracket screw, a flashlamp or a matrix lamp, or at no opening at all. Their placement IDs are retired.
REMOVED = {
	f"{GI}.placement-6": "gi6, at a screw of the right mounting bracket",
	f"{GI}.placement-7": "gi17, at a matrix lamp's board",
	f"{GI}.placement-8": "gi4, at the socket of Flash 8",
	f"{GI}.placement-9": "gi2, at the lamp of Track 1",
	f"{GI}.placement-10": "gi5, at the socket of Flash 5",
	f"{GI}.placement-11": "gi18, beside the SKATE targets without an opening",
	f"{GI}.placement-14": "gi11, at the socket of Flash 8",
	f"{GI}.placement-15": "gi14, at the socket of Flash 8",
}
# Coils under the board that are placed where they act on the ball: at a switch whose own callout confirms the place.
ACTS_AT = {
	"device.outhole-kicker.placement-1": ("switch.outhole.placement-1", "the ball in the outhole"),
	"device.3-bank-drop-target-reset.placement-1": ("switch.drop-target-a.placement-1", "the target bank, whose middle target"),
}
MEASURED_PART = {
	"switch.upper-kickback.placement-1": "the front end of its slot, where the switch sits",
	"switch.ball-popper.placement-1": "the hole of the ball popper",
	"device.ball-popper.placement-1": "the hole of the ball popper",
	"device.deep-freeze-magnet.placement-1": "the hole of the magnet core",
	"switch.ball-trough-1-left.placement-1": "the body of its switch on the trough plate",
	"switch.ball-trough-2-middle.placement-1": "the body of its switch on the trough plate",
	"switch.ball-trough-3-right.placement-1": "the body of its switch at the end of the trough",
	"device.flash-1.placement-4": "the socket on the underside in front of the ball popper",
	"switch.ball-lock-1.placement-1": "its drawn body",
	"switch.ball-lock-2.placement-1": "its drawn body",
	"device.ramp-diverter.placement-1": "its drawn coil",
	"device.lock-kickback.placement-1": "its drawn coil",
}


def sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def read_seeds(root: Path) -> dict[str, dict[str, Any]]:
	seeds = {}
	for name, (path, digest) in SEEDS.items():
		if not (root / path).is_file() or sha(root / path) != digest:
			raise RuntimeError(f"spatial evidence absent or changed: {path}")
		seeds[name] = load_json(root / path)
		if seeds[name]["machine_id"] != MACHINE_ID:
			raise RuntimeError("spatial seeds belong to another machine")
	return seeds


def table_points(definition: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {p["id"]: (p["x"], p["y"]) for key in ("inputs", "outputs") for device in definition[key] for p in device.get("spatial", {}).get("placements", [])}


def owner(name: str, devices: dict[str, dict[str, Any]]) -> dict[str, Any]:
	"""The device of a placement ID."""
	return devices[name.rsplit(".", 1)[0]]


def ramp_plan(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The gates on the ramps, read on one photograph of the ramps from above.

	The domes tie the photograph to the table; the drawing gives the coil and the two pivots of the diverter rod behind them. The ramps lie some
	way above the playfield, all at about the same height, so one homography holds for them.
	"""
	plan, page = seeds["open"]["ramp_plan"], seeds["callouts"]["pages"]["solenoids"]
	drawn = drawing.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]])
	pairs = []
	for control in plan["controls"]:
		if "placement" in control:
			target = table[control["placement"]]
		elif "measurement" in control:
			target = drawing.measured(seeds["callouts"], control["measurement"])
		else:
			target = drawing.apply(drawn, control["drawing_pixel"])
		pairs.append((tuple(control["pixel"]), target))
	transform = register.homography(pairs)
	corners = register.hull([target for _, target in pairs])
	places = {}
	for name, pixel in plan["reads"].items():
		x, y = register.project(transform, tuple(pixel))
		places[name] = {"x": round(x, 3), "y": round(y, 3), "beyond_hull": round(register.beyond((x, y), corners), 4)}
	return {"controls": len(pairs), "residual_max": round(max(register.distance(register.project(transform, pixel), target) for pixel, target in pairs), 4), "places": places}


def two_boards(seeds: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""Parts that two boards show further apart than the register's limit; the middle is recorded."""
	photos, result = seeds["register"], {}
	for name, reads in seeds["open"]["two_boards"].items():
		places = {}
		for read in reads:
			page = photos["pages"][read["page"]]
			pairs = register._pairs(photos, read["page"], {})
			places[read["page"]] = [round(value, 3) for value in register.project(register.homography(pairs), tuple(page["reads"][read["read"]]["pixel"]))]
		first, second = places.values()
		if math.dist(first, second) <= photos["limit"]:
			raise ValueError(f"{name}: the two boards agree, so it belongs in the register")
		result[name] = {"x": round((first[0] + second[0]) / 2, 3), "y": round((first[1] + second[1]) / 2, 3), "pages": places, "disagreement": round(math.dist(first, second), 4)}
	return result


_RESOLVED: dict[str, tuple[dict[str, dict[str, Any]], dict[str, Any]]] = {}


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the checks; ``table`` holds the table coordinates by placement ID."""
	key = hashlib.sha256(json.dumps([seeds, sorted(table.items())], sort_keys=True).encode()).hexdigest()
	if key not in _RESOLVED:
		_RESOLVED[key] = _resolve(seeds, table)
	return copy.deepcopy(_RESOLVED[key])


def _resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	measured, plan, boards = register.evaluate(seeds["register"], {}), ramp_plan(seeds, table), two_boards(seeds)
	sources = {
		"measurement": measured["positions"], "ramp_plan": plan["places"], "two_boards": boards,
		"drawn": {name: dict(zip("xy", drawing.measured(seeds["callouts"], name)), page=item["page"]) for name, item in seeds["callouts"]["measurements"].items()},
	}
	rows: dict[str, dict[str, Any]] = {}
	for kind, places in sources.items():
		for name, item in places.items():
			if name in rows:
				raise ValueError(f"{name} is measured twice")
			rows[name] = {"x": item["x"], "y": item["y"], kind: item}
	picture = seeds["register"]["pages"]["picture"]
	for row in rows.values():
		# Of some slots a photograph shows one end only. The end is compared, and the middle on the picture is recorded.
		if row.get("measurement", {}).get("read", "").endswith(" end"):
			(x, y), size = picture["reads"][row["measurement"]["read"].removesuffix(" end")]["pixel"], picture["image"]
			row.update(x=round(x / size["width"], 3), y=round(y / size["height"], 3), slot_end=True)
	for name, row in rows.items():
		if name in table:
			row["table_offset"] = round(math.dist((row["x"], row["y"]), table[name]), 4)
			if row["table_offset"] <= TABLE_AGREEMENT:
				row.update(x=table[name][0], y=table[name][1], table_kept=True)
	for name, point in table.items():
		if name not in rows and name not in REMOVED:
			rows[name] = {"x": point[0], "y": point[1], "from_table": True}
	decided = drawing.evaluate(seeds["callouts"], {name: (row["x"], row["y"]) for name, row in rows.items()}, seeds["callouts"]["limit"])
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {field: item.get(field) for field in ("page", "label", "point", "control_offset", "callout_offset", "agrees")}
	for row in rows.values():
		seen = row.get("measurement", {})
		row["status"] = "validated" if seen.get("enclosed") or "extrapolation" in seen or row.get("callout", {}).get("agrees") else "observed"
	for name, (switch, _) in ACTS_AT.items():
		if (rows[name]["x"], rows[name]["y"]) != (rows[switch]["x"], rows[switch]["y"]):
			raise ValueError(f"{name} does not stand at {switch}")
		rows[name].update(status=rows[switch]["status"], acts_at=switch)
	return rows, {"register": measured, "callouts": decided, "ramp_plan": plan, "two_boards": boards}


def references(row: dict[str, Any], sources: dict[str, str]) -> list[str]:
	refs = [sources["table"]] if {"from_table", "table_kept", "measurement"} & set(row) else []
	if {"measurement", "ramp_plan", "two_boards"} & set(row):
		refs.append(sources["photos"])
	if row.get("callout", {}).get("agrees") or "drawn" in row or "acts_at" in row:
		refs.append(sources["manual"])
	return refs


def listed(words: list[str]) -> str:
	return words[0] if len(words) == 1 else f"{', '.join(words[:-1])} and {words[-1]}"


def extrapolation(item: dict[str, Any]) -> str:
	"""The values that must be stated for a position outside its controls."""
	seen = item["extrapolation"]
	parts = [
		f"{page['beyond_hull']} outside the controls on the {name} (controls held out as far as {page['hold_out_distance']} from the rest "
		f"come out within {page['worst_held_out_error']})"
		for name, page in sorted(seen["pages"].items()) if page["beyond_hull"] > 0
	]
	return f"{' and '.join(parts)}, where the photographs of two boards differ by {seen['disagreement']}"


def sentence(name: str, row: dict[str, Any], seeds: dict[str, dict[str, Any]]) -> str:
	"""How one placement was settled, for its device note."""
	parts = []
	what = MEASURED_PART.get(name, "its insert" if name.startswith("lamp.") else "its slot" if name.startswith("switch.") else "its opening")
	if "acts_at" in row:
		switch, place = ACTS_AT[name]
		if name.startswith("device.3-bank"):
			return f"projected onto {place} it stands at; the reset coil itself is under the board, and callout {row['callout']['label']} of the manual's drawing ends at the end of the bank, {row['callout']['control_offset']} away"
		return f"projected onto {place}, where switch 9 stands; the coil itself lies beside it under the board, and callout {row['callout']['label']} of the manual's drawing ends there, {row['callout']['control_offset']} away"
	if "from_table" in row:
		parts.append("the table's own object")
	elif "measurement" in row:
		item = row["measurement"]
		page = "picture of the playfield" if item["page"] == "picture" else item["page"]
		seen = f"{max(check['offset'] for check in item['checks'])} on {listed(['the ' + check['page'] for check in item['checks']])}"
		parts.append(f"the middle of its slot on the {page}, one end of which is seen within {seen}" if row.get("slot_end") else f"{what}, measured on the {page} and seen within {seen}")
		if "extrapolation" in item:
			parts.append(extrapolation(item))
	elif "ramp_plan" in row:
		parts.append(f"its gate, read on one photograph of the ramps from above, tied to the table by the domes; {'the table and this single photograph are not enough to settle it' if row.get('table_kept') else 'this single photograph does not settle it'}")
	elif "two_boards" in row:
		item = row["two_boards"]
		parts.append(f"{what}, which the {' and the '.join(item['pages'])} show {item['disagreement']} apart; the middle is recorded, observed only")
	else:
		title = seeds["callouts"]["pages"][row["drawn"]["page"]]["locator"].split(": ")[1]
		parts.append(f"{what}, measured on the manual's drawing \"{title}\" alone, outside or at the edge of the drawing's controls, so observed only")
	if "table_offset" in row:
		parts.append(f"the table's object lies {row['table_offset']} from it and {'gives the coordinate' if row.get('table_kept') else 'is not used'}")
	if "callout" in row and row["callout"]["control_offset"] is not None:
		callout = row["callout"]
		title = seeds["callouts"]["pages"][callout["page"]]["locator"].split(": ")[1]
		far = max(callout["control_offset"], callout["callout_offset"])
		parts.append(f"the dome drawn on the manual's drawing \"{title}\" lies {far} away" if callout["point"] else f"callout {callout['label']} of the manual's drawing \"{title}\" ends {far} away")
	elif "from_table" in row:
		parts.append("nothing else shows it, so it is observed only")
	return "; ".join(parts)


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of the general illumination were settled."""
	seen = max(check["offset"] for name in names for check in rows[name]["measurement"]["checks"])
	number = lambda name: name.rsplit("-", 1)[1]
	kept = [name for name in names if rows[name].get("table_kept")]
	return (
		f"{len(names)} bulbs on the playfield, traced by their white-violet and yellow wires on the wired undersides, each at an opening or socket measured on the picture of the playfield or "
		f"on the bare underside and seen within {seen} on other photographs; placements {', '.join(map(number, kept))} keep the coordinate of the table's bulb, which lies within {max(rows[name]['table_offset'] for name in kept)}, "
		f"and the others have no table bulb. Two stand behind targets A and C and three in the jet bumpers. {len(REMOVED)} table lights have no G.I. socket and are not placed: {'; '.join(REMOVED.values())}"
		+ "".join(f". Placement {number(name)} lies {extrapolation(rows[name]['measurement'])}" for name in names if "extrapolation" in rows[name]["measurement"])
	)


def apply(definition: dict[str, Any], root: Path, sources: dict[str, str]) -> dict[str, dict[str, Any]]:
	"""Give every playfield device its settled placements and return them."""
	seeds = read_seeds(root)
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	inputs = {device["id"] for device in definition["inputs"]}
	table = table_points(definition)
	if not set(REMOVED) <= set(table):
		raise RuntimeError("a retired table light is not in the geometry seed")
	rows, _ = resolve(seeds, table)
	placed: dict[str, list[str]] = {}
	for name in rows:
		placed.setdefault(owner(name, devices)["id"], []).append(name)
	for identifier, names in placed.items():
		device = devices[identifier]
		names.sort(key=lambda name: int(name.rsplit("-", 1)[1]))
		role = "sensor" if identifier in inputs else "emitter" if device["kind"] in ("lamp", "flasher", "gi") else "effect"
		device["spatial"] = {
			"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed",
			"placements": [{"id": name, "role": role, "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
				"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name], sources)}} for name in names],
		}
		physical = device.setdefault("physical", {})
		if identifier == GI:
			text = sockets(names, rows)
			physical["quantity"] = len(names)
		else:
			text = ". ".join(f"{f'Placement {index}: ' if len(names) > 1 else ''}{sentence(name, rows[name], seeds)}" for index, name in enumerate(names, 1))
		physical["notes"] = f"{physical.get('notes', '')} Position (see the spatial report): {text}.".strip()
	return rows


def summary(table: dict[str, tuple[float, float]], root: Path) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements."""
	seeds = read_seeds(root)
	rows, results = resolve(seeds, table)
	return {"rows": rows, "seeds": seeds, **results}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / MACHINE_ID / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
		for page in [*seeds["register"]["pages"].values(), *seeds["callouts"]["pages"].values(), seeds["open"]["ramp_plan"]]:
			if page["image"].get("root") != "vpx-sources" and sha(review_artifacts / page["image"]["path"]) != page["image"]["sha256"]:
				raise RuntimeError(f"retained picture changed: {page['image']['path']}")
	if vpx_sources is None:
		return
	picture = seeds["register"]["pages"]["picture"]
	if sha(vpx_sources / picture["image"]["path"]) != picture["image"]["sha256"]:
		raise RuntimeError("the table's playfield picture changed")
	for page in seeds["callouts"]["pages"].values():
		for control in page["controls"]:
			if "read" in control:
				(x, y), size = picture["reads"][control["read"]]["pixel"], picture["image"]
				point = (x / size["width"], y / size["height"])
			else:
				path = vpx_sources / EXTRACTION / control["object_file"]
				if sha(path) != control["object_sha256"]:
					raise RuntimeError(f"table object changed: {control['object_file']}")
				center = next(iter(load_json(path).values()))["center"]
				point = (center["x"] / 952, center["y"] / 2162)
			if math.dist(point, control["xy"]) > 1e-3:
				raise RuntimeError(f"control does not lie at its part: {control['feature']}")

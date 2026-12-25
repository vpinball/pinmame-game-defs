"""Measured positions of the South Park record.

Three pinned seeds carry the evidence. The photo register compares holes, inserts, sockets and assemblies on photographs of five
playfields with the retained table's playfield picture and with the table's objects. The callout seed fits the numbers of the
manual's switch, lamp, coil and flash lamp location drawings. The back-panel seed locates the bulbs behind the panel's windows on
photographs and in a film. ``apply`` settles every playfield placement of the definition; ``summary`` reports how each was settled.

The manual's location drawings only check points that the table, the playfield picture or a photograph gave. The two UK outlane
deflectors are fitted on no photographed playfield; the four screw holes for their brackets are, and the coil location drawing, which
draws the assemblies themselves, must agree with the middle of these holes.
"""

from __future__ import annotations

import hashlib
import math
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

import drawing_callouts as drawing
import playfield_register as register
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

MACHINE_ID = "sega.south-park.1999"
GAME = "sprk"
SEEDS = {
	"register": (Path("tools/seeds/sega/south-park-1999-photo-register.json"), "1a737d009b24c0e45071d73a2d61bbd8c904e28131b9d8cddea84a35fdf464a5"),
	"callouts": (Path("tools/seeds/sega/south-park-1999-callouts.json"), "5ba94db62cc9abd978492890fbca705eb5294505d5c60db565624899dc17cf52"),
	"panel": (Path("tools/seeds/sega/south-park-1999-back-panel.json"), "a428a80e9d34fb971596e958d2b62312d2ff087159c3a9ecfb8a5801dfbc726f"),
}
TABLE_SEED = Path("tools/seeds/sega/south-park-1999-spatial.json")
RETAINED = "south-park-1999"
# Retained folders under the review-artifacts root, with their manifest digests.
FOLDERS = {
	"photographs": "92159b6bf47679ecc879a4470e730bef178ca63b0d521f62fcc5e465de2ac88a",
	"placement-reads": "52693b771e586b4f5c119c7e3ee8af68dd4a14e86b40c3353cc2348906912295",
}
# A table coordinate stays when the measurement lies this close to it; otherwise the measurement is recorded.
TABLE_AGREEMENT = 0.02
# The middle of a drawn assembly must lie this close to the screw holes that the photographs show for it.
DRAWN_AGREEMENT = 0.01
# A part on the upright back panel needs a second source this close to the photographs of one machine; a table object is none.
PANEL_AGREEMENT = 0.02

TABLE_EXTRACTION = "vpx-extraction.south-park-knorr-1-3"
MANUAL = "manual.sega.south-park.1999"
PHOTOS = "photographs.south-park.owners"

# What was measured, where it is not simply the device's hole or socket.
MEASURED_PART = {
	**{f"switch.{number}-5-ball-trough-{name}.sensor": "the micro switch in the trough" for number, name in ((10, "1-left"), (11, "2"), (12, "3"), (13, "4"))},
	"switch.14-5-ball-trough-vuk-opto.sensor": "the trough opto board, which carries both optos",
	"switch.15-5-ball-stacking-opto.sensor": "the trough opto board, which carries both optos",
	"switch.43-under-trough-toilet.sensor": "the switch on the plastic under-trough",
	"switch.44-under-trough-kenny.sensor": "the switch on the plastic under-trough",
	"switch.45-super-vuk.sensor": "the switch on the up-kicker",
	"switch.48-under-trough-super-vuk.sensor": "the switch on the plastic under-trough",
	"device.q1-trough-up-kicker.effect": "the opening through which the trough serves a ball",
	"device.q2-auto-launch.effect": "the coil",
	"device.q5-toilet-seat-lid.effect": "the coil",
	"device.q14-kenny-pivot-dead.effect": "the coil",
	"device.q19-kenny-left.effect": "the coil",
	"device.q20-kenny-right.effect": "the coil",
	"device.q21-left-outlane-ball-deflector-uk-only.effect": "the middle of the four screw holes for the deflector's bracket",
	"device.q22-right-outlane-ball-deflector-uk-only.effect": "the middle of the four screw holes for the deflector's bracket",
	"device.q23-up-down-post-uk-only.effect": "the hole for the post",
	**{f"lamp.{number}-{side}-turbo-bumper.emitter": "the bumper's middle, above which the lamp sits in the cap" for number, side in ((38, "left"), (39, "right"), (40, "bottom"))},
	"gi.relay.emitter.31": "the socket above the left slingshot's lane guide",
	"gi.relay.emitter.32": "the socket above the right slingshot's lane guide",
}
# Parts of one assembly, placed at the middle that was measured.
PIVOTS = {
	"device.q15-left-flipper.effect": "part.left-flipper-pivot",
	"switch.83-left-flipper-end-of-stroke.sensor": "part.left-flipper-pivot",
	"device.q16-right-flipper.effect": "part.right-flipper-pivot",
	"switch.81-right-flipper-end-of-stroke.sensor": "part.right-flipper-pivot",
	"switch.49-left-turbo-bumper.sensor": "part.left-turbo-bumper",
	"switch.50-right-turbo-bumper.sensor": "part.right-turbo-bumper",
	"switch.51-bottom-turbo-bumper.sensor": "part.bottom-turbo-bumper",
}
# The Mr. Hankey assembly carries both coils, which act on one figure.
FOLLOWS = {"device.q6-mr-hankey-latch.effect": "device.q13-mr-hankey-down.effect"}
PAGE_NAMES = {
	"board": "the playfield picture",
	"under-old": "the underside of board 1",
	"under-old-wired": "the wired underside of board 1",
	"under-new": "the underside of board 2",
	"under-new-2": "a second photograph of board 2's underside",
	"bare-top": "the bare top of board 3",
	"under-k": "the rear underside of board 4",
	"under-k-front": "the front underside of board 4",
	"under-r": "the rear underside of board 5",
	"under-r-front": "the front underside of board 5",
	"under-r-2": "a second photograph of board 5's underside",
	"top-new": "the top of board 2",
	"top-r": "the top of board 5",
	"dr5-switches": "the switch location drawing (DR. 5)",
	"dr5-lamps": "the lamp location drawing (DR. 5)",
	"dr7-coils": "the coil location drawing (DR. 7)",
	"dr7-flash": "the flash lamp location drawing (DR. 7)",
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


def table_objects(root: Path) -> dict[str, tuple[float, float]]:
	"""The normalized points of the table objects that the table seed records."""
	seed = load_json(root / TABLE_SEED)
	return {entry["object"]: (entry["x"], entry["y"]) for group in ("switch", "solenoid", "lamp", "gi") for entries in seed[group].values() for entry in entries}


def object_points(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	"""Everything that a control or a check may name.

	Table objects by their names; ``board <read>``, a read on the playfield picture; and the corners of the playfield.
	"""
	points = dict(table)
	board = seeds["register"]["pages"]["board"]
	points.update({f"{end} {side} corner": (float(side == "right"), float(end == "front")) for side in ("left", "right") for end in ("rear", "front")})
	points.update({f"board {name}": (read["pixel"][0] / board["image"]["width"], read["pixel"][1] / board["image"]["height"]) for name, read in board["reads"].items()})
	return points


@lru_cache(maxsize=4)
def _register(root: Path) -> dict[str, Any]:
	seeds = read_seeds(root)
	return register.evaluate(seeds["register"], object_points(seeds, table_objects(root)))


def is_settled(position: dict[str, Any], boards: dict[str, str]) -> bool:
	"""Whether pictures of two boards enclose the part and agree, or an extrapolation from two boards held.

	``boards`` names the playfield that each picture shows; two views of one playfield do not settle a part.
	"""
	own = boards[position["page"]]
	return "extrapolation" in position or (position["enclosed"] and any(check.get("enclosed") and boards[check["page"]] != own for check in position["checks"] if "page" in check))


def check_controls(callouts: dict[str, Any], objects: dict[str, tuple[float, float]]) -> None:
	"""Every control of a location drawing stands at the point it names."""
	for key, page in callouts["pages"].items():
		for control in page["controls"]:
			if register.distance(objects[control["point"]], tuple(control["xy"])) > 1e-5:
				raise ValueError(f"{key}: control {control['feature']} does not stand at {control['point']}")


def _line(pairs: list[tuple[float, float]]) -> tuple[float, float, float]:
	"""The projective map u = (a x + b) / (c x + 1) of a line through three points."""
	(x1, u1), (x2, u2), (x3, u3) = pairs
	rows = [[x1, 1.0, -u1 * x1, u1], [x2, 1.0, -u2 * x2, u2], [x3, 1.0, -u3 * x3, u3]]
	for index in range(3):
		pivot = max(range(index, 3), key=lambda row: abs(rows[row][index]))
		rows[index], rows[pivot] = rows[pivot], rows[index]
		rows[index] = [value / rows[index][index] for value in rows[index]]
		for row in range(3):
			if row != index:
				rows[row] = [value - rows[row][index] * base for value, base in zip(rows[row], rows[index])]
	return rows[0][3], rows[1][3], rows[2][3]


def back_panel(seed: dict[str, Any], table: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The flashers on the back panel: x along the panel.

	The first photograph shows a panel face on and gives its windows. The second shows a panel from behind, with
	the bulbs in place. Two separate sources check them: a film of another machine, in which the two bulbs behind
	the oblong window light up, and the manual's drawing, which shows the panel from above. A position is settled
	when one of them stands within ``PANEL_AGREEMENT`` of it and neither misses it by more than the seed's limit.
	"""
	limit, height = seed["limit"], seed["panel_height"]
	front, rear, film = seed["front"], seed["rear"], seed["film"]
	corners = {"top-left": (0.0, 0.0), "top-right": (1.0, 0.0), "bottom-left": (0.0, height), "bottom-right": (1.0, height)}
	flat = register.homography([(tuple(front["corners"][name]), point) for name, point in corners.items()])
	on_panel = {name: register.project(flat, tuple(pixel)) for name, pixel in front["reads"].items()}
	on_panel.update({f"corner-{name}": point for name, point in corners.items()})

	a, b, c = _line([(pixel, on_panel[name][0]) for name, pixel in rear["controls"].items()])
	across = lambda pixel: (a * pixel + b) / (c * pixel + 1.0)
	held_out = abs(across(rear["held_out"]["pixel"]) - rear["held_out"]["x"])
	if held_out > limit:
		raise ValueError(f"the rear photograph misses {rear['held_out']['what']} by {held_out:.4f}")
	behind = {name: across(pixel) for name, pixel in rear["bulbs"].items()}

	pairs = [(tuple(control["pixel"]), on_panel[control["point"]]) for control in film["controls"]]
	left_out = [abs(register.project(register.homography(pairs[:index] + pairs[index + 1:]), pixel)[0] - point[0]) for index, (pixel, point) in enumerate(pairs)]
	if max(left_out) > limit:
		raise ValueError(f"the film misses a feature of the panel by {max(left_out):.4f}")
	seen = register.homography(pairs)
	window = {control["point"]: abs(register.project(register.homography(pairs[:index] + pairs[index + 1:]), pairs[index][0])[0] - pairs[index][1][0]) for index, control in enumerate(film["controls"])}
	drawing_page = seed["drawing"]
	first, last = drawing_page["ends"]["left"], drawing_page["ends"]["right"]
	drawn = {name: (pixel - first) / (last - first) for name, pixel in drawing_page["symbols"].items()}
	spots = {name: [register.project(seen, tuple(frame["bulbs"][name]))[0] for frame in film["frames"]] for name in rear["bulbs"]}

	result: dict[str, Any] = {
		"windows": {"red": [round(on_panel[f"red-window-{end}"][0], 3) for end in ("left", "right")], "oblong": [round(on_panel[f"oblong-window-{end}"][0], 3) for end in ("left", "right")]},
		"rear_held_out_error": round(held_out, 4), "film_leave_one_out_max": round(max(left_out), 4), "positions": {},
	}
	for name, item in seed["positions"].items():
		if "bulb" in item:
			x = behind[item["bulb"]]
			offsets = {"film": max(abs(spot - x) for spot in spots[item["bulb"]])}
		else:
			x = on_panel[item["read"]][0]
			offsets = {"film": window[item["read"]]}
		offsets["drawing"] = abs(drawn[item["symbol"]] - x)
		settled = min(offsets.values()) <= PANEL_AGREEMENT and max(offsets.values()) <= limit
		row = {"x": round(x, 3), "y": seed["plane_y"], "settled": settled, "checks": {key: round(value, 4) for key, value in offsets.items()}, "drawing_x": round(drawn[item["symbol"]], 3)}
		if "bulb" in item:
			row["film_x"] = [round(end(spots[item["bulb"]]), 3) for end in (min, max)]
		if "object" in item:
			row.update(object=item["object"], object_offset=round(abs(table[item["object"]][0] - x), 4), x=table[item["object"]][0], y=table[item["object"]][1], measured_x=round(x, 3))
		result["positions"][name] = row
	return result


def bracket_holes(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The four screw holes of each UK outlane deflector on the undersides of two playfields.

	The holes are the corners a to d of a rectangle, and the read ``middle`` is where its diagonals cross. The sides are given in
	units of the playfield's width.
	"""
	picture, result = seed["pages"]["board"]["image"], {}
	for side in ("left", "right"):
		for key, page in seed["pages"].items():
			reads = page.get("reads", {})
			if f"uk-{side}-middle" not in reads:
				continue
			flat = register.homography(register._pairs(seed, key, objects))
			corners = {name: tuple(reads[f"uk-{side}-{name}"]["pixel"]) for name in "abcd"}
			(ax, ay), (bx, by), (cx, cy), (dx, dy) = corners.values()
			spread = (ax - cx) * (by - dy) - (ay - cy) * (bx - dx)
			one, two = ax * cy - ay * cx, bx * dy - by * dx
			middle = ((one * (bx - dx) - (ax - cx) * two) / spread, (one * (by - dy) - (ay - cy) * two) / spread)
			if math.dist(middle, reads[f"uk-{side}-middle"]["pixel"]) > 0.1:
				raise ValueError(f"{key}: the middle of the {side} deflector's holes is not where their diagonals cross")
			places = {name: (x, y * picture["height"] / picture["width"]) for name, (x, y) in ((name, register.project(flat, pixel)) for name, pixel in corners.items())}
			length = lambda one, two: math.dist(places[one], places[two])
			sides = {"short": [length("a", "b"), length("c", "d")], "long": [length("b", "c"), length("a", "d")], "diagonals": [length("a", "c"), length("b", "d")]}
			if any(max(pair) > 1.05 * min(pair) for pair in sides.values()):
				raise ValueError(f"{key}: the {side} deflector's holes are no rectangle")
			result.setdefault(side, {})[key] = {name: [round(value, 4) for value in pair] for name, pair in sides.items()}
	return result


def drawn_parts(callouts: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The assemblies that a location drawing shows, each measured between controls that enclose it."""
	result = {}
	for name, item in callouts["measurements"].items():
		controls = [(tuple(control["pixel"]), tuple(control["xy"])) for control in callouts["pages"][item["page"]]["controls"]]
		if not register.inside(tuple(item["pixel"]), register.hull([pixel for pixel, _ in controls])):
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose the drawn part")
		x, y = drawing.measured(callouts, name)
		result[name] = {"x": x, "y": y, "page": item["page"]}
	return result


def resolve(seeds: dict[str, dict[str, Any]], table: dict[str, tuple[float, float]], placed: dict[str, tuple[float, float]], measured: dict[str, Any] | None = None) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	"""Every settled placement and the results of the three checks.

	``table`` holds the table objects and ``placed`` the coordinates that the curator took from the table, by placement ID;
	``measured`` is an evaluation of the photo register that was made before.
	"""
	objects = object_points(seeds, table)
	measured = measured or register.evaluate(seeds["register"], objects)
	check_controls(seeds["callouts"], objects)
	panel = back_panel(seeds["panel"], table)
	boards = {name: page["board"] for name, page in seeds["register"]["pages"].items()}
	rows: dict[str, dict[str, Any]] = {}
	parts: dict[str, dict[str, Any]] = {}
	for name, item in measured["positions"].items():
		row = {"x": item["x"], "y": item["y"], "measurement": item, "settled": is_settled(item, boards)}
		near = [check for check in item["checks"] if "object" in check]
		if near and near[0]["offset"] <= TABLE_AGREEMENT:
			x, y = objects[near[0]["object"]]
			row.update(x=round(x, 6), y=round(y, 6), object=near[0]["object"], object_offset=near[0]["offset"])
		(parts if name.startswith("part.") else rows)[name] = row
	for name, item in drawn_parts(seeds["callouts"]).items():
		offset = round(math.dist((item["x"], item["y"]), (rows[name]["x"], rows[name]["y"])), 4)
		rows[name].update(drawn={**item, "offset": offset}, settled=rows[name]["settled"] and offset <= DRAWN_AGREEMENT)
	for name, part in PIVOTS.items():
		rows[name] = {**parts[part], "pivot": part}
	for name, item in panel["positions"].items():
		rows[name] = {"x": item["x"], "y": item["y"], "panel": item, "settled": item["settled"]}
	for name in placed:
		if name not in rows and name not in FOLLOWS:
			rows[name] = {"x": placed[name][0], "y": placed[name][1], "from_table": True}
	for name, other in FOLLOWS.items():
		rows[name] = {"x": rows[other]["x"], "y": rows[other]["y"], "follows": other}
	places = {name: (row["x"], row["y"]) for name, row in rows.items()}
	decided = drawing.evaluate(seeds["callouts"], places)
	for name, item in decided["placements"].items():
		rows[name]["callout"] = {key: item[key] for key in ("page", "label", "control_offset", "callout_offset", "agrees") if key in item}
	for row in rows.values():
		row["status"] = "validated" if row.get("settled") or row.get("callout", {}).get("agrees") else "observed"
	for name, other in FOLLOWS.items():
		rows[name]["status"] = rows[other]["status"]
	return rows, {"register": measured, "callouts": decided, "panel": panel, "bracket_holes": bracket_holes(seeds["register"], objects)}


def settle(root: Path, placed: dict[str, tuple[float, float]]) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
	return resolve(read_seeds(root), table_objects(root), placed, _register(root))


def references(row: dict[str, Any], origin: list[str]) -> list[str]:
	"""The sources of one placement; ``origin`` holds those of the table coordinate, if it had one."""
	refs = list(origin) if {"object", "from_table", "follows"} & set(row) or "object" in row.get("panel", {}) else []
	if "measurement" in row:
		for page in (row["measurement"]["page"], *(check["page"] for check in row["measurement"]["checks"] if "page" in check)):
			refs.append(TABLE_EXTRACTION if page == "board" else PHOTOS)
	if "drawn" in row:
		refs.append(MANUAL)
	if "panel" in row:
		refs += [PHOTOS, MANUAL] if row["panel"]["settled"] else [PHOTOS]
	if "follows" in row or row.get("callout", {}).get("agrees"):
		refs.append(MANUAL)
	return list(dict.fromkeys(refs))


def sentence(name: str, row: dict[str, Any], placed: dict[str, tuple[float, float]]) -> str:
	"""How one placement was settled, for its device note."""
	what = MEASURED_PART.get(name, "the insert" if name.startswith("lamp.") or re.match(r"device\.q2[5-9]-", name) else "the socket")
	parts = []
	if "follows" in row:
		return (
			"the Mr. Hankey figure, on which both coils of the Mr. Hankey assembly act, as for Q13, whose number on DR. 7 confirms the place; the trip coil's "
			"own number stands on the front left of the assembly, 0.07 to 0.09 away, and no photograph shows that coil"
		)
	if "panel" in row:
		item = row["panel"]
		if "object" in item:
			parts.append(f"the table's {item['object']} on the back panel")
		if name == "device.q18-top-vuk-flasher.emitter":
			parts.append(
				f"the middle of the panel's red window stands at x {item['measured_x']} on a photograph of the panel face on; the film of another machine puts the window "
				f"{item['checks']['film']} from there, and the manual's drawing of the flash lamps puts the bulb at x {item['drawing_x']}, {item['checks']['drawing']} from there"
			)
		else:
			at = item.get("measured_x", item["x"])
			parts.append(
				f"the bulb stands at x {at} on a photograph of the panel from behind, but the bright spot in the lit window of another machine in a film lies at x {item['film_x'][0]} to "
				f"{item['film_x'][1]} and the manual's drawing of the flash lamps puts the bulb at x {item['drawing_x']}, so the place is observed and not confirmed"
			)
			if "object" not in item:
				parts.append("its y is that of the panel")
		return "; ".join(parts)
	if "pivot" in row:
		kind = "the bumper's middle" if "bumper" in row["pivot"] else "the flipper's pivot"
		parts.append(f"{kind} at the table's {row['object']}, {row['object_offset']} from it on {PAGE_NAMES[row['measurement']['page']]}")
	elif "measurement" in row:
		item = row["measurement"]
		checks = [f"{check['offset']} on {PAGE_NAMES[check['page']]}" for check in item["checks"] if "page" in check]
		parts.append(f"{what}, measured on {PAGE_NAMES[item['page']]} and found again within " + ", ".join(checks))
		if "extrapolation" in item:
			parts.append("it lies outside the controls of these photographs: " + register.extrapolation_figures(item["extrapolation"]))
		elif not row["settled"]:
			reason = "the photographs' controls enclose it on one playfield only" if item["enclosed"] else "the photographs' controls end short of it"
			parts.append(f"{reason}, so its printed number is the second check")
		if "drawn" in row:
			parts.append(f"the middle of the assembly that the coil location drawing (DR. 7) draws under the number lies {row['drawn']['offset']} away; no photograph shows a fitted deflector")
		if "object" in row:
			parts.append(f"the table's {row['object']} lies {row['object_offset']} from it and gives the coordinate")
	else:
		parts.append("the table's own object")
	if row.get("callout", {}).get("agrees"):
		callout = row["callout"]
		parts.append(f"its number {callout['label']} on {PAGE_NAMES[callout['page']]} stands {max(callout['control_offset'], callout['callout_offset'])} away")
	if name in placed and not {"from_table", "object"} & set(row):
		parts.append(f"the table's object for it stands {drawing.distance(placed[name], (row['x'], row['y'])):.3f} away")
	return "; ".join(parts)


def sockets(names: list[str], rows: dict[str, dict[str, Any]]) -> str:
	"""How the sockets of the G.I. were settled."""
	modelled = [name for name in names if "object" in rows[name]]
	number = lambda items: ", ".join(name.rsplit(".", 1)[1] for name in items)
	raised = [name for name in names if rows[name]["measurement"]["page"] != "board"]
	added = [name for name in names if name not in modelled and name not in raised]
	offsets = [check["offset"] for name in modelled + added for check in rows[name]["measurement"]["checks"] if "page" in check]
	return (
		f"placements 1-{len(modelled)} are the table's lights, each within {max(rows[name]['object_offset'] for name in modelled)} of a socket hole of the playfield picture; "
		f"{number(added)} is the hole beside 27 that the table leaves empty; each of these holes was found again within {max(offsets)} on photographs of one to three playfields; "
		f"{number(raised)} are the two sockets above the lane guides at the slingshots, measured on the tops of boards 2 and 5, which agree within "
		f"{max(check['offset'] for name in raised for check in rows[name]['measurement']['checks'])}"
	)


def split(identifier: str) -> tuple[str, str]:
	"""The device and the role of a placement ID."""
	match = re.fullmatch(r"(.+)\.(sensor|effect|emitter)(?:\.\d+)?", identifier)
	if match is None:
		raise ValueError(f"not a placement ID: {identifier}")
	return match.group(1), match.group(2)


def _order(identifier: str) -> int:
	tail = identifier.rsplit(".", 1)[1]
	return int(tail) if tail.isdigit() else 0


def apply(definition: dict[str, Any], root: Path) -> dict[str, dict[str, Any]]:
	"""Settle every playfield placement of ``definition``, add the ones the table lacks and return them."""
	devices = {device["id"]: device for key in ("inputs", "outputs") for device in definition[key]}
	placed = drawing.placements_of(definition)
	origins = {item["id"]: item["provenance"]["source_refs"] for device in devices.values() for item in (device.get("spatial") or {}).get("placements", [])}
	rows, _ = settle(root, placed)
	groups: dict[str, list[str]] = {}
	for name in rows:
		groups.setdefault(split(name)[0], []).append(name)
	for identifier, names in groups.items():
		device = devices[identifier]
		names.sort(key=_order)
		placements = [{
			"id": name, "role": split(name)[1], "space": "playfield", "x": rows[name]["x"], "y": rows[name]["y"],
			"provenance": {"status": rows[name]["status"], "source_refs": references(rows[name], origins.get(name, []))},
		} for name in names]
		device["spatial"] = {"status": "validated" if all(rows[name]["status"] == "validated" for name in names) else "observed", "placements": placements}
		if identifier == "gi.relay":
			text = sockets(names, rows)
		elif len(names) == 1:
			text = sentence(names[0], rows[names[0]], placed)
		else:
			text = "; ".join(f"({_order(name) or 1}) {sentence(name, rows[name], placed)}" for name in names)
		device["physical"]["notes"] = device["physical"]["notes"].rstrip() + " Position (see the spatial report): " + text + "."
	return rows


def summary(root: Path, placed: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""The part of the spatial report that shows the measurements; ``placed`` as in ``resolve``."""
	seeds = read_seeds(root)
	rows, results = settle(root, placed)
	photos, callouts, panel = seeds["register"], seeds["callouts"], seeds["panel"]
	entry = lambda name: {"seed": SEEDS[name][0].as_posix(), "sha256": SEEDS[name][1], "read_by": seeds[name]["read_by"]}
	moved = {name: round(drawing.distance(placed[name], (row["x"], row["y"])), 4) for name, row in rows.items() if name in placed}
	return {
		"photo_register": {
			**entry("register"), "limit": photos["limit"],
			"pages": {key: {**results["register"]["pages"][key], "locator": page["locator"], "board": page["board"], "image_sha256": page["image"]["sha256"]} for key, page in photos["pages"].items()},
			"positions": results["register"]["positions"], "deflector_screw_holes": results["bracket_holes"],
		},
		"drawing_callouts": {
			**entry("callouts"), "limit": callouts["limit"], "excluded": callouts["excluded"], "measurements": callouts["measurements"],
			"pages": {key: {**value, "locator": callouts["pages"][key]["locator"]} for key, value in results["callouts"]["pages"].items()},
			"placements": results["callouts"]["placements"],
		},
		"back_panel": {
			**entry("panel"), "limit": panel["limit"], **results["panel"],
			"pictures": {key: {"locator": panel[key]["locator"], "image_sha256": panel[key]["image"]["sha256"]} for key in ("front", "rear", "film", "drawing")},
		},
		"moved_from_the_table": {name: offset for name, offset in sorted(moved.items()) if offset > TABLE_AGREEMENT},
		"measured_parts": MEASURED_PART,
		"retained_folders": {f"{RETAINED}/{name}": digest for name, digest in FOLDERS.items()},
	}


def verify_external(root: Path, vpx_sources: Path | None, review_artifacts: Path | None) -> None:
	"""Compare the seeds with the retained files they were read from."""
	seeds = read_seeds(root)
	roots = {"vpx-sources": vpx_sources, "review-artifacts": review_artifacts, "repository": root}
	if review_artifacts is not None:
		for name, digest in FOLDERS.items():
			if check_manifest(review_artifacts / RETAINED / name, GAME) != digest:
				raise RuntimeError(f"retained folder changed: {name}")
	panel = seeds["panel"]
	pages = [*seeds["register"]["pages"].values(), *seeds["callouts"]["pages"].values(), panel["front"], panel["rear"], panel["film"], panel["drawing"], *panel["film"]["frames"]]
	for page in pages:
		folder = roots[page["image"]["root"]]
		if folder is not None and sha(folder / page["image"]["path"]) != page["image"]["sha256"]:
			raise RuntimeError(f"retained picture changed: {page['image']['path']}")

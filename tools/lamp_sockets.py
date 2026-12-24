"""Place the general-illumination sockets of a playfield and check them on photographs of its underside.

A socket seed records images of four kinds, each with controls tied to objects of the retained table: ``board``, a scan of
the bare playfield whose drilled holes place the sockets; ``underside``, a photograph of the wired playfield with its lamps
lit, and ``underside-2``, the same of another machine; ``bottom``, the factory drawing of the parts under the playfield; and
``wiring``, the lighting diagram. Every page is fitted by a homography (``playfield_register.py``). A control names a table
``object`` or a ``corner`` of the drawing's outline frame, which stands for the same corner of the playfield.

A socket is placed by its hole or opening on the board (``board_hole``) or, where it stands in a larger routed opening, by a table
``object``. Every read of a socket must land within the seed's limit of that place. Where a socket lies outside the hull of a page's controls, the fit is extrapolated and ``beyond_controls``
reports how far. The table light is further evidence with the same limit. A hole or a table object alone does not show that a
lamp is fitted, so every socket needs a read on a photograph or on the drawing. A socket without a read on a photograph is
reported as ``unseen``. No read may serve two sockets.

A socket that only photographs show must lie among tested ground: inside the hull of the board's controls, and inside the hull of
a photograph's controls together with the other sockets on it that the drawing also shows. The fit over those must predict it
within the limit too (``bracket_offset``).

A plain fixing looks much like a socket on the drawing, so ``bottom`` lists the socket symbols that a reader identified and the
``nuts`` beside them, and a socket names its symbol there. A symbol that lies on a nut is refused.

``points`` are places read on a page that stand for parts without a hole or a table object, such as the balls of a trough. A
point must lie inside the hull of its page's controls, and no two points may share a read. ``rows`` are contacts of one assembly:
only the two ends are read, and the points between them are spread evenly on the line.

``board_checks`` compare published placements with what the board shows for them: the insert over a lamp, the slot of a switch
or the opening of a mechanism. Each names one of the board's ``reads``, and a read serves one placement unless ``shared_reads``
says why it serves more.
"""

from __future__ import annotations

import math
from typing import Any

from playfield_register import distance, homography, hull, inside, project

FORMAT = "pinmame-lamp-sockets"
MIN_CONTROLS = 12
NUT_RADIUS = 10
PHOTOGRAPHS = ("underside", "underside-2")
CORNERS = {"rear-left": (0.0, 0.0), "rear-right": (1.0, 0.0), "front-left": (0.0, 1.0), "front-right": (1.0, 1.0)}

Point = tuple[float, float]


def _beyond(point: Point, corners: list[Point]) -> float:
	if inside(point, corners):
		return 0.0
	best = math.inf
	for a, b in zip(corners, corners[1:] + corners[:1]):
		length = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
		along = max(0.0, min(1.0, ((point[0] - a[0]) * (b[0] - a[0]) + (point[1] - a[1]) * (b[1] - a[1])) / length))
		best = min(best, distance(point, (a[0] + along * (b[0] - a[0]), a[1] + along * (b[1] - a[1]))))
	return best


def _bracket(seed: dict[str, Any], name: str, places: dict[str, Point], board: list[Point], objects: dict[str, Point]) -> float:
	"""How far a socket that no drawing shows lies from the image of its read, by a fit whose controls and drawn sockets surround it."""
	sockets = {**seed["sockets"], **seed.get("other_sockets", {})}
	if "board_hole" in sockets[name] and not inside(places[name], board):
		raise ValueError(f"{name}: only photographs show it, and it lies outside the controls of the board")
	offsets = []
	for key in PHOTOGRAPHS:
		if key not in sockets[name] or key not in seed["pages"]:
			continue
		pairs = [(tuple(control["pixel"]), tuple(objects[control["object"]])) for control in seed["pages"][key]["controls"]]
		pairs += [(tuple(socket[key]), places[other]) for other, socket in sockets.items() if key in socket and "bottom" in socket]
		if inside(places[name], hull([target for _, target in pairs])):
			offsets.append(distance(project(homography(pairs), tuple(sockets[name][key])), places[name]))
	if not offsets or max(offsets) > seed["limit"]:
		raise ValueError(f"{name}: only photographs show it, and none surrounds it with controls and drawn sockets that predict it: {offsets}")
	return max(offsets)


def evaluate(seed: dict[str, Any], objects: dict[str, Point]) -> dict[str, Any]:
	"""Place every socket and point; ``objects`` holds the table objects' normalized points."""
	if seed.get("format") != FORMAT:
		raise ValueError("not a lamp socket seed")
	limit = seed["limit"]
	if len({page["image"]["sha256"] for page in seed["pages"].values()}) != len(seed["pages"]):
		raise ValueError("two pages of a lamp socket seed are the same image")
	fits, corners = {}, {}
	result: dict[str, Any] = {"limit": limit, "pages": {}, "sockets": {}, "points": {}}
	for key, page in seed["pages"].items():
		pairs = [(tuple(control["pixel"]), CORNERS[control["corner"]] if "corner" in control else tuple(objects[control["object"]])) for control in page["controls"]]
		if len(pairs) < MIN_CONTROLS:
			raise ValueError(f"{key}: a lamp socket page needs at least {MIN_CONTROLS} controls")
		left_out = max(distance(project(homography(pairs[:i] + pairs[i + 1:]), pixel), target) for i, (pixel, target) in enumerate(pairs))
		if left_out > limit:
			raise ValueError(f"{key}: a control lies {left_out:.4f} from its image when it is left out of the fit")
		fits[key], corners[key] = homography(pairs), hull([target for _, target in pairs])
		result["pages"][key] = {"controls": len(pairs), "leave_one_out_max": round(left_out, 4)}
	symbols = seed["pages"]["bottom"].get("sockets", {})
	for symbol, pixel in symbols.items():
		if any(distance(tuple(pixel), tuple(nut)) < NUT_RADIUS for nut in seed["pages"]["bottom"]["nuts"]):
			raise ValueError(f"bottom: {symbol} lies on a nut")
	seen: dict[tuple[str, Point], str] = {}
	places: dict[str, Point] = {}
	for name, socket in {**seed["sockets"], **seed.get("other_sockets", {})}.items():
		if "board_hole" in socket:
			place, method = project(fits["board"], tuple(socket["board_hole"])), "board hole"
			if "object" in socket and distance(place, objects[socket["object"]]) > limit:
				raise ValueError(f"{name}: its hole does not lie at {socket['object']}")
		else:
			place, method = tuple(objects[socket["object"]]), f"table object {socket['object']}"
		entry: dict[str, Any] = {"x": round(place[0], 3), "y": round(place[1], 3), "placed_by": method}
		if not {*PHOTOGRAPHS, "bottom"} & set(socket):
			raise ValueError(f"{name}: no photograph or drawing shows a socket there")
		for key in (*PHOTOGRAPHS, "bottom"):
			if key not in socket:
				continue
			if key == "bottom" and socket[key] not in symbols:
				raise ValueError(f"{name}: {socket[key]} is no socket symbol of the drawing")
			pixel = tuple(symbols[socket[key]] if key == "bottom" else socket[key])
			if seen.setdefault((key, pixel), name) != name:
				raise ValueError(f"{name}: its {key} read already belongs to {seen[(key, pixel)]}")
			offset = distance(project(fits[key], pixel), place)
			if offset > limit:
				raise ValueError(f"{name}: its {key} read lies {offset:.4f} from it")
			entry[f"{key}_offset"] = round(offset, 3)
		entry["beyond_controls"] = {key: beyond for key in ("board", *PHOTOGRAPHS, "bottom") if key in socket or key == "board" and "board_hole" in socket for beyond in [round(_beyond(place, corners[key]), 3)] if beyond}
		if "table_light" in socket:
			offset = distance(tuple(objects[socket["table_light"]]), place)
			if offset > limit:
				raise ValueError(f"{name}: {socket['table_light']} lies {offset:.4f} from it")
			entry["table_offset"] = round(offset, 3)
		if not set(PHOTOGRAPHS) & set(socket):
			entry["unseen"] = True
		result["sockets"][name] = entry
		places[name] = place
	for name, socket in result["sockets"].items():
		if "bottom_offset" not in socket:
			result["sockets"][name]["bracket_offset"] = round(_bracket(seed, name, places, corners["board"], objects), 3)
	taken: dict[tuple[str, Point], str] = {}
	points = dict(seed.get("points", {}))
	for row in seed.get("rows", {}).values():
		(a, b), last = row["ends"], len(row["points"]) - 1
		points.update({name: {"page": row["page"], "pixel": [a[axis] + (b[axis] - a[axis]) * i / last for axis in (0, 1)]} for i, name in enumerate(row["points"])})
	for name, point in points.items():
		read = (point["page"], tuple(point["pixel"]))
		if taken.setdefault(read, name) != name:
			raise ValueError(f"{name}: its read already belongs to {taken[read]}")
		x, y = project(fits[point["page"]], tuple(point["pixel"]))
		if not inside((x, y), corners[point["page"]]):
			raise ValueError(f"{name}: it lies {_beyond((x, y), corners[point['page']]):.3f} outside the controls of its page")
		result["points"][name] = {"x": round(x, 3), "y": round(y, 3), "page": point["page"]}
	return result


def check_board(seed: dict[str, Any], objects: dict[str, Point], placements: dict[str, Point]) -> dict[str, float]:
	"""Compare the placements of ``board_checks`` with the board scan; returns the offsets by placement."""
	pairs = [(tuple(control["pixel"]), tuple(objects[control["object"]])) for control in seed["pages"]["board"]["controls"]]
	fit, corners, offsets = homography(pairs), hull([target for _, target in pairs]), {}
	reads = seed["pages"]["board"]["reads"]
	owners: dict[Point, list[str]] = {}
	for identifier, check in seed["board_checks"].items():
		owners.setdefault(tuple(reads[check["read"]]), []).append(identifier)
	for sharing in owners.values():
		names = {seed["board_checks"][identifier]["read"] for identifier in sharing}
		if len(sharing) > 1 and (len(names) > 1 or sorted(sharing) != sorted(seed["shared_reads"].get(names.pop(), {}).get("placements", []))):
			raise ValueError(f"{sharing[-1]}: its board read already belongs to {sharing[0]}")
	for identifier, check in seed["board_checks"].items():
		place = project(fit, tuple(reads[check["read"]]))
		offsets[identifier] = round(distance(place, placements[identifier]), 3)
		if offsets[identifier] > seed["limit"]:
			raise ValueError(f"{identifier}: {offsets[identifier]} from its {check['read']} on the board, {_beyond(place, corners):.3f} outside the controls")
	return offsets

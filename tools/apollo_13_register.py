"""Placements of Sega Apollo 13 (1995) measured on the bare playfield, the manual's drawings and photographs.

``apollo-13-1995-register.json`` holds the pages of a playfield register (``playfield_register.py``): a flat scan of a bare
playfield, five location drawings of the manual and five photographs of the undersides of two machines.
``apollo-13-1995-cameras.json`` holds photographs from above of five machines, from which ``photo_cameras.py`` locates what stands
above the board. ``apollo-13-1995-camera-stability.json`` holds what both camera tools make of that seed; ``check_cameras``
computes it again. ``apollo-13-1995-spatial.json`` holds the table objects that all of it is compared with.

``placements`` of the register seed names the position of every placement. ``positions`` measures a part on one page and finds it on
another. ``confirmed`` keeps the coordinate of a table object that a drawing or an underside puts at the same place. ``along``
carries the parts of an assembly from its side view onto the board. ``drawn`` holds the parts that rest on one drawing alone.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import os
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json, write_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/sega/apollo-13-1995-spatial.json"
REGISTER_SEED = "tools/seeds/sega/apollo-13-1995-register.json"
CAMERA_SEED = "tools/seeds/sega/apollo-13-1995-cameras.json"
STABILITY_SEED = "tools/seeds/sega/apollo-13-1995-camera-stability.json"
GAMEITEMS = "sega/apollo-13-1995/vr-room-v2-1-4/Apollo 13 (Sega 1995) w VR Room v2.1.4/gameitems"
DRIVER = "apollo13"

CORE_SOURCE = "pinmame.core.46e1a01a0f73"
MANUAL_SOURCE = "manual.sega.apollo-13.1995"
TABLE_SOURCE = "vpx-table.apollo-13-vr-room-2-1-4"
OBJ_SOURCE = "vpx-obj.apollo-13-vr-room-2-1-4"
BOARD_SOURCE = "scan.apollo-13.bare-playfield"
UNDERSIDE_SOURCE = "photos.apollo-13.undersides"
MACHINE_SOURCE = "photos.apollo-13.machines"
COIL_SOURCE = "photos.apollo-13.coils"
REGISTER_SOURCE = "register.apollo-13.2026-12-25"

PAGES = {
	"board": "the scan of the bare playfield", "lamp-boards": "the lamp board drawing (PDF 74)", "switch-map": "the switch location drawing (PDF 31)",
	"coil-map": "the coil location drawing (PDF 33)", "flasher-map": "the flash lamp location drawing (PDF 33)", "lamp-map": "the lamp location drawing (PDF 37)",
	**{f"under-n{number}": "an underside photograph of machine n" for number in (1, 2, 3)}, **{f"under-f{number}": "an underside photograph of machine f" for number in (1, 2)},
	**{f"front-l{number}": f"photograph {number} of the front end of machine l" for number in (1, 2)},
}
PAGE_SOURCES = {"board": BOARD_SOURCE, **{f"under-{page}": UNDERSIDE_SOURCE for page in ("n1", "n2", "n3", "f1", "f2")}, "front-l1": COIL_SOURCE, "front-l2": COIL_SOURCE}
SIDE_VIEWS = {"trough": "the trough's side view (PDF 81)", "trough-switches": "the trough's side view (PDF 81)", "rocket": "the rocket ramp's side view (PDF 90)"}
# What each side view is laid along; its share counts from the first end to the second.
SPANS = {"trough": "the whole trough", "trough-switches": "the row of its five switches", "rocket": "the assembly"}
# How far two machines may differ along the back panel for every lens and read.
PANEL_ALONG = 0.02
# A raised part keeps the coordinate of the table's own object when the photographs put it nearer than this.
KEEP_TABLE = 0.02
# The spot lamps. A holder that one screw keeps may be aimed by hand, so its lamp stands elsewhere on each machine and stays observed.
AIMED = {"spot-left-outer": "left outer", "spot-left-inner": "left inner", "spot-right-inner": "right inner", "spot-right-outer": "right outer"}
# Raised parts whose checking table object stands for something else, so its coordinate is never kept.
OTHER_OBJECT = {"f6-corner", "lamp-63", "f5-panel", "spot-right-inner", "spot-right-outer"}
SLING = "The two contacts are the holes at the ends of the slingshot's rubber, the upper one first."
SLING_ARM = "The place is the kicker arm's opening behind the rubber."
TROUGH = "The place is the switch body under the ball channel, which hangs below the board, so an underside photograph enlarges the distances along it."
SHOOTER = "The place is that of the ball resting on the switch in the shooter lane."
PANEL = "The upright back panel stands at the rear edge, y = 0."
MAGNET = "The place is the outer end of the magnet's core with the moon at home, where the ball is caught."
# Device id prefix -> what its places are.
WHAT = {
	"switch.10-": TROUGH, "switch.11-": TROUGH, "switch.12-": TROUGH, "switch.13-": TROUGH, "switch.14-": TROUGH,
	"switch.15-": "The place is the up-kicker, in which the ball breaks the beam.", "device.q1-": "The place is the up-kicker.",
	"switch.16-": SHOOTER, "device.q2-": SHOOTER,
	"switch.36-": "The place is the switch on the moon motor's bracket under the board.", "switch.37-": "The place is the switch on the moon motor's bracket under the board.",
	"switch.43-": "The place is the switch box under the rocket's trough.", "switch.50-": "The place is the rear of the two switches at the rocket motor's cam, under the board.",
	"switch.51-": "The place is the front one of the two switches at the rocket motor's cam, under the board.", "device.q5-": "The place is the tip of the plunger that lifts the ball out of the rocket.",
	"switch.61-": SLING, "switch.62-": SLING, "device.q12-": SLING_ARM, "device.q13-": SLING_ARM,
	"device.q19-": "The place is the relay board under the rear of the playfield.", "device.q20-": "The place is the relay board under the rear of the playfield.",
	"device.q17-": "The place is the finger that the plunger lowers into the trough.",
	"device.33-": MAGNET, "device.34-": MAGNET,
	"device.q28-": f"The two bulbs at the pop bumpers come first, then the middle dome of the back panel. {PANEL} The fourth bulb is in the backbox insert.",
	"device.q29-": f"The two lower right bulbs come first, then the bulb in the upper right corner, then the right dome of the back panel. {PANEL}",
	"device.q30-": "The bulb beside the rocket comes first, then the one at the lower left edge, then the dome in the upper left corner.",
	"device.q31-": f"The bulb at the pop bumpers comes first, then the left dome of the back panel. {PANEL} The third bulb is in the backbox insert.",
	"device.q32-": "The rear bulb of the rocket comes first. The other two bulbs are in the backbox insert.",
	"lamp.63-": f"The place is the red cap at the left end of the back panel. {PANEL}",
	"device.q18-": "The place is the post that lifts the ramp.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> tuple[dict[str, tuple[float, float]], dict[str, str]]:
	"""The normalized point and the table's own name of every object of the placement seed, keyed ``category address[.index]``."""
	points, names = {}, {}
	for category in ("switch", "solenoid", "lamp", "gi", "display"):
		for address, entries in seed[category].items():
			for index, entry in enumerate(entries, start=1):
				key = f"{category} {address}" + (f".{index}" if len(entries) > 1 else "")
				points[key] = (entry["x"], entry["y"])
				names[key] = f"{entry.get('type', 'Light')} {entry['object']}"
	return points, names


def _along(seed: dict[str, Any], objects: dict[str, tuple[float, float]], assembly: str, pixel: float) -> tuple[tuple[float, float], float]:
	"""The board point of one pixel of an assembly's side view, between the two ends that the register pages show, and its share."""
	item = seed["along"][assembly]
	located = [wiring.locate(seed, objects, end["page"], end["read"]) for end in item["ends"]]
	if not all(enclosed for _, enclosed in located):
		raise ValueError(f"{assembly}: the controls do not enclose its ends")
	first, last = item["side_ends"]
	share = (pixel - first) / (last - first)
	if not 0 < share <= 1:
		raise ValueError(f"{assembly}: pixel {pixel} lies beyond the assembly")
	return tuple(a + share * (b - a) for a, b in zip(located[0][0], located[1][0])), share


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Carry the parts of an assembly's side view onto the board. Everything else that shows a part has to lie within the limit."""
	result = {}
	for assembly, item in seed["along"].items():
		for name, part in item["parts"].items():
			point, share = _along(seed, objects, assembly, part["pixel"])
			checks = []
			for check in part["checks"]:
				enclosed = True
				if "object" in check:
					other = objects[check["object"]]
				elif "assembly" in check:
					other = _along(seed, objects, check["assembly"], check["pixel"])[0]
				else:
					other, enclosed = wiring.locate(seed, objects, check["page"], check["read"])
					enclosed = enclosed or seed["pages"][check["page"]].get("frame") == "table"
				offset = math.dist(point, other)
				if offset > seed["limit"] or not enclosed:
					raise ValueError(f"{name}: {check} lies {offset:.4f} away or outside the controls")
				checks.append({**check, "offset": round(offset, 4)})
			if not checks:
				raise ValueError(f"{name}: nothing else shows it")
			result[name] = {"assembly": assembly, "x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3), "checks": checks}
	return result


def drawn(seed: dict[str, Any], objects: dict[str, tuple[float, float]], pages: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that rest on one drawing alone, under the rule that ``wiring_drawing.one_drawing`` checks."""
	result = {}
	for name, item in seed["drawn"].items():
		point, _ = wiring.locate(seed, objects, item["page"], item["read"])
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"], "checks": []}
	reasons = wiring.one_drawing(seed, objects, {"pages": pages, "positions": result}, {name: [] for name in seed["one_drawing"]})
	if set(reasons) != set(result):
		raise ValueError("a part drawn once lacks its reason")
	return {name: {**item, "part": seed["one_drawing"][name]["part"], "reason": reasons[name]} for name, item in result.items()}


def camera_objects(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, tuple[float, float]]:
	return {**objects, **{key: tuple(value) for name in ("frame_points", "table_objects") for key, value in seed[name].items()}}


def cameras(root: Path = ROOT) -> dict[str, Any]:
	"""Compute the stability seed: every located part, and how far it moves with every lens the controls allow and both readers."""
	seed = load_json(root / CAMERA_SEED)
	objects = camera_objects(seed, table_objects(load_json(root / SPATIAL_SEED))[0])
	return {
		"camera_seed_sha256": sha256(root / CAMERA_SEED), "located": photo_cameras.evaluate(seed, objects),
		"stability": photo_camera_stability.measure(seed, objects, list(seed["parts"]), lens_range="controls"),
		"lenses": photo_camera_stability.describe_ranges(photo_camera_stability.lens_ranges(seed, objects)),
	}


def check_cameras(root: Path = ROOT) -> None:
	if cameras(root) != load_json(root / STABILITY_SEED):
		raise ValueError("the camera seed gives other figures than the recorded ones")


def raised(root: Path, objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The parts above the board, each with the machines that show it, under the strict stability criterion."""
	seed, figures = load_json(root / CAMERA_SEED), load_json(root / STABILITY_SEED)
	if figures["camera_seed_sha256"] != sha256(root / CAMERA_SEED):
		raise ValueError("the recorded camera figures belong to another camera seed")
	located, stability = figures["located"]["parts"], figures["stability"]
	points = camera_objects(seed, objects)
	result = {}
	for name, part in seed["parts"].items():
		if "agrees_with" in part:
			continue
		place, moves = located[name], stability[name]
		others = {key: stability[key] for key, other in seed["parts"].items() if other.get("agrees_with") == name}
		entry: dict[str, Any] = {"x": place["x"], "y": place["y"], "height": place["height"], "machine": next(iter(part["reads"]))[0], "photographs": sorted(part["reads"]), "worst": moves["worst"]}
		if part.get("panel"):
			along_panel = {key.rsplit(" ", 1)[1]: {"x": located[key]["x"], "apart_worst_along": moved["apart_worst_along"]} for key, moved in others.items()}
			entry.update(located_y=place["located_y"], worst_along=moves["worst_along"], agreeing={key: item for key, item in along_panel.items() if item["apart_worst_along"] <= PANEL_ALONG}, looser={key: item for key, item in along_panel.items() if item["apart_worst_along"] > PANEL_ALONG})
			if not entry["agreeing"] or moves["worst_along"] > seed["limit"]:
				raise ValueError(f"{name}: no second machine puts it at the same place along the panel for every lens and read")
		else:
			if moves["worst"] > seed["limit"]:
				raise ValueError(f"{name}: it moves {moves['worst']} with the lens and the reads")
			entry["agreeing"] = {key.rsplit(" ", 1)[1]: {"x": located[key]["x"], "y": located[key]["y"], "apart_worst": moved["apart_worst"]} for key, moved in others.items()}
			if any(item["apart_worst"] > seed["limit"] for item in entry["agreeing"].values()) or not entry["agreeing"] and "object" not in part:
				raise ValueError(f"{name}: nothing second shows it at the same place")
		if "object" in part:
			target = points[part["object"]]
			entry.update(object=part["object"], object_offset=round(math.dist((place["x"], place["y"]), target), 3))
			if name not in OTHER_OBJECT and entry["object_offset"] < KEEP_TABLE:
				entry.update(measured=[place["x"], place["y"]], x=target[0], y=target[1])
		if name in AIMED:
			places = {entry["machine"]: (place["x"], place["y"]), **{key.rsplit(" ", 1)[1]: (located[key]["x"], located[key]["y"]) for key in others}}
			machines = sorted(places)
			entry["apart"] = {f"{a} and {b}": round(math.dist(places[a], places[b]), 3) for index, a in enumerate(machines) for b in machines[index + 1:]}
		result[name] = entry
	return result


def aimed_text(figures: dict[str, Any]) -> str:
	"""What was measured of the spot lamps, how far the machines are apart, and why the places stay observed."""
	lamps = "; ".join(f"{label} {', '.join(f'{pair} {distance:.3f}' for pair, distance in figures['raised'][name]['apart'].items())}" for name, label in AIMED.items())
	return (
		"The four spot lamps, emitters 32-35, are placed at the middle of the reflector's front rim, not at the bulb, which sits behind it by an amount that was not measured. "
		"Their places stay observed: one screw holds each lamp's black wedge socket to its bracket, no stop shows on the photographs that would keep it from turning, and the rims stand apart from machine to machine, "
		f"at all but the right inner lamp by more than the reads and the lenses allow ({lamps})."
	)


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	table = load_json(root / SPATIAL_SEED)
	objects, names = table_objects(table)
	meshes = {key for category in ("switch", "solenoid", "lamp") for address, entries in table[category].items() for index, entry in enumerate(entries, start=1) if "mesh" in entry for key in [f"{category} {address}" + (f".{index}" if len(entries) > 1 else "")]}
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "along": along(seed, objects),
		"drawn": drawn(seed, objects, pages["pages"]), "raised": raised(root, objects),
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], sources: list[str], text: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: placed twice")
		positions[name] = {"x": item["x"], "y": item["y"], "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": text}

	def seen(check: dict[str, Any]) -> str:
		where = f"the retained table's {names[check['object']]}" if "object" in check else f"{SIDE_VIEWS[check['assembly']]} laid between its drawn ends" if "assembly" in check else PAGES[check["page"]]
		return f"{where} puts it {check['offset']:.3f} away"

	def used(checks: list[dict[str, Any]]) -> list[str]:
		return [TABLE_SOURCE if "object" in check else PAGE_SOURCES.get(check.get("page"), MANUAL_SOURCE) for check in checks]

	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		add(name, item, [*used([item]), *used(item["checks"])], f"measured on {PAGES[item['page']]}; {'; '.join(map(seen, item['checks']))}")
	for name, item in figures["confirmed"].items():
		key = item["object"]
		add(name, item, [TABLE_SOURCE, *([OBJ_SOURCE] if key in meshes else []), *used(item["checks"])], f"the retained table's {names[key]}; {'; '.join(map(seen, item['checks']))}")
	for name, item in figures["along"].items():
		side = SIDE_VIEWS[item["assembly"]]
		ends = [end["page"] for end in seed["along"][item["assembly"]]["ends"]]
		where = f"measured on {PAGES[ends[1]]}" if item["share"] == 1 else f"{item['share']:.2f} of the way along {SPANS[item['assembly']]} as {side} draws it, between its ends on {' and '.join(dict.fromkeys(PAGES[page] for page in ends))}"
		add(name, item, [MANUAL_SOURCE, *used([{"page": page} for page in ends]), *used(item["checks"])], where + "".join(f"; {seen(check)}" for check in item["checks"]))
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"the centre of {item['part']} on {PAGES[item['page']]}; {wiring.ONE_DRAWING}, because {item['reason']}")
	for name, item in figures["raised"].items():
		where = f"where the lines of sight of {len(item['photographs'])} photographs of machine {item['machine']} meet, {item['height']} units above the board"
		if "measured" in item:
			text = f"the retained table's {names.get(item['object'], item['object'])}; photographs of machine {item['machine']} put it {item['object_offset']:.3f} away"
		else:
			text = where + (f"; the retained table's {names.get(item['object'], item['object'])} stands {item['object_offset']:.3f} away" if "object" in item else "")
		if "worst_along" in item:
			text += "".join(f"; machine {key} has it at x {other['x']:.3f}, {abs(other['x'] - item['x']):.3f} away along the panel" for key, other in item["agreeing"].items())
		else:
			text += "".join(f"; machine {key} has it at ({other['x']:.3f}, {other['y']:.3f}), {math.dist((other['x'], other['y']), item.get('measured', (item['x'], item['y']))):.3f} away" for key, other in item["agreeing"].items())
		add(name, item, [*([TABLE_SOURCE] if "object" in item else []), *([OBJ_SOURCE] if item.get("object") in meshes else []), MACHINE_SOURCE], text)
	planned = set(seed["placements"].values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions, "placements": seed["placements"]}


def by_device(placements: dict[str, str]) -> dict[str, list[tuple[str, str]]]:
	"""Device id -> its (placement id, position) pairs in numerical order."""
	result: dict[str, list[tuple[str, str]]] = {}
	for identifier, name in placements.items():
		device = identifier
		while device.rsplit(".", 1)[1].isdigit():
			device = device.rsplit(".", 1)[0]
		result.setdefault(device.rsplit(".", 1)[0], []).append((identifier, name))
	number = lambda pair: int(pair[0].rsplit(".", 1)[1]) if pair[0].rsplit(".", 1)[1].isdigit() else 1
	return {device: sorted(pairs, key=number) for device, pairs in result.items()}


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices and the display."""
	devices = {item["id"]: item for item in definition["inputs"] + definition["outputs"] + definition["displays"]}
	positions = measured["positions"]
	for identifier, pairs in by_device(measured["placements"]).items():
		device = devices[identifier]
		if "spatial" in device:
			raise ValueError(f"{identifier}: it already has a spatial record")
		placements = []
		for key, name in pairs:
			item = positions[name]
			role = next(part for part in reversed(key.split(".")) if not part.isdigit())
			refs = list(dict.fromkeys([MANUAL_SOURCE, CORE_SOURCE, *item["sources"]])) if role == "display" else list(item["sources"])
			placements.append({"id": key, "role": role, "space": "playfield", "x": item["x"], "y": item["y"], "provenance": {"status": "observed" if name in AIMED else "validated", "source_refs": refs}})
		device["spatial"] = {"status": "observed" if any(name in AIMED for _, name in pairs) else "validated", "placements": placements}
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [ref for _, name in pairs for ref in positions[name]["sources"]]))
		if identifier == "gi.relay":
			device["physical"]["notes"] += " " + aimed_text(measured["figures"])
		if identifier in {"gi.relay", "display.playfield-7-segment"}:
			continue
		what = next((text for prefix, text in WHAT.items() if identifier.startswith(prefix)), "")
		texts = [f"Placement{f' {index}' if len(pairs) > 1 else ''}: {positions[name]['text']}." for index, (_, name) in enumerate(pairs, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"]["notes"], what, *texts) if part)


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed, camera_seed, figures = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED), measured["figures"]
	stability = load_json(root / STABILITY_SEED)
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED), "limit": seed["limit"], "camera_limit": camera_seed["limit"],
		"retained_artifacts": seed["retained_artifacts"], "read_by": seed["read_by"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"].get(key, {})} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "along", "drawn", "raised")},
		"photographs": {key: {"locator": photo["locator"], "image": photo["image"], **stability["located"]["photos"][key]} for key, photo in camera_seed["photos"].items()},
		"camera_stability": stability["stability"], "lenses": stability["lenses"], "left_out": camera_seed["left_out"],
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the extra table objects against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed, camera_seed = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	if "review-artifacts" in roots:
		for directory, digest in seed["retained_artifacts"].items():
			if check_manifest(roots["review-artifacts"] / directory, DRIVER) != digest:
				raise RuntimeError(f"retained evidence changed: {directory}")
		for key, page in {**seed["pages"], **seed["along"], **seed["views"], **camera_seed["photos"]}.items():
			path = roots["review-artifacts"] / page["image"]["path"]
			if not path.is_file() or sha256(path) != page["image"]["sha256"]:
				raise RuntimeError(f"{key}: picture absent or changed: {page['image']['path']}")
	if "vpx-sources" in roots:
		for name, point in camera_seed["table_objects"].items():
			record = next(iter(load_json(roots["vpx-sources"] / GAMEITEMS / f"{name.replace(' ', '.')}.json").values()))
			centre = record.get("center") or record["position"]
			if [round(centre["x"] / camera_seed["bounds"][0], 6), round(centre["y"] / camera_seed["bounds"][1], 6)] != point:
				raise RuntimeError(f"{name}: the table has it elsewhere")


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	seed, camera_seed = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	common = {"kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2026-12-25T00:00:00Z"}
	ad = "https://pinside.com/pinball/market/classifieds/ad/"

	def files(items: list[dict[str, Any]]) -> str:
		return "Retained under external:pinmame-review-artifacts/apollo-13-1995/photographs: " + "; ".join(f"{item['image']['path'].rsplit('/', 1)[1]} SHA-256 {item['image']['sha256']}" for item in items) + "."

	views = seed["views"]
	return [
		{"id": BOARD_SOURCE, **common, "attribution": "unnamed contributor of a playfield scan", "uri": "external:pinmame-review-artifacts/apollo-13-1995/photographs/bare-playfield-scan.jpg", "sha256": seed["pages"]["board"]["image"]["sha256"], "locator": "Flat scan of a bare Apollo 13 playfield with every hole and insert, reduced and laid on the playfield picture of the retained table by one homography. It is the picture that the table itself uses, so it counts as the table's own frame and never as a check of a table object. " + files([seed["pages"]["board"]])},
		{"id": UNDERSIDE_SOURCE, **common, "uri": ad + "161419", "locator": "Undersides of two machines: machine n in market ad 161419, machine f in market ad 58604. " + files([page for key, page in seed["pages"].items() if key.startswith("under-")] + [views["relay-wires"]])},
		{"id": MACHINE_SOURCE, **common, "uri": ad + "156748", "locator": "Photographs from above of five machines, offered in the market ads 156748 (machine n), 193773 (q), 39905 (g), 160520 (u) and 185751 (j). " + files(list(camera_seed["photos"].values()))},
		{"id": COIL_SOURCE, **common, "uri": ad + "117919", "locator": "Coil wrappers: the trough up-kicker of the machine in market ad 117919 and one on post 7361508 of the owners' club, both '090-5036-01 24-940', and the lock ball coil of machine l on post 5325417, '090-5034-00 25-1240', which stands over the trough's opening with the apron off. " + files([views["up-kicker-coil"], views["coil-24-940"], seed["pages"]["front-l1"], seed["pages"]["front-l2"]])},
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2026-12-25 register of the playfield: a bare playfield, the location drawings on PDF 31, 33, 37 and 74, the side views on PDF 81 and 90, and the undersides of two machines, with the photographs from above in {CAMERA_SEED} (SHA-256 {sha256(root / CAMERA_SEED)}). tools/apollo_13_register.py fits every page and refuses a position whose reads differ by more than {seed['limit']}. The pictures and the readers' lists are retained under " + " and ".join(f"external:pinmame-review-artifacts/{directory} (manifest SHA-256 {digest})" for directory, digest in seed["retained_artifacts"].items()) + "."},
	]


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write-cameras", action="store_true", help="compute the camera figures and write them")
	mode.add_argument("--check-cameras", action="store_true", help="compute the camera figures again and compare them")
	args = parser.parse_args()
	if args.write_cameras:
		write_json(ROOT / STABILITY_SEED, cameras())
	else:
		check_cameras()
		print("The camera figures match the camera seed.")


if __name__ == "__main__":
	main()

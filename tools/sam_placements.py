"""Placements of a Stern S.A.M. game from a playfield register and photographs taken from above.

Three seeds ``tools/seeds/stern/<stem>-{spatial,register,cameras}.json`` hold the retained table's object centres, the pages of
a register (``playfield_register.py``, ``wiring_drawing.py``) and the photographs of raised parts (``photo_cameras.py``).
``measure`` runs every check and returns two sets of named places:

- ``positions`` were confirmed by something that could have contradicted them: ``positions`` of the register (a part measured
  on one page and found again on others), ``confirmed`` (a table object that a page puts at the same place), ``raised`` (a part
  drawn on a page that photographs from above put at the same place) and the ``parts`` of the cameras that check a table object.
- ``weak`` have one source: ``drawn`` reads of a page, parts of the cameras that check nothing, and the table's objects.

A part of the cameras that another part ``agrees_with``, the same thing on photographs of other machines, is confirmed by that one,
which is no place of its own. A lamp of the upright back panel is confirmed when photographs and a drawing put it at the same place
along the panel; it is recorded at the rear edge. A game adds checks that only it has with ``Layout.checks``.

A game's ``Layout`` gives the places to its devices. ``apply`` marks a placement ``validated`` only where its place is one of the
first set, so a place that loses its check becomes ``observed`` by itself.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import functools
import hashlib
import json
import os
from pathlib import Path
from typing import Any, Callable

import photo_camera_stability
import photo_cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json
from sam_devices import CORE
from shrek_devices import provenance

ROOT = Path(__file__).resolve().parents[1]
# How far apart along the back panel photographs and a drawing may put one of its parts.
PANEL_LIMIT = 0.02
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


@dataclass(frozen=True)
class Layout:
	stem: str
	driver: str
	manual: str
	table: str
	photos: str
	register: str
	cameras: str
	# Page of the register -> how the notes call it.
	pages: dict[str, str]
	# (category, address) -> (role, names of its places, what they are).
	plan: dict[tuple[str, int], tuple[str, tuple[str, ...], str]]
	# Numbers of the G.I. emitters -> names of their places.
	gi: dict[int, str]
	gi_text: str
	cabinet_coils: frozenset[int]
	# Places that no seed holds: name -> (x, y, sources, where they come from).
	given: dict[str, tuple[float, float, tuple[str, ...], str]] = field(default_factory=dict)
	# Places halfway between two others, and never better than the weaker of them.
	middles: dict[str, tuple[str, str]] = field(default_factory=dict)
	# Devices whose first placement was published with a number.
	numbered: frozenset[tuple[str, int]] = frozenset()
	# Parts of the cameras on the back panel -> page and read of the drawing that shows them too.
	panel: dict[str, tuple[str, str]] = field(default_factory=dict)
	# (register seed, camera seed, table objects, what the cameras may refer to) -> (figures, checked places) of this game alone.
	checks: Callable[[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]], tuple[dict[str, Any], dict[str, dict[str, Any]]]] | None = None
	# Displays in the playfield -> names of their places.
	displays: dict[str, tuple[str, ...]] = field(default_factory=dict)

	def seed(self, kind: str) -> str:
		return f"tools/seeds/stern/{self.stem}-{kind}.json"


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


@functools.lru_cache(maxsize=4)
def _stability(text: str) -> str:
	views, sight = json.loads(text)
	return json.dumps([photo_camera_stability.evaluate(views, sight, lens_range="controls"), photo_camera_stability.lens_ranges(views, sight)])


def stability(views: dict[str, Any], sight: dict[str, tuple[float, float]]) -> tuple[dict[str, Any], dict[str, Any]]:
	"""How far each part moves with every lens its photographs' controls allow and with both readers' reads, and those lenses."""
	moved, lenses = json.loads(_stability(json.dumps([views, sight], sort_keys=True)))
	for name, item in moved.items():
		panel = views["parts"][name].get("panel")
		farthest = max(item["mixed_along" if panel else "mixed"], item.get("apart_mixed", 0.0))
		if farthest > views["limit"]:
			raise ValueError(f"{name}: another lens or the other reader's reads move it by {farthest:.4f}")
	return moved, lenses


def measure(layout: Layout, root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures", "positions", "weak"}`` with ``{"x", "y", "sources", "text"}`` for each place. Raises when one fails."""
	seed, views, spatial = (load_json(root / layout.seed(kind)) for kind in ("register", "cameras", "spatial"))
	objects = {name: tuple(point) for name, point in spatial["objects"].items()}
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, {name: item for name, item in pages["positions"].items() if "extrapolation" not in item})
	if not all(settled.values()):
		raise ValueError(f"nothing independent checks {sorted(name for name, checked in settled.items() if not checked)}")
	# Before the cameras, whose fits take long: an object that no page confirms is refused at once.
	confirmed = wiring.confirm(seed, objects)
	sight = {**objects, **wiring.drawn_points(seed, objects), **{name: tuple(point) for name, point in views["artwork"].items()}}
	seen = photo_cameras.evaluate(views, sight)
	moved, lenses = stability(views, sight)
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": confirmed, "raised": wiring.raised(seed, objects, seen["parts"]),
		"cameras": seen["photos"], "photographs": seen["parts"], "stability": moved, "lenses": lenses, "drawn": {},
	}
	if layout.panel:
		figures["panel"] = {}
	positions: dict[str, dict[str, Any]] = {}
	weak: dict[str, dict[str, Any]] = {}

	def add(target: dict[str, dict[str, Any]], name: str, x: float, y: float, sources: list[str], text: str) -> None:
		if name in positions or name in weak:
			raise ValueError(f"{name}: two measurements carry this name")
		target[name] = {"x": x, "y": y, "sources": list(dict.fromkeys(sources)), "text": text}

	def origin(page: str) -> str:
		return layout.photos if seed["pages"][page].get("photograph") else layout.manual

	def offsets(checks: list[dict[str, Any]]) -> str:
		return "; ".join(f"{layout.pages[check['page']]} puts it {check['offset']:.3f} away" for check in checks)

	def photographed(name: str) -> str:
		part = views["parts"][name]
		keys = part["reads"] if "reads" in part else {key for end in part["ends"] for key in end}
		machines = len({views["photos"][key]["locator"].split(",")[0] for key in keys})
		count = seen["parts"][name]["photos"]
		return f"{count} {'photograph' if count == 1 else 'photographs'} from above of {machines} {'machine' if machines == 1 else 'machines'}"

	def steady(name: str) -> str:
		along = "_along" if views["parts"][name].get("panel") else ""
		return f"every lens their controls allow and a second reader's reads move that by at most {moved[name]['mixed' + along]:.3f}, {moved[name]['worst' + along]:.3f} with all reads off in the worst direction"

	partners = {part["agrees_with"]: name for name, part in views["parts"].items() if "agrees_with" in part}

	for name, item in pages["positions"].items():
		text = f"measured on {layout.pages[item['page']]}; {offsets(item['checks'])}"
		if "extrapolation" in item:
			text += f"; it lies beyond the controls of the pages, and {' and '.join(layout.pages[page] for page in item['extrapolation']['pages'])}, two machines whose fits hold for controls left out over more than twice that distance, agree within {item['extrapolation']['disagreement']:.3f}"
		add(positions, name, item["x"], item["y"], [origin(page) for page in (item["page"], *(check["page"] for check in item["checks"]))] + [layout.register], text)
	for name, item in figures["confirmed"].items():
		add(positions, name, item["x"], item["y"], [layout.table, *(origin(check["page"]) for check in item["checks"]), layout.register], f"the centre of the retained table's {item['object']}; {offsets(item['checks'])}")
	for name, item in figures["raised"].items():
		add(positions, name, item["x"], item["y"], [layout.manual, layout.photos, layout.register, layout.cameras], f"measured on {layout.pages[item['page']]}; {photographed(name)} put it {item['offset']:.3f} away, and {steady(name)}")
	for name, item in seen["parts"].items():
		if name in positions or name in partners.values():
			continue
		if name in layout.panel:
			page, read = layout.panel[name]
			drawn_x = wiring.locate(seed, objects, page, read)[0][0]
			difference = abs(drawn_x - item["x"])
			if not views["parts"][name].get("panel") or difference > PANEL_LIMIT:
				raise ValueError(f"{name}: the drawing puts it {difference:.4f} further along the back panel")
			figures["panel"][name] = {"photographs_x": item["x"], "photographs_y": item["located_y"], "drawn_x": round(drawn_x, 3), "difference": round(difference, 3), "page": page}
			add(positions, name, item["x"], 0.0, [layout.photos, layout.manual, layout.cameras, layout.register], f"{photographed(name)} put it at x {item['x']:.3f} along the back panel and {layout.pages[page]} at {drawn_x:.3f}; {steady(name)}; the panel stands at the rear edge, so y is 0")
			continue
		if name in partners:
			other = partners[name]
			add(positions, name, item["x"], item["y"], [layout.photos, layout.cameras], f"located on {photographed(name)}; {photographed(other)} put the same part {seen['parts'][other]['offset']:.3f} away, at most {moved[other]['apart_mixed']:.3f} with other lenses and the second reader's reads; {steady(name)}" + (f"; the retained table's {views['parts'][name]['object']} lies {item['offset']:.3f} away" if "object" in views["parts"][name] else ""))
			continue
		target = views["parts"][name].get("object")
		if target:
			add(positions, name, *objects[target], [layout.table, layout.photos, layout.cameras], f"the centre of the retained table's {target}; {photographed(name)} put the part {item['offset']:.3f} away, and {steady(name)}")
		else:
			add(weak, name, item["x"], item["y"], [layout.photos, layout.cameras], f"located on {photographed(name)}; {steady(name)}; nothing else checks it")
	if layout.checks:
		figures["game"], checked = layout.checks(seed, views, objects, sight)
		for name, place in checked.items():
			add(positions, name, **place)
	for name, (page, read) in seed["drawn"].items():
		(x, y), enclosed = wiring.locate(seed, objects, page, read)
		figures["drawn"][name] = {"x": round(x, 3), "y": round(y, 3), "page": page, "enclosed": enclosed}
		add(weak, name, round(x, 3), round(y, 3), [origin(page), layout.register], f"{layout.pages[page]} alone shows it" + ("" if enclosed else ", beyond that page's controls"))
	for name, (x, y) in objects.items():
		add(weak, name, x, y, [layout.table], f"the centre of the retained table's {name}, which nothing checks")
	for name, (x, y, sources, text) in layout.given.items():
		add(weak, name, x, y, list(sources), text)
	for name, ends in layout.middles.items():
		pair = [positions.get(end) or weak[end] for end in ends]
		add(positions if all(end in positions for end in ends) else weak, name, *(round((pair[0][axis] + pair[1][axis]) / 2, 6) for axis in ("x", "y")), [ref for item in pair for ref in item["sources"]], f"the middle between two places, the first {pair[0]['text']}, the second {pair[1]['text']}")
	return {"figures": figures, "positions": positions, "weak": weak}


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def _describe(device: dict[str, Any], sources: list[str], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()
	device["provenance"]["source_refs"] = list(dict.fromkeys([*device["provenance"]["source_refs"], *sources]))


def _place(device: dict[str, Any], role: str, names: dict[int, str], measured: dict[str, Any], plain_first: bool) -> list[dict[str, Any]]:
	"""Give the device its placements and return the places they stand on."""
	places, items = [], []
	for number, name in names.items():
		checked = name in measured["positions"]
		place = measured["positions" if checked else "weak"][name]
		places.append(place)
		items.append({
			"id": f"{device['id']}.{role}" + ("" if number == 1 and plain_first else f".{number}"), "role": role, "space": "playfield", "x": place["x"], "y": place["y"],
			"provenance": provenance(*place["sources"], status="validated" if checked else "observed"),
		})
	device["spatial"] = {"status": "validated" if all(item["provenance"]["status"] == "validated" for item in items) else "observed", "placements": items}
	return places


def apply(layout: Layout, definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Give every device its places, or mark that it has none on the playfield."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	for key, (role, names, what) in layout.plan.items():
		device = devices[GROUPS[key[0]], key[1]]
		places = _place(device, role, dict(enumerate(names, start=1)), measured, key not in layout.numbered)
		texts = [f"{'Placement' if len(names) == 1 else f'Placement {number}'}: {place['text']}." for number, place in enumerate(places, start=1)]
		_describe(device, [ref for place in places for ref in place["sources"]], " ".join([what, *texts]))
	relay = devices["pinmame.output.gi", 0]
	places = _place(relay, "emitter", layout.gi, measured, False)
	relay["physical"]["quantity"] = len(places)
	_describe(relay, [ref for place in places for ref in place["sources"]], layout.gi_text)
	for device in [*definition["inputs"], *definition["outputs"]]:
		if device.get("spatial"):
			continue
		solenoid = device["binding"]["group"] == GROUPS["solenoid"]
		if solenoid and device["kind"] != "virtual" and device["availability"] != "unused" and device["binding"]["device"] not in layout.cabinet_coils:
			raise ValueError(f"{device['id']}: it has no place")
		reason = "dip_switch" if device["kind"] == "dip_switch" else "virtual" if device["kind"] == "virtual" else "unused" if device["availability"] == "unused" else "cabinet_or_service"
		device["spatial"] = not_applicable(reason, *device["provenance"]["source_refs"][:1])
	for display in definition["displays"]:
		if display["id"] in layout.displays:
			names = layout.displays[display["id"]]
			places = _place(display, "display", dict(enumerate(names, start=1)), measured, True)
			display["provenance"]["source_refs"] = list(dict.fromkeys([*display["provenance"]["source_refs"], *(ref for place in places for ref in place["sources"])]))
			for item in display["spatial"]["placements"]:
				item["provenance"]["source_refs"].append(CORE)
			display["physical_location"] = "playfield"
			continue
		display["spatial"] = not_applicable("cabinet_or_service", CORE, layout.manual)


def report(layout: Layout, measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The spatial report's record of the pages, the photographs and every check."""
	seeds = {kind: load_json(root / layout.seed(kind)) for kind in ("register", "cameras", "spatial")}
	figures = measured["figures"]
	return {
		"seeds": {kind: {"path": layout.seed(kind), "sha256": sha256(root / layout.seed(kind))} for kind in seeds},
		"limit": seeds["register"]["limit"], "photograph_limit": seeds["cameras"]["limit"], "read_by": {"pages": seeds["register"]["read_by"], "photographs": seeds["cameras"]["read_by"]}, "retained_artifacts": seeds["register"]["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **figures["pages"][key]} for key, page in seeds["register"]["pages"].items()},
		"photographs": {key: {"locator": photo["locator"], "image": photo["image"], **figures["cameras"][key], "lens_range": figures["lenses"][key]} for key, photo in seeds["cameras"]["photos"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "raised", "drawn", "stability", "panel", "game") if key in figures}, "raised_parts": figures["photographs"],
		"stability_method": "Every photograph is solved again with every lens its own controls allow. mixed is the largest move over every mixture of the two readers' reads and decides; worst moves all reads at once in the worst directions.",
		"general_illumination": {str(number): name for number, name in layout.gi.items()},
	}


def page_table(measured: dict[str, Any], layout: Layout) -> str:
	rows = [f"| {layout.pages[key]} | {page['controls']} | {page['residual_max']:.4f} | {page['leave_one_out_max']:.4f} |" for key, page in measured["figures"]["pages"].items() if "residual_max" in page]
	return "\n".join(["| Page | Controls | Worst residual | Worst leave-one-out |", "| --- | ---: | ---: | ---: |", *rows])


def verify_external(layout: Layout, root: Path = ROOT) -> None:
	"""Check the pages, the photographs and the table's coordinates against the retained files of every configured root."""
	roots = {"review-artifacts": os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), "vpx-sources": os.environ.get("PINMAME_VPX_SOURCES_ROOT")}
	seed, views, spatial = (load_json(root / layout.seed(kind)) for kind in ("register", "cameras", "spatial"))
	artifacts, tables = (Path(path).expanduser().resolve() if path else None for path in roots.values())
	if artifacts:
		retained = seed["retained_artifacts"]
		if check_manifest(artifacts / retained["directory"], layout.driver) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in [*seed["pages"].items(), *views["photos"].items()]:
		base = {"review-artifacts": artifacts, "vpx-sources": tables}[page["image"].get("root", "review-artifacts")]
		if base and (not (base / page["image"]["path"]).is_file() or sha256(base / page["image"]["path"]) != page["image"]["sha256"]):
			raise RuntimeError(f"{key}: picture absent or changed: {page['image']['path']}")
	if tables:
		from pinmame_game_defs.spatial import extract_spatial_candidates

		found = extract_spatial_candidates(tables / spatial["extraction"], tables / spatial["table"])
		centres = {f"{item['type']}.{item['name']}": [item["x"], item["y"]] for item in found["objects"]}
		if found["source"]["vpx_sha256"] != spatial["table_sha256"] or any(centres.get(name) != point for name, point in spatial["objects"].items()):
			raise RuntimeError("the retained table's objects are not where the committed seed puts them")

"""Placements of Stern Elvis (2004) measured on the manual's drawings and the bare board.

``elvis-2004-register.json`` holds the pages of a playfield register (``playfield_register.py``): the retained table's picture of a
bare board with its drilled holes and openings, the two wiring drawings whose points ``wiring_drawing.py`` computes
from the PDF, and the location and assembly drawings.

``PLAN`` names the measured position of every device placed here. The manual's drawings repeat one drawing, so a place is validated
only when something else shows it too: ``positions`` measures a part on one page and finds it on the bare board or the other way
round, and ``confirmed`` keeps the coordinate of a table object that a drawing puts at the same place. The rest is observed: the
parts ``drawn`` by the manual alone and the back ``panel``. A device that is not in ``PLAN`` keeps the observed place of its table
object.
"""

from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
from typing import Any

import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/elvis-2004-spatial.json"
REGISTER_SEED = "tools/seeds/stern/elvis-2004-register.json"
DRIVER = "elvis"

MANUAL_SOURCE = "manual.stern.elvis.2004"
TABLE_SOURCE = "vpx-table.elvis-1-0-2"
SCRIPT_SOURCE = "vpx-script.elvis-1-0-2"
EXTRACTION_SOURCE = "vpx-extraction.elvis-1-0-2"
REGISTER_SOURCE = "register.elvis.2026-12-24"

PAGES = {
	"board": "the picture of the bare board", "wiring": "the wiring drawing (PDF 122)", "gi-circuit": "the General Illumination drawing (PDF 120)",
	"map-switches": "the switch location drawing (PDF 33)", "map-coils": "the coil location drawing (PDF 35)", "map-lamps": "the lamp location drawing (PDF 39)",
	"map-parts": "the assembly view (PDF 84)",
}

SLING = "One placement for each of the two blade contacts, front one first."
OPTOS = "The two opto boards beside the up-kicker carry both beams, 15 above 14, so the two switches share one place."
TROUGH = "The place is the switch in the ball trough under the apron."
EOS = "The place is the contact on the flipper assembly below the board."
GATE = "The place is the middle of the gate's flap."
LANE = "The place is the lane switch's slot."
BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
PANEL = "The part sits on the upright back panel. The place is its column along the panel and the plane of the panel."
GIFTS = "The bulb stands beside the plate over the left drop targets."
EXTRAS = "The bulb stands beside the plate at the right ramp."
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 9): ("sensor", [("", "switch-9")], ""),
	("switch", 10): ("sensor", [("", "shooter-lane-gate")], GATE),
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-optos")], OPTOS),
	("switch", 15): ("sensor", [("", "trough-optos")], OPTOS),
	("switch", 16): ("sensor", [("", "auto-launch")], ""),
	**{("switch", number): ("sensor", [("", f"switch-{number}")], "") for number in (17, 18, 19, 20, 21, 22, 23, 24)},
	("switch", 25): ("sensor", [("", "spinner")], ""),
	("switch", 26): ("sensor", [("", "left-orbit-gate")], GATE),
	("switch", 27): ("sensor", [("", "inner-loop-gate")], GATE),
	("switch", 30): ("sensor", [("", "left-ramp-gate")], GATE),
	("switch", 31): ("sensor", [("", "left-ramp-exit-gate")], GATE),
	("switch", 32): ("sensor", [("", "top-saucer")], ""),
	("switch", 34): ("sensor", [("", "centre-saucer")], ""),
	**{("switch", number): ("sensor", [("", f"switch-{number}")], "") for number in (36, 37, 38, 39, 40)},
	**{("switch", number): ("sensor", [("", f"switch-{number}")], LANE) for number in (41, 42, 43, 57, 58, 60, 61)},
	**{("switch", number): ("sensor", [("", f"switch-{number}")], "") for number in (45, 46, 48, 52, 53)},
	("switch", 47): ("sensor", [("", "right-orbit-gate")], GATE),
	("switch", 49): ("sensor", [("", "left-bumper")], BUMPER),
	("switch", 50): ("sensor", [("", "right-bumper")], BUMPER),
	("switch", 51): ("sensor", [("", "bottom-bumper")], BUMPER),
	("switch", 59): ("sensor", [("", "left-sling-switch-front"), (".2", "left-sling-switch-rear")], SLING),
	("switch", 62): ("sensor", [("", "right-sling-switch-front"), (".2", "right-sling-switch-rear")], SLING),
	("switch", 64): ("sensor", [("", "hound-dog")], ""),
	("switch", 81): ("sensor", [("", "right-flipper-eos")], EOS),
	("switch", 83): ("sensor", [("", "left-flipper-eos")], EOS),
	("solenoid", 1): ("effect", [("", "trough-optos")], "The up-kicker lifts the ball that rests in the beam of switch 14, so the place is that of the opto boards."),
	("solenoid", 2): ("effect", [("", "auto-launch")], "The autoplunger strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "switch-19")], "The place is the middle one of the five targets the coil resets."),
	("solenoid", 5): ("effect", [("", "magnet")], ""),
	("solenoid", 6): ("effect", [("", "centre-saucer")], ""),
	("solenoid", 7): ("effect", [("", "hotel-lock")], ""),
	("solenoid", 9): ("effect", [("", "left-bumper")], BUMPER),
	("solenoid", 10): ("effect", [("", "right-bumper")], BUMPER),
	("solenoid", 11): ("effect", [("", "bottom-bumper")], BUMPER),
	("solenoid", 12): ("effect", [("", "top-saucer")], ""),
	("solenoid", 13): ("effect", [("", "upper-left-flipper")], FLIPPER),
	("solenoid", 14): ("effect", [("", "upper-right-flipper")], FLIPPER),
	("solenoid", 17): ("effect", [("", "left-slingshot")], "The place is the slingshot the coil's arm strikes through."),
	("solenoid", 18): ("effect", [("", "right-slingshot")], "The place is the slingshot the coil's arm strikes through."),
	("solenoid", 20): ("emitter", [(".1", "panel-flasher-left"), (".2", "panel-flasher-right")], PANEL),
	("solenoid", 21): ("emitter", [("", "panel-flasher-middle")], PANEL),
	("solenoid", 22): ("emitter", [("", "spinner-dome")], "The place is the dome's centre."),
	("solenoid", 23): ("emitter", [(".1", "flipper-flasher-front"), (".2", "flipper-flasher-rear")], "Front one first."),
	("solenoid", 31): ("emitter", [("", "spot-light")], "The place is the bulb in the reflector behind the center saucer."),
	("solenoid", 32): ("emitter", [(".1", "sling-flasher-right"), (".2", "sling-flasher-left")], "Right one first."),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", lamp): ("emitter", [("", f"lamp-{lamp}")], "") for lamp in (*range(1, 60), 63, 64)},
	**{("lamp", lamp): ("emitter", [("", f"panel-{lamp}")], PANEL) for lamp in (60, 61, 62)},
	**{("lamp", lamp): ("emitter", [("", f"gifts-{lamp}")], GIFTS) for lamp in range(65, 70)},
	**{("lamp", lamp): ("emitter", [("", f"extras-plate-{lamp - 69}")], EXTRAS) for lamp in (70, 71, 72)},
	**{("lamp", lamp): ("emitter", [("", f"encore-{lamp - 72}")], PANEL) for lamp in range(73, 79)},
}
# Emitter number -> position. 1-6 are the numbers the record has published. The ten bulbs of the back panel run left to right.
GI = {
	1: "gi-lane-left-outer", 2: "gi-lane-right-inner", 3: "gi-lane-right-outer", 4: "gi-lane-left-inner", 5: "gi-1", 6: "gi-2",
	**{number + 4: f"gi-{number}" for number in range(3, 28)}, 32: "left-bumper", 33: "right-bumper", 34: "bottom-bumper",
	35: "reflector-left", 36: "reflector-gate", **{number + 36: f"panel-gi-{number}" for number in range(1, 11)},
}
KEPT = {
	("switch", 28): "No drawing shows the flap of this gate clear of other lines.",
	("switch", 33): "The figure's home contact turns with it; its place is that of the figure.",
	("switch", 63): "The drawings print the number over the hotel and show no contact.",
	("solenoid", 8): "The wiring drawing shows the coil's bracket below the board, not the gate it works.",
	("solenoid", 19): "The wiring drawing shows the coil's bracket below the board, not the door it works.",
	**{("solenoid", number): "The place is the figure the output moves." for number in range(25, 31)},
}
DECISION = (
	"partial: {count} placements are only observed. The manual's location maps, assembly view and wiring pages count as one drawing, so their agreement checks nothing, "
	"and neither the table nor the bare board shows these parts where their place can be checked. Resolution path: a sharp photograph of the underside of a production board with the "
	"trough and both lower flipper assemblies in view, for the trough switches and the end-of-stroke contacts; and photographs from above, from two sides, of the ramps' gates, the "
	"hotel, the two plates with bulbs, the reflectors, the figure and the back panel, fitted with tools/photo_cameras.py."
)
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""Every object of the spatial seed under its table name."""
	entries = [entry for category in ("switch", "solenoid", "lamp", "gi") for rows in seed[category].values() for entry in rows]
	return {entry["object"]: (entry["x"], entry["y"]) for entry in entries}


def drawn(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that only the manual's drawings show; nothing here validates a place.

	``seed["drawn"]`` maps a name to the ``page`` and ``read`` that supply the coordinate and to the reads that ``also`` show the
	part. Those have to agree within the seed's limit, which finds a misread but proves no place.
	"""
	result = {}
	for name, item in seed["drawn"].items():
		if any(seed["pages"][read["page"]].get("frame") == "table" for read in (item, *item["also"])):
			raise ValueError(f"{name}: the board shows it, so it belongs to the measured positions")
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		also = []
		for read in item["also"]:
			offset = math.dist(point, wiring.locate(seed, objects, read["page"], read["read"])[0])
			if offset > seed["limit"]:
				raise ValueError(f"{name}: {read['page']} places it {offset:.4f} away")
			also.append({"page": read["page"], "read": read["read"], "offset": round(offset, 4)})
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"], "enclosed": enclosed, "also": also}
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"status", "x", "y", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "drawn": drawn(seed, objects), "panel": wiring.panel(seed, objects)}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], status: str, used: list[str], text: str, *extra: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		sources = list(dict.fromkeys([EXTRACTION_SOURCE if page == "board" else MANUAL_SOURCE for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"status": status, "x": item["x"], "y": item["y"], "sources": sources, "text": text}

	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing but the manual's drawings shows it")
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, "validated", [item["page"], *(check["page"] for check in item["checks"])], f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, "validated", [check["page"] for check in item["checks"]], f"the centre of the retained table's {item['object']}; {checks}", TABLE_SOURCE, SCRIPT_SOURCE)
	for name, item in figures["drawn"].items():
		also = "".join(f"; {PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["also"])
		add(name, item, "observed", [item["page"]], f"measured on {PAGES[item['page']]}{also}; it stays observed, because only the manual's one drawing shows it")
	for name, item in figures["panel"].items():
		add(name, item, "observed", ["map-lamps"], f"placed along the back panel on {PAGES['map-lamps']}; {PAGES['gi-circuit']} puts it {item['apart']:.3f} of the panel's width away; it stays observed, because only the manual shows it")
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	if len(set(GI.values())) != len(GI):
		raise ValueError("two G.I. emitters share a position")
	return {"figures": figures, "positions": positions}


def placement(identifier: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position["status"], "source_refs": list(position["sources"])}}


def spatial(placements: list[dict[str, Any]]) -> dict[str, Any]:
	"""A device is only as well placed as the least certain of its placements."""
	return {"status": "validated" if all(item["provenance"]["status"] == "validated" for item in placements) else "observed", "placements": placements}


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN`` and into the G.I. relay."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		if device.get("spatial"):
			raise ValueError(f"{device['id']}: it is already placed")
		device["spatial"] = spatial([placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places])
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[name]['text']}." for index, (_, name) in enumerate(places, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"]["notes"], what, *texts) if part)
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [ref for _, name in places for ref in positions[name]["sources"]]))
	for (category, address), reason in KEPT.items():
		device = devices[GROUPS[category], address]
		if device["spatial"]["status"] != "observed":
			raise ValueError(f"{device['id']}: only an observed table placement may be kept")
		device["physical"]["notes"] += f" It stays observed. {reason}"
	relay = devices["pinmame.output.gi", 0]
	relay["spatial"] = spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in GI.items()])
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))


def unresolved(definition: dict[str, Any], measured: dict[str, Any]) -> list[dict[str, str]]:
	"""The placements that nothing validates, each with its measurement or the reason why it has none."""
	identifiers = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in definition["inputs"] + definition["outputs"]}
	texts = {f"{identifiers[GROUPS[category], address]}.{role}{suffix}": measured["positions"][name]["text"] for (category, address), (role, places, _) in PLAN.items() for suffix, name in places}
	texts |= {f"gi.relay.emitter.{number}": measured["positions"][name]["text"] for number, name in GI.items()}
	kept = {identifiers[GROUPS[category], address]: reason for (category, address), reason in KEPT.items()}
	return [
		{"id": item["id"], "reason": texts.get(item["id"]) or f"the retained table's object. {kept[device['id']]}"}
		for device in definition["inputs"] + definition["outputs"] for item in device["spatial"].get("placements", []) if item["provenance"]["status"] != "validated"
	]


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	pages = {key: {"locator": page["locator"], "image": page["image"], **({"view": page["drawing"]["view"]} if "drawing" in page else {}), **figures["pages"][key]} for key, page in seed["pages"].items()}
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], "pages": pages,
		"panel_elevation": {key: seed["panel"]["elevation"][key] for key in ("locator", "image")}, **{key: figures[key] for key in ("positions", "confirmed", "drawn", "panel")},
	}


def report_markdown(data: dict[str, Any]) -> list[str]:
	listed = lambda checks: ", ".join(f"`{check['page']}` {check['offset']:.4f}" for check in checks)
	lines = [
		"## Drawings and board", "",
		f"The [register seed](../../../{data['seed']}) holds every point and every control. Each check has a limit of {data['limit']} normalized.", "",
		"| Page | Controls | Largest residual | Largest leave-one-out error |", "| --- | ---: | ---: | ---: |",
	]
	for key, page in data["pages"].items():
		fit = f"{page['controls']} | {page['residual_max']:.4f} | {page['leave_one_out_max']:.4f}" if page["controls"] else "the frame | - | -"
		lines.append(f"| `{key}`: {page['locator']}{' Drawn ' + page['view'] + '.' if 'view' in page else ''} | {fit} |")
	lines += ["", "Parts found on the bare board and on a drawing:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}) on `{item['page']}`: {listed(item['checks'])}." for name, item in data["positions"].items()]
	lines += ["", "Table objects a drawing confirms; the table's coordinate stays:", ""]
	lines += [f"- `{name}`, {item['object']} ({item['x']}, {item['y']}): {listed(item['checks'])}." for name, item in data["confirmed"].items()]
	lines += ["", "Parts that only drawings of the manual show, therefore only `observed`:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}) on `{item['page']}`{': ' + listed(item['also']) if item['also'] else ''}." for name, item in data["drawn"].items()]
	lines += ["", "Parts of the back panel, as a share of its width on two views of the manual, therefore only `observed`:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}): {item['apart']:.4f}." for name, item in data["panel"].items()]
	return lines + [""]


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages and the drawings' points against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	if "review-artifacts" in roots:
		retained = seed["retained_artifacts"]
		if check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], "panel": seed["panel"]["elevation"]}.items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")
		if "drawing" in page:
			try:
				import pymupdf  # noqa: F401
			except ImportError:
				continue
			wiring.verify(page, path)

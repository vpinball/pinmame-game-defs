"""Placements of Stern The Sopranos (2005) measured on the manual's drawings, the bare board and photographs.

The table models no trough switch, no end-of-stroke contact and no UK post, draws lights where the machine has no G.I. socket, and
is off by up to 0.07 at several parts of the rear. ``the-sopranos-2005-register.json`` holds the pages of a playfield
register (``playfield_register.py``): the playfield picture with its drilled holes, the wiring drawing whose points
``wiring_drawing.py`` computes from the PDF, the location and assembly drawings and a photograph of the underside.
``the-sopranos-2005-cameras.json`` holds three photographs from above (``photo_cameras.py``) that check the raised reflectors.

``PLAN`` names the measured position of every device placed here. The manual's drawings repeat one drawing, so a place is
validated only when something else shows it too: ``positions`` measures a part on one page and finds it on the bare board or the
photograph of the underside, ``confirmed`` keeps the coordinate of a table object that a drawing puts at the same place, and
``raised`` compares a raised part with the photographs. ``one_drawing`` names the ``positions`` that the wiring drawing draws itself and
nothing else shows; that drawing alone validates them. The rest is observed: the ``positions`` in ``OPEN``, the parts ``observed``
beyond the controls, and the back ``panel``.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
from typing import Any

import photo_cameras as cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/the-sopranos-2005-spatial.json"
REGISTER_SEED = "tools/seeds/stern/the-sopranos-2005-register.json"
CAMERA_SEED = "tools/seeds/stern/the-sopranos-2005-cameras.json"
DRIVER = "sopranos"

MANUAL_SOURCE = "manual.stern.the-sopranos.2005"
TABLE_SOURCE = "vpx-table.sopranos-freneticamnesic-32assassin-1-0-2"
SCRIPT_SOURCE = "vpx-script.sopranos-freneticamnesic-32assassin-1-0-2"
EXTRACTION_SOURCE = "vpx-extraction.sopranos-freneticamnesic-32assassin-1-0-2"
REGISTER_SOURCE = "register.the-sopranos.2026-12-24"
PHOTO_SOURCE = "photos.the-sopranos.ipdb-5053"

PAGES = {
	"board": "the print of the bare playfield", "wiring": "the wiring drawing (PDF 128)", "map-switches": "the switch location drawing (PDF 31)",
	"map-coils": "the coil location drawing (PDF 33)", "map-lamps": "the lamp location drawing (PDF 37)", "map-parts": "the assembly view (PDF 81)",
	"map-switch-parts": "the switch parts view (PDF 83)", "underside": "a photograph of the underside",
}
PAGE_SOURCE = {"board": EXTRACTION_SOURCE, "underside": PHOTO_SOURCE}

# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
SLING = "One placement for each of the two blade contacts, front one first."
OPTOS = "The transmitter and receiver boards face each other across the up-kicker and carry both beams, 15 above 14, so the two switches share the middle between the boards."
TROUGH = "The place is the switch in the ball trough under the apron."
EOS = "The place is the contact on the flipper assembly below the board."
SAFE = "The two coils work the safe doors from below; the place is the middle of the closed doors."
DROP = "The place is the drop target the coil works."
FLIPPER = "The place is the flipper's shaft."
DEFLECTOR = "The place is the coil body below the board."
POSTER = "The lamp stands behind its RIP portrait on the upright back panel. The place is its window's column along the panel and the plane of the panel; {row}."
SIGN = "The five Episodes lamps stand one above the other in the sign on its post, Arson (73) on top and Satisfaction (77) at the bottom, as a photograph shows, so 73-77 share one x and y and differ in height only. The leaders of the lamp location drawing (DR. 5) end in a slanted row beside the sign."
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 10): ("sensor", [("", "safe-limit-switch")], "The place is the limit switch below the board, which the parts view's arrow O-10 names."),
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-optos")], OPTOS),
	("switch", 15): ("sensor", [("", "trough-optos")], OPTOS),
	("switch", 29): ("sensor", [("", "ramp-exit-gate")], "The place is the wire gate across the ramp's exit; the retained table's gate sw29 stands 0.04 nearer the front."),
	("switch", 33): ("sensor", [("", "right-orbit-gate")], ""),
	("switch", 59): ("sensor", [("", "left-sling-switch-front"), (".2", "left-sling-switch-rear")], SLING),
	("switch", 62): ("sensor", [("", "right-sling-switch-front"), (".2", "right-sling-switch-rear")], SLING),
	("switch", 81): ("sensor", [("", "right-flipper-eos")], EOS),
	("switch", 83): ("sensor", [("", "left-flipper-eos")], EOS),
	("solenoid", 1): ("effect", [("", "trough-optos")], "The up-kicker lifts the ball that rests in the beam of switch 14, so the place is that of the two opto boards."),
	("solenoid", 2): ("effect", [("", "auto-launch")], "The autoplunger strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 6): ("effect", [("", "right-control-gate")], "The place is the gate's flap; the coil hangs below it. The retained table's gate sol6 stands 0.06 farther left."),
	("solenoid", 7): ("effect", [("", "drop-target")], DROP),
	("solenoid", 8): ("effect", [("", "safe")], SAFE),
	("solenoid", 12): ("effect", [("", "left-slingshot")], "The place is the slingshot the coil's arm strikes through."),
	("solenoid", 13): ("effect", [("", "right-slingshot")], "The place is the slingshot the coil's arm strikes through."),
	("solenoid", 14): ("effect", [("", "drop-target")], DROP),
	("solenoid", 17): ("effect", [("", "fish-jaw")], "The place is the jaw the coil works."),
	("solenoid", 18): ("effect", [("", "left-dancer"), (".2", "right-dancer")], "The places are the poles of the two dancers the motor turns; the relay itself sits below the board."),
	("solenoid", 25): ("emitter", [("", "fish-eyes")], "The place is the lamp housing in the fish's head, seen between its eyes."),
	("solenoid", 26): ("emitter", [("", "stage-dome"), (".2", "stage-flasher-1"), (".3", "stage-flasher-2")], "The first is the yellow dome at the stage, the other two are the bulbs on the back panel, left to right."),
	("solenoid", 30): ("effect", [("", "safe")], SAFE),
	("solenoid", 31): ("emitter", [("", "flasher-right"), (".2", "flasher-left")], "Right side first. The retained table draws only the right one."),
	("solenoid", 32): ("emitter", [(".1", "rip-flasher-right"), (".2", "rip-flasher-left")], "Right one first."),
	("solenoid", 33): ("effect", [("", "left-post")], DEFLECTOR),
	("solenoid", 34): ("effect", [("", "centre-post")], "The place is the post between the flippers."),
	("solenoid", 35): ("effect", [("", "right-post")], DEFLECTOR),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", lamp): ("emitter", [("", f"rip-window-{(lamp - 65) % 4 + 1}")], POSTER.format(row=f"{lamp + 4} stands below it" if lamp < 69 else f"{lamp - 4} stands above it")) for lamp in range(65, 73)},
	**{("lamp", lamp): ("emitter", [("", "episodes-sign")], SIGN) for lamp in range(73, 78)},
}
# Emitter number -> position. 1-33 are the numbers the record has published, 34-45 the bulbs of the back panel, left to right.
GI = {
	1: "gi-26", 2: "gi-27", 3: "gi-25", 4: "gi-24", 5: "gi-18", 6: "reflector-left", 7: "gi-1", 8: "gi-11", 9: "gi-14", 10: "gi-12", 11: "gi-13",
	12: "gi-15", 13: "gi-16", 14: "gi-17", 15: "gi-23", 16: "gi-29", 17: "reflector-right", 18: "reflector-ramp", 19: "gi-20", 20: "gi-22", 21: "gi-30",
	22: "gi-21", 23: "gi-28", 24: "gi-4", 25: "gi-7", 26: "gi-3", 27: "gi-6", 28: "gi-9", 29: "gi-8", 30: "gi-5", 31: "gi-10", 32: "gi-19", 33: "gi-2",
	**{number: f"panel-gi-{number - 33}" for number in range(34, 44)}, 44: "stage-gi-1", 45: "stage-gi-2",
}
# The positions that only the manual shows and that one drawing cannot validate either, each with the reason.
OPEN = {
	"trough-3": "the red cable line and the label cover the switch on the wiring drawing",
	"trough-optos": "the drawings show the two boards and not the beam between them, whose middle this is",
	"right-flipper-eos": "the red cable line covers the contact on the wiring drawing",
	"gi-23": "the bare board has no hole there, the nearest is 0.03 away",
	"ramp-exit-gate": "the retained table's gate sw29 stands 0.04 away and contradicts the drawing",
	"right-control-gate": "the retained table's gate sol6 stands 0.06 away and contradicts the drawing",
	"fish-eyes": "the drawings show the fish's head and not the lamp in it",
}
DECISION = (
	"partial: {count} placements are only observed, and {alone} rest on the wiring drawing alone. The location maps, the parts views and the wiring pages of the manual repeat one drawing, so their agreement checks nothing. "
	"The observed parts lie beyond the controls of the drawings, are not drawn themselves or are covered on the page, or stand elsewhere on the table or the bare board; the bare board only shows the holes of two, at the rear edge beyond the drawing's controls. Resolution path: a sharp photograph of the underside of a production board with the trough, the right flipper assembly "
	"and the right control gate in view; and photographs from above, from two sides, of the back panel, the dome, the fish and the ramp's exit, fitted with tools/photo_cameras.py."
)
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""Every object of the spatial seed under its table name."""
	entries = [entry for category in ("switch", "solenoid", "lamp", "gi") for rows in seed[category].values() for entry in rows]
	return {entry["object"]: (entry["x"], entry["y"]) for entry in entries}


def shown_by_table(seed: dict[str, Any]) -> dict[str, list[str]]:
	"""The table objects that stand for the part at each position of ``PLAN``; a projection onto something else is none."""
	result: dict[str, list[str]] = {}
	for (category, address), (_, places, _) in PLAN.items():
		for _, name in places:
			result.setdefault(name, []).extend(entry["object"] for entry in seed[category].get(str(address), []) if "projection" not in entry)
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"status", "x", "y", "check", "sources", "text"}}}``. Raises when one fails."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	alone = wiring.one_drawing(seed, objects, pages, shown_by_table(load_json(root / SPATIAL_SEED)))
	if {name for name, checked in settled.items() if not checked} - set(alone) != set(OPEN):
		raise ValueError(f"the open positions are not those reviewed: {sorted(set(OPEN) ^ {name for name, checked in settled.items() if not checked} - set(alone))}")
	seen = cameras.evaluate(views, {**objects, **wiring.drawn_points(seed, objects)})
	figures = {
		"pages": pages["pages"], "cameras": seen["photos"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "observed": wiring.observe(seed, objects),
		"raised": wiring.raised(seed, objects, seen["parts"]), "panel": wiring.panel(seed, objects),
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], check: str, status: str, used: list[str], text: str, *extra: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		sources = list(dict.fromkeys([PAGE_SOURCE.get(page, MANUAL_SOURCE) for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"status": status, "x": item["x"], "y": item["y"], "check": check, "sources": sources, "text": text}

	for name, item in figures["positions"].items():
		if not item["enclosed"]:
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		if name in alone:
			checks += f"; nothing but the manual shows the part, whose pages repeat one drawing, so {wiring.ONE_DRAWING}"
		elif not settled[name]:
			checks += f"; it stays observed, because the manual's pages repeat one drawing and {OPEN[name]}"
		add(name, item, "positions", "validated" if settled[name] or name in alone else "observed", [item["page"], *(check["page"] for check in item["checks"])], f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, "confirmed", "validated", [check["page"] for check in item["checks"]], f"the centre of the retained table's {item['object']}; {checks}", TABLE_SOURCE, SCRIPT_SOURCE)
	for name, item in figures["observed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["also"])
		far = " and ".join(f"{value:.3f} beyond the controls of {PAGES[page]}" for page, value in item["beyond_hull"].items() if value)
		add(name, item, "observed", "observed", [item["page"], *(check["page"] for check in item["also"])], f"measured on {PAGES[item['page']]}; {checks}; it stays observed, because it lies {far}")
	for name, item in figures["raised"].items():
		add(name, item, "raised", "validated", [item["page"]], f"measured on {PAGES[item['page']]}; {item['photos']} photographs from above put it {item['offset']:.3f} away", PHOTO_SOURCE)
	for name, item in figures["panel"].items():
		add(name, item, "panel", "observed", ["map-lamps"], f"placed along the back panel on {PAGES['map-lamps']}; the G.I. wiring diagram (PDF 126) puts it {item['apart']:.3f} of the panel's width away; it stays observed, because the panel lies {item['beyond_hull']:.3f} beyond the controls and the manual's pages repeat one drawing")
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	if len(set(GI.values())) != len(GI):
		raise ValueError("two G.I. emitters share a position")
	wiring.refuse_silent(alone, {name: item["text"] for name, item in positions.items()})
	return {"figures": figures, "positions": positions, "one_drawing": alone}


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
		refs = device["provenance"]["source_refs"]
		refs += [ref for _, name in places for ref in positions[name]["sources"] if ref not in refs]
		device["provenance"]["source_refs"] = list(dict.fromkeys(refs))
	relay = devices["pinmame.output.gi", 0]
	relay["spatial"] = spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in GI.items()])
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))


def _names(definition: dict[str, Any]) -> dict[str, str]:
	"""Placement -> the position that supplies it."""
	names = {f"{identifier}.{role}{suffix}": name for (category, address), (role, places, _) in PLAN.items() for suffix, name in places
		for identifier in [next(item["id"] for item in definition["inputs"] + definition["outputs"] if (item["binding"]["group"], item["binding"]["device"]) == (GROUPS[category], address))]}
	return names | {f"gi.relay.emitter.{number}": name for number, name in GI.items()}


def one_drawing_placements(definition: dict[str, Any], measured: dict[str, Any]) -> list[str]:
	"""The placements that one drawing alone validates."""
	return sorted(identifier for identifier, name in _names(definition).items() if name in measured["one_drawing"])


def unresolved(definition: dict[str, Any], measured: dict[str, Any]) -> list[dict[str, str]]:
	"""The placements that nothing validates, with the figures of their measurement."""
	names = _names(definition)
	return [
		{"id": item["id"], "reason": measured["positions"][names[item["id"]]]["text"]}
		for device in definition["inputs"] + definition["outputs"] for item in device["spatial"].get("placements", []) if item["provenance"]["status"] != "validated"
	]


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed = load_json(root / REGISTER_SEED)
	views = load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	pages = {}
	for key, page in seed["pages"].items():
		drawing = page.get("drawing")
		pages[key] = {"locator": page["locator"], "image": page["image"], **({"view": drawing["view"]} if drawing else {}), **figures["pages"][key]}
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "camera_read_by": views["read_by"], "retained_artifacts": seed["retained_artifacts"], "shared_drawing": seed["shared_drawing"], "pages": pages, "panel_elevation": {key: seed["panel"]["elevation"][key] for key in ("locator", "image")}, "photographs": figures["cameras"],
		"positions": {name: {"status": measured["positions"][name]["status"], **item} for name, item in figures["positions"].items()},
		"one_drawing": {name: {"part": seed["one_drawing"][name]["part"], "reason": reason} for name, reason in measured["one_drawing"].items()},
		**{key: figures[key] for key in ("confirmed", "observed", "raised", "panel")},
	}


def report_markdown(data: dict[str, Any]) -> list[str]:
	lines = [
		"## Drawings, board and photographs", "",
		f"The [register seed](../../../{data['seed']}) and the [camera seed](../../../{data['camera_seed']}) hold every point and every control. Each check has a limit of {data['limit']} normalized.", "",
		"| Page | Controls | Largest residual | Largest leave-one-out error |", "| --- | ---: | ---: | ---: |",
	]
	for key, page in data["pages"].items():
		fit = f"{page['controls']} | {page['residual_max']:.4f} | {page['leave_one_out_max']:.4f}" if page["controls"] else "the frame | - | -"
		lines.append(f"| `{key}`: {page['locator']}{' Drawn ' + page['view'] + '.' if 'view' in page else ''} | {fit} |")
	lines += [""] + [f"- `{key}`: {photo['controls']} insert centres, root mean square {photo['rms_pixels']:.1f} pixels, largest {photo['largest_pixels']:.1f}." for key, photo in data["photographs"].items()]
	for status, title in (
		("validated", "Parts measured on one page and found on the bare board or the photograph of the underside:"),
		("alone", "Parts that rest on one drawing alone. The wiring drawing draws the part itself, its controls enclose it, and nothing else shows the part; the other pages of the manual repeat the drawing:"),
		("observed", "Parts that only drawings of the manual show and that these cannot settle, therefore only `observed`:"),
	):
		lines += ["", title, ""]
		for name, item in data["positions"].items():
			if status == ("alone" if name in data["one_drawing"] else item["status"]):
				why = f" It draws {data['one_drawing'][name]['part']}. {data['one_drawing'][name]['reason']}" if status == "alone" else ""
				lines.append(f"- `{name}` ({item['x']}, {item['y']}) on `{item['page']}`: " + ", ".join(f"`{check['page']}` {check['offset']:.4f}" for check in item["checks"]) + "." + why)
	lines += ["", "Table objects a drawing confirms; the table's coordinate stays:", ""]
	lines += [f"- `{name}`, {item['object']} ({item['x']}, {item['y']}): " + ", ".join(f"`{check['page']}` {check['offset']:.4f}" for check in item["checks"]) + "." for name, item in data["confirmed"].items()]
	lines += ["", "Parts beyond the controls of the drawings that show them, therefore only `observed`:", ""]
	for name, item in data["observed"].items():
		also = ", ".join(f"`{check['page']}` {check['offset']:.4f}" for check in item["also"])
		far = ", ".join(f"{value:.4f} beyond the controls of `{page}`" for page, value in item["beyond_hull"].items() if value)
		lines.append(f"- `{name}` ({item['x']}, {item['y']}) on `{item['page']}`: {also}; {far}.")
	lines += ["", "Raised reflectors, measured on the assembly view and compared with the photographs:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}): {item['offset']:.4f} on {item['photos']} photographs." for name, item in data["raised"].items()]
	lines += ["", "Parts of the back panel, as a share of its width on two views of the manual, therefore only `observed`:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}): {item['apart']:.4f}; the panel lies {item['beyond_hull']:.4f} beyond the controls, and {item['held_out']} held out over {item['hold_out_distance']:.4f} are met within {item['worst_held_out_error']:.4f}." for name, item in data["panel"].items()]
	return lines + [""]


def shared_drawing(path: Path) -> dict[str, dict[str, float]]:
	"""How far each part's outline on the location maps and the switch parts view is from its outline on the wiring drawing."""
	pages = load_json(path)["pages"]
	return {key: {name: round(min(wiring.outline_difference(part["page"], part["wiring"]), wiring.outline_difference(part["wiring"], part["page"])), 4) for name, part in page["parts"].items()}
		for key, page in pages.items()}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages, the photographs and the drawing's points against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	if "review-artifacts" in roots:
		for retained in (seed["retained_artifacts"], seed["shared_drawing"]):
			if check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
				raise RuntimeError(f"retained evidence changed: {retained['directory']}")
		differences = shared_drawing(roots["review-artifacts"] / seed["shared_drawing"]["directory"] / "outlines.json")
		if differences != seed["shared_drawing"]["median_differences"]:
			raise RuntimeError(f"the outlines of the manual's pages differ by {differences}, not by the recorded figures")
	for key, page in {**seed["pages"], "panel": seed["panel"]["elevation"], **views["photos"]}.items():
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

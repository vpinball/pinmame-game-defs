"""Measured positions for the Stern NBA (2009) definition.

``tools/seeds/stern/nba-2009-register.json`` holds the reads of eight flat pages: the bare playfield picture of the retained
table, an owner's photograph of the coil location drawing in the machine's own manual, three undersides and three playfields
photographed from the front. ``nba-2009-cameras.json`` holds the photographs that place the raised parts. ``measure`` fits every
page with ``playfield_register`` and every photograph with ``photo_cameras``, runs all checks and says for each position whether
it is validated and why; ``report`` gives the spatial report the figures.

A position is ``validated`` when something independent of the measurement could have contradicted it: another page whose controls
enclose the part, or the table's own object. A raised part has to stay within the limit on ``worst``, the stricter figure of
``photo_camera_stability``. Everything else is ``observed``.
"""

from __future__ import annotations

import functools
import hashlib
import json
import math
import os
import statistics
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
	sys.path.insert(0, str(TOOLS))

import photo_camera_stability  # noqa: E402
import photo_cameras as cameras  # noqa: E402
import playfield_register as register  # noqa: E402
import wiring_drawing as wiring  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from nba_devices import MANUAL, OWNER_MANUAL, PHOTOS, TABLE  # noqa: E402

ROOT = TOOLS.parent
REGISTER_SEED = "tools/seeds/stern/nba-2009-register.json"
CAMERA_SEED = "tools/seeds/stern/nba-2009-cameras.json"
MANIFEST_KEY = "nba-2009-placement"
PAGES = {
	"board": "the bare playfield picture", "drawing": "the coil location drawing", "under109": "the underside of a first machine", "under158": "the front underside of a second machine",
	"under159": "the rear underside of a second machine", "top152": "a playfield photograph of the second machine", "top133": "a playfield photograph of a third machine", "top98": "a playfield photograph of a fourth machine",
}
PAGE_SOURCE = {"board": TABLE, "drawing": OWNER_MANUAL}

# What each part that stays observed still lacks.
OBSERVED = {
	"flash-14-rear": "the drawing draws the socket beside its number 14, and both underside photographs show a socket with an orange pair and a blue wire within about 0.02 of it, but neither encloses it and nobody read it there independently",
	"flash-30": "two undersides agree, but neither encloses it",
	"flash-31": "two undersides show one socket at the amber insert behind the top bumper, 0.024 apart; the other two of the three lamps are not in view on any photograph",
	"lane-23": "the slot of the bare playfield picture alone; the table's trigger agrees within 0.004, and no other page shows it",
	"trough-18": "one underside photograph, 0.15 beyond its controls, read once", "trough-19": "one underside photograph, 0.13 beyond its controls, read once", "trough-20": "one underside photograph, 0.10 beyond its controls, read once",
	"trough-optos": "one underside photograph, beyond its controls", "trough-coil": "the drawing alone, beyond its controls; the table releases the ball 0.020 from there",
	"post-12": "the ring of the post on the drawing; two undersides show its coil frame 0.03 to 0.06 further to the rear, beyond their controls",
	"post-21": "the post on the drawing, at the rear edge beyond its controls; the table's wall ODiv stands 0.004 away",
	"hoop": "the middle of the hoop on the drawing; the table's trigger lies 0.014 away, but the drawing's controls do not enclose it and no photograph places the opto within the limit",
	"diverter-5": "the middle of the lever on the drawing, beyond its controls on the left; the middle of the table's two diverter walls lies 0.022 away",
	"magnet": "photographs of one machine, from beyond their controls; the table's magnet trigger lies 0.013 away, but a second machine's photographs put the disc about 0.03 from there, which is more than the limit",
	"spotlight-left": "photographs of one machine; the head can be turned", "spotlight-right": "photographs of one machine; the head can be turned",
	**{f"gi-{n}": "the drilled hole of the bare playfield picture and the table's light agree, but no photograph or drawing confirms a lamp there" for n in (10, 11, 12, 16, 24)},
}
PANEL_REASON = "on the upright back panel: its place along the panel comes from the parts book's drawing, tied to x by sight lines to the seven clear lamps, and its depth is the rear edge"


def load_json(path: Path) -> Any:
	return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def banks(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The targets of a bank stand at equal steps along its slot in the bare playfield.

	Each division has to lie within the limit of its table object. The photographs show the targets above the playfield, so they
	count only for the order and the spacing: with the mean shift taken out, each target has to stay within the limit of its place.
	"""
	result: dict[str, dict[str, Any]] = {}
	for name, bank in seed["banks"].items():
		(first, last), count = (wiring.locate(seed, objects, bank["page"], end)[0] for end in bank["ends"]), len(bank["parts"])
		places = [tuple(a + (b - a) * (index + 0.5) / count for a, b in zip(first, last)) for index in range(count)]
		photographs = {}
		for page, reads in bank["photographs"].items():
			seen = [wiring.locate(seed, objects, page, read)[0] for read in reads]
			shift = [statistics.fmean(point[axis] - place[axis] for point, place in zip(seen, places)) for axis in (0, 1)]
			photographs[page] = {"shift": [round(value, 4) for value in shift], "largest": round(max(math.dist((point[0] - shift[0], point[1] - shift[1]), place) for point, place in zip(seen, places)), 4)}
			if photographs[page]["largest"] > seed["limit"]:
				raise ValueError(f"{name}: {page} shows other places: {photographs[page]}")
		for part, place, key in zip(bank["parts"], places, bank["objects"]):
			offset = math.dist(place, objects[key])
			if offset > seed["limit"] or any(math.dist(place, objects[other]) < offset for other in bank["objects"]):
				raise ValueError(f"{part}: {key} lies {offset:.4f} from its place in the slot")
			result[part] = {"x": round(place[0], 4), "y": round(place[1], 4), "bank": name, "object": key, "offset": round(offset, 4), "photographs": photographs}
	return result


@functools.lru_cache(maxsize=2)
def _seen(text: str, centres: str) -> str:
	views = json.loads(text)
	sight = {name: tuple(point) for name, point in (views["artwork"] | json.loads(centres)).items()}
	return json.dumps([cameras.evaluate(views, sight), photo_camera_stability.evaluate(views, sight, lens_range="controls")])


def raised(seed: dict[str, Any], objects: dict[str, tuple[float, float]], parts: dict[str, Any], play: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Each raised part from the sight lines of every machine that shows it, checked against the table and between the machines."""
	result = {}
	for name, item in seed["raised"].items():
		machines = [[statistics.fmean(parts[part][axis] for part in group) for axis in ("x", "y")] for group in item["machines"]]
		worst = max(play[part]["worst"] for group in item["machines"] for part in group)
		place = wiring.locate(seed, objects, item["at"]["page"], item["at"]["read"])[0] if "at" in item else tuple(statistics.fmean(point[axis] for point in machines) for axis in (0, 1))
		away = max(math.dist(place, point) for point in machines)
		offset = math.dist(place, objects[item["object"]])
		if max(worst, away, offset) > seed["limit"]:
			raise ValueError(f"{name}: worst {worst}, machines {away:.4f}, table {offset:.4f}")
		result[name] = {"x": round(place[0], 4), "y": round(place[1], 4), "machines": [[round(value, 3) for value in point] for point in machines], "worst": worst, "away": round(away, 4), "object": item["object"], "offset": round(offset, 4), "slot": "at" in item}
	return result


def measure(objects: dict[str, tuple[float, float]], root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	seen, play = json.loads(_seen(json.dumps(views, sort_keys=True), json.dumps(objects, sort_keys=True)))
	parts = seen["parts"]
	figures: dict[str, Any] = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "banks": banks(seed, objects),
		"raised": raised(seed, objects, parts, play), "cameras": seen["photos"], "photographs": parts, "stability": play, "observed": {},
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, x: float, y: float, status: str, used: list[str], text: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		if (status == "observed") != (name in OBSERVED or name in seed["panel"]["fractions"]):
			raise ValueError(f"{name}: it is {status}, but the list of what observed parts lack says otherwise")
		positions[name] = {"x": round(x, 4), "y": round(y, 4), "status": status, "sources": list(dict.fromkeys(used)), "text": text}

	def source(page: str) -> str:
		return PAGE_SOURCE.get(page, PHOTOS)

	for name, item in figures["positions"].items():
		checks = [f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" if "page" in check else f"the table's {check['object']} stands {check['offset']:.3f} away" for check in item["checks"]]
		valid = settled[name] or "extrapolation" in item
		text = f"measured on {PAGES[item['page']]}; " + "; ".join(checks)
		if "extrapolation" in item:
			text += f"; accepted beyond the controls ({register.extrapolation_figures(item['extrapolation'])})"
		if not valid:
			text += f". It stays observed: {OBSERVED.get(name)}"
		add(name, item["x"], item["y"], "validated" if valid else "observed", [source(item["page"]), *(source(check["page"]) if "page" in check else TABLE for check in item["checks"])], text)
	for name, item in figures["confirmed"].items():
		text = f"the table's {item['object']}; " + "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item["x"], item["y"], "validated", [TABLE, *(source(check["page"]) for check in item["checks"])], text)
	for name, item in figures["banks"].items():
		text = f"an equal division of the bank's slot in the bare playfield picture; the table's {item['object']} stands {item['offset']:.3f} away"
		if item["photographs"]:
			text += f"; photographs of {len(item['photographs'])} machines show the targets of this bank in this order and at equal steps within {max(value['largest'] for value in item['photographs'].values()):.3f}"
		ends = [positions[end] for end in seed["banks"][item["bank"]]["ends"] if end in positions]
		if len(ends) == 2:
			text += "; the slot's two ends: " + " and ".join(end["text"] for end in ends)
		elif not item["photographs"]:
			raise ValueError(f"{name}: only the table shows this bank")
		add(name, item["x"], item["y"], "validated", [TABLE, *([PHOTOS] if item["photographs"] else []), *(used for end in ends for used in end["sources"])], text)
	for name, item in figures["raised"].items():
		count = len(item["machines"])
		text = ("the pocket in the bare playfield picture; " if item["slot"] else "") + f"sight lines from photographs of {count} machine{'s' if count > 1 else ''} meet at " + ", ".join(f"({x:.3f}, {y:.3f})" for x, y in item["machines"])
		text += f", which no other lens or read moves by more than {item['worst']:.3f}; the table's {item['object']} stands {item['offset']:.3f} away"
		add(name, item["x"], item["y"], "validated", [PHOTOS, TABLE], text)
	loose = {name: [statistics.fmean(parts[part][axis] for part in group) for axis in ("x", "y")] for name, group in seed["loose"].items()}
	single = {name: wiring.locate(seed, objects, page, read)[0] for name, (page, read) in seed["seen"].items()}
	figures["loose"] = {name: {"x": round(point[0], 3), "y": round(point[1], 3), "worst": max(play[part]["worst"] for part in seed["loose"][name])} for name, point in loose.items()}
	figures["seen"] = {name: {"x": round(point[0], 3), "y": round(point[1], 3), "page": seed["seen"][name][0]} for name, point in single.items()}
	for name in OBSERVED:
		if name in positions:
			continue
		if name in seed["average"]:
			used = [{**loose, **single}[part] for part in seed["average"][name]]
			point, sources = [statistics.fmean(item[axis] for item in used) for axis in (0, 1)], [PHOTOS]
		elif name in single:
			point, sources = single[name], [source(seed["seen"][name][0])]
		else:
			point, sources = loose[name], [PHOTOS]
		add(name, *point, "observed", sources, f"observed: {OBSERVED[name]}")
	panel = seed["panel"]
	for index, row in enumerate(zip(*panel["sight"].values())):
		along = panel["fractions"][f"gi-panel-{index + 1}"] * panel["scale"] + panel["offset"]
		if max(abs(x - along) for x in row) > 0.01:
			raise ValueError(f"panel lamp {index + 1}: sight lines {row}, drawing {along:.3f}")
	for name, fraction in panel["fractions"].items():
		add(name, fraction * panel["scale"] + panel["offset"], panel["y"], "observed", [MANUAL, PHOTOS], f"observed: {PANEL_REASON}")
	figures["panel"] = panel
	for bank in seed["banks"].values():
		for end in bank["ends"]:
			positions.pop(end, None)
	return {"figures": figures, "positions": positions}


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The spatial report's record of the pages, the photographs and every check."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "camera_read_by": views["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		"stability_method": f"Every photograph is solved again with every lens its own controls allow, out to where their residual is {photo_camera_stability.RESIDUAL_GROWTH:g} times its best. worst moves all reads of a part by the distance between the two readers at once, mixed takes every mixture of the two sets of reads. Only worst counts.",
		**{key: figures[key] for key in ("positions", "confirmed", "banks", "raised", "cameras", "photographs", "stability", "loose", "seen", "panel")},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages and the photographs against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	retained = seed["retained_artifacts"]
	if "review-artifacts" in roots and check_manifest(roots["review-artifacts"] / retained["directory"], MANIFEST_KEY) != retained["manifest_sha256"]:
		raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], **load_json(root / CAMERA_SEED)["photos"]}.items():
		image = page["image"]
		if image["root"] in roots:
			path = roots[image["root"]] / image["path"]
			if not path.is_file() or sha256(path) != image["sha256"]:
				raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")

"""Placements of Stern Family Guy (2007) measured on bare boards, the manual's drawings and photographs.

The retained table models no trough switch, no back-panel lamp and no drilled G.I. socket, and it draws the opto pairs of the
mini playfield where a ball rolls instead of where the boards stand. ``family-guy-2007-register.json`` holds the pages of a
playfield register (``playfield_register.py``): the table's picture of the playfield with its drilled holes, photographs of two
bare boards, the manual's drawings and the two pictures of the mini playfield. ``family-guy-2007-cameras.json`` and
``family-guy-2007-mini-cameras.json`` hold the photographs from above (``photo_cameras.py``) that check the raised parts.

``PLAN`` names the measured position of every device placed here. Each position comes from a check that can fail:
``positions`` measures a part on one page and finds it again on a page of other art, ``confirmed`` keeps the coordinate of a table
object that another page puts at the same place, ``raised`` compares a part above the board with the photographs, ``photographs``
intersects the sight lines of three photographs or compares them with a table object, ``drop_targets`` compares the table's four
targets with the slot in a bare board, and ``trough`` compares the drawing of the underside with the slot the trough stands under.
``SHARED`` gives a coil the validated place of the switch it works on.

A spot light is aimed by hand. ``family-guy-2007-spot-lights.json`` holds the photographs of more machines, and ``spot_lights`` finds
where the necks of three reflectors stand on each. The one beside the Lois figure is lamp 70 and no general illumination.

The ten lamps on top of the back panel are only observed. ``panel`` compares their order and spacing on the assembly drawing with a
photograph, but ``panel_sight`` finds the sight lines of the photographs outside the limit.
"""

from __future__ import annotations

import hashlib
import math
import os
import statistics
from pathlib import Path
from typing import Any

import photo_camera_stability as stability
import photo_cameras as cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from family_guy_devices import MANUAL, RT_LATCH, SCRIPT, TABLE
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/family-guy-2007-spatial.json"
REGISTER_SEED = "tools/seeds/stern/family-guy-2007-register.json"
CAMERA_SEEDS = ("tools/seeds/stern/family-guy-2007-cameras.json", "tools/seeds/stern/family-guy-2007-mini-cameras.json")
SPOT_SEED = "tools/seeds/stern/family-guy-2007-spot-lights.json"
MANIFEST_KEY = "fg_1200ag"
REGISTER_SOURCE = "register.family-guy.2026-12-24"
PHOTO_SOURCE = "photos.family-guy.2026-12-24"
SPOT_SOURCE = "review.family-guy-spot-lights-2026-12-29"

PAGES = {
	"board": "the table's picture of the drilled playfield", "bare-1": "a photograph of a bare playfield (IPDB image 57)", "bare-2": "a photograph of another bare playfield (IPDB image 56)",
	"map-switches": "the drawing of the switch location page (PDF 7)", "map-coils": "the drawing of the coil location page (PDF 11)", "assembly": "the playfield assembly drawing (PDF 70)",
	"wiring": "the drawing of the underside (PDF 126)", "mini": "the manual's drawing of the mini playfield (PDF 7)", "mini-photo": "a photograph of the mini playfield (IPDB image 9)",
	"mini-print": "the table's picture of the mini playfield",
}
PAGE_SOURCE = {"board": TABLE, "mini-print": TABLE, "bare-1": PHOTO_SOURCE, "bare-2": PHOTO_SOURCE, "mini-photo": PHOTO_SOURCE}

SLING = "The slingshot has two leaf switches; the first place is the front one, the second the rear one."
EOS = "The end-of-stroke contact sits on the flipper assembly below the board; the place is a projection onto the flipper's shaft."
DROP = "F stands nearest the player and T at the rear, as a photograph of the machine shows and as the ROM answers: with switch {switch} down it lights lamp {lamp}, the {letter} insert beside this target. The switch location drawing (DR. 5) prints 44-47 in the reverse order beside the bank, and the retained table's walls follow the drawing."
OPTO = "An opto pair across the {lane}; the place is the middle between its two boards. The two boards stand on the mini playfield."
TROUGH = "The place is the switch on the ball trough under the apron, in the player's view of the machine."
VUK = "Both beams of the opto pair cross the ball that rests at the up-kicker, 22 above 21, so the two switches and coil Q1 share one place."
SPOT = "The lamp is the reflector that stands beside the Lois figure and points at Stewie. The assembly page (PDF 70) counts six reflectors, and the general illumination page names five of them, none beside Lois. On photographs of two machines a yellow wire leads to this one, and beside it a reddish or orange one whose colour is less certain, while the reflectors of general illumination circuit 2 have there a yellow and a white wire. The lamp chart prints a #44 bulb for lamp 70, the assembly page a #555 for all six reflectors. The place is the neck, where the reflector meets its lamp holder."
MINI_FLIPPER = "The place is the flipper's shaft on the mini playfield."
LETTER = "The place is the LED's round window on the mini playfield. The retained table lights the BRIAN and CHRIS letters under each other's names; the LED board's schematic decides which letter this lamp is."
LETTERS = {84: 1, 83: 2, 82: 3, 81: 4, 97: 5, 98: 6, 99: 7, 100: 8, 114: 9, 89: 10, 90: 11, 91: 12, 92: 13, 108: 14, 107: 15, 106: 16, 105: 17, 125: 18, 124: 19, 123: 20, 122: 21, 121: 22}
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 18): ("sensor", [("", "trough-4")], TROUGH),
	("switch", 19): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 20): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 21): ("sensor", [("", "trough-up-kicker")], VUK),
	("switch", 22): ("sensor", [("", "trough-up-kicker")], VUK),
	("switch", 26): ("sensor", [("", "left-sling-front"), (".2", "left-sling-rear")], SLING),
	("switch", 27): ("sensor", [("", "right-sling-front"), (".2", "right-sling-rear")], SLING),
	("switch", 44): ("sensor", [("", "Wall.sw47")], DROP.format(switch=44, lamp=38, letter="F")),
	("switch", 45): ("sensor", [("", "Wall.sw46")], DROP.format(switch=45, lamp=37, letter="A")),
	("switch", 46): ("sensor", [("", "Wall.sw45")], DROP.format(switch=46, lamp=36, letter="R")),
	("switch", 47): ("sensor", [("", "Wall.sw44")], DROP.format(switch=47, lamp=35, letter="T") + " As the fourth target down, it lights the lamp just before the ROM clears all four and raises the bank."),
	("switch", 50): ("sensor", [("", "mini-meg-target")], "The place is the target's slot in the mini playfield."),
	("switch", 51): ("sensor", [("", "mini-peter-target")], "The place is the target's slot in the mini playfield."),
	("switch", 52): ("sensor", [("", "opto-right")], OPTO.format(lane="right orbit lane")),
	("switch", 53): ("sensor", [("", "opto-left")], OPTO.format(lane="left orbit lane")),
	("switch", 54): ("sensor", [("", "opto-ramp")], OPTO.format(lane="ramp at the rear")),
	("switch", 55): ("sensor", [("", "mini-exit")], "The place is the hole between the mini flippers through which the mini-pinball drops into its trough."),
	("switch", 81): ("sensor", [("", "right-flipper")], EOS),
	("switch", 83): ("sensor", [("", "left-flipper")], EOS),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], VUK),
	("solenoid", 3): ("effect", [("", "drop-bank")], "The place is the middle of the four targets the coil raises."),
	("solenoid", 5): ("effect", [("", "clam")], "The place is the hole the coil clears."),
	("solenoid", 7): ("effect", [("", "left-slingshot")], "The place is the slingshot the coil's arm strikes through."),
	("solenoid", 8): ("effect", [("", "right-slingshot")], "The place is the slingshot the coil's arm strikes through."),
	("solenoid", 9): ("effect", [("", "bumper-bottom")], ""),
	("solenoid", 10): ("effect", [("", "bumper-right")], ""),
	("solenoid", 11): ("effect", [("", "bumper-top")], ""),
	("solenoid", 13): ("effect", [("", "scoop")], "The place is the scoop the coil clears."),
	("solenoid", 14): ("effect", [("", "upper-flipper")], "The place is the flipper's shaft."),
	("solenoid", 15): ("effect", [("", "left-flipper")], "The place is the flipper's shaft."),
	("solenoid", 16): ("effect", [("", "right-flipper")], "The place is the flipper's shaft."),
	("solenoid", 17): ("effect", [("", "mini-left-flipper")], MINI_FLIPPER),
	("solenoid", 18): ("effect", [("", "mini-right-flipper")], MINI_FLIPPER),
	("solenoid", 19): ("effect", [("", "latch-gate")], "The place is the flap the coil releases, not the coil on the housing above it."),
	("solenoid", 20): ("effect", [("", "stewie")], "The place is the Stewie figure the motor turns."),
	("solenoid", 21): ("effect", [("", "mini-exit")], "The coil shoots the ball out of the mini trough; the place is the hole above the trough."),
	("solenoid", 22): ("effect", [("", "meg-figure")], "The place is the Meg figure the coil shakes."),
	("solenoid", 23): ("emitter", [("", "flash-left")], "The place is the yellow dome."),
	("solenoid", 25): ("emitter", [("", "dome-25")], "The place is the dome on the back panel."),
	("solenoid", 26): ("emitter", [("", "dome-26")], "The place is the dome on the back panel."),
	("solenoid", 27): ("emitter", [("", "dome-27")], "The place is the dome on the back panel."),
	("solenoid", 28): ("emitter", [("", "beer-can-inserts")], "The bulb sits under the beer-can feature; the place is the insert at its middle, lamp 48's."),
	("solenoid", 29): ("emitter", [("", "meg-window")], "The place is the Meg window in the playfield."),
	("solenoid", 30): ("emitter", [("", "lois-round")], "The place is the round Lois window in the playfield."),
	("solenoid", 31): ("emitter", [("", "mystery-round")], "The place is the round window among the pop bumpers."),
	("solenoid", 32): ("emitter", [("", "flash-right")], "The place is the yellow dome."),
	("lamp", 68): ("emitter", [("", "mini-shoot-again")], "The place is the insert on the mini playfield."),
	("lamp", 69): ("emitter", [("", "centre-post")], "The lamp lights the up/down post between the flippers; the place is the post's hole."),
	("lamp", 70): ("emitter", [("", "spot-lois")], SPOT),
	**{("lamp", lamp): ("emitter", [("", f"letter-{number}")], LETTER) for lamp, number in LETTERS.items()},
}
# Coil -> the switch whose validated place it takes, and why.
SHARED: dict[int, tuple[int, str]] = {
	2: (23, "The autoplunger strikes the ball that rests on shooter-lane switch 23, so the place is that switch."),
	4: (1, "The coil works the up/down post, so the place is the post, which switches 1 and 2 share."),
	6: (9, "The place is the drop target the coil raises."),
	12: (1, "The coil works the up/down post, so the place is the post, which switches 1 and 2 share."),
}
# Emitter number -> position: 1-13 are the sockets of circuit 2, 14-21 those of circuit 4, 22-24, 26 and 27 the spot lights, 28-37 the back panel from left to right.
# Number 25 was the reflector beside Lois, which is lamp 70, and is not used again.
GI = {number: name for number, name in enumerate([
	*(f"gi-{hole}" for hole in (1, 9, 15, 24, 36, 49, 68, 78, 111, 115, 146, 150, 155)), *(f"gi-{hole}" for hole in (22, 50, 106, 113, 122, 145, 153, 157)),
	"spot-meg", "spot-peter", "spot-brian", None, "spot-mini-front", "spot-mini-rear", *(f"panel-gi-{lamp}" for lamp in range(1, 11)),
], start=1) if name}
# Measured, but not placed here: controls of the underside's drawing, the trough's slot and a second check of switch 33.
CONTROL_ONLY = {"ramp-exit-switch", "trough-left", "trough-right", "launch-front", "front-big-hole", "front-right-hole-rear", "front-right-hole-front", "front-left-hole-rear", "front-left-hole-front"}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}
DROP_BANK = "mean:drop-bank"


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def seed_objects() -> set[str]:
	"""The table objects the committed seeds name, for the spatial seed."""
	names: set[str] = set()

	def walk(value: Any) -> None:
		if isinstance(value, dict):
			for item in value.values():
				walk(item)
		elif isinstance(value, list):
			for item in value:
				walk(item)
		elif isinstance(value, str) and value.split(".")[0] in {"Bumper", "Flipper", "Gate", "HitTarget", "Kicker", "Light", "Primitive", "Trigger", "Wall"}:
			names.add(value)

	seed = load_json(ROOT / REGISTER_SEED)
	walk([[page.get("controls", []) for page in seed["pages"].values()], seed["confirmed"], seed["drop_targets"]["targets"]])
	for path in CAMERA_SEEDS:
		views = load_json(ROOT / path)
		walk([[photo["controls"] for photo in views["photos"].values()], [part.get("object", "") for part in views["parts"].values()]])
	return names


def table_objects(seed: dict[str, Any], targets: list[str]) -> dict[str, tuple[float, float]]:
	objects = {name: (entry[0], entry[1]) for name, entry in seed["objects"].items()}
	objects[DROP_BANK] = (sum(objects[name][0] for name in targets) / len(targets), sum(objects[name][1] for name in targets) / len(targets))
	return objects


def drop_targets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Compare the table's targets with the quarters of the photographed slot, rear one first."""
	item = seed["drop_targets"]
	ends = [wiring.locate(seed, objects, item["page"], name) for name in item["ends"]]
	if not all(enclosed for _, enclosed in ends):
		raise ValueError("the controls do not enclose the drop targets' slot")
	(rear, _), (front, _) = ends
	count, found = len(item["targets"]), {}
	quarters = [tuple(rear[axis] + (front[axis] - rear[axis]) * (index + 0.5) / count for axis in (0, 1)) for index in range(count)]
	for index, name in enumerate(item["targets"]):
		offsets = [math.dist(objects[name], quarter) for quarter in quarters]
		if offsets[index] > item["limit"] or min(offsets) != offsets[index]:
			raise ValueError(f"{name}: it lies {offsets[index]:.4f} from its quarter of the slot")
		found[name] = {"x": objects[name][0], "y": objects[name][1], "page": item["page"], "offset": round(offsets[index], 4)}
	return found


def trough(seed: dict[str, Any], objects: dict[str, tuple[float, float]], ends: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
	"""Measure the trough's switches on the drawing and compare them with the photographed slot above the trough, in the ball's order."""
	item = seed["trough"]
	(ax, ay), (bx, by) = ((end["x"], end["y"]) for end in ends)
	length = math.hypot(bx - ax, by - ay)
	last, found = 0.0, {}
	for name, read in ((entry["position"], entry["read"]) for entry in item["reads"]):
		(x, y), enclosed = wiring.locate(seed, objects, item["page"], read)
		if not enclosed:
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		along = ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / length ** 2
		beside = abs((x - ax) * (by - ay) - (y - ay) * (bx - ax)) / length
		if beside > item["limit"] or not last < along < 1:
			raise ValueError(f"{name}: it lies {beside:.4f} beside the slot, {along:.3f} of the way along it")
		last = along
		found[name] = {"x": round(x, 3), "y": round(y, 3), "page": item["page"], "along": round(along, 3), "beside": round(beside, 4)}
	# The ball at the up-kicker rests against the slot's upper end, so its centre lies one ball radius before that end.
	kicker = item["up_kicker"]
	width, height = seed["bounds"]
	reach = math.hypot((bx - ax) * width, (by - ay) * height)
	ball = (bx - (bx - ax) * kicker["ball_radius"] / reach, by - (by - ay) * kicker["ball_radius"] / reach)
	box, _ = wiring.locate(seed, objects, item["page"], kicker["read"])
	offset = math.dist(ball, box)
	if offset > item["limit"]:
		raise ValueError(f"{kicker['position']}: the drawing puts the box around it {offset:.4f} away")
	pairs = [pair for pair in register._pairs(seed, item["page"], objects) if math.dist(pair[1], box) >= register.HOLD_OUT]
	found[kicker["position"]] = {"x": round(ball[0], 3), "y": round(ball[1], 3), "page": item["page"], "offset": round(offset, 4), **register._hold_out(kicker["position"], item["page"], pairs, box, item["limit"])}
	return found


def panel_sight(seed: dict[str, Any], view: dict[str, Any], objects: dict[str, Any], panel: dict[str, Any]) -> dict[str, Any]:
	"""Where the sight lines of two machines' photographs meet for each lamp of the back panel, and how far that is from the drawing.

	The cameras are fitted to inserts, and the lamps stand high above them behind the last one, so this cannot settle a place; it
	records why the lamps stay observed.
	"""
	bounds, solved, result = tuple(view["bounds"]), {}, {}
	for key in seed["panel"]["sight"]:
		photo = view["photos"][key]
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		solved[key] = (cameras.solve_camera(photo["start"], size, controls, photo.get("focal")), size)
	for name, item in panel.items():
		seen = [(*solved[key], tuple(reads[name])) for key, reads in seed["panel"]["sight"].items() if name in reads]
		place, spread = cameras.locate(seen, bounds)
		result[name] = {"x": round(place[0], 3), "y": round(place[1], 3), "height": round(place[2]), "photos": len(seen), "largest_pixels": round(spread, 1), "offset": round(math.dist(place[:2], (item["x"], item["y"])), 3)}
	return result


def spot_lights(seed: dict[str, Any], view: dict[str, Any], objects: dict[str, Any], heights: dict[str, float], recorded: dict[str, dict[str, Any]], limit: float) -> dict[str, Any]:
	"""Where the neck of each reflector stands on every machine whose photographs show it.

	Two photographs of a machine locate it by themselves; a single one does at the height that the photographs of ``view`` give
	together. ``reach`` says how far the place goes from there with every lens the controls allow and with the reads of both
	readers. A lamp whose machines stand farther apart than the limit, or from its recorded place, has no one place: it is
	``observed``, and it takes the middle of the machines when the recorded place lies farther than the limit from that.
	"""
	bounds = tuple(view["bounds"])
	patches = {f"{key}:{index}": (x, y) for key, photo in seed["photos"].items() for index, (_, _, x, y) in enumerate(photo["controls"])}
	photos = {key: {**photo, "reads": {name: photo["reads"][part["reads"][key]] for name, part in view["parts"].items() if key in part["reads"]} | {read: photo["reads"][read] for read in photo["controls"]}} for key, photo in view["photos"].items()}
	for key, photo in seed["photos"].items():
		marks = {f"{key}:{index}": [px, py] for index, (px, py, _, _) in enumerate(photo["controls"])}
		width, height = photo["size"]
		photos[key] = {"image": {"width": width, "height": height}, "start": photo["start"], "controls": {mark: mark for mark in marks}, "reads": marks | photo["reads"], "second_reads": photo["second_reads"]}
	points, result = {**objects, **patches}, {}
	for name in seed["lights"]:
		machines = {}
		for machine, keys in seed["machines"].items():
			seen = [key for key in keys if name in photos[key]["reads"]]
			if len(seen) > 1:
				found = stability.spreads({"bounds": view["bounds"], "photos": {key: photos[key] for key in seen}, "parts": {name: {"reads": {key: name for key in seen}}}}, points)["parts"][name]
				machines[machine] = {"x": found["x"], "y": found["y"], "height": found["height"], "photos": len(seen), "reach": found["worst"]}
			elif seen:
				photo = photos[seen[0]]
				size = (photo["image"]["width"], photo["image"]["height"])
				reads = [tuple(marks[name]) for marks in (photo["reads"], photo.get("second_reads", {})) if name in marks]
				states = stability.lenses(photo, {}, bounds, points, "controls")
				places = [cameras.locate_level(state, size, read, heights[name], bounds)[:2] for state in states for read in reads]
				x, y = places[0]
				machines[machine] = {"x": round(x, 3), "y": round(y, 3), "height": heights[name], "photos": 1, "reach": round(max(math.dist(place, (x, y)) for place in places), 3)}
		if len(machines) < 2:
			raise ValueError(f"{name}: only one machine shows it")
		place = (recorded[name]["x"], recorded[name]["y"])
		for item in machines.values():
			item["offset"] = round(math.dist((item["x"], item["y"]), place), 3)
		apart = max(math.dist((a["x"], a["y"]), (b["x"], b["y"])) for a in machines.values() for b in machines.values())
		middle = tuple(round(statistics.median(item[axis] for item in machines.values()), 3) for axis in ("x", "y"))
		away = math.dist(middle, place)
		result[name] = {"machines": machines, "apart": round(apart, 3), "middle": {"x": middle[0], "y": middle[1]}, "middle_offset": round(away, 3), "agree": apart <= limit and all(item["offset"] <= limit for item in machines.values()), "moved": away > limit}
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}}``. Raises when one fails."""
	seed, views = load_json(root / REGISTER_SEED), [load_json(root / path) for path in CAMERA_SEEDS]
	objects = table_objects(load_json(root / SPATIAL_SEED), seed["drop_targets"]["targets"])
	wiring.refuse_repeated_controls(seed)
	# The drawing of the underside takes the bare boards' front holes as controls, so it comes second.
	pages = register.evaluate({**seed, "pages": {key: page for key, page in seed["pages"].items() if key != "wiring"}}, objects)
	objects.update({f"bare:{name}": (item["x"], item["y"]) for name, item in pages["positions"].items() if "extrapolation" in item})
	settled = wiring.settled(seed, objects, {name: item for name, item in pages["positions"].items() if "extrapolation" not in item})
	if not all(settled.values()):
		raise ValueError(f"nothing independent checks {sorted(name for name, checked in settled.items() if not checked)}")
	fits = register.evaluate({**seed, "positions": {}}, objects)["pages"]
	sight = {**objects, **wiring.drawn_points(seed, objects)}
	seen = [cameras.evaluate(view, sight) for view in views]
	parts = {name: part for view in seen for name, part in view["parts"].items()}
	figures = {
		"pages": fits, "cameras": {f"{Path(path).stem.removeprefix('family-guy-2007-')}/{key}": photo for path, view in zip(CAMERA_SEEDS, seen, strict=True) for key, photo in view["photos"].items()},
		"positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "raised": wiring.raised(seed, objects, parts), "photographs": parts,
		"panel": wiring.panel(seed, objects), "drop_targets": drop_targets(seed, objects), "trough": trough(seed, objects, [pages["positions"][name] for name in seed["trough"]["ends"]]),
	}
	for name, item in figures["raised"].items():
		if key := seed["raised"][name].get("object"):
			item.update(table_object=key, table_offset=round(math.dist(objects[key], (item["x"], item["y"])), 4))
			if item["table_offset"] > seed["limit"]:
				raise ValueError(f"{name}: the table's {key} lies {item['table_offset']} away")
	figures["photograph_spreads"] = [stability.spreads(view, sight) for view in views]
	spreads = {name: item for found in figures["photograph_spreads"] for name, item in found["parts"].items()}
	figures["panel_sight"] = panel_sight(seed, views[0], sight, figures["panel"])
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], used: list[str], text: str, *extra: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		sources = list(dict.fromkeys([PAGE_SOURCE.get(page, MANUAL) for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"x": round(item["x"], 6), "y": round(item["y"], 6), "sources": sources, "text": text}

	for name, item in figures["positions"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		if "extrapolation" in item:
			far = max(page["beyond_hull"] for page in item["extrapolation"]["pages"].values())
			held = min(page["hold_out_distance"] for page in item["extrapolation"]["pages"].values())
			worst = max(page["worst_held_out_error"] for page in item["extrapolation"]["pages"].values())
			checks += f"; it lies up to {far:.3f} beyond the controls, and controls held out over {held:.3f} are met within {worst:.3f}"
		elif not item["enclosed"]:
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		add(name, item, [item["page"], *(check["page"] for check in item["checks"])], f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		what = "the mean of the retained table's four targets" if item["object"] == DROP_BANK else f"the centre of the retained table's {item['object']}"
		add(name, item, [check["page"] for check in item["checks"]], f"{what}; {checks}", TABLE)
	for name, item in figures["raised"].items():
		add(name, item, [item["page"]], f"measured on {PAGES[item['page']]}; {item['photos']} photographs from above put it {item['offset']:.3f} away"
			+ (f", and the retained table's {item['table_object']} stands {item['table_offset']:.3f} away" if "table_object" in item else ""), PHOTO_SOURCE, *([TABLE] if "table_object" in item else []))
	for name, item in figures["photographs"].items():
		if "object" not in item:
			add(name, item, [], f"where the sight lines of {item['photos']} photographs meet, within {item['largest_pixels']:.1f} pixels", PHOTO_SOURCE)
			if spreads[name]["worst"] > seed["limit"]:
				positions[name]["status"] = "observed"
				positions[name]["text"] += f"; other lenses that their controls allow, with reads one pixel off, can put it {spreads[name]['worst']} away, more than the limit of {seed['limit']}"
		elif name == "spot-mini-front":
			x, y = objects[item["object"]]
			add(name, {"x": x, "y": y}, [], f"the centre of the retained table's {item['object']}; {item['photos']} photographs from above put it {item['offset']:.3f} away", TABLE, PHOTO_SOURCE)
	for name, item in figures["panel"].items():
		add(name, item, [seed["panel"]["page"]], f"placed along the back panel on {PAGES[seed['panel']['page']]}; a photograph of the panel puts it {item['apart']:.3f} of the panel's width away", PHOTO_SOURCE)
		positions[name]["status"] = "observed"
	for name, item in figures["drop_targets"].items():
		add(name, item, [item["page"]], f"the centre of the retained table's {name}; {PAGES[item['page']]} puts this quarter of the bank's slot {item['offset']:.3f} away", TABLE, RT_LATCH)
	for name, item in figures["trough"].items():
		if "offset" in item:
			add(name, item, [item["page"]], f"one ball radius before the upper end of the trough's slot, which two photographs of bare playfields place; {PAGES[item['page']]} puts the middle of the box around it {item['offset']:.3f} away", PHOTO_SOURCE)
			continue
		add(name, item, [item["page"]], f"measured on {PAGES[item['page']]}; it lies {item['beside']:.3f} beside the trough's slot, as two photographs of bare playfields place that slot, and {item['along']:.2f} of the way along it", PHOTO_SOURCE)
	figures["spot_lights"] = spot_lights(load_json(root / SPOT_SEED), views[0], sight, {name: item["height"] for name, item in figures["photographs"].items()}, positions, seed["limit"])
	for name, item in figures["spot_lights"].items():
		position, count = positions[name], len(item["machines"])
		near = sum(machine["offset"] <= seed["limit"] for machine in item["machines"].values())
		if item["moved"]:
			position.update(item["middle"], text=f"the middle of its places on photographs of {count} machines; the playfield assembly drawing (PDF 70) puts it {item['middle_offset']:.3f} away")
			near = sum(math.dist((machine["x"], machine["y"]), (position["x"], position["y"])) <= seed["limit"] for machine in item["machines"].values())
		position["sources"].append(SPOT_SOURCE)
		position["text"] += f"; on {near} of the {count} machines it stands within {seed['limit']} of the place, and two of them hold it {item['apart']:.3f} apart"
		if not item["agree"]:
			position["status"] = "observed"
			position["text"] += ", because the reflector is aimed by hand, so the place is only observed"
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values()) | CONTROL_ONLY
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions}


def identifier(category: str, address: int, role: str) -> str:
	kind = {"switch": "switch", "lamp": "lamp"}.get(category) or ("coil" if role == "effect" else "flasher")
	return f"placement.{kind}-{address}.{role}"


def placement(name: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": name, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position.get("status", "validated"), "source_refs": list(position["sources"])}}


def _describe(device: dict[str, Any], sources: list[str], *texts: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = " ".join(part for part in (physical.get("notes", ""), *texts) if part)
	device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + sources))


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN`` and ``SHARED`` and into the G.I. relay."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		if device.get("spatial"):
			raise ValueError(f"{device['id']}: it is already placed")
		name = identifier(category, address, role)
		status = "observed" if any(positions[place].get("status") == "observed" for _, place in places) else "validated"
		device["spatial"] = {"status": status, "placements": [placement(f"{name}{suffix}", role, positions[place]) for suffix, place in places]}
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[place]['text']}." for index, (_, place) in enumerate(places, start=1)]
		_describe(device, [ref for _, place in places for ref in positions[place]["sources"]], what, *texts)
	for address, (switch, what) in SHARED.items():
		device, other = devices[GROUPS["solenoid"], address], devices[GROUPS["switch"], switch]
		found = other["spatial"]["placements"]
		if device.get("spatial") or len(found) != 1 or found[0]["provenance"]["status"] != "validated":
			raise ValueError(f"{device['id']}: switch {switch} has no single validated place to share")
		sources = found[0]["provenance"]["source_refs"]
		device["spatial"] = {"status": "validated", "placements": [placement(identifier("solenoid", address, "effect"), "effect", {"x": found[0]["x"], "y": found[0]["y"], "sources": sources})]}
		_describe(device, sources, what)
	relay = devices["pinmame.output.gi", 0]
	relay["spatial"] = {"status": "observed" if any(positions[name].get("status") == "observed" for name in GI.values()) else "validated", "placements": [placement(f"placement.gi-{number}.emitter", "emitter", positions[name]) for number, name in GI.items()]}
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seeds": [{"path": path, "sha256": sha256(root / path)} for path in CAMERA_SEEDS],
		"spot_light_seed": {"path": SPOT_SEED, "sha256": sha256(root / SPOT_SEED)}, "limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		"panel_elevation": {key: seed["panel"]["elevation"][key] for key in ("locator", "art", "image")},
		**{key: figures[key] for key in ("cameras", "positions", "confirmed", "raised", "photographs", "photograph_spreads", "spot_lights", "panel", "panel_sight", "drop_targets", "trough")},
		"emitters": {str(number): name for number, name in GI.items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages and the photographs against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed, spots = load_json(root / REGISTER_SEED), load_json(root / SPOT_SEED)
	for retained in (seed["retained_artifacts"], spots["retained_artifacts"]) if "review-artifacts" in roots else ():
		if check_manifest(roots["review-artifacts"] / retained["directory"], MANIFEST_KEY) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], "panel": seed["panel"]["elevation"], **{f"{path}:{key}": photo for path in CAMERA_SEEDS for key, photo in load_json(root / path)["photos"].items()}, **spots["photos"]}.items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")

"""Placements of Stern Ripley's Believe It or Not! (2004) measured on a bare board and on the manual's drawings.

``ripleys-2004-register.json`` holds the pages of a playfield register (``playfield_register.py``): the retained table's playfield
picture, a photograph of the underside of a bare new board, the G.I. wiring drawing whose points ``wiring_drawing.py`` computes
from the PDF, the bottom view of the assemblies, and the switch and coil location drawings. ``ripleys-2004-spatial.json`` holds
the table objects they are compared with.

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on the board and finds it on a
drawing. ``confirmed`` keeps the coordinate of a table object that the board or a drawing puts at the same place. ``drawn`` and
``along`` hold the parts that rest on the manual's drawings alone. ``panel``, ``reflectors`` and ``head`` hold parts above the
board; what only photographs show of them stays observed.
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
SPATIAL_SEED = "tools/seeds/stern/ripleys-2004-spatial.json"
REGISTER_SEED = "tools/seeds/stern/ripleys-2004-register.json"
DRIVER = "ripleys"

MANUAL_SOURCE = "manual.stern-ripleys.2004"
TABLE_SOURCE = "vpx-table.ripleys-jpsalas-1.0.3-uk"
BOARD_SOURCE = "photos.ripleys.bare-playfield"
PANEL_SOURCE = "photos.ripleys.back-panel"
MACHINE_SOURCE = "photos.ripleys.machines"
REGISTER_SOURCE = "register.ripleys.2026-12-25"

PAGES = {
	"underside": "the photograph of a bare board's underside", "wiring": "the G.I. wiring drawing (PDF 120)", "bottom-view": "the bottom view (PDF 122)",
	"switch-map": "the switch location drawing (PDF 33)", "coil-map": "the coil location drawing (PDF 35)",
}
PAGE_SOURCES = {"underside": BOARD_SOURCE}
ONE_DRAWING = "it rests on one drawing alone"

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
EOS = "The place is the pair of contact points on the flipper assembly below the board."
TROUGH = "The place is the roller of the microswitch under the ball channel."
HOLE = "The place is the hole over the up-kicker, in which the ball stands."
SHOOTER = "The place is that of the ball resting on the switch's lever."
VARI_OPTOS = "The place is the opto board at the far end of the vari-target's frame, which holds all three optos. The table's three triggers, about 0.07 away, mark points of the moving arm's travel."
CONTACTS = "The two contacts are the square holes behind the slingshot's rubber, the upper one first."
SLING = "The place is the rubber that the kicker arm strikes."
DIVERTER = "The place is the middle of the flap on the ramp."
LOCK = "The place is the switch's wire lever in the slot under the lock lane."
UK_DEFLECTOR = (
	"It is the UK ball deflector, which rises through the board before the outlane. It is not the adjustable outlane post, a fixed post with a rubber that every machine has and that stands in the slot beside it. The bare board "
	"carries the four pilot holes of the deflector's bracket 535-6857-02, and the place is where their diagonals cross, beside the middle pilot hole. The coil location drawing (PDF 35) shows the coil there too. No fitted deflector is on a photograph."
)
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 9): ("sensor", [("", "target-9")], ""),
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-up-kicker")], HOLE),
	("switch", 15): ("sensor", [("", "trough-up-kicker")], f"{HOLE} Its beam runs above that of switch 14."),
	("switch", 16): ("sensor", [("", "shooter-ball")], SHOOTER),
	("switch", 17): ("sensor", [("", "target-17")], ""),
	("switch", 18): ("sensor", [("", "super-jackpot-opto")], "The place is the middle between the two opto boards at the ball's path. The table's trigger, about 0.08 away, stands beyond them."),
	("switch", 19): ("sensor", [("", "target-19")], ""),
	("switch", 20): ("sensor", [("", "left-spinner")], ""),
	("switch", 21): ("sensor", [("", "right-spinner")], ""),
	("switch", 22): ("sensor", [("", "target-22")], ""),
	("switch", 23): ("sensor", [("", "head-magnet")], "The opto looks along the magnet's core."),
	("switch", 24): ("sensor", [("", "idol-magnet")], "The opto looks along the magnet's core."),
	("switch", 25): ("sensor", [("", "bumper-25")], BUMPER),
	("switch", 26): ("sensor", [("", "bumper-26")], BUMPER),
	("switch", 27): ("sensor", [("", "bumper-27")], BUMPER),
	("switch", 28): ("sensor", [("", "side-scoop-switch")], "The place is the slot for the switch's lever in the floor of the side scoop. The table's kicker, about 0.07 away, only marks where its script takes the ball."),
	("switch", 29): ("sensor", [("", "scoop")], "The place is the chamber that holds the ball."),
	("switch", 30): ("sensor", [("", "slot-30")], ""),
	("switch", 31): ("sensor", [("", "left-ramp-switch")], "The switch sits on the ramp, its lever across the lane."),
	("switch", 32): ("sensor", [(".a", "target-32-front"), (".b", "target-32-rear")], "Two targets share the address, the one nearer the player first."),
	("switch", 33): ("sensor", [("", "slot-33")], ""),
	("switch", 34): ("sensor", [("", "slot-34")], ""),
	("switch", 35): ("sensor", [("", "slot-35")], ""),
	("switch", 36): ("sensor", [("", "slot-36")], ""),
	("switch", 38): ("sensor", [("", "mini-left")], ""),
	("switch", 39): ("sensor", [("", "mini-middle")], ""),
	("switch", 40): ("sensor", [("", "mini-right")], ""),
	("switch", 41): ("sensor", [("", "vari-target-optos")], VARI_OPTOS),
	("switch", 42): ("sensor", [("", "vari-target-optos")], VARI_OPTOS),
	("switch", 43): ("sensor", [("", "vari-target-optos")], VARI_OPTOS),
	("switch", 44): ("sensor", [("", "lock-top")], LOCK),
	("switch", 45): ("sensor", [("", "lock-middle")], LOCK),
	("switch", 46): ("sensor", [("", "lock-bottom")], LOCK),
	("switch", 47): ("sensor", [("", "slot-47")], ""),
	("switch", 48): ("sensor", [("", "slot-48")], ""),
	("switch", 49): ("sensor", [("", "bumper-49")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-50")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-51")], BUMPER),
	("switch", 52): ("sensor", [("", "vari-kicker")], "The place is the hole that holds the ball."),
	("switch", 53): ("sensor", [("", "right-ramp-switch")], "The switch sits on the ramp, its lever across the lane. The table's trigger stands about 0.06 further up the lane."),
	("switch", 57): ("sensor", [("", "slot-57")], ""),
	("switch", 58): ("sensor", [("", "slot-58")], ""),
	("switch", 59): ("sensor", [(".1", "left-sling-upper"), (".2", "left-sling-lower")], CONTACTS),
	("switch", 60): ("sensor", [("", "slot-60")], ""),
	("switch", 61): ("sensor", [("", "slot-61")], ""),
	("switch", 62): ("sensor", [(".1", "right-sling-upper"), (".2", "right-sling-lower")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-flipper-contact")], EOS),
	("switch", 83): ("sensor", [("", "left-flipper-contact")], EOS),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], HOLE),
	("solenoid", 2): ("effect", [("", "shooter-ball")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "vari-kicker")], ""),
	("solenoid", 4): ("effect", [("", "left-ramp-diverter")], f"{DIVERTER} The table's flipper object, about 0.08 away, marks the shaft of its own model."),
	("solenoid", 5): ("effect", [("", "right-ramp-diverter")], DIVERTER),
	("solenoid", 6): ("effect", [("", "bumper-25")], BUMPER),
	("solenoid", 7): ("effect", [("", "bumper-26")], BUMPER),
	("solenoid", 8): ("effect", [("", "bumper-27")], BUMPER),
	("solenoid", 9): ("effect", [("", "bumper-49")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-50")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-51")], f"{BUMPER} The bottom view draws this bumper about 0.04 too far to the left; the holes of the bare board stand where the table has it."),
	("solenoid", 12): ("effect", [("", "scoop")], ""),
	("solenoid", 13): ("effect", [("", "lock-kicker")], ""),
	("solenoid", 14): ("effect", [("", "upper-flipper")], FLIPPER),
	("solenoid", 17): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 18): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 19): ("effect", [("", "idol-magnet")], "The place is the magnet's core."),
	("solenoid", 20): ("effect", [("", "head-magnet")], "The place is the magnet's core."),
	("solenoid", 21): ("effect", [("", "vari-target-coil")], "The place is the coil at the rear of the vari-target's frame, below the board."),
	("solenoid", 22): ("effect", [("", "idol-magnet")], "The LED is on the same transceiver board as the sensor of switch 24 (wiring diagram, PDF 118), so it shares that place."),
	("solenoid", 23): ("effect", [("", "top-post")], ""),
	("solenoid", 25): ("emitter", [(".a", "insert-25"), (".b", "dome-25")], "The insert between the lower bumpers first, then the dome at the left edge."),
	("solenoid", 26): ("emitter", [("", "insert-65")], "The bulb stands beside that of lamp 65 below the same round insert at the left spinner."),
	("solenoid", 27): ("emitter", [("", "dome-27")], "The place is the dome in the rear left corner."),
	("solenoid", 28): ("emitter", [(".a", "head-bulb")], "The place is the bulb inside the Shrunken Head, not the magnet in front of it, where the table's light f28a stands."),
	("solenoid", 29): ("emitter", [("", "dome-29")], "The place is the clear dome over the vari-target."),
	("solenoid", 30): ("emitter", [(".a", "insert-30"), (".b", "right-ramp-dome")], "The insert between the upper bumpers first, then the dome on the right ramp."),
	("solenoid", 31): ("emitter", [("", "insert-52")], "The bulb stands beside that of lamp 52 below the same round insert at the right spinner."),
	("solenoid", 32): ("emitter", [("", "dome-32")], "The place is the dome beside the lower end of the right ramp."),
	("solenoid", 33): ("effect", [("", "aux-1")], UK_DEFLECTOR),
	("solenoid", 34): ("effect", [("", "aux-2")], "It is the UK center post between the flippers. The bare board has its pilot hole, but not the holes of its bracket. No fitted post is on a photograph."),
	("solenoid", 35): ("effect", [("", "aux-3")], UK_DEFLECTOR),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	("lamp", 76): ("emitter", [("", "lamp-76")], "Lamps 76, 77 and 78 stand above each other on the upright back panel, 76 at the top."),
	("lamp", 77): ("emitter", [("", "lamp-77")], "Lamps 76, 77 and 78 stand above each other on the upright back panel, 76 at the top."),
	("lamp", 78): ("emitter", [("", "lamp-78")], "Lamps 76, 77 and 78 stand above each other on the upright back panel, 76 at the top."),
}
# Emitter number -> position. A number up to 39 keeps the table light it was published for, where that light stands at a socket. The
# other lights are second renders of a socket or stand at none, so their numbers are retired. 40 and up are the sockets the table lacks.
GI = {
	**{number: f"gi-{socket}" for number, socket in {
		1: 1, 2: 5, 3: 8, 5: 6, 6: 2, 7: 13, 8: 14, 11: 9, 14: 3, 15: 22, 17: 20, 18: 15, 19: 17, 20: 16, 23: 18, 25: 19, 27: 11, 30: 4, 38: 7,
		40: 10, 41: 12, 42: 21, 43: 23, 44: 24, 45: 25,
	}.items()},
	46: "left-reflector", 47: "right-reflector",
	**{number + 47: f"bulb-{number}" for number in range(1, 11)},
	**{number + 57: f"sign-{number}" for number in range(1, 5)},
}
# Why a measured position stays observed, and what would settle it.
OBSERVED = {
	"left-reflector": (
		"The coil location drawing shows the left reflector's neck here, but the reflector swivels on its bracket, and the photograph of a complete machine shows it turned another way. Resolution path: a Stern drawing or bulletin that gives "
		"its aim, or matching photographs of two unaltered machines."
	),
	"right-reflector": "The coil location drawing shows the right reflector's neck here, but the reflector swivels on its bracket too. Resolution path: as for the left one.",
	"signs": (
		"The two signs of the back panel have two sockets each. A photograph of the rear of one removed panel shows them; the coil location drawing shows only the signs from above. Resolution path: a second, separate reading of that photograph, or "
		"a photograph of another panel's rear."
	),
	"lamps": (
		"Photographs of the front and the rear of one removed panel put the column at the same place, but both were read once and no drawing gives it. Resolution path: a second, separate reading of both photographs, or a photograph of another panel."
	),
	"head-bulb": (
		"The top view of the head (PDF 114) gives the bulb's place on its bracket. It was laid on two pilot holes of the bare board that are as far apart as the bracket's holes; that they are the bracket's holes is an assumption. A photograph with the "
		"head removed shows the bracket and the bulb behind the magnet. Resolution path: a photograph of the bracket on the board from straight above."
	),
}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


# A device that no source of a socket places, with the reason and what would place it.
WITHHELD = {
	("lamp", 16): (
		"No placement is given. The table has only a flat flasher sprite for it, which is no evidence of a socket. The photograph of a complete machine shows the arrow-shaped sign with its one bulb above the lower bumpers, but no drawing shows the "
		"bulb. Resolution path: photographs of the sign from two sides that also show the inserts around it."
	),
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def drawn(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Measure the parts that one drawing alone shows; the page's controls have to enclose each."""
	result = {}
	for name, item in seed["drawn"].items():
		if seed["pages"][item["page"]].get("photograph") or seed["pages"][item["page"]].get("frame") == "table":
			raise ValueError(f"{name}: it belongs to the measured positions")
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		if not enclosed:
			raise ValueError(f"{name}: the controls do not enclose it")
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "read": item["read"]}
	return result


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an assembly's side view on the axis that a drawing of the board shows.

	The side view gives how far along the assembly a part stands, the drawing where the assembly's ends are. Where the board has a
	slot for the assembly, the slot's ends have to lie within the seed's limit of the drawn ones. The controls have to enclose each part;
	the assembly's own end may lie just outside them, as the left end of the trough does.
	"""
	result = {}
	for assembly, item in seed["along"].items():
		page = item["page"]
		ends = [wiring.locate(seed, objects, page, read)[0] for read in item["ends"]]
		first, last = item["side_ends"]
		slot = {}
		for board_read, drawn_read in item.get("slot", {}).items():
			slot[board_read] = round(math.dist(wiring.locate(seed, objects, "underside", board_read)[0], wiring.locate(seed, objects, item["slot_page"], drawn_read)[0]), 4)
			if slot[board_read] > seed["limit"]:
				raise ValueError(f"{board_read}: the board's slot ends {slot[board_read]} from the drawing's")
		corners = register.hull([target for _, target in register._pairs(seed, page, objects)])
		places = {}
		for name, pixel in item["parts"].items():
			share = (pixel - first) / (last - first)
			point = tuple(a + share * (b - a) for a, b in zip(*ends))
			if not 0 < share < 1 or not register.inside(point, corners):
				raise ValueError(f"{name}: it lies beyond the assembly or the controls")
			places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3)}
		result[assembly] = {"page": page, "slot": slot, "places": places}
	return result


def panel(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Place the bulbs of the upright back panel along its width; the panel stands at the rear edge, y = 0.

	The coil location drawing shows the ten bulbs of the bottom strip. On each photograph of a removed panel, the panel's four
	corners flatten the picture, and the ten bulbs of the strip scale it to the drawing. The photograph has to repeat their spacing
	within the seed's limit. The scale then places the bulbs that only the photographs show.
	"""
	item = seed["panel"]
	strip = {}
	for name in item["bulbs"]:
		point, enclosed = wiring.locate(seed, objects, item["page"], name)
		if not enclosed:
			raise ValueError(f"{name}: the controls do not enclose it")
		strip[name] = point[0]
	columns = list(strip.values())
	if columns != sorted(columns):
		raise ValueError("the bulbs of the back panel are out of order")
	seen: dict[str, dict[str, float]] = {}
	photographs = {}
	for key, photo in item["photographs"].items():
		transform = register.homography(list(zip(map(tuple, photo["corners"]), [(1.0, 1.0), (1.0, 0.0), (0.0, 0.0), (0.0, 1.0)])))
		shares = [register.project(transform, tuple(pixel))[0] for pixel in photo["bulbs"]]
		mean_share, mean_x = sum(shares) / len(shares), sum(columns) / len(columns)
		scale = sum((share - mean_share) * (x - mean_x) for share, x in zip(shares, columns)) / sum((share - mean_share) ** 2 for share in shares)
		place = lambda share: mean_x + scale * (share - mean_share)
		worst = max(abs(place(share) - x) for share, x in zip(shares, columns))
		if worst > item["limit"]:
			raise ValueError(f"{key}: a bulb of the strip lies {worst:.4f} from the drawing")
		photographs[key] = {"left_edge": round(place(0.0), 3), "right_edge": round(place(1.0), 3), "largest_strip_error": round(worst, 4)}
		for name, pixel in photo["reads"].items():
			seen.setdefault(name, {})[key] = place(register.project(transform, tuple(pixel))[0])
	places = {}
	for name, values in seen.items():
		if max(values.values()) - min(values.values()) > item["limit"]:
			raise ValueError(f"{name}: the photographs disagree")
		places[name] = {"x": round(sum(values.values()) / len(values), 3), "y": 0.0, "photographs": {key: round(value, 3) for key, value in values.items()}}
	return {"limit": item["limit"], "photographs": photographs, "strip": {name: {"x": round(x, 3), "y": 0.0} for name, x in strip.items()}, "places": places}


def head(seed: dict[str, Any]) -> dict[str, float]:
	"""Lay the top view of the Shrunken Head's bracket on the two pilot holes of the board."""
	item = seed["head"]
	(ax, ay), (bx, by) = item["bracket_holes"]
	px, py = item["bulb"]
	length = (bx - ax) ** 2 + (by - ay) ** 2
	forward = ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / length
	sideways = ((bx - ax) * (py - ay) - (by - ay) * (px - ax)) / length
	(cx, cy), (dx, dy) = ((x * item["width"], y * item["height"]) for x, y in item["board_holes"])
	ux, uy = dx - cx, dy - cy
	return {"x": round((cx + forward * ux - sideways * uy) / item["width"], 3), "y": round((cy + forward * uy + sideways * ux) / item["height"], 3)}


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "drawn": drawn(seed, objects), "along": along(seed, objects), "panel": panel(seed, objects), "head": head(seed)}
	reflectors = {}
	for name, item in seed["reflectors"].items():
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		if not enclosed:
			raise ValueError(f"{name}: the controls do not enclose it")
		reflectors[name] = {"x": round(point[0], 3), "y": round(point[1], 3)}
	figures["reflectors"] = reflectors
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], sources: list[str], text: str, status: str = "validated") -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		positions[name] = {"x": item["x"], "y": item["y"], "status": status, "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": text}

	used = lambda pages: [PAGE_SOURCES.get(page, MANUAL_SOURCE) for page in pages]
	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, used([item["page"], *(check["page"] for check in item["checks"])]), f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [TABLE_SOURCE, *used(check["page"] for check in item["checks"])], f"the retained table's {item['object']}; {checks}")
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}; {ONE_DRAWING}")
	for assembly, side in (("trough", "the trough's side view (PDF 96)"), ("vari-target", "the assembly's side view (PDF 105)")):
		figure = figures["along"][assembly]
		slot = f" The slot cut in the bare board ends {' and '.join(f'{offset:.3f}' for offset in figure['slot'].values())} from the one on the bottom view (PDF 122)" if figure["slot"] else ""
		for name, item in figure["places"].items():
			add(name, item, [MANUAL_SOURCE, *([BOARD_SOURCE] if slot else [])], f"{item['share']:.2f} of the way along the assembly on {PAGES[figure['page']]}, as {side} draws it; it rests on the manual alone.{slot}".rstrip("."))
	worst = max(photo["largest_strip_error"] for photo in figures["panel"]["photographs"].values())
	for name, item in figures["panel"]["strip"].items():
		add(name, item, [MANUAL_SOURCE, PANEL_SOURCE], f"its column on {PAGES['coil-map']}, on the plane of the panel; two photographs of a removed panel repeat the spacing of the ten bulbs within {worst:.3f}")
	for name, item in figures["panel"]["places"].items():
		add(name, item, [PANEL_SOURCE], OBSERVED["signs" if name.startswith("sign") else "lamps"], "observed")
	for name, item in reflectors.items():
		add(name, item, [MANUAL_SOURCE, MACHINE_SOURCE], OBSERVED[name], "observed")
	add("head-bulb", figures["head"], [MANUAL_SOURCE, BOARD_SOURCE, MACHINE_SOURCE], OBSERVED["head-bulb"], "observed")
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	if len(set(GI.values())) != len(GI):
		raise ValueError("two G.I. emitters share a position")
	return {"figures": figures, "positions": positions}


def placement(identifier: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position["status"], "source_refs": list(position["sources"])}}


def _spatial(placements: list[dict[str, Any]]) -> dict[str, Any]:
	return {"status": "observed" if any(item["provenance"]["status"] == "observed" for item in placements) else "validated", "placements": placements}


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN`` and into the G.I. relay."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		device["spatial"] = _spatial([placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places])
		texts = []
		for index, (_, name) in enumerate(places, start=1):
			text = positions[name]["text"].rstrip(".")
			lead = "Placement" if len(places) == 1 else f"Placement {index}"
			texts.append(f"{lead} is observed. {text}." if positions[name]["status"] == "observed" else f"{lead}: {text}.")
		physical = device.setdefault("physical", {})
		physical["notes"] = " ".join(part for part in (physical.get("notes", ""), what, *texts) if part)
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [ref for _, name in places for ref in positions[name]["sources"]]))
	for (category, address), text in WITHHELD.items():
		device = devices[GROUPS[category], address]
		device.pop("spatial", None)
		device["physical"]["notes"] = f"{device['physical'].get('notes', '')} {text}".strip()
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [MACHINE_SOURCE]))
	relay = devices["pinmame.output.gi", 0]
	relay["spatial"] = _spatial([placement(f"gi.master.emitter.gi.{number:02d}", "emitter", positions[name]) for number, name in sorted(GI.items())])
	relay["physical"]["notes"] = " ".join([
		relay["physical"]["notes"],
		"Placements: the 25 drilled sockets of the bare board first (numbers up to 45), each found on the wiring drawing (PDF 120), then the left and right reflector (46, 47), the ten bulbs of the back panel from left to right (48-57) and the two "
		"bulbs of each of its two signs (58-61). The table's other lights rendered a socket twice or stood at none; their numbers are retired.",
		*(f"{lead}: {OBSERVED[key]}" for lead, key in (("Emitter 46 is observed", "left-reflector"), ("Emitter 47 is observed", "right-reflector"), ("Emitters 58-61 are observed", "signs"))),
	])
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))


def blockers(definition: dict[str, Any], measured: dict[str, Any]) -> list[dict[str, Any]]:
	"""One entry per reason that keeps placements observed."""
	listed: dict[str, list[str]] = {}
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in definition["inputs"] + definition["outputs"]}
	for (category, address), (role, places, _) in PLAN.items():
		for suffix, name in places:
			if measured["positions"][name]["status"] == "observed":
				listed.setdefault(measured["positions"][name]["text"], []).append(f"{devices[GROUPS[category], address]}.{role}{suffix}")
	for number, name in sorted(GI.items()):
		if measured["positions"][name]["status"] == "observed":
			listed.setdefault(measured["positions"][name]["text"], []).append(f"gi.master.emitter.gi.{number:02d}")
	withheld = [{"blocker": text, "placements": [], "device": devices[GROUPS[category], address]} for (category, address), text in WITHHELD.items()]
	return [{"blocker": text, "placements": placements} for text, placements in listed.items()] + withheld


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	pages = {key: {"locator": page["locator"], "image": page["image"], **({"view": page["drawing"]["view"]} if "drawing" in page else {}), **figures["pages"][key]} for key, page in seed["pages"].items()}
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], "pages": pages,
		**{key: figures[key] for key in ("positions", "confirmed", "drawn")},
		"along": {name: {"locator": seed["along"][name]["locator"], "image": seed["along"][name]["image"], **figure} for name, figure in figures["along"].items()},
		"panel": {**figures["panel"], "photographs": {key: {"locator": seed["panel"]["photographs"][key]["locator"], "image": seed["panel"]["photographs"][key]["image"], **figure} for key, figure in figures["panel"]["photographs"].items()}},
		"reflectors": figures["reflectors"], "head": {**figures["head"], "locator": seed["head"]["locator"], "image": seed["head"]["image"]},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the drawing's points against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	retained = seed["retained_artifacts"]
	if "review-artifacts" in roots and check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	pictures = {**seed["pages"], **seed["along"], **seed["panel"]["photographs"], "head": seed["head"], "board from above": {"image": seed["head"]["photograph"]}, **{f"machine {index}": {"image": image} for index, image in enumerate(seed["machines"], start=1)}}
	for key, page in pictures.items():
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


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	seed = load_json(root / REGISTER_SEED)
	directory = seed["retained_artifacts"]["directory"]
	photo = lambda image: f"{image['path'].rsplit('/', 1)[1]} SHA-256 {image['sha256']}"
	common = {"kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2026-12-25T00:00:00Z"}
	retained = f"Retained under external:pinmame-review-artifacts/{directory}: "
	panels = seed["panel"]["photographs"]
	return [
		{"id": BOARD_SOURCE, **common, "uri": "https://pinside.com/pinball/forum/topic/nos-rbion-playfield", "locator": "Two photographs of a bare new playfield, offered in market ad 213027 (post 9119274): the underside with every hole, slot and insert opening, and the board from above. " + retained + "; ".join((photo(seed["pages"]["underside"]["image"]), photo(seed["head"]["photograph"]))) + "."},
		{"id": PANEL_SOURCE, **common, "uri": "https://pinside.com/pinball/market/classifieds/ad/65974", "locator": "Front and rear of one removed back panel, offered in market ad 65974 (post 4471568). " + retained + "; ".join(photo(item["image"]) for item in panels.values()) + "."},
		{"id": MACHINE_SOURCE, **common, "uri": "https://pinside.com/pinball/forum/topic/rbion-the-strange-the-unusual-the-bizarre", "locator": "The Shrunken Head's bracket and bulb with the head removed (post 3307544 of the owners' club), and the upper half of a complete machine with both reflectors and the arrow-shaped sign (market ad 23558). " + retained + "; ".join(photo(item) for item in seed["machines"]) + "."},
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2026-12-25 register of the playfield: the underside of a bare board, the circles of the G.I. wiring drawing on PDF 120 computed from its paths (tools/wiring_drawing.py), the bottom view on PDF 122, the location drawings on PDF 33 and 35, the side views on PDF 96 and 105, the head on PDF 114 and photographs of a removed back panel. tools/ripleys_register.py fits every page and refuses a position whose reads differ by more than {seed['limit']}. The pictures are retained under external:pinmame-review-artifacts/{directory} with a pinned manifest."},
	]

"""Placements of Stern Austin Powers (2001) measured on a bare board and on the manual's drawings.

``austin-powers-2001-register.json`` holds the pages of a playfield register (``playfield_register.py``): the retained table's
playfield picture, two photographs of an unused bare board from above, the drill drawing, the G.I. wiring drawing, the switch and
coil location drawing and the overview of the assemblies below the board. The ``-spatial.json`` seed beside it holds the table
objects they are compared with.

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on the board and finds it on a
drawing. ``confirmed`` keeps the coordinate of a table object that the board or a drawing puts at the same place. ``drawn`` and
``along`` hold the parts that rest on the manual's drawings. ``sketched`` holds parts that stay observed.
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
SPATIAL_SEED = "tools/seeds/stern/austin-powers-2001-spatial.json"
REGISTER_SEED = "tools/seeds/stern/austin-powers-2001-register.json"
DRIVER = "austin"

MANUAL_SOURCE = "manual.stern.austin-powers.2001"
TABLE_SOURCE = "vpx-table.austin-powers-javier-1-01"
BOARD_SOURCE = "photos.austin-powers.bare-playfield"
REGISTER_SOURCE = "register.austin-powers.2026-12-25"

PAGES = {
	"board": "the photograph of a bare board", "rear": "the photograph of the bare board's rear half", "drill": "the drill drawing (PDF 109)",
	"map": "the switch and coil location drawing (PDF 31 and 33)",
}
PAGE_SOURCES = {"board": BOARD_SOURCE, "rear": BOARD_SOURCE}
ONE_DRAWING = "it rests on one drawing alone"

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
HOLE = "The place is the hole over the up-kicker, in which the ball stands."
CONTACTS = "The two contacts are the square holes behind the slingshot's rubber, the upper one first."
SLING = "The place is the rubber that the kicker arm strikes."
INSERT = "The place is the middle of its insert."
SHOOTER = "The place is the slot of the switch's lever in the shooter lane."
EVIL = "The place is the round opening in which the figure rises and sinks."
EVIL_SWITCH = f"{EVIL} The switch itself sits on the motor's bracket below the board and senses the cam (PDF 90), so it is projected onto the figure."
SCOOP = "The place is the scoop's opening in the board."
MACHINE = "The place is the middle of the spinning disc."
GATE = "The place is the middle of the gate across the ramp's lane."
OVAL = "The place is the bulb's oval hole behind the standup target."
UK_DEFLECTOR = (
	"It is the UK ball deflector, a plunger that rises through the board before the outlane. It is not the adjustable outlane post, a fixed post with a rubber that every machine has and that stands in the slot just behind it. "
	"The drill drawing shows the round hole of the plunger, and the overview of the assemblies below the board (PDF 79) draws the deflector's coil bracket, marked UK ONLY, around the same place. The photographed board has "
	"no such hole, and only its top is photographed. No fitted deflector is on a photograph."
)


def _flash(address: int, name: str) -> tuple[str, list[tuple[str, str]], str]:
	return "emitter", [("", f"flash-{address}")], f"The place is the flasher's own socket, under the insert {name}."


# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-up-kicker")], HOLE),
	("switch", 15): ("sensor", [("", "trough-up-kicker")], f"{HOLE} Its beam runs above that of switch 14."),
	("switch", 16): ("sensor", [("", "shooter-slot")], SHOOTER),
	("switch", 18): ("sensor", [("", "center-ramp-switch")], ""),
	("switch", 22): ("sensor", [("", "dr-evil")], EVIL_SWITCH),
	("switch", 23): ("sensor", [("", "dr-evil")], EVIL_SWITCH),
	("switch", 24): ("sensor", [("", "dr-evil")], EVIL),
	**{("switch", address): ("sensor", [("", f"target-{address}")], "") for address in range(25, 33)},
	**{("switch", address): ("sensor", [("", f"slot-{address}")], "") for address in (21, 33, 39, 47, 48, 57, 58, 60, 61)},
	("switch", 34): ("sensor", [("", "spinner")], "The place is the middle of the spinner, whose shaft turns the vane in the opto."),
	("switch", 35): ("sensor", [("", "center-ramp-opto")], "The place is halfway between the openings of the transmitter and the receiver."),
	("switch", 37): ("sensor", [("", "right-ramp-enter")], f"{GATE} The table's trigger stands about 0.03 further towards the player."),
	("switch", 38): ("sensor", [("", "right-ramp-exit")], f"{GATE} The table's trigger stands about 0.03 further towards the player."),
	("switch", 41): ("sensor", [("", "left-ramp-enter")], GATE),
	("switch", 42): ("sensor", [("", "left-ramp-exit")], f"{GATE} The table's trigger stands about 0.06 further towards the player, where the ramp ends."),
	("switch", 43): ("sensor", [("", "laser-home")], ""),
	("switch", 44): ("sensor", [("", "laser-enable")], ""),
	("switch", 45): ("sensor", [("", "laser-loaded")], ""),
	("switch", 46): ("sensor", [("", "scoop")], SCOOP),
	("switch", 49): ("sensor", [("", "bumper-left")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 52): ("sensor", [("", "dancing-switch")], "The place is the microswitch beside the crank below the board."),
	("switch", 59): ("sensor", [(".1", "left-sling-upper"), (".2", "left-sling-lower")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "right-sling-upper"), (".2", "right-sling-lower")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-flipper-contact")], "The place is the pair of contact points on the flipper assembly below the board."),
	("switch", 83): ("sensor", [("", "left-flipper-contact")], ""),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], HOLE),
	("solenoid", 2): ("effect", [("", "shooter-slot")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "scoop")], SCOOP),
	("solenoid", 4): ("effect", [("", "laser-turret")], ""),
	("solenoid", 5): ("emitter", [("", "q5")], "The place is the hole of its socket."),
	("solenoid", 6): ("emitter", [("", "dome-6")], ""),
	("solenoid", 7): ("effect", [("", "crank")], "The place is the hole of the shaft that turns the figure."),
	("solenoid", 8): ("effect", [("", "toilet-post")], "The place is the hole of the post."),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 12): ("emitter", [("", "dome-12")], "The table's dome stands about 0.05 further left."),
	("solenoid", 13): ("emitter", [("", "dome-13")], ""),
	("solenoid", 14): ("effect", [("", "time-machine")], f"{MACHINE} The magnet's coil sits right behind it."),
	("solenoid", 17): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 18): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 19): ("effect", [("", "dr-evil")], EVIL),
	("solenoid", 20): ("effect", [("", "time-machine")], f"{MACHINE} The motor drives it with a belt."),
	("solenoid", 21): ("effect", [("", "laser-motor")], ""),
	("solenoid", 22): ("effect", [("", "ramp-coil")], "The place is the mini coil on its bracket at the left ramp. The table's flap stands about 0.03 further towards the player."),
	("solenoid", 23): ("effect", [("", "orbit-gate")], "The place is the hole through which the coil moves the gate. The table's gate stands about 0.03 further to the rear."),
	("solenoid", 25): _flash(25, "of lamp 40"),
	("solenoid", 26): _flash(26, "of lamp 39"),
	("solenoid", 27): _flash(27, "of lamp 38"),
	("solenoid", 28): _flash(28, "of lamp 37"),
	("solenoid", 29): _flash(29, "of lamp 36"),
	("solenoid", 30): _flash(30, "of lamp 35"),
	("solenoid", 31): ("emitter", [(".1", "flash-31-rear"), (".2", "flash-31-front")], "The places are the two sockets under the insert between the bumpers, the rear one first."),
	("solenoid", 32): ("emitter", [("", "dome-32")], ""),
	("solenoid", 33): ("effect", [("", "aux-1")], UK_DEFLECTOR),
	("solenoid", 34): ("effect", [("", "aux-2")], "It is the UK center post between the flippers. No fitted post is on a photograph."),
	("solenoid", 35): ("effect", [("", "aux-3")], UK_DEFLECTOR),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], OVAL if address in (9, 10, 11, 12, 33, 34) else INSERT) for address in (*range(1, 13), *range(16, 53), *range(57, 69), *range(73, 77))},
	("lamp", 13): ("emitter", [("", "bumper-left")], BUMPER),
	("lamp", 14): ("emitter", [("", "bumper-right")], BUMPER),
	("lamp", 15): ("emitter", [("", "bumper-bottom")], BUMPER),
	("lamp", 54): ("emitter", [(".1", "spotlight-left"), (".2", "spotlight-right")], "The places are the two reflectors on their brackets, the front one first."),
}
# Emitter number -> position. In ``gi-y1`` the letter is the circuit that the wiring drawing prints on the socket.
GI = {
	**{number: f"gi-y{number}" for number in range(1, 15)}, **{number + 14: f"gi-g{number}" for number in range(1, 11)},
	**{number + 24: f"gi-v{number if number < 10 else number + 1}" for number in range(1, 13)}, 37: "spotlight-ramp",
}
UNDERSIDE = "Resolution path: a photograph of an assembled underside or of the front of a machine without its apron, with inserts or cut-outs around the part as controls."
CANNON = f"It is read on the location drawing, but outside that page's controls. {UNDERSIDE}"
SPOT = "The drill drawing shows the reflector here, but it swivels on a bracket with one screw. Resolution path: matching photographs of two unaltered machines."
# Why a position stays observed, and what would settle it.
OBSERVED = {
	**{name: f"The place is {what}. {CANNON}" for name, what in (
		("laser-home", "the pair of microswitches on the cannon's trough"), ("laser-loaded", "the tip of the switch's lever in the cannon's trough"),
		("laser-enable", "the microswitch at the turret"), ("laser-motor", "the shaft of the motor's cam plate"), ("laser-turret", "the pivot of the turret"),
	)},
	"spotlight-left": SPOT, "spotlight-right": SPOT,
	"spotlight-ramp": (
		"The location drawing shows the reflector here, but the manual says of it that its location may differ from that of the drawings (PDF 100). Resolution path: matching photographs of two unaltered machines."
	),
	"left-flipper-contact": f"The place is the pair of contact points on the flipper assembly below the board, which lies just outside the drill drawing's controls. {UNDERSIDE}",
	"aux-2": "The place is the post's round hole on the drill drawing, which lies outside that page's controls. Resolution path: a photograph of a UK machine's fitted post, or of a board's underside with the pilot holes of its bracket.",
}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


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


def sketched(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Read the parts that stay observed; ``enclosed`` tells whether the page's controls enclose them."""
	result = {}
	for name, item in seed["sketched"].items():
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "enclosed": enclosed}
	return result


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an assembly's side view on the line between two cut-outs of the bare board that it also shows.

	The side view gives how far along that line a part stands. The cut-outs named in ``slot`` have to lie within the seed's limit of the
	ones on the drill drawing, a part in ``check`` within the limit of its place on that page, and the board's controls have to enclose
	each part.
	"""
	result = {}
	for assembly, item in seed["along"].items():
		page = item["page"]
		ends = [wiring.locate(seed, objects, page, read)[0] for read in item["ends"]]
		first, last = item["side_ends"]
		slot = {}
		for board_read, drawn_read in item["slot"].items():
			slot[board_read] = round(math.dist(wiring.locate(seed, objects, page, board_read)[0], wiring.locate(seed, objects, item["slot_page"], drawn_read)[0]), 4)
			if slot[board_read] > seed["limit"]:
				raise ValueError(f"{board_read}: the slot ends {slot[board_read]} from the drawn one")
		corners = register.hull([target for _, target in register._pairs(seed, page, objects)])
		places = {}
		for name, pixel in item["parts"].items():
			share = (pixel - first) / (last - first)
			point = tuple(a + share * (b - a) for a, b in zip(*ends))
			if not 0 < share < 1 or not register.inside(point, corners):
				raise ValueError(f"{name}: it lies beyond the assembly or the controls")
			places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3)}
			if name in item.get("check", {}):
				shown, enclosed = wiring.locate(seed, objects, item["check"][name]["page"], item["check"][name]["read"])
				places[name]["check"] = {"page": item["check"][name]["page"], "offset": round(math.dist(point, shown), 4)}
				if not enclosed or math.dist(point, shown) > seed["limit"]:
					raise ValueError(f"{name}: {item['check'][name]['page']} shows it elsewhere")
		result[assembly] = {"page": page, "slot": slot, "places": places}
	return result


def deflectors(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, float]:
	"""Distance between a UK deflector's hole on the drill drawing and its outline on the overview of the assemblies."""
	result = {}
	for name in ("aux-1", "aux-3"):
		outline, enclosed = wiring.locate(seed, objects, "overview", name)
		result[name] = round(math.dist(outline, wiring.locate(seed, objects, "drill", name)[0]), 4)
		if not enclosed or result[name] > seed["limit"]:
			raise ValueError(f"{name}: the overview draws the deflector elsewhere")
	return result


def circuits(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, float]:
	"""Check that each circuit letter of the G.I. wiring drawing stands at the socket hole that is named for it."""
	names = [name for name in GI.values() if name.startswith("gi-")]
	holes = {name: wiring.locate(seed, objects, "drill", name)[0] for name in names}
	result = {}
	for name in names:
		note = seed["pages"]["wiring"]["reads"][name]["note"]
		if note != f"circuit letter {name[3].upper()}":
			raise ValueError(f"{name}: the letter reads {note!r}")
		letter = wiring.locate(seed, objects, "wiring", name)[0]
		if min(names, key=lambda other: math.dist(letter, holes[other])) != name:
			raise ValueError(f"{name}: its letter stands at another hole")
		result[name] = round(math.dist(letter, holes[name]), 4)
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {
		"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "drawn": drawn(seed, objects),
		"along": along(seed, objects), "sketched": sketched(seed, objects),
		"deflectors": deflectors(seed, objects), "circuits": circuits(seed, objects),
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], sources: list[str], text: str, status: str = "validated") -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		positions[name] = {"x": item["x"], "y": item["y"], "status": status, "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": text}

	used = lambda pages: [PAGE_SOURCES.get(page, MANUAL_SOURCE) for page in pages]
	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" if "page" in check else f"the retained table's {check['object']} stands {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [*used([item["page"], *(check["page"] for check in item["checks"] if "page" in check)]), *(TABLE_SOURCE for check in item["checks"] if "object" in check)], f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [TABLE_SOURCE, *used(check["page"] for check in item["checks"])], f"the retained table's {item['object']}; {checks}")
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}; {ONE_DRAWING}")
	for name, item in figures["along"]["trough"]["places"].items():
		ends = " and ".join(f"{offset:.3f}" for offset in figures["along"]["trough"]["slot"].values())
		add(name, item, [MANUAL_SOURCE, BOARD_SOURCE], f"{item['share']:.2f} of the way along the trough's slot on {PAGES['board']}, as the trough's side view (PDF 81) draws it; the drill drawing's slot ends {ends} from that one")
	disc = figures["along"]["machine"]["places"]["time-machine"]
	add("time-machine", disc, [MANUAL_SOURCE, BOARD_SOURCE], f"{disc['share']:.2f} of the way from the front bolt hole of the motor's bracket to the opening for the belt on {PAGES['board']}, as the assembly's side view (PDF 93) draws it; {PAGES['map']} puts the disc {disc['check']['offset']:.3f} away")
	for name, item in figures["sketched"].items():
		add(name, item, [MANUAL_SOURCE], OBSERVED[name], "observed")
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
		physical = device["physical"]
		physical["notes"] = " ".join(part for part in (physical.get("notes", ""), what, *texts) if part)
		refs = [ref for _, name in places for ref in positions[name]["sources"]]
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + refs))
	relay = devices["pinmame.output.gi", 0]
	relay["spatial"] = _spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in sorted(GI.items())])
	relay["physical"]["notes"] = " ".join([
		relay["physical"]["notes"],
		"Placements: the 37 playfield bulbs. The wiring drawing prints a circuit letter on each socket: emitters 1-14 are on circuit Y, 15-24 on circuit G and 25-37 on circuit V. Emitters 1-36 stand in holes that the bare board "
		"and the drill drawing show at the same places; emitter 37 is the spotlight on the right ramp.",
		f"Emitter 37 is observed. {OBSERVED['spotlight-ramp']}",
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
			listed.setdefault(measured["positions"][name]["text"], []).append(f"gi.relay.emitter.{number}")
	return [{"blocker": text, "placements": placements} for text, placements in listed.items()]


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	pages = {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()}
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"], "pages": pages,
		**{key: figures[key] for key in ("positions", "confirmed", "drawn", "sketched", "deflectors", "circuits")},
		"along": {name: {"locator": seed["along"][name]["locator"], "image": seed["along"][name]["image"], **figure} for name, figure in figures["along"].items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	retained = seed["retained_artifacts"]
	if "review-artifacts" in roots and check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], **seed["along"]}.items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	seed = load_json(root / REGISTER_SEED)
	directory = seed["retained_artifacts"]["directory"]
	photo = lambda image: f"{image['path'].rsplit('/', 1)[1]} SHA-256 {image['sha256']}"
	common = {"kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2026-12-25T00:00:00Z"}
	retained = f"Retained under external:pinmame-review-artifacts/{directory}: "
	return [
		{"id": BOARD_SOURCE, **common, "uri": "https://pinside.com/pinball/market/classifieds/ad/78701", "locator": "Photographs of an unused bare playfield from above, whole and its rear half, with every insert and cut-out, market ad 78701. " + retained + "; ".join(photo(seed["pages"][page]["image"]) for page in ("board", "rear")) + "."},
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2026-12-25 register of the playfield: a bare board from above, the drill drawing on PDF 109, the G.I. wiring drawing on PDF 107, the location drawing on PDF 31 and 33 and the overview of the assemblies on PDF 79, all compared with the table objects in {SPATIAL_SEED}. {seed['read_by']['method']}"},
	]

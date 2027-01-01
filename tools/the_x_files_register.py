"""Placements of Sega The X Files (1997) measured on a bare board, on the manual's drawings and on photographs.

``the-x-files-1997-register.json`` holds the pages of a playfield register (``playfield_register.py``): a scan of the bare production
board, a photograph of a second, stripped board, one of a board with its lamps and targets fitted, two undersides of complete machines,
and the manual's underside drawing and location maps. The ``-spatial.json`` seed beside it holds the objects of the retained table they
are compared with. ``-aimed-lamps.json`` holds the photographs for the two spotlights, the two domes on the file cabinet and the two
lamps of the alien's cylinder, which all stand above the playfield (``aimed_lamps.py``).

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on one board and finds it on another
or on a drawing. ``confirmed`` keeps the coordinate of a table object that a drawing or a photograph puts at the same place.
``along`` places the parts of the trough's side view between the two ends of its slot, and ``insets`` carries a part from an
assembly's own view to the drawing of the whole playfield.
"""

from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
from typing import Any

import aimed_lamps
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/sega/the-x-files-1997-spatial.json"
REGISTER_SEED = "tools/seeds/sega/the-x-files-1997-register.json"
AIMED_SEED = "tools/seeds/sega/the-x-files-1997-aimed-lamps.json"
DRIVER = "xfiles"

MANUAL_SOURCE = "manual.sega.the-x-files.1997"
TABLE_SOURCE = "vpx-table.the-x-files-hanibal-1-0"
BOARD_SOURCE = "photos.the-x-files.boards"
REGISTER_SOURCE = "register.the-x-files.2027-01-01"

PAGES = {
	"board": "the scan of the bare board", "second": "the photograph of a second, stripped board", "fitted": "the photograph of a board with its lamps and targets fitted",
	"under": "the drawing of the underside (PDF 82)", "map": "the location map (PDF 35)", "coils": "the coil map (PDF 37)",
	"flippers-a": "a photograph of the underside (ad 164821)", "flippers-b": "a photograph of the underside of another machine (ad 205776)",
}
PAGE_SOURCES = {"board": TABLE_SOURCE, "second": BOARD_SOURCE, "fitted": BOARD_SOURCE, "flippers-a": BOARD_SOURCE, "flippers-b": BOARD_SOURCE}
ONE_DRAWING = "it rests on one drawing alone"
# An assembly's view has to fit the drawing of the whole playfield this closely, in parts of the playfield.
INSET_FIT = 0.005

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
KICKER = "The place is the rear end of the trough, where the up-kicker stands under the ball."
CONTACTS = "The two contacts are the holes behind the slingshot's rubber, the rear one first."
SLING = "The place is the slot of the kicker arm."
INSERT = "The place is the middle of its insert."
LOGO = "The lamp stands under the big X."
FAN = "The lamp is one of the fan above the flippers."
SLOT = "The place is the slot of the switch's wire in the lane."
GATE = "The place is the wire gate across the ramp, which moves the switch."
EOS = "The place is the contact pair on the flipper assembly below the board."
SHOOTER = "The place is the switch at the ball's rest in the shooter lane."
CABINET = "The place is the cabinet's opening in the board."
TRAP_DOOR = "The place is the trap door's opening in the board."
VUK = "The place is the up-kicker's opening in the board."
FLASH = "The place is the flasher's own socket."
DOME = "The place is the dome on the plastic ramp, above the playfield."

# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 12): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 15): ("sensor", [("", "trough-up-kicker")], KICKER),
	("switch", 16): ("sensor", [("", "shooter-lane")], SHOOTER),
	**{("switch", address): ("sensor", [("", f"target-{address}")], "The place is the target's face.") for address in range(17, 23)},
	**{("switch", address): ("sensor", [("", f"gate-{address}")], GATE) for address in range(25, 29)},
	**{("switch", address): ("sensor", [("", f"slot-{address}")], SLOT) for address in (29, 30, 31, 33, 35, 37, 38, 57, 58, 60, 61)},
	("switch", 39): ("sensor", [("", "switch-39")], "The place is the blade of the switch in the metal trough below the shooter lane. The table's trigger stands 0.05 in front of it, over the opening through which the ball falls into that trough."),
	("switch", 40): ("sensor", [("", "trap-door")], f"{TRAP_DOOR} The switch sits on the door's bracket at the hinge."),
	("switch", 41): ("sensor", [("", "switch-41")], "The place is the blade of the switch in the plastic trough below the board. The table's trigger stands farther back in the same trough."),
	("switch", 42): ("sensor", [("", "switch-42")], "The place is the blade of the switch in the metal trough under the trap door. The table's trigger stands 0.03 to the right of it, where the ball leaves that trough."),
	**{("switch", address): ("sensor", [("", "cabinet")], f"{CABINET} The switch is a slotted opto at the cabinet's lift below the board.") for address in (43, 44, 45)},
	("switch", 46): ("sensor", [("", "magnet")], "The place is halfway between the openings of the transmitter and the receiver, on either side of the magnet."),
	("switch", 47): ("sensor", [("", "cabinet-beam")], "The place is halfway between the openings of the transmitter and the receiver, in front of the cabinet."),
	("switch", 48): ("sensor", [("", "vuk")], VUK),
	("switch", 49): ("sensor", [("", "bumper-top")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 59): ("sensor", [(".1", "left-sling-upper"), (".2", "left-sling-lower")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "right-sling-upper"), (".2", "right-sling-lower")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-eos")], EOS),
	("switch", 83): ("sensor", [("", "left-eos")], EOS),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], KICKER),
	("solenoid", 2): ("effect", [("", "shooter-lane")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "vuk")], VUK),
	("solenoid", 9): ("effect", [("", "bumper-top")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 12): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 13): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 14): ("effect", [("", "magnet")], "The magnet stands halfway between the two openings of the magnet opto; one bracket carries all three."),
	("solenoid", 17): ("effect", [("", "trap-door")], TRAP_DOOR),
	("solenoid", 18): ("effect", [("", "coil-18")], "The place is the coil on the left ramp, under the diverter's cover. The table's flap turns 0.03 to the right of it."),
	("solenoid", 19): ("effect", [("", "orbit-diverter")], "The place is the hole of the deflector's shaft."),
	("solenoid", 21): ("effect", [("", "cabinet")], f"{CABINET} The motor and its lift stand below it."),
	("solenoid", 22): ("emitter", [(".1", "flash-22-left"), (".2", "flash-22-right")], f"{FLASH} The left one comes first."),
	("solenoid", 23): ("emitter", [("", "flash-23")], "The place is the bulb's socket on the trough under the trap door."),
	("solenoid", 25): ("emitter", [("", "flash-25")], FLASH),
	("solenoid", 26): ("emitter", [(".1", "flash-26-left"), (".2", "flash-26-right")], f"{FLASH} The first stands under the red insert between the bumpers."),
	("solenoid", 27): ("emitter", [(".1", "dome-27-rear"), (".2", "dome-27-front")], f"{DOME} The rear one comes first."),
	("solenoid", 28): ("emitter", [(".1", "flash-28-rear"), (".2", "flash-28-front")], f"{FLASH} The rear one comes first."),
	("solenoid", 29): ("emitter", [("", "flash-29")], FLASH),
	("solenoid", 30): ("emitter", [("", "dome-30")], DOME),
	("solenoid", 31): ("emitter", [("", "dome-31")], DOME),
	("solenoid", 32): ("emitter", [("", "flash-32")], FLASH),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], LOGO) for address in (*range(1, 9), 48)},
	**{("lamp", address): ("emitter", [("", f"l{address}")], FAN) for address in (57, 58, 59, 61, 62, 63)},
	("lamp", 60): ("emitter", [("", "l60")], f"{FAN} The printed number 8 of the underside drawing covers its socket there."),
	**{("lamp", address): ("emitter", [("", f"l{address}")], INSERT) for address in (*range(9, 48), 49, 50, 51, 64, 71)},
	("lamp", 52): ("emitter", [("", "bumper-top")], BUMPER),
	("lamp", 53): ("emitter", [("", "bumper-bottom")], BUMPER),
	("lamp", 54): ("emitter", [("", "bumper-right")], BUMPER),
}
AIMED = (55, 56, 66, 68, 73, 74)
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of an assembly's side view on the line between the two ends of its slot in the bare board.

	The side view gives how far along that line a part stands. Each end has to lie within the seed's limit of the same end on the
	underside drawing, and a part in ``check`` within the limit of its place there.
	"""
	result = {}
	for assembly, item in seed["along"].items():
		ends = [wiring.locate(seed, objects, item["page"], read)[0] for read in item["ends"]]
		first, last = item["side_ends"]
		slot = {}
		for board_read, drawn_read in item["slot"].items():
			slot[board_read] = round(math.dist(wiring.locate(seed, objects, item["page"], board_read)[0], wiring.locate(seed, objects, item["slot_page"], drawn_read)[0]), 4)
			if slot[board_read] > seed["limit"]:
				raise ValueError(f"{board_read}: the slot ends {slot[board_read]} from the drawn one")
		places = {}
		for name, pixel in item["parts"].items():
			share = (pixel - first) / (last - first)
			if not 0 < share < 1:
				raise ValueError(f"{name}: it lies beyond the assembly")
			point = tuple(a + share * (b - a) for a, b in zip(*ends))
			places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3)}
			if name in item["check"]:
				check = item["check"][name]
				shown, enclosed = wiring.locate(seed, objects, check["page"], check["read"])
				places[name]["check"] = {"page": check["page"], "offset": round(math.dist(point, shown), 4)}
				if not enclosed or places[name]["check"]["offset"] > seed["limit"]:
					raise ValueError(f"{name}: {check['page']} shows it elsewhere")
		result[assembly] = {"page": item["page"], "slot": slot, "places": places}
	return result


def insets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Carry a part from an assembly's own view to a page that shows the whole playfield with the same assembly.

	A similarity through three or more shared points does it; ``mirrored`` is for a view from the other side. Both are pages of one
	manual, so they count as one drawing. ``seen`` names a photograph that has to show the part within the seed's limit, ``agrees``
	another page of the manual, and ``hangs`` a photograph whose offset is only stated, because the part hangs far below the board.
	"""
	result = {}
	for name, item in seed["insets"].items():
		view = (lambda pixel: complex(pixel[0], -pixel[1])) if item["mirrored"] else (lambda pixel: complex(*pixel))
		pairs = [(view(corner["pixel"]), complex(*corner["on_page"])) for corner in item["corners"]]
		if len(pairs) < 3:
			raise ValueError(f"{name}: a similarity needs three shared points to be checked")
		middle = sum(a for a, _ in pairs) / len(pairs), sum(b for _, b in pairs) / len(pairs)
		turn = sum((b - middle[1]) * (a - middle[0]).conjugate() for a, b in pairs) / sum(abs(a - middle[0]) ** 2 for a, _ in pairs)
		carry = lambda value: middle[1] + turn * (value - middle[0])
		controls = register._pairs(seed, item["page"], objects)
		matrix = register.homography(controls)
		on_board = lambda value: register.project(matrix, (value.real, value.imag))
		off = max(math.dist(on_board(carry(a)), on_board(b)) for a, b in pairs)
		point = on_board(carry(view(item["part"])))
		if off > INSET_FIT or not register.inside(point, register.hull([target for _, target in controls])):
			raise ValueError(f"{name}: the view does not fit the page ({off:.4f}), or the controls do not enclose the part")
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "view_off": round(off, 4)}
		for kind in ("seen", "agrees", "hangs"):
			if kind in item:
				shown, enclosed = wiring.locate(seed, objects, item[kind]["page"], item[kind]["read"])
				result[name][kind] = {"page": item[kind]["page"], "offset": round(math.dist(point, shown), 4)}
				if kind != "hangs" and (not enclosed or result[name][kind]["offset"] > seed["limit"]):
					raise ValueError(f"{name}: {item[kind]['page']} shows it elsewhere")
		if "seen" in item and not seed["pages"][item["seen"]["page"]].get("photograph"):
			raise ValueError(f"{name}: only a photograph can check the manual")
	return result


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	between = {name: {"x": round(sum(pages["positions"][end]["x"] for end in ends) / 2, 4), "y": round(sum(pages["positions"][end]["y"] for end in ends) / 2, 4), "between": ends} for name, ends in seed["midpoints"].items()}
	figures = {"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "midpoints": between, "along": along(seed, objects), "insets": insets(seed, objects)}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], sources: list[str], text: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		positions[name] = {"x": item["x"], "y": item["y"], "status": "validated", "sources": list(dict.fromkeys([*sources, REGISTER_SOURCE])), "text": text}

	used = lambda pages: [PAGE_SOURCES.get(page, MANUAL_SOURCE) for page in pages]
	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, used([item["page"], *(check["page"] for check in item["checks"])]), f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [TABLE_SOURCE, *used(check["page"] for check in item["checks"])], f"{item['object'].split(' ', 1)[1]} of Hanibal's table; {checks}")
	for name, item in figures["midpoints"].items():
		ends = [figures["positions"][end] for end in item["between"]]
		add(name, item, [ref for end in item["between"] for ref in positions[end]["sources"] if ref != REGISTER_SOURCE], f"between ({ends[0]['x']}, {ends[0]['y']}) and ({ends[1]['x']}, {ends[1]['y']}), both measured on {PAGES['board']} and on {PAGES['second']}")
	trough = figures["along"]["trough"]
	slot = " and ".join(f"{offset:.3f}" for offset in trough["slot"].values())
	for name, item in trough["places"].items():
		check = f"; that drawing puts the up-kicker {item['check']['offset']:.3f} away" if "check" in item else ""
		add(name, item, [MANUAL_SOURCE, TABLE_SOURCE], f"{item['share']:.2f} of the way from the front to the rear end of the trough's slot on {PAGES['board']}, as the assembly's side view (PDF 85) draws it; {PAGES['under']} ends the slot {slot} from there{check}")
	for name, item in figures["insets"].items():
		page = seed["insets"][name]["pdf_page"]
		text = f"carried from the assembly's own view (PDF {page}) to {PAGES[item['page']]}, which it fits within {item['view_off']:.3f}"
		sources = [MANUAL_SOURCE]
		if "agrees" in item:
			text += f"; {PAGES[item['agrees']['page']]} puts it {item['agrees']['offset']:.3f} away"
		if "seen" in item:
			text += f"; {PAGES[item['seen']['page']]} puts it {item['seen']['offset']:.3f} away"
			sources.append(BOARD_SOURCE)
		else:
			text += f"; {ONE_DRAWING}"
		if "hangs" in item:
			text += f". {PAGES[item['hangs']['page']].capitalize()} shows it {item['hangs']['offset']:.3f} away, farther out to the right, as it must for a part that hangs below the board near the picture's edge; that proves nothing more exact"
			sources.append(BOARD_SOURCE)
		add(name, item, sources, text)
	ends = {end for item in figures["midpoints"].values() for end in item["between"]}
	emitters = gi_emitters(figures["positions"])
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(emitters) | ends
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions, "aimed_lamps": aimed_lamps.measure(AIMED_SEED, root)}


def gi_emitters(positions: dict[str, dict[str, Any]]) -> list[str]:
	"""The sockets of the general illumination, from the rear to the front of the board."""
	return sorted((name for name in positions if name.startswith("gi-")), key=lambda name: (positions[name]["y"], positions[name]["x"]))


def placement(identifier: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": position["status"], "source_refs": list(position["sources"])}}


def _spatial(placements: list[dict[str, Any]]) -> dict[str, Any]:
	return {"status": "validated", "placements": placements}


def _add_refs(device: dict[str, Any], refs: list[str]) -> None:
	device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + refs))


def apply(definition: dict[str, Any], measured: dict[str, Any], root: Path = ROOT) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN``, the G.I. relay and the lamps above the board."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		device["spatial"] = _spatial([placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places])
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[name]['text'].rstrip('.')}." for index, (_, name) in enumerate(places, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"].get("notes", ""), what, *texts) if part)
		_add_refs(device, [ref for _, name in places for ref in positions[name]["sources"]])
	relay = devices["pinmame.output.gi", 0]
	emitters = gi_emitters(measured["figures"]["positions"])
	relay["spatial"] = _spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in enumerate(emitters, start=1)])
	largest = max(check["offset"] for name in emitters for check in measured["figures"]["positions"][name]["checks"])
	relay["physical"]["notes"] += (
		f" Placements: the {len(emitters)} sockets on the playfield, numbered from the rear to the front. Each is a round hole of the bare board in which {PAGES['under']} draws a socket "
		f"or a photograph shows a bulb; the other pages put them up to {largest:.3f} away. No source says which socket is on which of the four circuits, and one relay switches them all."
	)
	_add_refs(relay, [ref for name in emitters for ref in positions[name]["sources"]])
	seed = load_json(root / AIMED_SEED)
	found = aimed_lamps.places(AIMED_SEED, root)
	lamps = [devices[GROUPS["lamp"], address] for address in AIMED]
	if {f"{lamp['id']}.emitter" for lamp in lamps} != set(found):
		raise ValueError("the seed of the lamps above the board names other lamps")
	for lamp in lamps:
		identifier = f"{lamp['id']}.emitter"
		item = found[identifier]
		lamp["spatial"] = {"status": item["status"], "placements": [placement(identifier, "emitter", {"x": item["x"], "y": item["y"], "status": item["status"], "sources": [seed["source"]["id"]]})]}
		lamp["physical"]["notes"] = " ".join(part for part in (lamp["physical"].get("notes", ""), item["text"]) if part)
		_add_refs(lamp, [seed["source"]["id"]])


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed = load_json(root / REGISTER_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "table_objects": SPATIAL_SEED, "table_objects_sha256": sha256(root / SPATIAL_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "midpoints")},
		**{kind: {name: {"locator": seed[kind][name]["locator"], "image": seed[kind][name]["image"], **figure} for name, figure in figures[kind].items()} for kind in ("along", "insets")},
		"gi_emitters": {str(number): name for number, name in enumerate(gi_emitters(figures["positions"]), start=1)},
		"aimed_lamps": {"seed": {"path": AIMED_SEED, "sha256": sha256(root / AIMED_SEED)}, **measured["aimed_lamps"]},
	}


def _pictures(root: Path) -> dict[str, dict[str, Any]]:
	"""Every picture that a seed here names."""
	seed, aimed = (load_json(root / path) for path in (REGISTER_SEED, AIMED_SEED))
	return {name: item["image"] for group in (seed["pages"], seed["along"], seed["insets"], aimed["photos"]) for name, item in group.items()}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the table against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	retained = load_json(root / REGISTER_SEED)["retained_artifacts"]
	if "review-artifacts" in roots and check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	tables = {name: {"root": "vpx-sources", **table} for name, table in load_json(root / SPATIAL_SEED)["tables"].items()}
	for key, image in {**_pictures(root), **tables}.items():
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: file absent or changed: {image['path']}")


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	seed = load_json(root / REGISTER_SEED)
	directory = seed["retained_artifacts"]["directory"]
	photos = "; ".join(f"{page['locator'].rstrip('.')}, {page['image']['path'].rsplit('/', 1)[1]} SHA-256 {page['image']['sha256']}" for page in seed["pages"].values() if page.get("photograph"))
	return [
		{
			"id": BOARD_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed", "acquired_at": "2027-01-01T00:00:00Z",
			"uri": "https://pinside.com/pinball/forum/topic/x-files-challenge-restore/page/2",
			"locator": f"Photographs of playfields from Pinside's restoration topic, its topic thoughts-and-rules-to-x-files and two market ads. Retained under external:pinmame-review-artifacts/{directory}, whose sources.json gives the page of each: {photos}.",
		},
		aimed_lamps.source(AIMED_SEED, root),
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2027-01-01 register of the playfield: a scan of the bare board, photographs of a stripped and of a fitted board and of two undersides, the underside drawing on PDF 82, the location maps on PDF 35 to 37 and the assembly views on PDF 85, 93, 96 and 97, compared with the objects of the table in {SPATIAL_SEED}. {seed['read_by']['method']}"},
	]

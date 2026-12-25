"""Placements of Stern Terminator 3: Rise of the Machines (2003) measured on a bare board and on the manual's drawings.

``terminator-3-rise-of-the-machines-2003-register.json`` holds the pages of a playfield register (``playfield_register.py``): the
retained table's playfield picture, a photograph of the underside of a bare board, the drill drawing, the G.I. wiring drawing whose
sockets ``wiring_drawing.py`` computes from the PDF, and the switch and coil location drawings. The ``-spatial.json`` seed beside it
holds the table objects they are compared with.

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on the board and finds it on a
drawing. ``confirmed`` keeps the coordinate of a table object that the board or a drawing puts at the same place. ``drawn`` and
``along`` hold the parts that rest on the manual's drawings alone. ``sketched`` holds parts that stay observed.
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
SPATIAL_SEED = "tools/seeds/stern/terminator-3-rise-of-the-machines-2003-spatial.json"
REGISTER_SEED = "tools/seeds/stern/terminator-3-rise-of-the-machines-2003-register.json"
DRIVER = "term3"

MANUAL_SOURCE = "manual.stern.terminator-3-rise-of-the-machines.2003"
TABLE_SOURCE = "vpx-table.terminator-3-hanibal-1-5"
BOARD_SOURCE = "photos.terminator-3.bare-playfield"
MACHINE_SOURCE = "photos.terminator-3.machines"
REGISTER_SOURCE = "register.terminator-3.2026-12-25"

PAGES = {
	"underside": "the photograph of a bare board's underside", "drill": "the drill drawing (PDF 123)", "wiring": "the G.I. wiring drawing (PDF 121)",
	"assemblies": "the G.I. wiring drawing (PDF 121)", "switch-map": "the switch location drawing (PDF 31)", "coil-map": "the coil location drawing (PDF 33)",
}
PAGE_SOURCES = {"underside": BOARD_SOURCE}
ONE_DRAWING = "it rests on one drawing alone"

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
TROUGH = "The place is the roller of the microswitch under the ball channel."
HOLE = "The place is the hole over the up-kicker, in which the ball stands."
CONTACTS = "The two contacts are the square holes behind the slingshot's rubber, the upper one first."
SLING = "The place is the rubber that the kicker arm strikes."
INSERT = "The place is the middle of its insert."
DROP = "The place is the drop target."
SHOOTER = "The place is in the slot of the switch's lever in the shooter lane."
LOCKUP = "The place is the body of the microswitch on the cannon trough. The table has one kicker for the whole lockup, which stands beside the trough."
VUK = "The place is the round opening in which the ball stands."
UK_DEFLECTOR = (
	"It is the UK ball deflector, which rises through the board before the outlane. It is not the adjustable outlane post, a fixed post with a rubber that every machine has and that stands in one of three holes behind it. The bare board "
	"carries the four pilot holes of the deflector's bracket 535-6857-02, and the place is where their diagonals cross, beside the middle pilot hole. No fitted deflector is on a photograph."
)
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 10): ("sensor", [("", "target-10")], ""),
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-up-kicker")], HOLE),
	("switch", 15): ("sensor", [("", "trough-up-kicker")], f"{HOLE} Its beam runs above that of switch 14."),
	("switch", 16): ("sensor", [("", "shooter-slot")], SHOOTER),
	**{("switch", address): ("sensor", [("", f"plate-{address}")], "") for address in range(17, 23)},
	("switch", 23): ("sensor", [("", "target-23")], ""),
	("switch", 25): ("sensor", [("", "drop-25")], DROP),
	**{("switch", address): ("sensor", [("", f"slot-{address}")], "") for address in (24, 28, 29, 37, 38, 39, 46, 57, 58, 60, 61)},
	("switch", 30): ("sensor", [("", "left-ramp-gate")], "The place is the gate across the end of the ramp."),
	("switch", 31): ("sensor", [("", "t-x-gate")], "The place is the lever of the gate across the lane into the cannon trough."),
	("switch", 32): ("sensor", [("", "right-ramp-switch")], "The place is the switch's lever at the end of the ramp. The table's trigger stands about 0.06 to the left, on the ramp's other leg."),
	("switch", 33): ("sensor", [("", "lockup-1")], "The place is the middle between the two opto boards, across the ball channel of the cannon trough."),
	("switch", 34): ("sensor", [("", "lockup-2")], LOCKUP),
	("switch", 35): ("sensor", [("", "lockup-3")], LOCKUP),
	("switch", 36): ("sensor", [("", "vuk")], VUK),
	("switch", 40): ("sensor", [("", "center-ramp-gate")], "The place is the gate across the ramp's lane."),
	("switch", 49): ("sensor", [("", "bumper-left")], BUMPER),
	("switch", 50): ("sensor", [("", "bumper-right")], BUMPER),
	("switch", 51): ("sensor", [("", "bumper-bottom")], BUMPER),
	("switch", 59): ("sensor", [(".1", "left-sling-upper"), (".2", "left-sling-lower")], CONTACTS),
	("switch", 62): ("sensor", [(".1", "right-sling-upper"), (".2", "right-sling-lower")], CONTACTS),
	("switch", 81): ("sensor", [("", "right-flipper-contact")], ""),
	("switch", 83): ("sensor", [("", "left-flipper-contact")], ""),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], HOLE),
	("solenoid", 2): ("effect", [("", "shooter-slot")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 3): ("effect", [("", "drop-25")], DROP),
	("solenoid", 8): ("effect", [("", "drop-25")], DROP),
	("solenoid", 9): ("effect", [("", "bumper-left")], BUMPER),
	("solenoid", 10): ("effect", [("", "bumper-right")], BUMPER),
	("solenoid", 11): ("effect", [("", "bumper-bottom")], BUMPER),
	("solenoid", 12): ("effect", [("", "kickback")], "The place is the tip of the kicker's plunger. The table's plunger object stands about 0.03 further towards the player."),
	("solenoid", 13): ("effect", [("", "vuk")], VUK),
	("solenoid", 14): ("effect", [("", "t-x-vuk")], "The place is the up-kicker's plunger at the right end of the cannon trough. The table's kicker, about 0.12 away, stands at the trough's other end."),
	("solenoid", 17): ("effect", [("", "left-slingshot")], SLING),
	("solenoid", 18): ("effect", [("", "right-slingshot")], SLING),
	("solenoid", 22): ("effect", [("", "post-22")], ""),
	("solenoid", 23): ("effect", [("", "post-23")], ""),
	("solenoid", 26): ("emitter", [(".1", "dome-26-rear"), (".2", "dome-26-front")], "The places are the two blue domes at the T-X figure, the rear one first."),
	("solenoid", 29): ("emitter", [("", "l61")], "The coil location drawing prints 29 on the arrow insert of lamp 61, and a photograph of a complete machine's underside shows a second, orange-wired bayonet socket below that insert beside the lamp's own. The place is the middle of the insert."),
	("solenoid", 31): ("emitter", [(".1", "dome-31-left"), (".2", "dome-31-right")], "The places are the two domes, the left one first."),
	("solenoid", 32): ("emitter", [(".1", "dome-32-left"), (".2", "dome-32-right")], "The places are the two domes, the left one first."),
	("solenoid", 33): ("effect", [("", "aux-1")], UK_DEFLECTOR),
	("solenoid", 34): ("effect", [("", "aux-2")], "It is the UK center post between the flippers, and the place is its pilot hole. No fitted post is on a photograph."),
	("solenoid", 35): ("effect", [("", "aux-3")], UK_DEFLECTOR),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
	**{("lamp", address): ("emitter", [("", f"l{address}")], INSERT) for address in (*range(1, 53), *range(55, 63), *range(72, 79), 80)},
}
# Emitter number -> position. A number up to 43 keeps the table light it was published for, where that light stands at a socket. The
# table's other lights stand at none, so their numbers are retired. 44 and up are the sockets the table lacks. In ``gi-y1`` the letter
# is the circuit that the wiring drawing prints on the socket.
GI = {
	1: "bumper-left", 2: "bumper-right", 3: "bumper-bottom", 4: "gi-y2", 6: "gi-y10", 7: "gi-y12", 8: "gi-y13", 10: "gi-y14", 11: "gi-y1", 12: "gi-y15",
	13: "gi-v18", 14: "gi-v15", 15: "gi-v7", 16: "gi-v5", 17: "gi-y3", 19: "gi-v6", 20: "gi-v4", 21: "gi-v3", 22: "gi-v2", 23: "gi-v1", 24: "gi-v10",
	25: "gi-v11", 26: "gi-v12", 27: "gi-y4", 28: "gi-v13", 30: "gi-y9", 32: "gi-v8", 34: "gi-v9",
	44: "gi-y5", 45: "gi-y6", 46: "gi-y7", 47: "gi-y8", 48: "gi-y11", 49: "gi-y16", 50: "gi-y17", 51: "gi-y18", 52: "gi-v14", 53: "gi-v16",
	54: "left-reflector", 55: "right-reflector", **{number + 55: f"bulb-{number}" for number in range(1, 11)},
}
SWIVEL = "The switch location drawing shows the reflector here, but it swivels on its bracket. Resolution path: a Stern drawing or bulletin that gives its aim, or matching photographs of two unaltered machines."
STRIP = "Only the location drawings show the ten bulbs of the back panel's light board. Resolution path: a photograph of the panel, bare or on a machine, that shows the bulbs and the panel's ends."
# Why a position stays observed, and what would settle it.
OBSERVED = {
	"left-reflector": SWIVEL, "right-reflector": SWIVEL, **{f"bulb-{number}": STRIP for number in range(1, 11)},
	"right-flipper-contact": (
		"The G.I. wiring drawing shows the pair of contact points on the flipper assembly below the board, but outside that page's controls. Resolution path: a photograph of an assembled underside whose controls enclose the flippers."
	),
	"left-flipper-contact": (
		"The place is the flipper's shaft, not the contact: a text box hides that part of the left assembly on the G.I. wiring drawing. Resolution path: a photograph of an assembled underside whose controls enclose the flippers."
	),
}
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}
EXTRA_SOURCES = {("solenoid", 29): [MACHINE_SOURCE]}
# A device that no source of a socket places, with the reason and what would place it.
WITHHELD = {
	("lamp", 64): (
		"No placement is given. The retained table's Lights l64 and l64a show no bulb mesh, so they mark no socket, and the toy primitives LED8 and LED9 beside them belong to its own model of the head. The assembly page shows the bulb in the head, but not "
		"where over the board it stands. Resolution path: photographs of the head from two sides that also show the inserts around it."
	),
	("lamp", 71): (
		"No placement is given. The retained table's Light l71 shows no bulb mesh, so it marks no socket, and the toy primitive LED7 beside it belongs to its own model of the head. Photographs show the LED in the head's eye on the viewer's right, but no drawing "
		"gives where over the board it stands. Resolution path: photographs of the head from two sides that also show the inserts around it."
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


def sketched(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Read the parts that stay observed; ``enclosed`` tells whether the page's controls enclose them."""
	result = {}
	for name, item in seed["sketched"].items():
		point, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		result[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "page": item["page"], "enclosed": enclosed}
	return result


def along(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Place the parts of the trough's side view on the axis of the slot that the drill drawing shows.

	The side view gives how far along the slot a part stands. The slot's ends on the bare board have to lie within the seed's limit of
	the drawn ones, and the controls have to enclose each part.
	"""
	result = {}
	for assembly, item in seed["along"].items():
		page = item["page"]
		ends = [wiring.locate(seed, objects, page, read)[0] for read in item["ends"]]
		first, last = item["side_ends"]
		slot = {}
		for board_read, drawn_read in item["slot"].items():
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
		what = lambda page: "the socket" if page == "wiring" else "it"
		checks = "; ".join(f"{PAGES[check['page']]} puts {what(check['page'])} {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, used([item["page"], *(check["page"] for check in item["checks"])]), f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [TABLE_SOURCE, *used(check["page"] for check in item["checks"])], f"the retained table's {item['object']}; {checks}")
	for name, item in figures["drawn"].items():
		add(name, item, [MANUAL_SOURCE], f"measured on {PAGES[item['page']]}; {ONE_DRAWING}")
	trough = figures["along"]["trough"]
	for name, item in trough["places"].items():
		ends = " and ".join(f"{offset:.3f}" for offset in trough["slot"].values())
		add(name, item, [MANUAL_SOURCE, BOARD_SOURCE], f"{item['share']:.2f} of the way along the trough's slot on {PAGES[trough['page']]}, as the trough's side view (PDF 97) draws it; it rests on the manual alone. The slot cut in the bare board ends {ends} from the drawn one")
	for name, item in figures["sketched"].items():
		add(name, item, [MANUAL_SOURCE, *([MACHINE_SOURCE] if name.endswith("reflector") else [])], OBSERVED[name], "observed")
	add("left-flipper-contact", positions["left-flipper"], [TABLE_SOURCE], OBSERVED["left-flipper-contact"], "observed")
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


def _numbers(prefix: str) -> str:
	return ", ".join(str(number) for number, name in sorted(GI.items()) if name.startswith(prefix))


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
		refs = [*(ref for _, name in places for ref in positions[name]["sources"]), *EXTRA_SOURCES.get((category, address), [])]
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + refs))
	for (category, address), text in WITHHELD.items():
		device = devices[GROUPS[category], address]
		device["physical"]["notes"] = f"{device['physical']['notes']} {text}"
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [TABLE_SOURCE, MACHINE_SOURCE]))
	relay = devices["pinmame.output.gi", 0]
	relay["spatial"] = _spatial([placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in sorted(GI.items())])
	relay["physical"]["notes"] = " ".join([
		relay["physical"]["notes"],
		f"Placements: the 40 playfield bulbs and the ten of the back panel. The wiring drawing prints a circuit letter on each socket: emitters {_numbers('gi-y')} are on circuit Y, {_numbers('gi-v')} and the bumpers 1-3 on circuit V, "
		"and the left and right reflector (54, 55) and the back panel from left to right (56-65) on circuit B. The table's other lights stand at no socket; their numbers are retired.",
		f"Emitters 54 and 55 are observed. {SWIVEL}", f"Emitters 56-65 are observed. {STRIP}",
	])
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))


def blockers(definition: dict[str, Any], measured: dict[str, Any]) -> list[dict[str, Any]]:
	"""One entry per reason that keeps placements observed or missing."""
	listed: dict[str, list[str]] = {}
	devices = {(item["binding"]["group"], item["binding"]["device"]): item["id"] for item in definition["inputs"] + definition["outputs"]}
	for (category, address), (role, places, _) in PLAN.items():
		for suffix, name in places:
			if measured["positions"][name]["status"] == "observed":
				listed.setdefault(measured["positions"][name]["text"], []).append(f"{devices[GROUPS[category], address]}.{role}{suffix}")
	for number, name in sorted(GI.items()):
		if measured["positions"][name]["status"] == "observed":
			listed.setdefault(measured["positions"][name]["text"], []).append(f"gi.relay.emitter.{number}")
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
		**{key: figures[key] for key in ("positions", "confirmed", "drawn", "sketched")},
		"along": {name: {"locator": seed["along"][name]["locator"], "image": seed["along"][name]["image"], **figure} for name, figure in figures["along"].items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the drawing's points against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	retained = seed["retained_artifacts"]
	if "review-artifacts" in roots and check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
		raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	pictures = {**seed["pages"], **seed["along"], **{f"machine {index}": {"image": image} for index, image in enumerate(seed["machines"], start=1)}}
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
	return [
		{"id": BOARD_SOURCE, **common, "uri": "https://pinside.com/pinball/market/classifieds/ad/89334", "locator": "Photograph of the underside of a bare playfield with every hole, slot and insert opening, market ad 89334. " + retained + photo(seed["pages"]["underside"]["image"]) + "."},
		{"id": MACHINE_SOURCE, **common, "uri": "https://pinside.com/pinball/market/classifieds/ad/37898", "locator": "Rear and middle of an assembled playfield's underside and its rear half from above with both heads and reflectors (market ad 37898), and the lit eye of the T-850 head (market ad 41284). " + retained + "; ".join(photo(item) for item in seed["machines"]) + "."},
		{"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED), "locator": f"2026-12-25 register of the playfield: the underside of a bare board, the drill drawing on PDF 123, the sockets of the G.I. wiring drawing on PDF 121 computed from its paths (tools/wiring_drawing.py), and the switch and coil location drawings on PDF 31 and 33, all compared with the table objects in {SPATIAL_SEED}. {seed['read_by']['method']} {seed['read_by']['verification']}"},
	]

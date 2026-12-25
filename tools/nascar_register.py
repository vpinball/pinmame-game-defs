"""Placements of Stern NASCAR (2005) measured on a bare board, the manual's drawings and photographs.

``nascar-2005-register.json`` holds the pages of a playfield register (``playfield_register.py``): the retained table's playfield
picture, a flat scan of a bare production board, the wiring drawing whose points ``wiring_drawing.py`` computes from the PDF, a
render of the same page, the switch and coil location drawings and a photograph of the garage. ``nascar-2005-cameras.json`` holds
three photographs of two machines (``photo_cameras.py``) that show the upright back panel.

``PLAN`` names the measured position of every device placed here. ``positions`` measures a part on the board and finds it on a
drawing. ``confirmed`` keeps the coordinate of a table object that the board, a drawing or the photograph puts at the same place.
``drawn`` and ``trough`` hold the parts that rest on the manual's drawings alone, and ``panel`` the bulbs of the back panel.
"""

from __future__ import annotations

import hashlib
import itertools
import math
import os
from pathlib import Path
from typing import Any

import photo_cameras as cameras
import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/nascar-2005-spatial.json"
REGISTER_SEED = "tools/seeds/stern/nascar-2005-register.json"
CAMERA_SEED = "tools/seeds/stern/nascar-2005-cameras.json"
DRIVER = "nascar"

MANUAL_SOURCE = "manual.stern.nascar.2005"
TABLE_SOURCE = "vpx-table.nascar-zedonius-1-01"
SCRIPT_SOURCE = "vpx-script.nascar-zedonius-1-01"
BOARD_SOURCE = "scan.nascar.bare-playfield"
PHOTO_SOURCE = "photos.nascar.pinside"
DEALER_SOURCE = "photo.grand-prix.uk-dealer"
REGISTER_SOURCE = "register.nascar.2026-12-24"

PAGES = {
	"board": "the scan of a bare board", "wiring": "the wiring drawing (PDF 136)", "underside": "the bottom view (PDF 136)",
	"switch-map": "the switch location drawing (PDF 85)", "coil-map": "the coil location drawing (PDF 9)", "garage": "a photograph of the garage from above",
}
PAGE_SOURCES = {"board": BOARD_SOURCE, "garage": PHOTO_SOURCE}
ONE_DRAWING = "it rests on one drawing alone"

BUMPER = "The place is the bumper's centre."
FLIPPER = "The place is the flipper's shaft."
CONTACT = "The place is the pair of contact points on the flipper assembly below the board."
OPTO = "The place is the middle between the opto's two halves."
TROUGH = "The place is the roller of the microswitch under the ball channel."
SCOOP = "The place is the test car that the coil moves."
SLINGSHOT = "The place is the rubber that the kicker arm strikes."
MAGNET = "The place is the coil under the race track."
HOLE = "The place is the hole over the up-kicker, in which the ball stands. The table's BallRelease, about 0.03 away, only marks where its script releases the ball."
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 11): ("sensor", [("", "trough-1")], TROUGH),
	("switch", 12): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 13): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 14): ("sensor", [("", "trough-up-kicker")], HOLE),
	("switch", 15): ("sensor", [("", "trough-up-kicker")], f"{HOLE} Its beam runs above that of switch 14."),
	("switch", 16): ("sensor", [("", "shooter-ball")], "The place is that of the ball resting on the switch's lever, against the tip of the shooter."),
	("switch", 20): ("sensor", [("", "motor")], "The place is the wheel whose position the opto reads."),
	("switch", 21): ("sensor", [("", "left-ramp-opto")], OPTO),
	("switch", 30): ("sensor", [("", "track-exit-popper")], "The switch stands beside the popper's coil below the board (PDF 103), so it shares the place of the popper."),
	("switch", 34): ("sensor", [("", "switch-34")], "The place is the opto bracket between the two coils."),
	("switch", 35): ("sensor", [("", "switch-35")], OPTO),
	("switch", 36): ("sensor", [(".1", "left-garage-target"), (".2", "right-garage-target")], "Left target first."),
	("switch", 37): ("sensor", [("", "switch-37")], "The place is the opto bracket at the entry of the lower accelerator."),
	("switch", 39): ("sensor", [("", "test-car")], "The switch closes when the car's bracket is down, so it shares the place of the car."),
	("switch", 47): ("sensor", [("", "switch-47")], OPTO),
	("switch", 48): ("sensor", [("", "switch-48")], "The place is the opto bracket at the entry of the upper accelerator."),
	("switch", 49): ("sensor", [("", "left-bumper")], BUMPER),
	("switch", 51): ("sensor", [("", "bottom-bumper")], BUMPER),
	("switch", 81): ("sensor", [("", "right-flipper-contact")], CONTACT),
	("switch", 83): ("sensor", [("", "left-flipper-contact")], CONTACT),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], HOLE),
	("solenoid", 2): ("effect", [("", "shooter-ball")], "The coil strikes the ball that rests on shooter-lane switch 16, so the place is that switch."),
	("solenoid", 4): ("effect", [("", "motor")], "The place is the wheel that the motor turns."),
	("solenoid", 5): ("effect", [("", "test-car")], SCOOP),
	("solenoid", 7): ("effect", [("", "track-exit-popper")], ""),
	("solenoid", 12): ("effect", [("", "drop-target-bank")], "The place is the middle one of the three targets the coil resets."),
	("solenoid", 13): ("effect", [("", "right-ramp-diverter")], "The place is the middle of the flap on the ramp."),
	("solenoid", 14): ("effect", [("", "test-car")], SCOOP),
	("solenoid", 17): ("effect", [("", "left-slingshot")], SLINGSHOT),
	("solenoid", 18): ("effect", [("", "right-slingshot")], SLINGSHOT),
	("solenoid", 20): ("effect", [("", "upper-magnet")], MAGNET),
	("solenoid", 21): ("effect", [("", "right-track-diverter")], "The place is the diverter's shaft."),
	("solenoid", 22): ("effect", [("", "left-track-diverter")], "The place is the diverter's shaft."),
	("solenoid", 25): ("effect", [("", "lower-magnet-right")], MAGNET),
	("solenoid", 26): ("effect", [("", "lower-magnet-left")], MAGNET),
	("solenoid", 29): ("effect", [("", "midway-sign")], "The place is the sign that the coil swings."),
	("solenoid", 30): ("emitter", [("", "left-dome"), (".2", "left-spinner-insert"), (".3", "left-middle-insert")], "The dome above the slingshot first, then the insert at the left spinner and the left one of the two yellow inserts in the middle."),
	("solenoid", 31): ("emitter", [("", "right-dome"), (".2", "right-spinner-insert"), (".3", "right-middle-insert")], "The dome above the slingshot first, then the insert at the right spinner and the right one of the two yellow inserts in the middle."),
	("solenoid", 32): ("emitter", [(".1", "upper-test-car-flasher"), (".2", "lower-test-car-flasher")], "The socket behind the left bumper first, then the insert below the test car."),
	("solenoid", 46): ("effect", [("", "right-flipper")], FLIPPER),
	("solenoid", 48): ("effect", [("", "left-flipper")], FLIPPER),
}
# Emitter number -> position. 1-6 and 8-19 keep the numbers the record has published. The table light that was 7 stands at no socket, so
# that number is retired. 20-22 are the sockets the table lacks, and the ten bulbs of the back panel run left to right.
GI = {
	**{number: f"gi-{socket}" for number, socket in {
		1: 17, 2: 20, 3: 18, 4: 21, 5: 19, 6: 14, 8: 15, 9: 9, 10: 6, 11: 4, 12: 13, 13: 8, 14: 12, 15: 10, 16: 3, 17: 16, 18: 7, 19: 11, 20: 1, 21: 2, 22: 5,
	}.items()},
	**{number + 22: f"bulb-{number}" for number in range(1, 11)},
}
UK_KIT = (
	"The coil chart (PDF 8), the UK assembly page (PDF 131) and the cabinet diagram (PDF 141) list it, but neither the coil map (PDF 9) nor the bottom view (PDF 136) draws it. The small board outline on "
	"PDF 131 cannot place it: that outline puts AUX 2 below the drain opening, where the bare board has the rail and the exit channel of the race track, and AUX 3 on the two holes of the lane guide between the "
	"right return lane and the outlane. "
)
UK_PATH = " Resolution path: a photograph of this area, from above or below, on a NASCAR or Grand Prix sold in the United Kingdom, or Stern's installation sheet for the UK post kit."
UK_DEFLECTOR = UK_KIT + (
	"The short slot before the outlane is not its opening: it belongs to the adjustable outlane post, a fixed post with a rubber that every machine has; photograph c004 shows the right one standing there on an ordinary NASCAR."
) + UK_PATH
UNPLACED = {
	"device.aux1-uk-left-up-down-post-left-outlane-ball-deflector": UK_DEFLECTOR,
	"device.aux2-uk-center-up-down-post": UK_KIT + (
		"The scanned board has no hole for it between the flippers, where the drain opening leaves no wood in front of the flipper tips. A British dealer's stock picture of a Grand Prix shows no post there, but does "
		"not say whether that machine had the kit."
	) + UK_PATH,
	"device.aux3-uk-right-up-down-post-right-outlane-ball-deflector": UK_DEFLECTOR,
}
# What the record says about the bulbs of the three playfield flashers.
FLASHERS = {
	30: "The retained table models only the dome; the two inserts were found on the board and on the wiring drawing.",
	31: "The retained table models only the dome; the two inserts were found on the board and on the wiring drawing.",
	32: "The retained table draws both bulbs as flat sprites and lets their NFadeL 132 share lamp l40, so neither place comes from it.",
}
# The truck kicker's coil strikes the ball that rests on switch 23; the callout check validates that switch.
SHARED_KICKER = ("solenoid", 3)
KICKER_SWITCH = ("switch", 23)
# The sources that ``UNPLACED`` weighs.
UNPLACED_SOURCES = (BOARD_SOURCE, PHOTO_SOURCE, DEALER_SOURCE)
# The lenses the back panel is measured with again: a share of the fitted focal length, with or without distortion.
LENSES = [(share, distorted) for share in (0.95, 1.0, 1.05) for distorted in (True, False)]
# The least error of a read, in pixels.
READ_ERROR = 1.0
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(seed: dict[str, Any]) -> dict[str, tuple[float, float]]:
	"""Every object of the spatial seed under its table name."""
	entries = [entry for category in ("switch", "solenoid", "lamp", "gi") for rows in seed[category].values() for entry in rows]
	return {entry["object"]: (entry["x"], entry["y"]) for entry in entries}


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


def trough(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Place the three rollers of the trough's side view on the axis that the bottom view draws.

	The side view gives how far along the channel a roller stands, the bottom view where the channel's ends are. The ends of the
	slot cut in the bare board have to lie within the seed's limit of the drawn ones, and the controls have to enclose each roller.
	"""
	item = seed["trough"]
	page = item["page"]
	ends = [wiring.locate(seed, objects, page, read)[0] for read in item["ends"]]
	first, last = item["side_ends"]
	slot = {}
	for board_read, drawn_read in item["slot"].items():
		slot[board_read] = round(math.dist(wiring.locate(seed, objects, "board", board_read)[0], wiring.locate(seed, objects, page, drawn_read)[0]), 4)
		if slot[board_read] > seed["limit"]:
			raise ValueError(f"{board_read}: the board's slot ends {slot[board_read]} from the drawing's")
	controls = register._pairs(seed, page, objects)
	corners = register.hull([target for _, target in controls])
	places = {}
	for name, pixel in item["rollers"].items():
		share = (pixel - first) / (last - first)
		point = tuple(a + share * (b - a) for a, b in zip(*ends))
		if not 0 < share < 1 or not register.inside(point, corners):
			raise ValueError(f"{name}: it lies beyond the channel or the controls")
		places[name] = {"x": round(point[0], 3), "y": round(point[1], 3), "share": round(share, 3)}
	return {"slot": slot, "places": places}


def _with_lens(camera: list[float], size: tuple[float, float], controls: list[Any], share: float, distorted: bool) -> list[float]:
	"""Fit a solved camera again with ``share`` of its focal length, with or without lens distortion."""
	fixed = {0: camera[0] * share, **({} if distorted else {1: 0.0})}
	free = [index for index in range(len(camera)) if index not in fixed]

	def whole(values: list[float]) -> list[float]:
		given = dict(zip(free, values))
		return [fixed.get(index, given.get(index, 0.0)) for index in range(len(camera))]

	def residuals(values: list[float]) -> list[float]:
		trial = whole(values)
		return [seen - read for pixel, point in controls for seen, read in zip(cameras.image_of(trial, size, point), pixel)]

	return whole(cameras.least_squares(residuals, [camera[index] for index in free], [cameras.CAMERA_STEPS[index] for index in free]))


def panel(seed: dict[str, Any], photos: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, Any]:
	"""Place the bulbs of the upright back panel along its width.

	Two photographs of one machine locate the four right bulbs by themselves, which also shows how far in front of the rear edge the
	bulbs stand. One of the two shows the six left bulbs, behind the hauler; they are taken at that distance. The coil location
	drawing is the separate source and has to agree within the seed's panel limit. The second machine's photograph is reported.

	Every bulb is placed again with its reads moved along the panel by the larger distance between two readings, at least
	``READ_ERROR`` pixels, and with the ``LENSES``: each for both photographs, and one of its own for each. The largest move has to
	stay within the panel limit too.
	"""
	item = photos["panel"]
	bounds = tuple(photos["bounds"])
	known = {**objects, **{name: wiring.locate(seed, objects, "board", name.removeprefix("board:"))[0] for photo in photos["photos"].values() for name in photo["controls"].values() if name.startswith("board:")}}
	fits = cameras.evaluate(photos, known)["photos"]
	views, sizes, across = {}, {}, {}
	for key, photo in photos["photos"].items():
		size = (photo["image"]["width"], photo["image"]["height"])
		controls = [(tuple(photo["reads"][read]), [known[name][0] * bounds[0], known[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
		camera = cameras.solve_camera(photo["start"], size, controls)
		sizes[key] = size
		views[key] = {None: camera, **({lens: _with_lens(camera, size, controls, *lens) for lens in LENSES} if key in item["pair"] else {})}
		across[key] = [known[name][0] for name in photo["controls"].values()]
	first = {key: photo["reads"] for key, photo in photos["photos"].items()}
	single = item["single"]

	def sighted(key: str, lens: Any, pixel: Any, depth: float) -> float:
		def residuals(free: list[float]) -> list[float]:
			seen = cameras.image_of(views[key][lens], sizes[key], [free[0], depth * bounds[1], free[1]])
			return [seen[0] - pixel[0], seen[1] - pixel[1]]
		return cameras.least_squares(residuals, [bounds[0] / 2, -200.0], [1.0, 1.0])[0] / bounds[0]

	def paired(name: str, lenses: Any, reads: dict[str, Any]) -> tuple[list[float], float]:
		return cameras.locate([(views[key][lens], sizes[key], tuple(reads[key][name])) for key, lens in zip(item["pair"], lenses)], bounds)

	places, depths = {}, []
	for name in item["paired"]:
		point, spread = paired(name, (None, None), first)
		if spread > photos["pixel_limit"] or not 0 <= point[1] <= item["depth_limit"]:
			raise ValueError(f"{name}: the photographs put it at {point} with a spread of {spread:.1f} pixels")
		depths.append(point[1])
		places[name] = {"x": round(point[0], 3), "y": 0.0, "photographs": list(item["pair"]), "located_y": round(point[1], 3), "pixels": round(spread, 1)}
	depth = sum(depths) / len(depths)
	for name in item["sighted"]:
		places[name] = {"x": round(sighted(single, None, first[single][name], depth), 3), "y": 0.0, "photographs": [single]}

	def error(name: str, key: str) -> float:
		return max(READ_ERROR, math.dist(first[key][name], item["second_reads"][key][name]))

	def moved(name: str, key: str, sign: int) -> dict[str, Any]:
		"""The reads with this one moved along the row of bulbs."""
		row = [first[key][other] for other in (item["paired"][0], item["paired"][-1])]
		length = math.dist(*row)
		return {**first, key: {**first[key], name: [first[key][name][axis] + sign * error(name, key) * (row[1][axis] - row[0][axis]) / length for axis in (0, 1)]}}

	tried: dict[str, list[float]] = {name: [] for name in places}
	depth_range = []
	for lenses in itertools.product((None, *LENSES), repeat=2):
		found = {name: paired(name, lenses, first)[0] for name in item["paired"]}
		depth_range.append(sum(point[1] for point in found.values()) / len(found))
		for name, point in found.items():
			# The effect of each read is taken as linear, so the worst case adds both.
			reach = sum(max(abs(paired(name, lenses, moved(name, key, sign))[0][0] - point[0]) for sign in (-1, 1)) for key in item["pair"])
			tried[name] += [point[0] - reach, point[0] + reach]
		lens = lenses[item["pair"].index(single)]
		for name in item["sighted"]:
			tried[name] += [sighted(single, lens, moved(name, single, sign)[single][name], depth_range[-1]) for sign in (-1, 1)]
	drawing = item["drawing"]
	for name, place in places.items():
		point, enclosed = wiring.locate(seed, objects, drawing["page"], drawing["reads"][name])
		place["drawing_x"] = round(point[0], 3)
		place["drawing_offset"] = round(abs(point[0] - place["x"]), 3)
		if not all(min(across[key]) < place["x"] < max(across[key]) for key in place["photographs"]):
			raise ValueError(f"{name}: it stands beyond the photographs' controls along the panel")
		if not enclosed or place["drawing_offset"] > item["limit"]:
			raise ValueError(f"{name}: the drawing puts it {place['drawing_offset']} away")
		place["read_error"] = round(max(error(name, key) for key in place["photographs"]), 1)
		place["largest_move"] = round(max(abs(x - place["x"]) for x in tried[name]), 3)
		place["range"] = [round(min(tried[name]), 3), round(max(tried[name]), 3)]
		if place["largest_move"] > item["limit"]:
			raise ValueError(f"{name}: with other lenses or reads it moves {place['largest_move']}")
		second = item["second_machine"]
		if name in first[second]:
			x = sighted(second, None, first[second][name], depth)
			place["second_machine_x"] = round(x, 3)
			place["second_machine_enclosed"] = min(across[second]) < x < max(across[second])
	ordered = dict(sorted(places.items(), key=lambda entry: int(entry[0].rsplit("-", 1)[1])))
	if [place["x"] for place in ordered.values()] != sorted(place["x"] for place in ordered.values()):
		raise ValueError("the bulbs of the back panel are out of order")
	return {"limit": item["limit"], "depth": round(depth, 3), "depth_range": [round(min(depth_range), 3), round(max(depth_range), 3)], "photos": {key: {**fit, "across": [round(min(across[key]), 3), round(max(across[key]), 3)]} for key, fit in fits.items()}, "places": ordered}


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}}``. Raises when one fails."""
	seed = load_json(root / REGISTER_SEED)
	photos = load_json(root / CAMERA_SEED)
	objects = table_objects(load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "drawn": drawn(seed, objects), "trough": trough(seed, objects), "panel": panel(seed, photos, objects)}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], used: list[str], text: str, *extra: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		sources = list(dict.fromkeys([PAGE_SOURCES.get(page, MANUAL_SOURCE) for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"x": item["x"], "y": item["y"], "sources": sources, "text": text}

	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		checks = "; ".join(f"{PAGES[check['page']]} puts it {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [item["page"], *(check["page"] for check in item["checks"])], f"measured on {PAGES[item['page']]}; {checks}")
	for name, item in figures["confirmed"].items():
		checks = "; ".join(f"{PAGES[check['page']]} puts the part {check['offset']:.3f} away" for check in item["checks"])
		add(name, item, [check["page"] for check in item["checks"]], f"the retained table's {item['object']}; {checks}", TABLE_SOURCE, SCRIPT_SOURCE)
	for name, item in figures["drawn"].items():
		add(name, item, [item["page"]], f"measured on {PAGES[item['page']]}; {ONE_DRAWING}")
	for name, item in figures["trough"]["places"].items():
		slot = " and ".join(f"{offset:.3f}" for offset in figures["trough"]["slot"].values())
		add(name, item, ["underside", "board"], f"{item['share']:.2f} of the way along the ball channel of the bottom view (PDF 136), as the trough's side view (PDF 102) draws it; {ONE_DRAWING}, though the slot cut in the bare board ends {slot} from the drawn one")
	for name, item in figures["panel"]["places"].items():
		count = len(item["photographs"])
		add(name, item, ["coil-map", "garage"], f"its column along the back panel on {'two photographs' if count > 1 else 'a photograph'} of one machine, on the plane of the panel; {PAGES['coil-map']} puts it {item['drawing_offset']:.3f} away")
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	if len(set(GI.values())) != len(GI):
		raise ValueError("two G.I. emitters share a position")
	return {"figures": figures, "positions": positions}


def placement(identifier: str, role: str, position: dict[str, Any]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": position["x"], "y": position["y"], "provenance": {"status": "validated", "source_refs": list(position["sources"])}}


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices of ``PLAN`` and into the G.I. relay."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for (category, address), (role, places, what) in PLAN.items():
		device = devices[GROUPS[category], address]
		if device.get("spatial"):
			raise ValueError(f"{device['id']}: it is already placed")
		device["spatial"] = {"status": "validated", "placements": [placement(f"{device['id']}.{role}{suffix}", role, positions[name]) for suffix, name in places]}
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[name]['text']}." for index, (_, name) in enumerate(places, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"]["notes"], what, *texts) if part)
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [ref for _, name in places for ref in positions[name]["sources"]]))
	relay = devices["pinmame.output.gi", 0]
	if relay.get("spatial"):
		raise ValueError("gi.relay: it is already placed")
	relay["spatial"] = {"status": "validated", "placements": [placement(f"gi.relay.emitter.{number}", "emitter", positions[name]) for number, name in sorted(GI.items())]}
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))
	for identifier, reason in UNPLACED.items():
		device = next(item for item in devices.values() if item["id"] == identifier)
		if device.get("spatial"):
			raise ValueError(f"{identifier}: it has a place")
		device["physical"]["notes"] += f" It has no coordinate. {reason}"
		device["provenance"]["source_refs"] = list(dict.fromkeys([*device["provenance"]["source_refs"], *UNPLACED_SOURCES]))


def share_kicker(definition: dict[str, Any]) -> None:
	"""Give the truck kicker's coil the validated place of the switch under the ball it strikes; runs after the callout check."""
	devices = {(item["binding"]["group"], item["binding"]["device"]): item for item in definition["inputs"] + definition["outputs"]}
	coil, switch = (devices[GROUPS[category], address] for category, address in (SHARED_KICKER, KICKER_SWITCH))
	[place] = switch["spatial"]["placements"]
	if place["provenance"]["status"] != "validated" or coil.get("spatial"):
		raise ValueError(f"{coil['id']}: switch 23 is not validated or the coil is already placed")
	coil["spatial"] = {"status": "validated", "placements": [{**place, "id": f"{coil['id']}.effect", "role": "effect", "provenance": {"status": "validated", "source_refs": list(place["provenance"]["source_refs"])}}]}
	coil["physical"]["notes"] += " The coil strikes the ball that rests on switch 23, so the place is that switch."
	coil["provenance"]["source_refs"] = list(dict.fromkeys(coil["provenance"]["source_refs"] + place["provenance"]["source_refs"]))


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed, photos = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	pages = {key: {"locator": page["locator"], "image": page["image"], **({"view": page["drawing"]["view"]} if "drawing" in page else {}), **figures["pages"][key]} for key, page in seed["pages"].items()}
	side = {key: seed["trough"][key] for key in ("locator", "image")}
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "photographs_read_by": photos["read_by"], "retained_artifacts": seed["retained_artifacts"], "pages": pages,
		"photographs": {key: {"locator": photo["locator"], "image": photo["image"], **figures["panel"]["photos"][key]} for key, photo in photos["photos"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "drawn")}, "trough": {**side, **figures["trough"]}, "panel": {key: figures["panel"][key] for key in ("limit", "depth", "depth_range", "places")},
		"unplaced": UNPLACED,
	}


def report_markdown(data: dict[str, Any]) -> list[str]:
	listed = lambda checks: ", ".join(f"`{check['page']}` {check['offset']:.4f}" for check in checks)
	lines = [
		"## Board, drawings and photographs", "",
		f"The [register seed](../../../{data['seed']}) holds every point and every control, the [camera seed](../../../{data['camera_seed']}) those of the photographs. Each check has a limit of {data['limit']} normalized.", "",
		"| Page | Controls | Largest residual | Largest leave-one-out error |", "| --- | ---: | ---: | ---: |",
	]
	for key, page in data["pages"].items():
		fit = f"{page['controls']} | {page['residual_max']:.4f} | {page['leave_one_out_max']:.4f}" if page["controls"] else "the frame | - | -"
		lines.append(f"| `{key}`: {page['locator']}{' Drawn ' + page['view'] + '.' if 'view' in page else ''} | {fit} |")
	lines += ["", "Parts measured on the bare board and found on a drawing, whose controls enclose them:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}): {listed(item['checks'])}." for name, item in data["positions"].items()]
	lines += ["", "Table objects that the board, a drawing or the photograph confirms; the table's coordinate stays:", ""]
	lines += [f"- `{name}`, {item['object']} ({item['x']}, {item['y']}): {listed(item['checks'])}." for name, item in data["confirmed"].items()]
	lines += ["", "Parts that rest on one drawing alone. The drawing draws the part itself, and the page's controls enclose it:", ""]
	lines += [f"- `{name}` ({item['x']}, {item['y']}) on `{item['page']}`." for name, item in data["drawn"].items()]
	lines += [f"- `{name}` ({item['x']}, {item['y']}): {item['share']} of the way along the ball channel on the trough's side view (PDF 102), between the channel's ends on `underside`." for name, item in data["trough"]["places"].items()]
	slot = " and ".join(f"{offset:.4f}" for offset in data["trough"]["slot"].values())
	lines += ["", f"The left end of the channel lies beyond the controls of the bottom view. The slot cut in the bare board runs the same way: its left and right ends lie {slot} from the drawn ones."]
	lines += [
		"", "## Back panel", "",
		f"The ten bulbs stand on the upright panel at the rear edge. Two photographs of one NASCAR locate the four right ones by themselves and put them {data['panel']['depth']} in front of the edge; one of the two photographs shows the six left ones, which are taken at that distance. The coil location drawing is the separate source; its limit is {data['panel']['limit']}. A Dale Jr. machine, photographed separately, is given for comparison and decides nothing.", "",
		"The controls lie on the board, in front of the panel and below the bulbs. They reach beyond every bulb to the left and to the right, but not in depth or height. Each bulb was therefore placed again with other lenses: 5 percent more or less focal length and the fitted one, each with and without distortion, in every combination for the two photographs, and with its reads moved along the row by the distance between two readings, at least 1 pixel. "
		f"The distance to the edge changes between {data['panel']['depth_range'][0]} and {data['panel']['depth_range'][1]} then, but no bulb moves along the panel by more than {max(item['largest_move'] for item in data['panel']['places'].values())}.", "",
		"| Photograph | Controls | From x to x | RMS, pixels | Largest, pixels |", "| --- | ---: | --- | ---: | ---: |",
	]
	lines += [f"| `{key}`: {photo['locator']} | {photo['controls']} | {photo['across'][0]} to {photo['across'][1]} | {photo['rms_pixels']} | {photo['largest_pixels']} |" for key, photo in data["photographs"].items()]
	lines += ["", "| Bulb | Photographs, x | Drawing, x | Difference | Read error, pixels | Range with other lenses and reads | Dale Jr. machine, x |", "| --- | ---: | ---: | ---: | ---: | --- | --- |"]
	for name, item in data["panel"]["places"].items():
		second = "not visible" if "second_machine_x" not in item else f"{item['second_machine_x']}{'' if item['second_machine_enclosed'] else ', beyond its controls'}"
		lines.append(f"| `{name}` | {item['x']} | {item['drawing_x']} | {item['drawing_offset']} | {item['read_error']} | {item['range'][0]} to {item['range'][1]} | {second} |")
	lines += ["", "## Without a place", ""]
	lines += [f"- `{name}`: {reason}" for name, reason in data["unplaced"].items()]
	return lines + [""]


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the drawing's points against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed, photos = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	if "review-artifacts" in roots:
		for retained in (seed["retained_artifacts"], photos["retained_artifacts"]):
			if check_manifest(roots["review-artifacts"] / retained["directory"], DRIVER) != retained["manifest_sha256"]:
				raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], "trough": seed["trough"], **photos["photos"]}.items():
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

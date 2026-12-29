"""Placements of Stern Shrek (2008) measured on bare boards, the manual's drawings and photographs.

The retained table models no trough switch and no drilled G.I. socket, and it draws the opto pairs of the mini playfield where a
ball rolls instead of where the boards stand. ``shrek-2008-register.json`` holds the pages of a playfield register
(``playfield_register.py``): the table's picture of the playfield with its drilled holes, photographs of two bare boards, the
manual's drawings, and pictures of the mini playfield of five machines. ``shrek-2008-cameras.json`` holds photographs of two
machines from above (``photo_cameras.py``) for the parts that stand above the board.

``PLAN`` names the measured position of every device placed here. Each position comes from a check that can fail:
``positions`` measures a part on one page and finds it again on a page of other art; ``confirmed`` keeps the coordinate of a table
object that another page puts at the same place; ``raised`` compares a drawing's place of a part above the board with the photographs;
``panel`` compares the drawing's places along the back panel with the photographs; ``opto_pairs`` measures the middle of two opto
boards on the drawing and compares the ends that photographs of three machines show; ``ramp_opto`` compares the pair that only the
photographs from above place with the table's trigger and the drawing; ``drop_targets`` compares the table's four targets with the
drawn slot; and ``trough`` compares the drawing of the underside with the slot in the bare board that the trough stands under.
``SHARED`` gives a coil the validated place of the switch it works on.

``shrek_reflectors.py`` compares the spot lights, whose reflectors can be turned, between machines. One that differs by more than the
limit is placed at the screw that holds it, or keeps its place as observed only.

``stability`` tries every lens a photograph's controls allow and both readers' reads, and refuses a part whose ``mixed`` figure, which
takes every mixture of the two sets of reads, goes beyond the limit, unless a drawing places it by itself (``DRAWING_ALONE``). ``worst``,
which moves all reads at once by the difference between the readers, is stricter; the report gives both and names the parts that pass
only the first.
"""

from __future__ import annotations

import functools
import hashlib
import json
import math
import os
from pathlib import Path
from typing import Any

import photo_camera_stability
import photo_cameras as cameras
import playfield_register as register
import shrek_reflectors
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json
from shrek_devices import MANUAL, TABLE

ROOT = Path(__file__).resolve().parents[1]
SPATIAL_SEED = "tools/seeds/stern/shrek-2008-spatial.json"
REGISTER_SEED = "tools/seeds/stern/shrek-2008-register.json"
CAMERA_SEED = "tools/seeds/stern/shrek-2008-cameras.json"
MANIFEST_KEY = "shr_141"
REGISTER_SOURCE = "register.shrek.2026-12-25"
PHOTO_SOURCE = "photos.shrek.2026-12-25"

PAGES = {
	"board": "the table's picture of the drilled playfield", "line-1": "a photograph of a bare playfield (IPDB image 17)", "line-2": "a photograph of another bare playfield (IPDB image 18)",
	"map-switches": "the drawing of the switch location page (PDF 7)", "map-coils": "the drawing of the coil location page (PDF 11)", "assembly": "the playfield assembly drawing (PDF 72)",
	"wiring": "the drawing of the underside (PDF 126)", "mini": "the manual's drawing of the mini playfield (PDF 7)", "mini-cover": "the manual's drawing of the assembled mini playfield (PDF 115)",
	"mini-print": "the table's picture of the mini playfield", **{f"mini-{n}": f"a photograph of the mini playfield of machine {n}" for n in range(1, 6)},
}
PAGE_SOURCE = {"board": TABLE, "mini-print": TABLE, "line-1": PHOTO_SOURCE, "line-2": PHOTO_SOURCE, **{f"mini-{n}": PHOTO_SOURCE for n in range(1, 6)}}

BUMPER_NAMES = (
	"The bumper page labels the bumper switches \"TOP RIGHT BOT.\" over \"SW. 30 SW. 31 SW. 32\", the ROM's switch and coil tests name 30 and Q11 TOP, 31 and Q10 RIGHT, 32 and Q9 BOTTOM, and the switch "
	"location drawing numbers the rear bumper 30. The retained table pulses switch 32 from its rear Bumper1 and switch 30 from its front Bumper3, the reverse, so the placement follows the factory naming "
	"and not the script (a table defect)."
)
BUMPER_SWITCH = BUMPER_NAMES + " The place is the bumper's hole; the switch is the stack (blade) switch on its bracket below it (PDF page 95, items 16-17), worked by the skirt through its spoon actuator."
MINI = " The mini playfield stands over the upper right of the main playfield, and the placement is in the main playfield's space."
POST = "The place is the hole of the post between the flippers; switches 1 (up) and 2 (down) are separate microswitches on the post assembly below it (PDF page 97)."
SLING = "The slingshot has two blade switches (PDF page 96, \"{side} SW. {n} (Qty. 2)\"); the first place is the front one, the second the rear one, each at its hole in the playfield."
DROP = "{order}; the bank's assembly drawing prints \"SW. 47, 46, 45, 44\" from top to bottom, and the retained table names this wall {wall}. The place is the target; the switch is one of the four slotted optos on the bank's opto PCB 520-5252-04 below the playfield (PDF pages 102-103, item 6 \"PCB, Slotted OPTO X4\")."
EOS = "The end-of-stroke contact sits on the flipper assembly below the board; the place is a projection onto the flipper's shaft."
TROUGH = "The place is the switch on the ball trough under the apron, in the player's view of the machine."
VUK = "Both beams of the opto pair cross the ball that rests at the up-kicker, 22 above 21, so the two switches and coil Q1 share one place."
OPTO = "One of the mini OPTO transceiver pairs on mounting plates 535-9918-00 (PDF page 115, \"Mini OPTO Trans. (Qty. 4)\") across the {lane}; the place is the middle between its two boards." + MINI
TARGET = "The place is the target's slot in the mini playfield." + MINI
MINI_FLIPPER = "The place is the flipper's shaft on the mini playfield." + MINI
MINI_EXIT = "The place is the hole between the mini flippers through which the mini-pinball drops to the shooter ramp." + MINI
INSERT = "The place is the insert this lamp lights from below."
DOME = "The place is the dome's screw on the back panel."
LETTER = "The place is the LED's round window under this printed letter of the mini playfield." + MINI
LETTERS = {
	84: 18, 83: 19, 82: 20, 81: 21, 97: 22, 98: 6, 99: 7, 100: 8, 125: 1, 124: 2, 123: 3, 122: 4, 121: 5,
	114: 9, 89: 10, 90: 11, 91: 12, 92: 13, 108: 14, 107: 15, 106: 16, 105: 17,
}
INSERTS = (*range(3, 59), 62, 63, 64, 65, 66)
# (category, public address) -> (role, [(placement suffix, position)], what the positions are).
PLAN: dict[tuple[str, int], tuple[str, list[tuple[str, str]], str]] = {
	("switch", 1): ("sensor", [("", "centre-post")], POST),
	("switch", 2): ("sensor", [("", "centre-post")], POST),
	("switch", 9): ("sensor", [("", "pinocchio")], "The place is the drop target's slot; the switch is the slotted opto PCB 520-5252-01 on the 1-bank assembly below the playfield, which the target interrupts (PDF pages 100-101, item 6, \"SW. 9\")."),
	("switch", 13): ("sensor", [("", "scoop")], "The place is the scoop's hole; switch 13 is the scoop switch (item 7, 180-5183-00) mounted on the scoop weldment beside the up-kicker (PDF page 98, \"SW. 13\")."),
	("switch", 18): ("sensor", [("", "trough-4")], TROUGH),
	("switch", 19): ("sensor", [("", "trough-3")], TROUGH),
	("switch", 20): ("sensor", [("", "trough-2")], TROUGH),
	("switch", 21): ("sensor", [("", "trough-up-kicker")], VUK),
	("switch", 22): ("sensor", [("", "trough-up-kicker")], VUK),
	("switch", 26): ("sensor", [("", "left-sling-front"), (".2", "left-sling-rear")], SLING.format(side="LEFT", n=26)),
	("switch", 27): ("sensor", [("", "right-sling-front"), (".2", "right-sling-rear")], SLING.format(side="RIGHT", n=27)),
	("switch", 30): ("sensor", [("", "bumper-top")], BUMPER_SWITCH),
	("switch", 31): ("sensor", [("", "bumper-right")], BUMPER_SWITCH),
	("switch", 32): ("sensor", [("", "bumper-bottom")], BUMPER_SWITCH),
	("switch", 33): ("sensor", [("", "gate-switch")], "The place is the exit gate's microswitch (item 5, 180-5087-00), which the gate's wire form works (PDF page 106)."),
	("switch", 35): ("sensor", [("", "latch-gate")], "The place is the flap of the latch gate on the left ramp; switch 35 is the roller-actuator microswitch (180-5119-02) on the housing beside the trip coil (PDF pages 106-107, \"SW. 35\")."),
	("switch", 39): ("sensor", [("", "spinner")], "The place is the middle of the spinner's plate; switch 39 is the 1-1/4 in. blade-actuator microswitch (180-5010-04) on the spinner bracket beside it (parts row B-39)."),
	("switch", 44): ("sensor", [("", "Wall.sw47")], DROP.format(order="The front (bottom) target", wall="sw47")),
	("switch", 45): ("sensor", [("", "Wall.sw46")], DROP.format(order="The third target from the rear", wall="sw46")),
	("switch", 46): ("sensor", [("", "Wall.sw45")], DROP.format(order="The second target from the rear", wall="sw45")),
	("switch", 47): ("sensor", [("", "Wall.sw44")], DROP.format(order="The rear (top) target", wall="sw44")),
	("switch", 49): ("sensor", [("", "mirror")], "The place is the hole of the Magic Mirror's bracket; the switch is the Omron SS-01-FT microswitch (item 9) on that bracket (PDF page 110, \"SW. 49\")."),
	("switch", 50): ("sensor", [("", "mini-left-target")], TARGET),
	("switch", 51): ("sensor", [("", "mini-rear-target")], TARGET),
	("switch", 52): ("sensor", [("", "opto-right")], OPTO.format(lane="right orbit lane")),
	("switch", 53): ("sensor", [("", "opto-left")], OPTO.format(lane="left orbit lane")),
	("switch", 54): ("sensor", [("", "opto-ramp")], "The mini OPTO transceiver pair on the plastic ramp at the rear of the mini playfield (PDF page 118, item 2, 500-6775-01, \"SW. 54\" at both transceivers); the place is the middle between its two boards." + MINI),
	("switch", 55): ("sensor", [("", "mini-exit")], "Switch 55 is the pair of mini OPTO transceivers on the shooter ramp's bracket whose beam crosses the resting mini-pinball (PDF page 117). " + MINI_EXIT),
	("switch", 64): ("sensor", [("", "merlin")], "The place is the eject hole; switch 64 is the simulated-roller microswitch (item 7, 180-5209-00) on the eject housing beside the up-kicker (PDF page 99, \"SW. 64\")."),
	("switch", 81): ("sensor", [("", "right-flipper")], EOS),
	("switch", 83): ("sensor", [("", "left-flipper")], EOS),
	("solenoid", 1): ("effect", [("", "trough-up-kicker")], VUK),
	("solenoid", 3): ("effect", [("", "drop-bank")], "The place is the middle of the four targets the coil raises."),
	("solenoid", 5): ("effect", [("", "merlin")], "The place is the eject hole the coil clears."),
	("solenoid", 7): ("effect", [("", "left-slingshot")], "The place is the slot the coil's arm strikes through."),
	("solenoid", 8): ("effect", [("", "right-slingshot")], "The place is the slot the coil's arm strikes through."),
	("solenoid", 9): ("effect", [("", "bumper-bottom")], BUMPER_NAMES),
	("solenoid", 10): ("effect", [("", "bumper-right")], BUMPER_NAMES),
	("solenoid", 11): ("effect", [("", "bumper-top")], BUMPER_NAMES),
	("solenoid", 13): ("effect", [("", "scoop")], "The place is the scoop's hole, which the coil clears."),
	("solenoid", 14): ("effect", [("", "upper-flipper")], "The place is the flipper's shaft."),
	("solenoid", 15): ("effect", [("", "left-flipper")], "The place is the flipper's shaft."),
	("solenoid", 16): ("effect", [("", "right-flipper")], "The place is the flipper's shaft."),
	("solenoid", 17): ("effect", [("", "mini-left-flipper")], MINI_FLIPPER),
	("solenoid", 18): ("effect", [("", "mini-right-flipper")], MINI_FLIPPER),
	("solenoid", 19): ("effect", [("", "latch-gate")], "The place is the flap the coil releases, not the coil on the housing beside it."),
	("solenoid", 20): ("effect", [("", "donkey")], "The place is the shaft of the Donkey figure the motor turns."),
	("solenoid", 21): ("effect", [("", "mini-exit")], "The coil shoots the mini-pinball back up; the place is the hole above the shooter ramp." + MINI),
	("solenoid", 23): ("emitter", [("", "flash-left")], "The place is the hole under the yellow dome."),
	("solenoid", 25): ("emitter", [("", "dome-25")], DOME),
	("solenoid", 26): ("emitter", [("", "dome-26")], DOME),
	("solenoid", 27): ("emitter", [("", "dome-27")], DOME),
	("solenoid", 28): ("emitter", [("", "mirror-inserts")], "The bulb lights the Magic Mirror's inserts from below; the coil location page prints 28 at their middle insert, lamp 48's, which is the place. The retained table draws this flash only as glow sprites."),
	("solenoid", 29): ("emitter", [("", "window-left")], "The place is the round window at the Fiona figure."),
	("solenoid", 30): ("emitter", [("", "window-right")], "The place is the round window at the right orbit."),
	("solenoid", 31): ("emitter", [("", "window-bumpers")], "The place is the round window among the pop bumpers."),
	("solenoid", 32): ("emitter", [("", "flash-right")], "The place is the hole under the yellow dome."),
	**{("lamp", lamp): ("emitter", [("", f"insert-{lamp}")], INSERT) for lamp in INSERTS},
	("lamp", 61): ("emitter", [("-l61", "bumper-top"), ("-l61a", "bumper-bottom")], "One placement per LED module, in the caps of the top and the bottom bumper; the bumper page lists two modules, and the place is the middle of the bumper. DR.7 draws a single white box 61."),
	("lamp", 67): ("emitter", [("", "window-right")], "The place is the round window at the right orbit, which this lamp shares with flash lamp Q30."),
	("lamp", 68): ("emitter", [("", "mini-shoot-again")], "The place is the insert on the mini playfield." + MINI),
	("lamp", 69): ("emitter", [("", "centre-post")], "The lamp lights the up/down post between the flippers; the place is the post's hole."),
	("lamp", 70): ("emitter", [("", "spot-right")], "The place is the reflector of the Donkey spot light above the playfield."),
	**{("lamp", lamp): ("emitter", [("", f"letter-{number}")], LETTER) for lamp, number in LETTERS.items()},
}
# Coil -> the switch whose validated place it takes, and why.
SHARED: dict[int, tuple[int, str]] = {
	2: (23, "The autoplunger strikes the ball that rests on shooter-lane switch 23, so the place is that switch."),
	4: (1, "The coil works the up/down post, so the place is the post's hole."),
	6: (9, "The place is the drop target the coil raises."),
	12: (1, "The coil works the up/down post, so the place is the post's hole."),
}
# Emitter number -> position: 1-13 are the sockets of circuit 2, 14-21 those of circuit 4, 22-26 the spot lights, 27-36 the back panel from left to right.
GI = dict(enumerate([*(f"socket-{n}" for n in range(1, 22)), "spot-drop-bank", "spot-left", "spot-castle", "spot-mini-front", "spot-mini-rear", *(f"panel-gi-{n}" for n in range(1, 11))], start=1))
GROUPS = {"switch": "pinmame.input.switch", "solenoid": "pinmame.output.solenoid", "lamp": "pinmame.output.lamp"}
DROP_BANK = "mean:drop-bank"
RAMP_OPTO = "opto-ramp"
# The two photographs that show this reflector leave its place too open to check the drawing that measures it.
DRAWING_ALONE = {"spot-castle"}
# The spot lights by the placement that carries them.
SPOTS = {"spot-drop-bank": "gi-22", "spot-left": "gi-23", "spot-castle": "gi-24", "spot-mini-front": "gi-25", "spot-mini-rear": "gi-26", "spot-right": "lamp-70"}
# The ends of the opto pairs are measured for the pairs' check only.
CONTROL_ONLY = {"opto-left-outer", "opto-right-inner", "opto-right-outer"}
KINDS = ("Bumper", "Flipper", "HitTarget", "Kicker", "Light", "Primitive", "Trigger", "Wall")


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def seed_objects() -> set[str]:
	"""The table objects the committed seeds name, for the spatial seed."""
	names: set[str] = {"Trigger.sw54"}

	def walk(value: Any) -> None:
		if isinstance(value, dict):
			for item in value.values():
				walk(item)
		elif isinstance(value, list):
			for item in value:
				walk(item)
		elif isinstance(value, str) and value.split(".")[0] in KINDS:
			names.add(value)

	seed, views = load_json(ROOT / REGISTER_SEED), load_json(ROOT / CAMERA_SEED)
	walk([[page.get("controls", []) for page in seed["pages"].values()], [item["checks"] for item in seed["positions"].values()], seed["confirmed"], seed["drop_targets"]["targets"]])
	walk([part.get("object", "") for part in views["parts"].values()])
	return names


def table_objects(seed: dict[str, Any], spatial: dict[str, Any]) -> dict[str, tuple[float, float]]:
	objects = {name: (entry[0], entry[1]) for name, entry in spatial["objects"].items()}
	targets = seed["drop_targets"]["targets"]
	objects[DROP_BANK] = (sum(objects[name][0] for name in targets) / len(targets), sum(objects[name][1] for name in targets) / len(targets))
	objects.update({name: tuple(point) for name, point in seed["outline"]["corners"].items()})
	return objects


def drop_targets(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Compare the table's targets with the quarters of the drawn slot, rear one first."""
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


def trough(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Measure the trough's switches on the drawing and compare them with the bare board's slot above the trough, in the ball's order."""
	item = seed["trough"]
	(ax, ay), (bx, by) = (wiring.locate(seed, objects, item["slot_page"], name)[0] for name in item["ends"])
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
	box, enclosed = wiring.locate(seed, objects, item["page"], kicker["read"])
	if not enclosed:
		raise ValueError(f"{kicker['position']}: the controls of {item['page']} do not enclose it")
	offset = math.dist(ball, box)
	if offset > item["limit"]:
		raise ValueError(f"{kicker['position']}: the drawing puts the box around it {offset:.4f} away")
	found[kicker["position"]] = {"x": round(ball[0], 3), "y": round(ball[1], 3), "page": item["page"], "offset": round(offset, 4)}
	return found


def opto_pairs(seed: dict[str, Any], objects: dict[str, tuple[float, float]], measured: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""The middle of each pair on the drawing; the ends that the photographs show have to lie where the drawing puts them.

	The photographed ends are controls of the drawing too, and each is held out when it is compared.
	"""
	found = {}
	for name, item in seed["opto_pairs"].items():
		(x, y), enclosed = wiring.locate(seed, objects, item["page"], item["read"])
		if not enclosed:
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		ends = {}
		for read, position in item["ends"].items():
			offset = math.dist(wiring.locate(seed, objects, item["page"], read)[0], (measured[position]["x"], measured[position]["y"]))
			if offset > seed["limit"]:
				raise ValueError(f"{name}: {read} lies {offset:.4f} from the photographs' place")
			ends[position] = round(offset, 4)
		found[name] = {"x": round(x, 3), "y": round(y, 3), "page": item["page"], "ends": ends}
	return found


def ramp_opto(seed: dict[str, Any], objects: dict[str, tuple[float, float]], part: dict[str, Any]) -> dict[str, Any]:
	"""Compare the photographs' place of the ramp's opto pair with the table's trigger and with the drawing."""
	item = seed["ramp_opto"]
	drawn, enclosed = wiring.locate(seed, objects, item["page"], item["read"])
	place = (part["x"], part["y"])
	offsets = {"table": round(math.dist(place, objects[item["object"]]), 4), "drawing": round(math.dist(place, drawn), 4)}
	if max(offsets.values()) > seed["limit"]:
		raise ValueError(f"{RAMP_OPTO}: the other sources put it elsewhere: {offsets}")
	return {"x": part["x"], "y": part["y"], "object": item["object"], "page": item["page"], "offsets": offsets, "drawing_encloses": enclosed}


def panel(seed: dict[str, Any], objects: dict[str, tuple[float, float]], parts: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Compare the drawing's place of each part along the back panel with the photographs', and their order."""
	item, found = seed["panel"], {}
	for name, read in item["parts"].items():
		(x, _), _ = wiring.locate(seed, objects, item["page"], read)
		seen = parts[name]
		difference = abs(x - seen["x"])
		if difference > min(item["limit"], seed["limit"]):
			raise ValueError(f"{name}: the photographs put it {difference:.4f} further along the panel")
		found[name] = {"x": round(x, 3), "y": 0.0, "page": item["page"], "photographs_x": seen["x"], "photographs_y": seen["located_y"], "difference": round(difference, 4)}
	for prefix in ("panel-gi-", "dome-"):
		row = sorted((int(name.removeprefix(prefix)), value) for name, value in found.items() if name.startswith(prefix))
		for axis in ("x", "photographs_x"):
			if [value[axis] for _, value in row] != sorted(value[axis] for _, value in row):
				raise ValueError(f"{prefix}: the drawing and the photographs order the panel's parts differently")
	return found


@functools.lru_cache(maxsize=2)
def _stability(text: str) -> str:
	views, sight = json.loads(text)
	for photo in views["photos"].values():
		# Every photograph gets its own lens here: that two pictures of one machine share one is not proven.
		photo.pop("camera", None)
	return json.dumps([photo_camera_stability.evaluate(views, sight, lens_range="controls"), photo_camera_stability.lens_ranges(views, sight)])


def stability(seed: dict[str, Any], views: dict[str, Any], sight: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""How far every placed part moves with the lens and the reads; along the panel for a part that stands on it."""
	found, _ = json.loads(_stability(json.dumps([views, sight], sort_keys=True)))
	result = {}
	for name, item in found.items():
		if name.startswith("cover-"):
			continue
		along = "worst_along" in item
		limit = seed["panel"]["limit"] if along else views["limit"]
		if (item["mixed_along" if along else "mixed"] > limit or item.get("apart_mixed", 0.0) > limit) != (name in DRAWING_ALONE):
			raise ValueError(f"{name}: another lens or other reads move it by {item}")
		result[name] = {**item, "limit": limit}
	return result


def lenses(views: dict[str, Any], sight: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""The focal lengths each photograph's own controls allow, in lengths of its long side."""
	return json.loads(_stability(json.dumps([views, sight], sort_keys=True)))[1]


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "sources", "text"}}}``. Raises when one fails."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	objects = table_objects(seed, load_json(root / SPATIAL_SEED))
	wiring.refuse_repeated_controls(seed)
	# The drawing of the mini playfield takes the photographed opto boards as controls, so it comes second.
	pages = register.evaluate({**seed, "pages": {key: page for key, page in seed["pages"].items() if key != "mini"}}, objects)
	objects.update({f"photo:{name}": (pages["positions"][name]["x"], pages["positions"][name]["y"]) for name in CONTROL_ONLY})
	settled = wiring.settled(seed, objects, {name: item for name, item in pages["positions"].items() if "extrapolation" not in item})
	if not all(settled.values()):
		raise ValueError(f"nothing independent checks {sorted(name for name, checked in settled.items() if not checked)}")
	fits = register.evaluate({**seed, "positions": {}}, objects)["pages"]
	sight = {**objects, **wiring.drawn_points(seed, objects), **{name: tuple(point) for name, point in views["artwork"].items()}}
	seen = cameras.evaluate(views, sight)
	parts = seen["parts"]
	figures = {
		"pages": fits, "cameras": seen["photos"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "raised": wiring.raised(seed, objects, parts), "photographs": parts,
		"stability": stability(seed, views, sight), "lenses": lenses(views, sight), "panel": panel(seed, objects, parts), "opto_pairs": opto_pairs(seed, objects, pages["positions"]), "ramp_opto": ramp_opto(seed, objects, parts[RAMP_OPTO]),
		"drop_targets": drop_targets(seed, objects), "trough": trough(seed, objects),
	}
	positions: dict[str, dict[str, Any]] = {}

	def add(name: str, item: dict[str, Any], used: list[str], text: str, *extra: str) -> None:
		if name in positions:
			raise ValueError(f"{name}: measured twice")
		sources = list(dict.fromkeys([PAGE_SOURCE.get(page, MANUAL) for page in used] + list(extra) + [REGISTER_SOURCE]))
		positions[name] = {"x": round(item["x"], 6), "y": round(item["y"], 6), "sources": sources, "text": text}

	def checked(item: dict[str, Any]) -> str:
		return "; ".join(f"{PAGES[check['page']] if 'page' in check else 'the retained table' + chr(39) + 's ' + check['object']} puts it {check['offset']:.3f} away" for check in item["checks"])

	for name, item in figures["positions"].items():
		if name in CONTROL_ONLY:
			continue
		text = f"measured on {PAGES[item['page']]}; {checked(item)}"
		if "extrapolation" in item:
			reach = item["extrapolation"]["pages"].values()
			text += (f"; it lies up to {max(page['beyond_hull'] for page in reach):.3f} beyond the controls, controls held out over {min(page['hold_out_distance'] for page in reach):.3f} are met within "
			         f"{max(page['worst_held_out_error'] for page in reach):.3f}, and the two photographs differ by {item['extrapolation']['disagreement']:.3f}")
		elif not item["enclosed"] and seed["pages"][item["page"]].get("frame") != "table":
			raise ValueError(f"{name}: the controls of {item['page']} do not enclose it")
		add(name, item, [item["page"], *(check["page"] for check in item["checks"] if "page" in check)], text, *([TABLE] if any("object" in check for check in item["checks"]) else []))
	for name, item in figures["confirmed"].items():
		add(name, item, [check["page"] for check in item["checks"]], f"the centre of the retained table's {item['object']}; {checked(item)}", TABLE)
	for name, item in figures["raised"].items():
		compared = "the middle of its rim, compared on the same drawing," if "by" in seed["raised"][name] else "it"
		text = f"measured on {PAGES[item['page']]}; {item['photos']} photographs of one machine from above put {compared} {item['offset']:.3f} away"
		if name in DRAWING_ALONE:
			text += f", but other lenses that their controls allow move that by up to {figures['stability'][name]['mixed']:.3f}, so they do no more than not contradict the place, which rests on this one drawing alone"
		add(name, item, [item["page"]], text, *([] if name in DRAWING_ALONE else [PHOTO_SOURCE]))
	spot, twin, lamp = (figures["photographs"][name] for name in ("spot-drop-bank", "spot-drop-bank-2", "spot-right"))
	add("spot-drop-bank", spot, [], f"where the sight lines of {spot['photos']} photographs of one machine meet; {twin['photos']} photographs of a second machine put it {twin['offset']:.3f} away", PHOTO_SOURCE)
	x, y = objects[lamp["object"]]
	add("spot-right", {"x": x, "y": y}, [], f"the centre of the retained table's {lamp['object']}; {lamp['photos']} photographs of one machine from above put it {lamp['offset']:.3f} away", TABLE, PHOTO_SOURCE)
	for name, item in figures["panel"].items():
		add(name, item, [item["page"]], f"measured along the back panel on {PAGES[item['page']]} (x {item['x']:.3f}); photographs of one machine put it at x {item['photographs_x']:.3f}, {item['difference']:.3f} away", PHOTO_SOURCE)
	for name, item in figures["opto_pairs"].items():
		ends = " and ".join(f"{offset:.3f}" for offset in item["ends"].values())
		add(name, item, [item["page"]], f"measured on {PAGES[item['page']]}; photographs of the mini playfields of several machines put the board{'s' if len(item['ends']) > 1 else ' at the outer end'} {ends} away" + ("" if len(item["ends"]) > 1 else ", and the inner board shows on the drawing alone"), PHOTO_SOURCE)
	item = figures["ramp_opto"]
	add(RAMP_OPTO, item, [item["page"]], f"where the sight lines of {parts[RAMP_OPTO]['photos']} photographs of one machine put the two boards' middle; the retained table's {item['object']} lies {item['offsets']['table']:.3f} and the manual's drawing puts it {item['offsets']['drawing']:.3f} away", TABLE, PHOTO_SOURCE)
	for name, item in figures["drop_targets"].items():
		add(name, item, [item["page"]], f"the centre of the retained table's {name}; {PAGES[item['page']]} puts this quarter of the bank's slot {item['offset']:.3f} away", TABLE)
	middle = objects[DROP_BANK]
	add("drop-bank", {"x": middle[0], "y": middle[1]}, [seed["drop_targets"]["page"]], "the mean of the retained table's four targets, each of which the drawn slot confirms", TABLE)
	for name, item in figures["trough"].items():
		if "offset" in item:
			add(name, item, [item["page"]], f"one ball radius before the upper end of the trough's slot in the table's picture of the drilled playfield; {PAGES[item['page']]} puts the middle of the box around it {item['offset']:.3f} away", TABLE)
			continue
		add(name, item, [item["page"]], f"measured on {PAGES[item['page']]}; it lies {item['beside']:.3f} beside the trough's slot in the table's picture of the drilled playfield and {item['along']:.2f} of the way along it", TABLE)
	planned = {name for _, places, _ in PLAN.values() for _, name in places} | set(GI.values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	compared = figures["reflectors"] = shrek_reflectors.measure({name: (positions[name]["x"], positions[name]["y"]) for name in SPOTS if name not in DRAWING_ALONE}, root)
	for name in compared["differ"]:
		if name not in compared["settled"]:
			positions[name]["status"] = "observed"
	for name, mount in compared["settled"].items():
		# The bulb's own place stays in the audit; the placement is the screw's.
		positions[name] = {
			"x": mount["x"], "y": mount["y"], "sources": [PHOTO_SOURCE, REGISTER_SOURCE], "text": "the screw that holds the light's bracket, measured on photographs of three machines",
			"bulb": {key: positions[name][key] for key in ("x", "y", "text")},
		}
	return {"figures": figures, "positions": positions}


def spot_text(name: str, measured: dict[str, Any]) -> str:
	"""What the comparison between machines says about one spot light."""
	turned = "The reflector is screwed to a bracket and can be turned."
	compared = measured["figures"]["reflectors"]
	if name not in compared["lights"]:
		return f"{SPOTS[name]}: {measured['positions'][name]['text']}. {turned} No second machine shows it."
	light, limit = compared["lights"][name], compared["limit"]
	count = {2: "two", 3: "three"}[len(light["machines"])]
	text = f"{SPOTS[name]}: {turned} On {count} machines it stands up to {light['apart']:.3f} apart and up to {light['from_place']:.3f} from the place; the limit is {limit}."
	if name in compared["settled"]:
		screw, bulb = compared["settled"][name], measured["positions"][name]["bulb"]
		play, ads = screw["play"], {"A": "149492", "B": "126247", "C": "138575"}
		away = ", ".join(f"{distance:.3f} (ad {ads[machine]})" for machine, distance in screw["bulb_away"].items())
		beyond = ", which is beyond the limit" if play["worst"] > limit else ""
		return (f"{text.replace('from the place;', 'from the place that the playfield assembly drawing gives;')} {compared['differ'][name]} That place is ({bulb['x']}, {bulb['y']}), {bulb['text']}. The placement is therefore not the bulb but the light's fixed mounting, a projection of the "
		        f"emitter: the screw that holds its bracket on the post, at ({screw['x']}, {screw['y']}), which does not move when the light is turned. Two readers put it up to {screw['farthest_apart']:.3f} apart on the three machines. "
		        f"Over every lens that the photographs' controls allow it lies up to {play['mixed']:.3f} from the placement with the two readers' own points, which decides, and up to {play['worst']:.3f} with all reads "
		        f"moved the worst way at once{beyond}. The bulb lies {away} from the placement, and a recreation can aim it as it likes.")
	if name in compared["differ"]:
		return f"{text} {compared['differ'][name]} Its place is therefore observed only."
	loose = light["machines"]["C"]["farthest_mixed"]
	if light["from_place"] > 0.9 * limit:
		text += " That is only just inside it."
	if loose > limit:
		text += f" The photographs of ad 138575 hold it loosely: other lenses that their controls allow put it up to {loose:.3f} away."
	return text


def identifier(category: str, address: int, role: str, suffix: str = "") -> str:
	kind = {"switch": "switch", "lamp": "lamp"}.get(category) or ("coil" if role == "effect" else "flasher")
	return f"placement.{kind}-{address}{suffix}.{role}" if suffix.startswith("-") else f"placement.{kind}-{address}.{role}{suffix}"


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
		device["spatial"] = {"status": "validated", "placements": [placement(identifier(category, address, role, suffix), role, positions[place]) for suffix, place in places]}
		texts = [f"{'Placement' if len(places) == 1 else f'Placement {index}'}: {positions[place]['text']}." for index, (_, place) in enumerate(places, start=1)]
		texts += [spot_text(place, measured) for _, place in places if place in SPOTS]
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
	placements = [placement(f"placement.gi-{number}.emitter", "emitter", positions[name]) for number, name in GI.items()]
	relay["spatial"] = {"status": "validated" if all(place["provenance"]["status"] == "validated" for place in placements) else "observed", "placements": placements}
	relay["provenance"]["source_refs"] = list(dict.fromkeys(relay["provenance"]["source_refs"] + [ref for name in GI.values() for ref in positions[name]["sources"]]))
	_describe(relay, [], *(spot_text(name, measured) for name in GI.values() if name in SPOTS))


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages, the photographs and every check."""
	seed, views = load_json(root / REGISTER_SEED), load_json(root / CAMERA_SEED)
	figures = measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "camera_seed": CAMERA_SEED, "camera_seed_sha256": sha256(root / CAMERA_SEED),
		"limit": seed["limit"], "read_by": seed["read_by"], "camera_read_by": views["read_by"], "retained_artifacts": seed["retained_artifacts"],
		"pages": {key: {"locator": page["locator"], "art": page["art"], "image": page["image"], **figures["pages"][key]} for key, page in seed["pages"].items()},
		"stability_method": (f"Every photograph is solved again with every lens its own controls allow, with and without distortion: out to where their residual is {photo_camera_stability.RESIDUAL_GROWTH:g} times its best. worst moves "
		                     "all reads of a part by the distance between the two readers at once, mixed takes every mixture of the two sets of reads, and _along counts only the direction along the back panel. lenses "
		                     f"gives the ends of that range in lengths of the picture's long side. The parts keep their places on mixed, the less strict figure, which stays within the limit but for {', '.join(sorted(DRAWING_ALONE))}, which rests on its drawing alone; worst, the stricter one, goes beyond it for "
		                     f"{', '.join(sorted(name for name, item in figures['stability'].items() if item['worst_along' if 'worst_along' in item else 'worst'] > item['limit'] and name not in DRAWING_ALONE))}."),
		"reflector_seed": shrek_reflectors.SEED, "reflector_seed_sha256": sha256(root / shrek_reflectors.SEED),
		**{key: figures[key] for key in ("reflectors", "cameras", "positions", "confirmed", "raised", "photographs", "stability", "lenses", "panel", "opto_pairs", "ramp_opto", "drop_targets", "trough")},
		"emitters": {str(number): name for number, name in GI.items()},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pages and the photographs against the retained files whose root is configured."""
	roots = {name: Path(value).expanduser().resolve() for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT")) if (value := os.environ.get(variable))}
	seed = load_json(root / REGISTER_SEED)
	if "review-artifacts" in roots:
		retained = seed["retained_artifacts"]
		if check_manifest(roots["review-artifacts"] / retained["directory"], MANIFEST_KEY) != retained["manifest_sha256"]:
			raise RuntimeError(f"retained evidence changed: {retained['directory']}")
	for key, page in {**seed["pages"], **load_json(root / CAMERA_SEED)["photos"], **load_json(root / shrek_reflectors.SEED)["photos"]}.items():
		image = page["image"]
		if image["root"] not in roots:
			continue
		path = roots[image["root"]] / image["path"]
		if not path.is_file() or sha256(path) != image["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {image['path']}")

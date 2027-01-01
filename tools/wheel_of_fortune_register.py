"""Places of the devices of Stern Wheel of Fortune (2007) for ``sam_placements``.

The register holds the table's picture of the bare, drilled board and three of the manual's vector drawings of the playfield:
two from below (PDF pages 113 and 116) and one from above (PDF page 7). Thirteen photographs of five machines place the parts that
stand above the board, and ``wheel_of_fortune_wheel`` measures how the upright board of the wheel stands.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import photo_cameras
import wheel_of_fortune_wheel as wheel
import wiring_drawing as wiring
from pinmame_game_defs.jsonio import load_json
from sam_placements import Layout
from wheel_of_fortune_devices import CAMERAS, LAMP_NAMES, MANUAL, PHOTOS, REGISTER, STEM, TABLE, WHEEL_BOARD, WHEEL_LEDS

ROOT = Path(__file__).resolve().parents[1]
WHEEL_SEED = f"tools/seeds/stern/{STEM}-wheel.json"

LANE, TARGET, BUMPER, INSERT = "The place is the lane's slot that the switch's wire comes up through.", "The place is the target.", "The place is the bumper's centre.", "The place is the insert this lamp lights from below."
SLING = "The first place is the rear switch, the second the front one."
SLING_COIL = "The place is the middle between the slingshot's two switches, where the kicker arm strikes."
TROUGH = "The place is the ball that rests on the switch."
LOADED = "The place is the up-kicker's hole, where the ball at the upper end of the trough stands."
GATE, BEAM = "The place is the gate's switch.", "The place is the middle of the beam."
DROP, CONTESTANT = "The place is the target's slot in the playfield.", "The place is the round opening through which the bobble-head's plunger works."
FLIPPER, EOS = "The place is the flipper's shaft.", "The contact sits on the flipper's base below the playfield; the place is a projection onto the flipper's shaft."
POST, SOCKET, DOME = "The place is the post's hole.", "The place is the lamp's socket.", "The place is the lamp's dome."
MOTOR = "The place is the motor's shaft, which carries the wheel."
SIGN = "The place is the bulb on the sign."
WHEEL_LED = "The place is the LED on the upright board."

PLAN = {
	**{("switch", n): ("sensor", (f"sw{n}",), LANE) for n in (1, 2, 23, 24, 25, 28, 29, 33, 42, 43, 45, 57, 58, 59, 60)},
	**{("switch", n): ("sensor", (f"sw{n}",), TARGET) for n in (7, 8, 9, 10, 11, 12, 36, 37, 38)}, **{("switch", n): ("sensor", (f"target-{n}",), TARGET) for n in (13, 14, 61)}, **{("switch", n): ("sensor", (f"drop-{n}",), DROP) for n in (39, 40, 41)},
	**{("switch", n): ("sensor", (f"sw{n}",), GATE) for n in (6, 50, 52)}, **{("switch", n): ("sensor", (f"sw{n}",), BEAM) for n in (51, 53)},
	("switch", 18): ("sensor", ("trough-4",), TROUGH), ("switch", 19): ("sensor", ("trough-3",), TROUGH), ("switch", 20): ("sensor", ("trough-2",), TROUGH), ("switch", 21): ("sensor", ("up-kicker",), LOADED),
	("switch", 22): ("sensor", ("up-kicker",), LOADED + " The jam beam crosses the same hole above it."),
	("switch", 26): ("sensor", ("sling-left-rear", "sling-left-front"), SLING), ("switch", 27): ("sensor", ("sling-right-rear", "sling-right-front"), SLING),
	**{("switch", n): ("sensor", (f"bumper-{side}",), BUMPER) for n, side in ((30, "left"), (31, "right"), (32, "bottom"))},
	("switch", 47): ("sensor", ("wheel-OPTO1",), "The place is the opto on the upright board."), ("switch", 81): ("sensor", ("flipper-right",), EOS), ("switch", 83): ("sensor", ("flipper-left",), EOS),
	("solenoid", 1): ("effect", ("up-kicker",), LOADED), ("solenoid", 2): ("effect", ("sw23",), "The place is the shooter lane's switch, where the launcher meets the ball."),
	**{("solenoid", n): ("effect", ("wheel-hub",), MOTOR) for n in (4, 5, 6, 7)}, ("solenoid", 8): ("effect", ("drop-40",), "The place is the middle one of the three targets that the coil raises."),
	**{("solenoid", n): ("effect", (f"bumper-{side}",), BUMPER) for n, side in ((9, "left"), (10, "right"), (11, "bottom"))}, **{("solenoid", n): ("effect", (f"contestant-{colour}",), CONTESTANT) for n, colour in ((12, "red"), (13, "yellow"), (14, "blue"))},
	("solenoid", 15): ("effect", ("flipper-left",), FLIPPER), ("solenoid", 16): ("effect", ("flipper-right",), FLIPPER), ("solenoid", 17): ("effect", ("sling-left",), SLING_COIL), ("solenoid", 18): ("effect", ("sling-right",), SLING_COIL),
	**{("solenoid", n): ("emitter", (f"x{n}",), SOCKET) for n in (19, 20, 21, 27, 28, 29, 30, 31)}, ("solenoid", 22): ("effect", ("post22",), POST), ("solenoid", 23): ("effect", ("post23",), POST),
	("solenoid", 25): ("emitter", tuple(f"wheel-F{n}" for n in range(1, 5)), "The places are the LEDs F1 to F4 on the upright board."), ("solenoid", 26): ("emitter", ("dome-26",), DOME), ("solenoid", 32): ("emitter", ("dome-32",), DOME),
	**{("lamp", n): ("emitter", (f"lamp-{n}",), INSERT) for n in LAMP_NAMES}, **{("lamp", n): ("emitter", (f"lamp-{n}",), SIGN) for n in (41, 42, 43, 44)},
	**{("lamp", n): ("emitter", (f"bumper-{side}",), BUMPER) for n, side in ((60, "left"), (61, "right"), (62, "bottom"))},
	**{("lamp", n): ("emitter", (f"wheel-{designator}",), WHEEL_LED) for n, (designator, _, _) in WHEEL_LEDS.items()},
}
GI = {**{n: f"gi{n}" for n in range(1, 38)}, 38: "spot-sling-left", 39: "spot-sling-right", 40: "spot-sign", 41: "spot-ramp", **{41 + n: f"panel-{n:02d}" for n in range(1, 11)}}
# A 1-1/16 in. ball on a playfield 20.25 in. wide, in table units; and how far the trough's measurements may lie apart.
BALL, TROUGH_LIMIT = 50.0, 0.015
UP_KICKER = "Kicker.BallRelease"
# The bulb of each reflector lamp on the photographs.
BULBS = {"spot-sling-left": "spotL", "spot-sling-right": "spotR", "spot-sign": "spotsign", "spot-ramp": "spotramp"}


def trough(seed: dict[str, Any], objects: dict[str, Any]) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
	"""The three roller switches, each under the ball that rests on it.

	The balls touch each other in a straight trough, the first one at the up-kicker, so their centres follow from the up-kicker's
	place, the line of the opening in the bare board and the size of a ball. The manual's labels have to agree with the count.
	"""
	width, length = seed["bounds"]
	lower, upper = ((x * width, y * length) for x, y in (wiring.locate(seed, objects, "board", f"trough-{end}")[0] for end in ("lower", "upper")))
	reach = math.dist(lower, upper)
	axis = [(a - b) / reach for a, b in zip(lower, upper)]
	x, y = objects[UP_KICKER]
	kicker = (x * width, y * length)
	beside = abs((kicker[0] - lower[0]) * axis[1] - (kicker[1] - lower[1]) * axis[0]) / width
	if beside > TROUGH_LIMIT:
		raise ValueError(f"the up-kicker lies {beside:.4f} beside the opening of the trough")
	places, offsets = {}, {}
	for ball, switch in ((2, 20), (3, 19), (4, 18)):
		centre = [(start + step * BALL * (ball - 1)) / size for start, step, size in zip(kicker, axis, (width, length))]
		label, enclosed = wiring.locate(seed, objects, "switches", f"label-{switch}")
		offset = math.dist(centre, label)
		if not enclosed or offset > seed["limit"]:
			raise ValueError(f"switch {switch}: the manual's label lies {offset:.4f} from ball {ball}")
		offsets[f"trough-{ball}"] = round(offset, 4)
		places[f"trough-{ball}"] = {"x": round(centre[0], 3), "y": round(centre[1], 3), "sources": [MANUAL, TABLE, REGISTER], "text": (
			f"the centre of ball {ball}, a projection: {ball - 1} ball {'width' if ball == 2 else 'widths'} of 1-1/16 in. from the up-kicker's checked place along the opening that the bare board has for the trough. The label of switch {switch} on the manual's drawing from above (PDF page 7) lies {offset:.3f} away and only confirms the order. No drawing shows the microswitch itself")}
	return {"up_kicker_beside": round(beside, 4), "ball": BALL, "labels": offsets}, places


def bulbs(views: dict[str, Any], sight: dict[str, Any]) -> dict[str, Any]:
	"""How far the bulb of each reflector lamp lies from its mount, on every photograph that shows the bulb.

	All photographs together give the bulb's height, and each one alone then its place at that height, because an owner can turn the lamp.
	"""
	bounds = tuple(views["bounds"])
	feet = photo_cameras.evaluate(views, sight)["parts"]
	found: dict[str, Any] = {}
	for lamp, read in BULBS.items():
		seen = []
		for key, photo in views["photos"].items():
			if read not in photo["reads"]:
				continue
			size, levels = (photo["image"]["width"], photo["image"]["height"]), photo.get("levels", {})
			controls = [(tuple(photo["reads"][control]), [sight[name][0] * bounds[0], sight[name][1] * bounds[1], -views["levels"][levels[control]] if control in levels else 0.0]) for control, name in photo["controls"].items()]
			seen.append((key, photo_cameras.solve_camera(photo["start"], size, controls, photo.get("focal")), size, tuple(photo["reads"][read])))
		height = photo_cameras.locate([view[1:] for view in seen], bounds)[0][2]
		foot = (feet[lamp]["x"], feet[lamp]["y"])
		found[lamp] = {"height": round(height), "from_mount": {key: round(math.dist(photo_cameras.locate_level(camera, size, pixel, height, bounds)[:2], foot), 3) for key, camera, size, pixel in seen}}
	return found


def checks(seed: dict[str, Any], views: dict[str, Any], objects: dict[str, Any], sight: dict[str, Any]) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
	"""The places that only this game has: the trough's switches and the parts on the upright board of the wheel."""
	trough_figures, places = trough(seed, objects)
	board = load_json(ROOT / WHEEL_SEED)
	label = {"OPTO1": list(wiring.locate(seed, objects, "switches", "label-47")[0])}
	found = wheel.measure(board, views, sight, label)
	machines = found["machines"]
	text = (f"the manual's drawing of the wheel's board (PDF page 155) gives the part's place on the board, and {sum(found['photographs'].values())} readings of the lamps around its rim on {len(found['photographs'])} photographs of {len(machines)} machines how the upright board stands; "
	        f"one machine alone moves no part of the board by more than {max(item['moves'] for item in machines.values()):.3f}, one reader alone or another lens by no more than {max(found['readers'], found['lenses']):.3f}, and the manual's drawing of the playfield from above (PDF page 7) puts the home opto {found['drawn']['OPTO1']:.3f} away")
	for name, (x, y) in found.pop("places").items():
		places[f"wheel-{name}"] = {"x": x, "y": y, "sources": [MANUAL, PHOTOS, WHEEL_BOARD, CAMERAS, REGISTER], "text": text}
	return {"trough": trough_figures, "reflector_bulbs": bulbs(views, sight), "wheel": found}, places


LAYOUT = Layout(
	stem=STEM, driver="wof_500", manual=MANUAL, table=TABLE, photos=PHOTOS, register=REGISTER, cameras=CAMERAS,
	pages={"board": "the table's picture of the bare board", "underside": "the manual's drawing of the underside with the G.I. lamps (PDF page 113)", "inserts": "the manual's drawing of the underside with the terminal strips (PDF page 116)", "switches": "the manual's drawing of the switch locations from above (PDF page 7)"},
	plan=PLAN, gi=GI, cabinet_coils=frozenset({24}),
	gi_text=("Placements 1 to 37 are the sockets in the playfield: 1 to 12 belong to circuit 1, 13 to 23 to circuit 2 and 24 to 37 to circuit 4, as the letters B, Y and V on PDF page 113 mark them. 38 to 41 are the reflector lamps on the left slingshot's plastic (circuit 2), on the right slingshot's plastic, on the sign over the mini ramp and on the right plastic ramp (circuit 3). "
	         "Each of the four can be turned, so its place is the fixed foot of its mount and not its bulb, which the photographs show 0.036 to 0.056 away on the left slingshot, 0.035 to 0.054 on the right one, 0.043 to 0.052 on the sign and 0.044 to 0.071 on the ramp. 42 to 51 are the bulbs of the back panel from left to right (circuit 3), whose y is the rear edge."),
	middles={"sling-left": ("sling-left-rear", "sling-left-front"), "sling-right": ("sling-right-rear", "sling-right-front"), "sw51": ("sw51-left", "sw51-right"), "sw53": ("sw53-left", "sw53-right")},
	panel={**{f"panel-{n:02d}": ("switches", f"panel-{n:02d}") for n in range(1, 11)}, "dome-26": ("switches", "dome-26"), "dome-32": ("switches", "dome-32")},
	checks=checks, displays={"display.mini": ("display",)},
)

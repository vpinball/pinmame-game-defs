"""Jurassic Park (1993) placements: the photo register over the table's playfield picture, cameras for the raised parts, and the clear subway."""
from __future__ import annotations

import functools
import json
import math
from pathlib import Path
from typing import Any, Callable

from pinmame_game_defs.jsonio import load_json
import photo_camera_stability as camera_stability
import photo_cameras as cameras
import photo_register_placements as placements
import playfield_register as register

MACHINE_ID = "data-east.jurassic-park.1993"
TABLE = "vpx-table.jurassic-park.dark-and-friends-1-03"
MANUAL = "manual.jurassic-park.1993"
TOPIC = "photos.jurassic-park.topic"
MARKET = "photos.jurassic-park.market"
SCAN = "photos.jurassic-park.playfield-scan"
PHOTOS = Path("by-machine") / MACHINE_ID / "photos"
FOLDERS = {
	"topic": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-topic", "a345b6495a3fa2463f215450ce527287bb23e0615220e3006fd6a5d9cede49d1"),
	"market": ("PINMAME_MANUALS_ROOT", PHOTOS / "pinside-market", "d107b7dc088e1df5af9b06bb40bfe49cbf2e482ea10a4c0cfa462a09ac882a86"),
	"scan": ("PINMAME_MANUALS_ROOT", PHOTOS / "playfield-scan", "fbbea86c53b12e8b95434e76e0d8b19b00612ce7547fb0738b6a4cdda7773bf5"),
}
CAMERAS = Path("tools/seeds/data-east/jurassic-park-1993-photo-cameras.json")
CAMERAS_SHA = "ac0c4f879cbcd185e2dbe35fa0237901425f48c4c574a588d373f82658a4a7b0"

Planned = str | tuple[str, ...]
WINDOWS: dict[int, Planned] = {
	1: ("visitor-small", "visitor-big"), 3: "brachio-map", 4: "spitter-map", 5: "herrera-map", 6: "baryonyx-map", 7: "tricera-map", 8: "gallimimus-map", 10: ("mosquito-small", "amber-hole"),
	11: "crt-electric", 12: "crt-spitter", 13: "crt-2ball", 14: "crt-boot", 15: "crt-raptor", 16: "crt-extra", 19: ("helo-small", "helo-big"), 20: "crt-mosquito", 21: "crt-feed", 22: "crt-bone", 23: "crt-escape",
	24: "crt-stampede", 25: "spitter-1", 26: "spitter-2", 27: "spitter-3", 28: ("dock-small", "dock-big"), 29: "jackpot-loop", 30: "jackpot-ramp", 35: "adv-x", 36: "tricera-low", 37: "trex-map", 38: "herrera-low",
	39: "herrera-top", 40: "brachio-low", 41: "letter-c", 42: "letter-h", 43: "letter-a", 44: "letter-o", 45: "letter-s", 49: "baryonyx-target", 50: "gallimimus-target", 51: "two-ball", 52: "raptor-round",
	53: "jackpot-small", 54: "danger", 55: ("special-left", "special-right"), 56: "shoot-again", 59: "brachio-top", 61: "egg", 63: "extra-ball", 64: "missile",
}
ROLLOVERS = {17: "slot-outer-low", 18: "slot-outer-top", 19: "slot-inner-low", 20: "slot-inner-top", 21: "slot-outlane-right", 22: "slot-return-right", 23: "slot-return-left", 24: "slot-outlane-left"}
# Position -> address of its switch and of its coil.
KICK_HOLES = {"left-scoop": (35, 4), "trex-saucer": (55, 7), "right-saucer": (56, 1), "vuk": (61, 5)}
SLINGSHOTS = {"sling-left-slot": (43, 20), "sling-right-slot": (44, 21)}
# The same with the bumper's lamp.
BUMPERS = {"bumper-top": (45, 17, 31), "bumper-left": (46, 18, 62), "bumper-right": (47, 19, 32)}
TREX_SWITCHES, TREX_CONTROLS = (31, 32, 36, 57, 58), (12, 13, 14, 15)
GI = 11
ILLUMINATION = (
	"sling-left-1", "sling-left-2", "sling-left-3", "sling-left-4", "sling-right-1", "sling-right-2", "sling-right-3", "sling-right-4", "inlane-hole-left", "inlane-hole-right", "lite-dock", "lite-adv", "side-hole-1", "side-hole-2",
	"side-hole-3", "left-hole", "right-hole-a", "right-hole-b", "right-hole-c", "right-edge-hole-1", "right-edge-hole-3", "raptor-hole-1", "raptor-hole-2", "raptor-hole-3", "raptor-hole-4", "raptor-hole-5", "raptor-hole-6",
	"corner-hole-right-small", "corner-hole-1", "corner-hole-3", "corner-hole-4")
FLASHERS: dict[int, Planned] = {
	25: ("raptor-flash-1", "raptor-flash-2"), 26: ("flash-front-right", "flash-hole-right", "window-right"), 27: ("flash-orbit-4", "flash-orbit-1", "flash-orbit-3", "flash-orbit-2"),
	28: ("window-1", "window-3", "window-5", "corner-hole-right"), 29: ("window-2", "window-4", "window-6", "corner-hole-2"), 30: ("flash-front-left", "flash-hole-left", "window-left"),
	31: ("trex-lane-flash", "flash-bumper-2", "flash-bumper-3", "flash-bumper-1"), 32: ("flash-captive", "amber-hole"),
}
# Device ids behind the output addresses.
OUTPUTS = {
	1: "device.boat-dock-eject", 2: "device.trough-release", 3: "device.autolaunch", 4: "device.left-scoop-eject", 5: "device.right-vuk", 6: "device.ramp-diverter", 7: "device.t-rex-saucer-eject", 9: "device.raptor-pit", 11: "device.gi",
	12: "device.t-rex-left-right-select", 13: "device.t-rex-mouth", 14: "device.t-rex-up-down-motor", 15: "device.t-rex-left-right-motor-on-off", 16: "device.trough-lockout", 17: "device.top-jet-bumper", 18: "device.left-jet-bumper",
	19: "device.right-jet-bumper", 20: "device.left-slingshot", 21: "device.right-slingshot", 25: "device.flasher-1-top-middle", 26: "device.flasher-2-middle-right", 27: "device.flasher-3", 28: "device.flasher-4-right",
	29: "device.flasher-5-left", 30: "device.flasher-6-middle-left", 31: "device.flasher-7", 32: "device.flasher-8",
}
SWITCHES = {
	9: "switch.drain", 10: "switch.trough-5", 11: "switch.trough-4", 12: "switch.trough-3", 13: "switch.trough-2", 14: "switch.trough-1-launch-position", 15: "switch.shooter-lane-lockout", 16: "switch.shooter-lane",
	17: "switch.outer-loop-low", 18: "switch.outer-loop-top", 19: "switch.inner-loop-low", 20: "switch.inner-loop-top", 21: "switch.right-outlane", 22: "switch.right-return", 23: "switch.left-return", 24: "switch.left-outlane",
	25: "switch.spitter-target-1-bottom", 26: "switch.spitter-target-2-middle", 27: "switch.spitter-target-3-top", 29: "switch.raptor-pit", 31: "switch.t-rex-right", 32: "switch.t-rex-left", 33: "switch.right-ramp-enter",
	34: "switch.right-ramp-exit", 35: "switch.left-scoop", 36: "switch.t-rex-center", 37: "switch.middle-scoop-trough", 38: "switch.herrerasaurus-low", 39: "switch.herrerasaurus-top", 40: "switch.brachiasaurus-low",
	43: "switch.left-slingshot", 44: "switch.right-slingshot", 45: "switch.jet-bumper-top", 46: "switch.jet-bumper-left", 47: "switch.jet-bumper-right", 48: "switch.mosquito-captive-ball", 49: "switch.baryonyx-target",
	50: "switch.gallimimus-target", 52: "switch.gallimimus-target.52", 53: "switch.brachiasaurus-top", 55: "switch.t-rex-saucer", 56: "switch.boat-dock-saucer", 57: "switch.t-rex-top-up", 58: "switch.t-rex-forward-down",
	59: "switch.t-rex-trough", 60: "switch.right-scoop-trough", 61: "switch.right-vuk",
}
# What the published ids name after the role, where that is not the address.
SWITCH_ENDS = {16: "swpls", 43: "leftslingshot", 44: "rightslingshot", 61: "vuk", **{n: "trex-pivot" for n in TREX_SWITCHES}}
COIL_ENDS = {
	1: "sw56", 2: "ballrelease", 3: "plunger1", 4: "sw35", 5: "vuk", 6: "diverter_on", 7: "sw55", 9: "sw29", 12: "trex-pivot", 13: "trex-jaw", 14: "trex-pivot", 15: "trex-pivot", 16: "lockout", 17: "sw45", 18: "sw46", 19: "sw47",
	20: "leftslingshot", 21: "rightslingshot",
}
FLASHER_ENDS = {
	25: ("l1r", "l1ra"), 26: ("l2rb", "l2r", "l2ra"), 27: ("l3r", "l3ra", "l3rb", "l3rd"), 28: ("l4r", "l4ra", "l4rb", "l4rc"), 29: ("l5r", "l5ra", "l5rb", "l5rc"), 30: ("l6ra", "l6r", "l6rb"), 31: ("l7ra", "l7rb", "l7rc", "l7rd"),
	32: ("l8r", "l8ra"),
}
TARGETS = {25: "spitter-front", 26: "spitter-middle", 27: "spitter-rear", 38: "herrerasaurus-low", 39: "herrerasaurus-top", 40: "brachiosaurus-low", 49: "red-baryonyx", 50: "gallimimus", 52: "triceratops", 53: "brachiosaurus-top"}
# Raised parts: device -> (end of the published id, part of the camera seed).
RAISED: dict[placements.Key, tuple[tuple[str, str], ...]] = {
	("lamp", 2): (("l2", "arch-t"),), ("lamp", 47): (("l47", "arch-r"),), ("lamp", 48): (("l48", "arch-e"),), ("lamp", 60): (("l60", "arch-x"),),
	("lamp", 17): (("l17", "left-scoop-bottom"),), ("lamp", 18): (("l18", "left-scoop-top"),), ("lamp", 33): (("l33", "centre-scoop-bottom"),), ("lamp", 34): (("l34", "centre-scoop-top"),),
	("lamp", 57): (("l57", "right-scoop-bottom"),), ("lamp", 58): (("l58", "right-scoop-top"),), ("lamp", 46): (("l46", "gate-lamp-left"), ("l46a", "gate-lamp-right")), ("lamp", 37): (("l37a", "box-lamp"),),
	**{("switch", n): ((f"sw{n}", part),) for n, part in TARGETS.items()}, ("switch", 33): (("sw33", "ramp-loop"),), ("switch", 34): (("sw34", "ramp-strap"),),
	**{("switch", n + 8): ((f"sw{n + 8}", f"trough-{n}"),) for n in range(1, 7)},
	("solenoid", GI): ((str(len(ILLUMINATION) + 1), "gate-spot"), (str(len(ILLUMINATION) + 2), "box-spot")),
}
# The same part on other machines' photographs, which is reported and decides nothing.
FURTHER = {
	"gate-lamp-left": "gate-lamp-left-m2", "gate-lamp-right": "gate-lamp-right-m2", "centre-scoop-top": "centre-scoop-top-m2", "centre-scoop-bottom": "centre-scoop-bottom-m2", "right-scoop-top": "right-scoop-top-m2",
	"right-scoop-bottom": "right-scoop-bottom-m2", "box-lamp": "box-lamp-m2", "ramp-loop": "ramp-loop-m2",
}
# The table objects of the same switches that lie farther from the part than the limit.
MISPLACED = {33: "sw33", 34: "sw34", 59: "sw59"}


def _plan() -> dict[placements.Key, Planned]:
	plan: dict[placements.Key, Planned] = {("lamp", n): name for n, name in WINDOWS.items()}
	plan.update({("switch", n): name for n, name in ROLLOVERS.items()})
	for name, (switch, coil, lamp) in BUMPERS.items():
		plan.update({("switch", switch): name, ("solenoid", coil): name, ("lamp", lamp): name})
	for name, (switch, coil) in (KICK_HOLES | SLINGSHOTS).items():
		plan.update({("switch", switch): name, ("solenoid", coil): name})
	plan.update({("switch", n): "trex-centre" for n in TREX_SWITCHES} | {("solenoid", n): "trex-centre" for n in TREX_CONTROLS})
	plan.update({("switch", 15): "trough-end", ("switch", 16): "lane-slot-middle", ("switch", 29): "slot-raptor", ("switch", 37): "centre-scoop", ("switch", 48): "captive-slot"})
	plan.update({("solenoid", 2): "trough-end", ("solenoid", 3): "lane-slot-front", ("solenoid", 6): "diverter-hole", ("solenoid", 9): "slot-raptor", ("solenoid", GI): ILLUMINATION, ("solenoid", 16): "lock-coil"})
	plan.update({("solenoid", n): name for n, name in FLASHERS.items()})
	return plan


def device_id(key: placements.Key) -> str:
	return {"switch": SWITCHES, "solenoid": OUTPUTS}[key[0]][key[1]] if key[0] != "lamp" else f"lamp.outputs-{key[1]}"


def role_of(key: placements.Key) -> str:
	return "emitter" if key[0] == "solenoid" and (key[1] == GI or key[1] > 24) else placements.ROLES[key[0]]


def _published_ids(plan: dict[placements.Key, Planned]) -> dict[placements.Key, tuple[str, ...]]:
	ids = {}
	for key, planned in plan.items():
		group, address = key
		count = 1 if isinstance(planned, str) else len(planned)
		if group == "lamp":
			ends = (f"l{address}", f"l{address}a")[:count]
		elif group == "switch":
			ends = (SWITCH_ENDS.get(address, f"sw{address}"),)
		elif address == GI:
			ends = tuple(str(n) for n in range(1, count + 1))
		else:
			ends = FLASHER_ENDS[address] if address in FLASHER_ENDS else (COIL_ENDS[address],)
		ids[key] = tuple(f"{device_id(key)}.{role_of(key)}-{end}" for end in ends)
	return ids


PLAN = _plan()
_WINDOW = "the window in the board; the bulb stands in a socket below it"
_HOLE = "the ball's hole in the board; the coil and the switch hang below it"
_BUMPER = "the jet bumper's centre"
_SLING = "the slot of the kicker arm in the board"
_TREX = "the middle of the opening in the board in which the dinosaur stands; its switches, motors, relays and jaw coil belong to the mechanism above and below it"
_TROUGH_END = "the rear right end of the ball trough, where the staged ball rests"
_TARGET = "the table's target, which photographs of the assembled playfield confirm"
_SCOOP = "the tip of the bulb's coloured cap, on the bracket over the scoop; the two caps stand one above the other"
_ARCH = "the table's light, which photographs of the letter's lens on the raised arch confirm"
_TROUGH = "the switch's body on the trough's switch plate, measured on undersides of two machines"
_SUBWAY = ("the switch's body on the bottom of the clear subway below the board, seen on undersides of two machines, at the depth that the manual's Under Chute Assembly drawing gives the channel")
PROJECTIONS: dict[placements.Key, str] = {
	**{("lamp", n): _WINDOW for n in WINDOWS if n not in (1, 10, 19, 28, 37, 55, 64)}, **{("lamp", n): "the two windows in the board; one bulb stands below each" for n in (1, 19, 28, 55)},
	("lamp", 10): "the window in the board, and the hole at the rear behind the captive ball, in which the second bulb stands", ("lamp", 37): "the T-Rex window of the map, and the bulb on the T-Rex paddock's box, which stands above the board",
	("lamp", 64): "the wide window in the board; both bulbs stand below it", **{("lamp", lamp): _BUMPER + "; the bulb is in the bumper's body" for _, _, lamp in BUMPERS.values()},
	**{("lamp", n): _SCOOP for n in (33, 34, 57, 58)}, **{("lamp", n): _SCOOP + ". Measured on one machine; on others the bracket holds the caps elsewhere" for n in (17, 18)}, **{("lamp", n): _ARCH for n in (2, 47, 48, 60)}, ("lamp", 46): "the lamps on the gate over the entrance of the right ramp, the left one first",
	**{("switch", n): "the slot in the board in which the rollover's wire stands" for n in ROLLOVERS}, **{("switch", n): _TARGET for n in TARGETS}, **{("switch", n): _TREX for n in TREX_SWITCHES},
	**{("switch", switch): _BUMPER for switch, _, _ in BUMPERS.values()}, **{("solenoid", coil): _BUMPER for _, coil, _ in BUMPERS.values()},
	**{(group, address): _HOLE for pair in KICK_HOLES.values() for group, address in zip(("switch", "solenoid"), pair)}, **{(group, address): _SLING for pair in SLINGSHOTS.values() for group, address in zip(("switch", "solenoid"), pair)},
	**{("switch", n): _TROUGH for n in range(9, 15)}, ("switch", 15): _TROUGH_END + " on the switch", ("switch", 16): "the middle of the slot at the foot of the shooter lane, in which the rollover's wire stands",
	("switch", 29): "the slot in the raptor pit's lane, in which the switch's wire stands", ("switch", 33): "the pivot of the wire loop that swings in the ramp's entrance, halfway between its two upper ends",
	("switch", 34): "the metal strap over the ramp's channel that carries the switch", ("switch", 37): "the scoop's hole in the board; the switch hangs below it", ("switch", 48): "the slot of the captive ball's switch in the board",
	("switch", 59): _SUBWAY, ("switch", 60): _SUBWAY,
	**{("solenoid", n): _TREX for n in TREX_CONTROLS}, ("solenoid", 2): _TROUGH_END + ", from which the coil lifts it into the shooter lane", ("solenoid", 3): "the front end of the shooter lane's slot, where the launcher's plunger strikes the ball",
	("solenoid", 6): "the hole of the diverter's pivot in the board", ("solenoid", 9): "the slot in the raptor pit's lane, along which the kicker strikes the ball",
	("solenoid", 16): "the coil of the Lock Ball Assembly below the board, on two photographs of one machine; the manual's coil drawing prints its number 0.01 away",
	("solenoid", GI): "the playfield bulbs that the relay switches, each its socket's hole in the board, the clip socket on a slingshot or lane guide, or the spotlight; the last two are the spotlights on the ramp's gate and on the T-Rex paddock's box, measured on one machine each, which stand elsewhere on others. The relay is on the power supply board",
	("solenoid", 25): "the two holes of the flash lamps in the raptor pit", ("solenoid", 26): "the hole at the right front, the hole of the dome on the right side and the window beside it",
	("solenoid", 27): "the four windows along the two orbits", ("solenoid", 28): "windows 1, 3 and 5 under the right ramp and the hole of the red dome in the rear right corner",
	("solenoid", 29): "windows 2, 4 and 6 under the right ramp and the hole of the red dome in the rear left corner", ("solenoid", 30): "the hole at the left front, the hole of the dome on the left side and the window beside it",
	("solenoid", 31): "the hole beside the T-Rex lane and the three holes between the bumpers", ("solenoid", 32): "the hole behind the captive ball's target and the hole at the rear that it shares with the second bulb of lamp 10",
}

GAME = placements.Game(
	machine_id=MACHINE_ID, title="Jurassic Park (Data East 1993)", driver="jupk_513", definition=Path("machines/partial/data-east/jurassic-park-1993.json"),
	geometry=Path("tools/seeds/data-east/jurassic-park-1993-geometry.json"), geometry_sha256="8aae3b43d75c887f3982976f05f2127abfc577ca5a7b23d401914be7b302ae2f",
	register=Path("tools/seeds/data-east/jurassic-park-1993-photo-register.json"), register_sha256="bc361e0477a655c438906bfe7e1f627cedd67fe0037185afe4cb3eb4f2bbd54e",
	table=placements.Table(source=TABLE, folder=Path("data-east/jurassic-park-1993"), filename="tables/de-1.03-dcd0e2e88abe/Jurassic Park (Data East 1993)1.03.vpx",
		sha256="dcd0e2e88abe9bf9956e2dba57bd8abd7891a668d49666c22ea0fd2b6e740ba9", size=128135168, manifest_sha256="7f2797c57ef9f92be9a7b6cb8affa1f189b52460ae1158c6dd10b26f8442af78",
		file_count=1045, byte_count=151666688, script_sha256="8d5045162f3ad7011e924b424a12123ffc0fcee49c598a8d6b649cd993e21b8b", extracted="extractions/de-1.03-dcd0e2e88abe"),
	page_sources={"photos/pinside-topic/": TOPIC, "photos/pinside-market/": MARKET, "photos/playfield-scan/": SCAN, "/render/": MANUAL, "extractions/de-1.03-dcd0e2e88abe/": TABLE},
	picture_folders=tuple(FOLDERS.values()), plan=PLAN, frame_picture="which the table's author drew over a real playfield, perhaps over the retained scan (the two count as one source)",
	projections={key: text for key, text in PROJECTIONS.items() if key in PLAN}, extra_sources={key: (MANUAL,) for key in PLAN if key != ("solenoid", GI)},
	roles={key: "emitter" for key in PLAN if role_of(key) == "emitter" and key[0] == "solenoid"}, published_ids=_published_ids(PLAN))
SEEDS = {GAME.geometry: GAME.geometry_sha256, GAME.register: GAME.register_sha256, CAMERAS: CAMERAS_SHA}


def camera_seed(root: Path) -> dict[str, Any]:
	if not (root / CAMERAS).is_file() or placements.sha(root / CAMERAS) != CAMERAS_SHA:
		raise RuntimeError(f"spatial evidence absent or changed: {CAMERAS}")
	return load_json(root / CAMERAS)


def matched(root: Path) -> dict[str, register.Point]:
	"""The places of the flat parts that the cameras are fitted to: reads of the scanned board and of the playfield picture, table objects and register positions."""
	geometry, seed = placements.read_seeds(GAME, root)
	[frame] = [page for page in seed["pages"].values() if page.get("frame") == "table"]
	size, scan = (frame["image"]["width"], frame["image"]["height"]), seed["pages"]["board-scan"]
	objects = {name: (o["x"], o["y"]) for name, o in geometry["objects"].items()}
	onto = register.homography(register._pairs(seed, "board-scan", objects))
	points = {name: register.project(onto, tuple(read["pixel"])) for name, read in scan["reads"].items()}
	points.update({name: (read["pixel"][0] / size[0], read["pixel"][1] / size[1]) for name, read in frame["reads"].items()} | objects)
	points.update({name: (item["x"], item["y"]) for name, item in register.evaluate(seed, objects)["positions"].items()})
	return points


def _subway(seed: dict[str, Any], points: dict[str, register.Point]) -> dict[str, dict[str, Any]]:
	"""The two switches on the clear subway, each seen on one photograph of either machine.

	A single photograph places a part whose height is known. The Under Chute Assembly drawing gives the channel's depth below the board, and the switch's body lies between its
	bottom and the body's own thickness farther down. The place is the mean of the two photographs' places at these two heights. The test takes each photograph alone: how far from
	the published place it can put the switch, with every lens that its controls allow, at both heights, with either reader's read moved by the readers' difference in eight directions.
	"""
	chute, bounds = seed["chute"], tuple(seed["bounds"])
	depth = chute["depth"]
	bottom = (depth["channel_bottom"] - depth["plate_top"]) / depth["dots_per_inch"] / depth["scale"] * depth["units_per_inch"]
	heights = (-bottom, -bottom - chute["switch_body_units"])
	work = camera_stability._Seed(seed, points, False, "controls")
	drawn, result = _drawn_subway(chute, points, bounds), {}
	for number, item in chute["switches"].items():
		views = {}
		for key in chute["photos"]:
			photo = seed["photos"][key]
			views[key] = ([state[key] for state in work.states(key)], (photo["image"]["width"], photo["image"]["height"]), photo["reads"][item["read"]], photo["second_reads"][item["read"]])
		errors = {key: max(1.0, math.dist(first, second)) for key, (_, _, first, second) in views.items()}

		def seen(key: str, camera: cameras.Vector, pixel: Any, height: float) -> register.Point:
			return tuple(cameras.locate_level(camera, views[key][1], tuple(pixel), height, bounds)[:2])

		def mean(a: register.Point, b: register.Point) -> register.Point:
			return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
		first, second = chute["photos"]
		best = {height: {key: seen(key, views[key][0][0], views[key][2], height) for key in views} for height in heights}
		place = mean(*(mean(*pair.values()) for pair in best.values()))
		turns = [(math.cos(turn * math.pi / 4), math.sin(turn * math.pi / 4)) for turn in range(8)]
		reach = {key: max(
			register.distance(seen(key, camera, (read[0] + errors[key] * x, read[1] + errors[key] * y), height), place)
			for camera in views[key][0] for read in views[key][2:] for height in heights for x, y in turns) for key in views}
		result[number] = {"x": round(place[0], 3), "y": round(place[1], 3), "heights": [round(h) for h in heights], "photos": {key: [[round(v, 3) for v in best[height][key]] for height in heights] for key in views},
			"apart": round(max(register.distance(*pair.values()) for pair in best.values()), 3), "read_error_pixels": {key: round(error, 1) for key, error in errors.items()}, "worst": {key: round(value, 4) for key, value in reach.items()},
			"drawn": [round(v, 3) for v in drawn[number]], "from_drawn": round(register.distance(drawn[number], place), 3)}
	return result


def _elsewhere(seed: dict[str, Any], points: dict[str, register.Point], located: dict[str, Any]) -> dict[str, dict[str, float]]:
	"""How many pixels the place of a part, measured on one machine, misses the same part on photographs of other machines."""
	bounds, result = tuple(seed["bounds"]), {}
	for part, reads in seed["elsewhere"].items():
		place, result[part] = located["parts"][part], {}
		for key, read in reads.items():
			photo = seed["photos"][key]
			size = (photo["image"]["width"], photo["image"]["height"])
			camera = cameras.solve_camera(photo["start"], size, camera_stability._controls(photo, seed["levels"], bounds, points), photo.get("focal"))
			seen = cameras.image_of(camera, size, [place["x"] * bounds[0], place["y"] * bounds[1], -place["height"]])
			result[part][key] = round(math.dist(seen, photo["reads"][read]), 1)
	return result


def _elsewhere_reason(seed: dict[str, Any], misses: dict[str, float]) -> str:
	seen = " and ".join(f"{miss} pixels on the {seed['photos'][key]['machine']}" for key, miss in misses.items() if miss > seed["pixel_limit"])
	return (f"it was measured on one machine, and it does not stand there on every machine: seen from there, the part is off by {seen}, more than the {seed['pixel_limit']} allowed. "
		"Resolution path: photographs of the part from two sides on further machines, to say where it usually stands")


def _drawn_subway(chute: dict[str, Any], points: dict[str, register.Point], bounds: tuple[float, float]) -> dict[str, register.Point]:
	"""Where the assembly drawing puts the switches when its three ball holes are laid over the board's: a bottom view, so mirrored, over two pages."""
	left = chute["manual"][0]

	def on_sheet(page: int, pixel: list[float]) -> complex:
		shift = (0.0, 0.0) if page == left else chute["join"]
		return complex(pixel[0] + shift[0], -pixel[1] - shift[1])
	pairs = []
	for name, hole in chute["holes"].items():
		ends = hole.get("between") or [hole["pixel"]]
		pairs.append((sum(on_sheet(hole["page"], end) for end in ends) / len(ends), complex(points[name][0] * bounds[0], points[name][1] * bounds[1])))
	middle, target = (sum(pair[i] for pair in pairs) / len(pairs) for i in (0, 1))
	turn = sum((b - target) * (a - middle).conjugate() for a, b in pairs) / sum(abs(a - middle) ** 2 for a, _ in pairs)
	result = {}
	for number, item in chute["switches"].items():
		spot = turn * (on_sheet(item["drawn"]["page"], item["drawn"]["pixel"]) - middle) + target
		result[number] = (spot.real / bounds[0], spot.imag / bounds[1])
	return result


@functools.lru_cache(maxsize=2)
def _measured(root: Path, digests: tuple[str, ...]) -> str:
	seed, points = camera_seed(root), matched(root)
	located = cameras.evaluate(seed, points)
	return json.dumps({"located": located, "elsewhere": _elsewhere(seed, points, located), "stability": camera_stability.evaluate(seed, points, lens_range="controls"), "lenses": camera_stability.lens_ranges(seed, points), "subway": _subway(seed, points)})


def measured(root: Path) -> dict[str, Any]:
	"""The raised parts, how far each can move, the lenses tried, and the subway's switches."""
	return json.loads(_measured(root, tuple(placements.sha(root / path) for path in SEEDS)))


def _subway_reason(number: str, item: dict[str, Any], limit: float) -> str:
	worst = max(item["worst"].values())
	return (f"two photographs of two machines show the switch, but their lines of sight meet too flatly to give its height, which therefore comes from the assembly drawing. One photograph alone can put it {worst} from the published "
		f"place, {'more than' if worst > limit else 'within'} the {limit} allowed, and laying the drawing over the board puts it {item['from_drawn']} away. No rule yet lets a drawing's depth settle a place. "
		"Resolution path: a sharp photograph of the underside's rear half from another side, with the clear subway fitted")


def raised_rows(root: Path) -> list[dict[str, Any]]:
	seed, points, result, rows = camera_seed(root), matched(root), measured(root), []

	def row(key: placements.Key, end: str, part: str, place: register.Point, worst: float, photos: set[str], basis: str, reason: str | None = None) -> None:
		sources = {TOPIC if "/pinside-topic/" in seed["photos"][name]["image"]["path"] else MARKET for name in photos}
		rows.append({"group": key[0], "address": key[1], "device_id": device_id(key), "placement_id": f"{device_id(key)}.{role_of(key)}-{end}", "part": part, "role": role_of(key), "x": place[0], "y": place[1],
			"status": "validated" if reason is None and worst <= seed["limit"] else "observed", "basis": basis, "projection": PROJECTIONS[key], "source_refs": [TABLE, *sorted(sources), MANUAL]})
		if rows[-1]["status"] == "observed":
			rows[-1]["reason"] = reason or f"its place moves by up to {worst} under the lenses that the photographs' controls allow and the readers' error, more than the {seed['limit']} allowed. Resolution path: further photographs of the part from other sides"
	for key, parts in sorted(RAISED.items()):
		for end, part in parts:
			item, seen = seed["parts"][part], result["located"]["parts"][part]
			place = points[item["object"]] if "object" in item else (seen["x"], seen["y"])
			misses = result["elsewhere"].get(part, {})
			reason = _elsewhere_reason(seed, misses) if any(miss > seed["pixel_limit"] for miss in misses.values()) else None
			row(key, end, part, place, result["stability"][part]["worst"], cameras._photos_of(item) | set(misses), "table object, confirmed by photographs" if "object" in item else "measured on photographs", reason)
	for number, item in result["subway"].items():
		row(("switch", int(number)), f"sw{number}", f"subway switch {number}", (item["x"], item["y"]), max(item["worst"].values()), set(item["photos"]), "measured on photographs at the drawing's depth", _subway_reason(number, item, seed["limit"]))
	return rows


def apply(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	devices, later = placements.devices_by_key(definition), []
	for row in raised_rows(root):
		key = (row["group"], row["address"])
		device = devices[key]
		if device["id"] != row["device_id"]:
			raise RuntimeError(f"{key} is {device['id']}, not {row['device_id']}")
		entry = {"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": {"status": row["status"], "source_refs": row["source_refs"]}}
		if key in PLAN:
			later.append((device, entry))
		elif "spatial" in device:
			device["spatial"]["placements"].append(entry)
			device["spatial"]["status"] = "observed" if "observed" in (row["status"], device["spatial"]["status"]) else row["status"]
		else:
			device["spatial"] = {"status": row["status"], "placements": [entry]}
			device["physical"]["notes"] += f" Position: {row['projection']}."
	placements.apply(GAME, definition, root)
	for device, entry in later:
		device["spatial"]["placements"].append(entry)
		if entry["provenance"]["status"] == "observed":
			device["spatial"]["status"] = "observed"
	return definition


def report(definition: dict[str, Any], root: Path) -> dict[str, Any]:
	data, seed, result, points, raised = placements.report(GAME, definition, root), camera_seed(root), measured(root), matched(root), raised_rows(root)
	data["seeds"][CAMERAS.as_posix()] = CAMERAS_SHA
	data["placement_count"] += len(raised)
	still_open = [{"placement_id": row["placement_id"], "reason": row["reason"]} for row in raised if row["status"] == "observed"]
	if still_open:
		data["unresolved"] += still_open
		data["format"], data["status"] = "pinmame-spatial-blockers", f"partial at {GAME.definition.as_posix()}"
		if definition["coverage"]["status"] != "partial":
			raise RuntimeError(f"{MACHINE_ID} is {definition['coverage']['status']} with unsettled placements")
	places = {row["address"]: (row["x"], row["y"]) for row in raised if row["group"] == "switch"}
	parts = result["located"]["parts"]
	data["raised"] = {
		"limit": seed["limit"], "pixel_limit": seed["pixel_limit"], "read_by": seed["read_by"], "levels": seed["levels"], "lenses_tried": result["lenses"], "stability": result["stability"], "parts": parts, "placements": raised,
		"further_machines": {part: {"part": other, "apart": round(register.distance((parts[part]["x"], parts[part]["y"]), (parts[other]["x"], parts[other]["y"])), 3)} for part, other in FURTHER.items()},
		"other_machines_off_by_pixels": result["elsewhere"], "subway": result["subway"], "table_objects_elsewhere": {str(n): {"object": name, "x": points[name][0], "y": points[name][1], "apart": round(register.distance(points[name], places[n]), 3)} for n, name in MISPLACED.items()},
		"not_used": seed["not_used"],
		"photos": {key: {"image": photo["image"]["path"], "sha256": photo["image"]["sha256"], "machine": photo["machine"], **result["located"]["photos"][key]} for key, photo in seed["photos"].items()}}
	return data


def report_markdown(data: dict[str, Any]) -> str:
	"""The audit in prose; the raised parts stand after what the shared module writes."""
	raised = data["raised"]
	lines = [placements.report_markdown(GAME, data).rstrip("\n"), "", "## Raised parts", "",
		f"{len(raised['photos'])} photographs locate what stands above the board or hangs below it. The camera of each is fitted to flat parts at their register positions, and a part stands where the lines of sight of two or "
		"more photographs meet. The lamps and the wire loop are seen on several photographs of one machine. The targets, the ramp exit's strap and the trough's switches are seen on one photograph each of two or three machines, "
		"which fits only parts that sit alike on all of them.", "", raised["read_by"], "",
		"| Photograph | Machine | Controls | Largest offset, pixels |", "| --- | --- | ---: | ---: |",
		*(f"| `{key}` {photo['image'].rsplit('/', 1)[-1]} | {photo['machine']} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in raised["photos"].items()), "",
		"Every photograph has its own lens. The test tries every lens, with and without distortion, that the photograph's controls allow, and moves all reads of a part at once by the readers' largest difference, at least one pixel, in "
		f"the directions that hurt most. A place counts when it moves by no more than {raised['limit']}. The column of mixed readers takes either reader's own read on each photograph; it decides nothing.", "",
		camera_stability.describe_ranges(raised["lenses_tried"]), "",
		"| Part | x | y | Height | Photographs | Table object, offset | Read error, pixels | Moves by at most | Readers mixed |", "| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |"]
	for name, item in raised["parts"].items():
		stable = raised["stability"][name]
		lines.append(f"| `{name}` | {item['x']} | {item['y']} | {item['height']} | {item['photos']} | {f'`{item['object']}`, {item['offset']}' if 'object' in item else '-'} | {stable['read_error_pixels']} | {stable['worst']} | {stable['mixed']} |")
	lines += ["", "The parts whose names end in `-m2` are the same parts on other machines. They are compared and decide nothing:", "", "| Part | On other machines | Apart |", "| --- | --- | ---: |",
		*(f"| `{part}` | `{item['part']}` | {item['apart']} |" for part, item in raised["further_machines"].items()), "",
		"The two lamps of the left scoop and the two spotlights of the illumination were measured on one machine each, and other machines carry them elsewhere. The table says how far, in pixels, the measured place misses the "
		f"part on photographs of other machines; {raised['pixel_limit']} are allowed. These four places stay observed.", "", "| Part | Photograph | Off by, pixels |", "| --- | --- | ---: |",
		*(f"| `{part}` | `{key}` | {miss} |" for part, misses in raised["other_machines_off_by_pixels"].items() for key, miss in misses.items()), "",
		"On the right scoop the two machines carry the green and the clear cap the other way round, so a scoop's lamps are told apart by their height, as the names Top and Bottom say.", "", "## The subway's switches", "",
		"Switches 59 and 60 sit below the clear subway that leads from the T-Rex, with a side arm from the right scoop, to the right up-kicker. One photograph each of two machines shows them. The manual's Under Chute Assembly drawing "
		"(printed page 69) gives the channel's depth, so each photograph places the switch by itself, and the published place is the mean of both. Both switches stay observed. The wires name the switches: white-orange at 59, white-yellow at 60.", "",
		"| Switch | x | y | Heights | The two photographs apart | Read errors, pixels | Farthest that one photograph alone can put it | Drawing laid over the board's holes | Apart |", "| ---: | ---: | ---: | --- | ---: | --- | --- | --- | ---: |"]
	for number, item in raised["subway"].items():
		lines.append(f"| {number} | {item['x']} | {item['y']} | {item['heights'][0]} to {item['heights'][1]} | {item['apart']} | {', '.join(f'`{k}` {v}' for k, v in item['read_error_pixels'].items())} | {', '.join(f'`{k}` {v}' for k, v in item['worst'].items())} | {item['drawn'][0]}, {item['drawn'][1]} | {item['from_drawn']} |")
	lines += ["", f"The limit for one photograph alone was {raised['limit']}. Switch 60 misses it. Switch 59 keeps it only with all controls of photograph `F`: with that photograph's 21 controls of the rear half, the first set tried, it "
		"could move by 0.027. Triangulating the two photographs without the drawing's depth fails too: the place of 60 moves by up to 0.075, and 59 has no stable solution. The last two columns are a comparison only: the drawing shows "
		"the subway without the board, and its three ball holes were laid over the board's.", "",
		"The table draws three of these switches elsewhere, where the photographs show no switch. Its objects are not used:", "", "| Switch | Table object | Place | From the published place |", "| ---: | --- | --- | ---: |",
		*(f"| {number} | `{item['object']}` | {item['x']}, {item['y']} | {item['apart']} |" for number, item in raised["table_objects_elsewhere"].items()), "",
		"Reads that were not used:", "", *(f"- {name}: {reason}." for name, reason in raised["not_used"].items()), ""]
	return "\n".join(lines)


def verify_external(root: Path, configured_root: Callable[[str], Path | None]) -> None:
	placements.verify_external(GAME, root, configured_root)
	if (base := configured_root("PINMAME_MANUALS_ROOT")) is not None:
		for key, photo in camera_seed(root)["photos"].items():
			path = base / photo["image"]["path"]
			if not path.is_file() or placements.sha(path) != photo["image"]["sha256"]:
				raise RuntimeError(f"camera photograph absent or changed: {key}")

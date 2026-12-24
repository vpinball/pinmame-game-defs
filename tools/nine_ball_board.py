"""Where Nine Ball's playfield devices stand: the retained table's objects, each checked at an opening of real boards.

``tools/seeds/stern/nine-ball-1980-photo-register.json`` holds every point read on photographs of real boards: four bare or stripped boards, each
from above and from below, and three wired undersides of two machines and of one of those boards. Each photograph is fitted to the table's frame by the table
objects its reads name as controls. A placement is a table object that lies within the register's limit of its opening, or the opening itself
where the table has no object. A drop target stands in a slot it shares with the others of its bank, so its object is checked against its even
share of the slot between the slot's two ends. The balls of the lock lane rest one behind the other, so its two upper switches are checked
against the places of the second and third ball behind the kick-out hole. The two trough switches stand under a slot that no photograph shows
together with them, so they are placed on the slot at the mean of three photographs of two machines.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import nine_ball_data as data
import playfield_register

REGISTER_SEED_PATH = Path("tools/seeds/stern/nine-ball-1980-photo-register.json")
TABLE_SOURCE = "vpx-table.nine-ball-bord-1-0"
PINSIDE = "by-machine/stern.nine-ball.1980/pinside"
PINSIDE_MANIFEST_SHA256 = "5a824f2fb13414ced28321a8099327ca56445b8c1ec8816979186232c9062132"
TOPIC = "https://pinside.com/pinball/forum/topic/"
# photograph -> (retained file, SHA-256, topic and post, when it was fetched, what it shows)
PINSIDE_PHOTOS = {
	"a-top": ("a-top-bare-7418604-0.jpg", "e57b9a45229542c9ace46f7476639faa15ff549bc41b30d34ab8a9e7893da3ea",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:26:55Z",
		"Post 7418604: a new reproduction board, bare, from above"),
	"a-underside": ("a-underside-bare-7418604-5.jpg", "272f3b1f50144c8ea418f4a8bed1fb061626fdd9c2de4027e399d7f82d3e703d",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:26:57Z",
		"Post 7418604: the same new board, bare, from below"),
	"a-front": ("a-underside-front-7418604-38.jpg", "ff995ca831cdc43089c0cc11783778d198031aea0bb5b3f12dee07d1d3ecca5e",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:28:03Z",
		"Post 7418604: the front half of the same board from below, wired, with its mechanisms"),
	"a-wired": ("a-underside-wired-7418604-39.jpg", "1002ec335c5c66de4e242f295f72cbc6af7cd44653a2da4afe2e821822492db8",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:17Z",
		"Post 7418604: the whole of the same board from below, wired, with its mechanisms"),
	"b-top": ("b-top-stripped-7418604-18.jpg", "f55b5fe9adc75c5dd621f9d1b7d384d378414327301b37494470f64616042cbe",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:00Z",
		"Post 7418604: the same machine's original board from above, stripped of its plastics and mechanisms, with its lighting bulbs"),
	"b-underside": ("b-underside-bare-7418604-29.jpg", "f6b891a22b398d69ca39e171a12cd506264030f0a7dc087aa4c46cfeb0dd653a",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:04Z",
		"Post 7418604: the original board, bare, from below"),
	"b-left": ("b-underside-left-7418604-23.jpg", "8a39dc98ccb33ceb7371a7de39508ce8eef18d7868b44a2521c39ca255fc4ed4",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:31Z",
		"Post 7418604: the left side of the original board from below with its left drop targets removed, showing the lock lane's switches"),
	"c-top": ("c-top-bare-4690477-59.jpg", "951596ca9c3ad3b4b993e5a6a77d3f355538ab3aa270bd07944ca58ec1a4d5d9",
		"fs-stern-nine-ball-playfield-partially-restored#post-4690477", "2026-12-24T22:29:31Z",
		"Post 4690477: a third, original board, bare, from above"),
	"c-underside": ("c-underside-sockets-4690477-63.jpg", "60a9a32db9a426f967c2472f05624a54b708171c6a9115f0c19c7401a0e19acc",
		"fs-stern-nine-ball-playfield-partially-restored#post-4690477", "2026-12-24T22:29:34Z",
		"Post 4690477: the third board from below, stripped but for its board-mounted lighting sockets"),
	"d-top": ("d-top-bare-3124449-80.jpg", "758aee30a54d56e12ae251887d5d676adece9815a8cbea103298ab5623f69e6f",
		"1980-stern-nine-ball-restore-seshpilot#post-3124449", "2026-12-24T22:29:45Z",
		"Post 3124449: a fourth, original board, bare, from above"),
	"d-underside": ("d-underside-bare-3124449-78.jpg", "25a762dee7ba8145bdc6bbc20041ef2e5cf446640aec96dd1477d98585b0cc6f",
		"1980-stern-nine-ball-restore-seshpilot#post-3124449", "2026-12-24T22:29:42Z",
		"Post 3124449: the fourth board from below, bare but for its slingshot and kick-out coils"),
	"g-wired": ("g-underside-wired-4232533.jpg", "a47918661baece645f64477122e87aa2e6eb0da3496ccce1808a536770fa8aec",
		"nine-ball-overhaul-my-attempt-to-resurrect-a-long-dormant-machine#post-4232533", "2026-12-24T22:30:53Z",
		"Post 4232533: the complete, wired underside of another machine, with its mechanisms"),
	"a-rear": ("a-underside-rear-7418604-35.jpg", "da9da8ff1b513d1f0eae9db018e52d3a1c9f5b2dff1be2d7b9a07a5e2e99d5f5",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:28:06Z",
		"Post 7418604: the rear of the new board from below, wired, with its mechanisms"),
	"a-middle": ("a-underside-middle-7418604-36.jpg", "6a58ec7a82d7e97b1148e3af009a6ff410003cbf0ffa30d1e20beaecf0533f99",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:57Z",
		"Post 7418604: the middle of the new board from below, wired, with the pop bumper"),
	"b-rear": ("b-underside-rear-7418604-22.jpg", "3a4e0d017afb4ad318cd7d64e604a9d9d9a50a2e36513d2655716fa4b04ae701",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:29Z",
		"Post 7418604: the rear of the original board from below, wired, without its pop bumper and left drop targets"),
	"g-rear": ("g-underside-rear-4261704-197.jpg", "d316df01bfdcd62c7b250ba38df8742de07bb662221d9bad4c9a5d5e1ead0835",
		"nine-ball-overhaul-my-attempt-to-resurrect-a-long-dormant-machine#post-4261704", "2026-12-24T22:49:02Z",
		"Post 4261704: the rear of the other machine's underside with its center drop targets removed"),
	"a-lit": ("a-lit-rear-7418604-45.jpg", "1a00002916051bc91cc8b71e2446584f4005e1ec5881b4a38f3a4eee8204fa06",
		"stern-nine-ball-playfield-swap#post-7418604", "2026-12-24T22:27:55Z",
		"Post 7418604: the rear of the rebuilt machine with all its lamps lit"),
	"h-play": ("h-play-rear-3165088-436.jpg", "47da954c8c9c37dc507bce183c9ba2c35e1837b5b7555d8ed8aacc69300a1fb9",
		"stern-nine-ball-fried-up-stern-nine-ball-fully-operational#post-3165088", "2026-12-24T22:47:48Z",
		"Post 3165088: the rear of another machine in play"),
}


def page_source(page: str) -> str:
	return f"photo.nine-ball.{page}"


# bank of targets, rear or left end first -> the register's two ends of its slot.
BANKS = {
	("sw10", "sw12", "sw14", "sw16"): ("bank-a-end-rear", "bank-a-end-front"),
	("sw15", "sw13", "sw11", "sw9"): ("bank-b-end-rear", "bank-b-end-front"),
	("sw18", "sw19", "sw20"): ("cb-end-left", "cb-end-right"),
	("sw22", "sw23", "sw24"): ("rb-end-rear", "rb-end-front"),
	("sw21",): ("loop-end-left", "loop-end-right"),
}
SHARE_WORDS = {1: "slot", 3: "third of the slot", 4: "quarter of the slot"}
# The retained table's Spinner.sw5.json: length across the lane, without rotation.
SPINNER_LENGTH = 100.0
# A ball's diameter in VPX units (1 1/16 inch).
BALL = 50.0
# Trough switch -> the read of its body on the wired undersides, which are photographs of two machines.
TROUGH_READS = {36: "trough-switch-right", 37: "trough-switch-left"}
TROUGH_PAGES = ("a-wired", "a-front", "g-wired")
WIRE_PAGE, WIRE_READ = "b-left", "lock-wire-middle"

# What stands in an opening, where "its window in the board" does not say it.
OPENING_WORDS = {
	"outhole": "the middle of the round part of the outhole cut-out",
	"bumper-hole": "the middle of the pop bumper's opening",
	"dead-bumper": "the middle of the dead bumper's opening",
	"gate-hole": "the round opening at the rear left corner through which the roll-under gate works its switch",
	"stand-up": "the opening of the stand-up target",
	"lock-hole": "the middle of the kick-out hole",
	"shooter-slot": "the middle of the slot in the shooter lane",
	"left-lane": "the middle of the rollover's slot",
	**{f"lane-{side}-{part}": "the middle of the rollover's slot" for side in ("left", "right") for part in ("outer", "inner")},
	**{f"flipper-{name}": "the opening of the flipper's shaft" for name in ("left", "right")},
	**{f"sling-{side}-kicker": "the opening of the kicker's arm" for side in ("left", "right")},
	**{f"sling-{side}-2": "the rear one of the slingshot's two inner round openings" for side in ("left", "right")},
	**{f"sling-{side}-3": "the front one of the slingshot's two inner round openings" for side in ("left", "right")},
	**{f"sling-{side}-{number}": "the round opening of its socket" for side in ("left", "right") for number in (1, 4)},
	**{opening: "the opening of its window" for lights in data.INSERT_LIGHTS.values() for _, _, _, opening in lights},
	"spinner-wedge": "the opening of its window",
}

# Matrix switch -> its placements: suffix of the placement identity and where it stands.
SWITCH_PLACES: dict[int, tuple[tuple[str, str], ...]] = {
	4: (("", "opening:gate-hole"),), 5: (("", "spinner:sw5"),),
	17: (("", "sw17@dead-bumper"),), 25: (("", "sw25@lane-right-outer"),), 26: (("", "sw26@lane-left-outer"),), 27: (("", "sw27@lane-right-inner"),), 28: (("", "sw28@lane-left-inner"),),
	29: (("", "opening:sling-right-2"), ("-front", "opening:sling-right-3")), 30: (("", "opening:sling-left-2"), ("-front", "opening:sling-left-3")),
	31: (("", "sw31@bumper-hole"),), 32: (("", "sw32@left-lane"),), 33: (("", "opening:outhole"),), 34: (("", "sw34@lock-hole"),), 35: (("", "sw35@stand-up"),),
	36: (("", "trough:36"),), 37: (("", "trough:37"),), 38: (("", "lane:sw38:1"),), 39: (("", "lane:sw1:2"),), 40: (("", "opening:shooter-slot"),),
	**{address: (("", f"target:sw{address}"),) for address in (*range(9, 17), *range(18, 25))},
}
# Solenoid -> where it acts: the target a knock-down coil drops, the middle of the targets a reset coil raises, or the opening its part works in.
SOLENOID_PLACES: dict[int, str] = {
	1: "opening:sling-right-kicker", 2: "opening:sling-left-kicker", 5: "sw31@bumper-hole", 7: "opening:outhole", 8: "sw34@lock-hole",
	3: "bank:sw22", 4: "bank:sw18", 17: "bank:sw10+sw15", 20: "bank:sw21",
	**{address: f"target:sw{8 + spec['object']}" for address, spec in data.SOLENOIDS.items() if "object" in spec},
}
# The dead bumper's lamp, for which the table has no light of its own, stands under the bumper's cap.
DEAD_BUMPER_LAMP = "sw17@dead-bumper"
FLIPPER_OPENINGS = {"LeftFlipper": "flipper-left", "RightFlipper": "flipper-right"}
# The bulb filament of the retained table -> the round opening of its socket. The numbers 1-25 are those the placements were published with.
GI_OPENINGS = {
	1: "sling-left-4", 2: "sling-right-4", 3: "sling-left-1", 4: "sling-right-1", 5: "gi-left-front", 6: "gi-right-7", 7: "gi-right-5", 8: "gi-right-4", 9: "gi-right-3", 10: "gi-right-2",
	11: "gi-right-1", 12: "gi-rear-3", 13: "gi-rear-4", 14: "gi-rear-2", 15: "gi-target-1", 16: "gi-target-2", 17: "gi-rear-1", 18: "gi-loop-island", 19: "gi-left-rear", 20: "gi-bank-1",
	21: "gi-bank-2", 22: "gi-bank-3", 23: "gi-bank-4", 24: "gi-bank-5", 25: "gi-right-6",
}
# General-illumination emitter number -> where it stands.
GI_PLACES: dict[int, str] = {**{number: f"BulbFil{number}@{opening}" for number, opening in GI_OPENINGS.items()}, 26: "L30@spinner-wedge", 27: "sw31@bumper-hole"}
OPENING_WORDS.update({opening: "the round opening of its socket" for opening in GI_OPENINGS.values()})


def table_points() -> dict[str, tuple[float, float]]:
	"""Every table object a placement or a photograph's fit uses, normalized."""
	raw = {name: (item[1], item[2]) for name, item in data.OBJECTS.items()}
	raw.update({bulb: (x, y) for bulb, (x, y, _) in data.GI_BULBS.items()})
	raw.update({light: (x, y) for lights in data.INSERT_LIGHTS.values() for light, x, y, _ in lights})
	raw[data.WEDGE_LIGHT[0]] = data.WEDGE_LIGHT[1:]
	return {name: (round(x / data.TABLE_WIDTH, 6), round(y / data.TABLE_HEIGHT, 6)) for name, (x, y) in raw.items()}


def share(start: tuple[float, float], end: tuple[float, float], index: int, count: int) -> tuple[float, float]:
	"""The middle of the ``index``-th of ``count`` equal parts of the line from ``start`` to ``end``."""
	part = (2 * index + 1) / (2 * count)
	return start[0] + part * (end[0] - start[0]), start[1] + part * (end[1] - start[1])


class Board:
	"""The table's objects and the openings of real boards that check them."""

	def __init__(self, root: Path) -> None:
		self.seed = json.loads((root / REGISTER_SEED_PATH).read_text(encoding="utf-8"))
		self.points = table_points()
		self.register = playfield_register.evaluate(self.seed, self.points)
		self.openings = self.register["positions"]
		self.limit = self.seed["limit"]
		self.checks: dict[str, str] = {}
		self.used: set[str] = set()
		for name, found in self.openings.items():
			if not found["enclosed"] and "extrapolation" not in found:
				raise RuntimeError(f"{name}: no controls surround this opening and no two boards extrapolate it")
		if not set(self.seed["pages"]) <= set(PINSIDE_PHOTOS):
			raise RuntimeError("a photograph of the register has no source record")

	def pages_of(self, *names: str) -> list[str]:
		pages = []
		for name in names:
			position = self.seed["positions"][name]
			pages += [position["page"], *(check["page"] for check in position["checks"] if "page" in check)]
		return list(dict.fromkeys(pages))

	def photographs(self, *names: str) -> str:
		pages = self.pages_of(*names)
		boards = {self.seed["pages"][page]["board"] for page in pages}
		text = f"read on {len(pages)} photographs of {len(boards)} real boards"
		claims = [self.openings[name]["extrapolation"] for name in names if "extrapolation" in self.openings[name]]
		if claims:
			text += "; it lies outside the controls of two of them, of different boards, which agree within " + " and ".join(f"{claim['disagreement']}" for claim in claims) + " (see the spatial report)"
		return text

	def point(self, name: str) -> tuple[float, float]:
		return self.openings[name]["x"], self.openings[name]["y"]

	def near(self, name: str, here: tuple[float, float], there: tuple[float, float]) -> float:
		offset = playfield_register.distance(here, there)
		if offset > self.limit:
			raise RuntimeError(f"{name} lies {offset:.4f} from its opening, more than {self.limit}")
		return offset

	def read(self, page: str, name: str) -> tuple[float, float]:
		"""A read of a photograph in the table's frame, by the fit of all of the photograph's controls."""
		pairs = [(tuple(control["pixel"]), self.points[control["object"]]) for control in self.seed["pages"][page]["controls"]]
		return playfield_register.project(playfield_register.homography(pairs), tuple(self.seed["pages"][page]["reads"][name]["pixel"]))

	def trough(self, address: int) -> tuple[tuple[float, float], list[str], str, str]:
		"""A trough switch, on the centre line of the outhole's slot beside the body that the wired undersides show."""
		(x0, y0), (x1, y1) = self.point("outhole"), self.point("outhole-slot-end")
		self.used.update(("outhole", "outhole-slot-end", "apron-hole"))
		seen = []
		for page in TROUGH_PAGES:
			# The nearest opening the wired boards leave in view shows how far this photograph's fit may be trusted at the front edge.
			self.near(f"apron-hole on {page}", self.read(page, "apron-hole"), self.point("apron-hole"))
			x, _ = self.read(page, TROUGH_READS[address])
			if not x1 < x < x0:
				raise RuntimeError(f"trough switch {address} does not stand beside the slot on {page}")
			seen.append((x, y0 + (x - x0) / (x1 - x0) * (y1 - y0)))
		middle = tuple(round(sum(point[axis] for point in seen) / len(seen), 3) for axis in (0, 1))
		spread = max(playfield_register.distance(one, other) for one in seen for other in seen)
		if spread > self.limit:
			raise RuntimeError(f"trough switch {address}: the photographs differ by {spread:.4f}")
		return middle, [page_source(page) for page in dict.fromkeys((*TROUGH_PAGES, *self.pages_of("outhole", "outhole-slot-end")))], f"on the slot, mean of {', '.join(TROUGH_PAGES)}: largest difference {spread:.4f}", (
			f"on the centre line of the outhole's long slot, whose ends are {self.photographs('outhole', 'outhole-slot-end')}, beside the body of the {'right' if address == 36 else 'left'} one of the two microswitches "
			f"on the bracket at that slot: its mean place on three photographs of two wired machines, which lie at most {spread:.3f} apart")

	def lane(self, name: str, ball: int) -> tuple[tuple[float, float], list[str], str, str]:
		"""A switch of the lock lane: the table's trigger, at the place of the ball that rests ``ball`` diameters behind the kick-out hole."""
		hole, end = self.point("lock-hole"), self.point("lock-slot-end")
		self.used.update(("lock-hole", "lock-slot-end"))
		here = self.points[name]
		resting = (hole[0], hole[1] - ball * BALL / data.TABLE_HEIGHT)
		offset = self.near(name, here, resting)
		if not end[1] < here[1] < hole[1]:
			raise RuntimeError(f"{name} does not lie over the slot of the lock lane")
		pages = self.pages_of("lock-hole", "lock-slot-end")
		check = f"ball {ball + 1} behind lock-hole: {offset:.4f}"
		words = (f"at the retained table's {data.OBJECTS[name][0]} `{name}`, {offset:.3f} from the middle of the {'second' if ball == 1 else 'third'} ball resting in the lane, {'one diameter' if ball == 1 else 'two diameters'} behind the "
			f"first in the kick-out hole, and over the narrow slot behind the hole through which the switch's wire works (hole and slot are {self.photographs('lock-hole', 'lock-slot-end')})")
		if ball == 1:
			wire = self.near(f"{name} wire", here, self.read(WIRE_PAGE, WIRE_READ))
			pages = [*pages, WIRE_PAGE]
			check += f"; its wire at the slot on {WIRE_PAGE}: {wire:.4f}"
			words += f"; one underside shows that wire enter the slot {wire:.3f} from there, on the side of its bracket"
		return here, [TABLE_SOURCE, *(page_source(page) for page in dict.fromkeys(pages))], check, words

	def locate(self, spec: str) -> tuple[tuple[float, float], list[str], str, str]:
		"""The point, its sources, its check in short and the sentence for the device's note."""
		if spec.startswith("opening:"):
			opening = spec.removeprefix("opening:")
			self.used.add(opening)
			return self.point(opening), [page_source(page) for page in self.pages_of(opening)], f"opening {opening}", f"at {OPENING_WORDS[opening]}, {self.photographs(opening)}"
		if spec.startswith("target:"):
			name = spec.removeprefix("target:")
			bank, ends = next((bank, ends) for bank, ends in BANKS.items() if name in bank)
			self.used.update(ends)
			offset = self.near(name, self.points[name], share(*(self.point(end) for end in ends), bank.index(name), len(bank)))
			return self.points[name], [TABLE_SOURCE, *(page_source(page) for page in self.pages_of(*ends))], f"share {bank.index(name) + 1} of {len(bank)} of the slot {ends[0]} to {ends[1]}: {offset:.4f}", (
				f"at the retained table's {data.OBJECTS[name][0]} `{name}`, {offset:.3f} from the middle of {'its' if len(bank) == 1 else 'this target' + chr(39) + 's'} {SHARE_WORDS[len(bank)]}, whose ends are {self.photographs(*ends)}")
		if spec.startswith("bank:"):
			groups = [next((bank, ends) for bank, ends in BANKS.items() if name in bank) for name in spec.removeprefix("bank:").split("+")]
			targets = [name for bank, _ in groups for name in bank]
			ends = [end for _, pair in groups for end in pair]
			self.used.update(ends)
			middle = tuple(round(sum(self.points[name][axis] for name in targets) / len(targets), 6) for axis in (0, 1))
			slot = tuple(sum(self.point(end)[axis] for end in ends) / len(ends) for axis in (0, 1))
			offset = self.near(spec, middle, slot)
			return middle, [TABLE_SOURCE, *(page_source(page) for page in self.pages_of(*ends))], f"middle of {' and '.join(ends)}: {offset:.4f}", (
				f"at {'the retained table' + chr(39) + 's target' if len(targets) == 1 else f'the mean of the retained table{chr(39)}s {len(targets)} targets'}, {offset:.3f} from the middle of the "
				f"{'two slots' if len(groups) > 1 else 'slot'}, whose ends are {self.photographs(*ends)}")
		if spec.startswith("spinner:"):
			name = spec.removeprefix("spinner:")
			x, y = self.points[name]
			self.used.add("spinner-hole")
			end = self.near(name, (x + SPINNER_LENGTH / 2 / data.TABLE_WIDTH, y), self.point("spinner-hole"))
			return (x, y), [TABLE_SOURCE, *(page_source(page) for page in self.pages_of("spinner-hole"))], f"right end at the switch's opening: {end:.4f}", (
				f"at the middle of the retained table's Spinner `{name}`: its right end lies {end:.3f} from the round opening at which the switch's blade ends under the board and through which the spinner's wire works it, "
				f"{self.photographs('spinner-hole')}")
		if spec.startswith("trough:"):
			return self.trough(int(spec.removeprefix("trough:")))
		if spec.startswith("lane:"):
			_, name, ball = spec.split(":")
			return self.lane(name, int(ball))
		name, _, opening = spec.partition("@")
		self.used.add(opening)
		offset = self.near(name, self.points[name], self.point(opening))
		kind = data.OBJECTS[name][0] if name in data.OBJECTS else "bulb filament" if name in data.GI_BULBS else "Light"
		return self.points[name], [TABLE_SOURCE, *(page_source(page) for page in self.pages_of(opening))], f"opening {opening}: {offset:.4f}", (
			f"at the retained table's {kind} `{name}`, {offset:.3f} from {OPENING_WORDS[opening]}, {self.photographs(opening)}")

	def place(self, identifier: str, role: str, places: tuple[tuple[str, str], ...], prov, *refs: str) -> tuple[dict, list[str]]:
		"""The spatial record of a device and, for each placement, the words that say where it comes from."""
		placements, words = [], []
		for suffix, spec in places:
			(x, y), sources, check, sentence = self.locate(spec)
			key = f"{identifier}.{role}{suffix}"
			self.checks[key] = check
			placements.append({"id": key, "role": role, "space": "playfield", "x": x, "y": y, "provenance": prov(*dict.fromkeys((*sources, *refs)))})
			words.append(sentence)
		return {"status": "validated", "placements": placements}, words

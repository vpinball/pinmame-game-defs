"""Where Meteor's playfield devices stand: the retained table's objects, each checked at an opening of real boards.

``tools/seeds/stern/meteor-1979-photo-register.json`` holds every point read on photographs of real boards (three bare boards from above and from
below, and a fourth from below with its lamp sockets), each photograph fitted to the table's frame by the table objects its reads
name as controls. A placement is a table object that lies within the register's limit of its opening, or the opening itself where the table has no
object. A drop target stands in a slot it shares with the others of its bank, so its object is checked against its even share of the slot between
the slot's two ends; the spinner is checked by the end of its wire at the switch's opening and by the four posts that carry its bracket.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import meteor_data as data
import playfield_register

REGISTER_SEED_PATH = Path("tools/seeds/stern/meteor-1979-photo-register.json")
TABLE_SOURCE = "vpx-table.meteor-bord-1-0"
EXTRACTION_SOURCE = "vpx-extraction.meteor-bord-1-0"
PINSIDE = "by-machine/stern.meteor.1979/pinside"
PINSIDE_MANIFEST_SHA256 = "0d9689cccaf63039b84e1b85972923bd2fc9f5b7abc6f1bfa226a3140f91d536"
IPDB_PICTURES = "by-machine/stern.meteor.1979/ipdb-1580"
IPDB_PICTURES_MANIFEST_SHA256 = "793a5f0690a39eb8d0b5947cdeaa6d8463a36f3eb64435e3d9208ef19015d884"
TOPIC = "https://pinside.com/pinball/forum/topic/"
# photograph -> (retained file, SHA-256, topic and post, when it was fetched, what it shows)
PINSIDE_PHOTOS = {
	"a-top": ("a-top-bare-7921338.jpg", "b53c04cf8e632531d133041c5086eaedf54da1f9ebf8245aa0e60feec9b4ed76",
		"meteor-playfield-and-backglass#post-7921338", "2026-12-24T21:33:35Z",
		"Post 7921338: a used board, bare, from above"),
	"a-underside": ("a-underside-bare-7921338.jpg", "17c39b51c54a14fcb59e97a14b67fc23d113c315d78d34ce45819cf1cb0c81b1",
		"meteor-playfield-and-backglass#post-7921338", "2026-12-24T21:33:38Z",
		"Post 7921338: the same board, bare, from below"),
	"b-top": ("b-top-bare-7793330.jpg", "a0cede8a38822e14c71d1a2a202fd962896c3dfd25060e6c835ee442ad19e921",
		"original-meteor-playfield-#post-7793330", "2026-12-24T21:33:20Z",
		"Post 7793330: a second board, bare, from above"),
	"b-underside": ("b-underside-bare-7793330.jpg", "e8c8f8e37f7cd616702b3d1fd3c26bdffd0a7be40fa5022489c9a8a83eb15207",
		"original-meteor-playfield-#post-7793330", "2026-12-24T21:33:24Z",
		"Post 7793330: the second board, bare, from below"),
	"c-top": ("c-top-bare-8173698.jpg", "f2e515c73c6c526a6851208549737a29c17691d44af3bc6420181d7e0ea4853e",
		"nice-oem-meteor-playfield-#post-8173698", "2026-12-24T21:33:32Z",
		"Post 8173698: a third board, bare, from above"),
	"c-underside": ("c-underside-bare-8173698.jpg", "07cde065c04e874a91ccbc4996ce1fff696f9a9675ccef905085912f9bccbced",
		"nice-oem-meteor-playfield-#post-8173698", "2026-12-24T21:33:29Z",
		"Post 8173698: the third board, bare, from below"),
	"e-sockets": ("e-underside-sockets-6406863.jpg", "4626b8dd1f43f1a11541f50513170c593f6925aa0a642d3755effe187e2a5c66",
		"1979-stern-meteor-project#post-6406863", "2026-12-24T21:59:14Z",
		"Post 6406863: a fourth board from below with its lamp sockets and lighting wires, without mechanisms"),
	"e-underside": ("e-underside-wired-6385419.jpg", "54ddd780f7a89643df432b7e065099dc73f821d0e39ba696852213bf6c71a2a6",
		"1979-stern-meteor-project#post-6385419", "2026-12-24T21:58:59Z",
		"Post 6385419: the complete, wired underside of the machine of the same project, with its mechanisms"),
	"f-underside": ("f-underside-wired-6300544.jpg", "23cb3f92fe41633b06223f7c2768104abdc53b09556946b20a2d3bf49c6f0d9a",
		"stern-meteor-20201#post-6300544", "2026-12-24T21:59:02Z",
		"Post 6300544: the complete, wired underside of another machine, with its mechanisms"),
}
# photograph -> (retained file, SHA-256, when it was fetched, what it shows)
IPDB_PHOTOS = {
	"d-underside": ("image-23.jpg", "42d1bb7b7c761cfb0682ee1bdda09c966bc6c68b1f94061ff01c8dad035c546d", "2026-12-24T21:37:58Z",
		"IPDB picture 23, `Under Playfield`: a complete, wired board from below, with its mechanisms"),
	"d-play-20": ("image-20.jpg", "46cbc1b9c9698df12b7d9c10f367c4bfab4de584349d2886d8a982425e8cf44b", "2026-12-24T21:38:04Z",
		"IPDB picture 20: the playfield of a machine at play, middle and rear, with the cap of the thumper bumper lit"),
	"d-play-21": ("image-21.jpg", "ef97b759614c3c677a8697ec2bc802196941ff7f3b530cb875cdf413684a6640", "2026-12-24T21:38:07Z",
		"IPDB picture 21: the playfield of the same machine, middle, with the cap of the thumper bumper lit"),
}


def page_source(page: str) -> str:
	return f"photo.meteor.{page}"


# bank of targets, rear or left end first -> the register's two ends of its slot.
BANKS = {
	("sw32", "sw31", "sw30", "sw29", "sw28", "sw27"): ("six-end-left", "six-end-right"),
	("sw9", "sw10", "sw11"): ("rb-end-rear", "rb-end-front"),
	("sw19", "sw20", "sw21"): ("tl-end-rear", "tl-end-front"),
	("sw22", "sw23", "sw24"): ("ll-end-rear", "ll-end-front"),
}
SPINNER_POSTS = ("spinner-post-left-rear", "spinner-post-left-front", "spinner-post-right-rear", "spinner-post-right-front")
# The retained table's Spinner.sw5.json: length across the lane and rotation in degrees.
SPINNER_LENGTH, SPINNER_ROTATION = 96.0, 22.0

# What stands in an opening, where "its opening in the board" does not say it.
OPENING_WORDS = {
	"outhole": "the middle of the outhole cut-out",
	"bumper-hole": "the middle of the thumper bumper's opening",
	"clover": "the middle of the cloverleaf opening of the stand-up target",
	"clover-rear": "the rear lobe of the cloverleaf opening, behind the stand-up target",
	"dead-left": "the opening of the upper left scoring bumper",
	"dead-right": "the opening of the upper right scoring bumper",
	"gi-upper-flipper": "the round opening of the spinner's switch",
	**{f"star-{name}": "the opening of the star rollover" for name in ("upper", "middle", "lower")},
	**{f"lane-{side}-{part}": "the middle of the rollover's slot" for side in ("left", "right") for part in ("outer", "inner")},
	**{f"flipper-{name}": "the opening of the flipper's shaft" for name in ("left", "right", "upper")},
	**{f"sling-{side}-kicker": "the opening of the kicker's arm" for side in ("left", "right")},
	**{f"sling-{side}-2": "the rear one of the slingshot's two inner round openings" for side in ("left", "right")},
	**{f"sling-{side}-3": "the front one of the slingshot's two inner round openings" for side in ("left", "right")},
	**{opening: "the opening of its insert" for lights in data.INSERT_LIGHTS.values() for _, _, _, opening in lights if not opening.startswith(("star-", "dead-"))},
	**{f"gi-{name}": "the round opening of its socket" for name in ("rear-left", "rear-right", "star-1", "star-2", "island-1", "island-2", "left-1", "left-2", "left-3", "left-4", "right-1", "right-2", "right-3")},
	**{f"sling-{side}-{number}": "the round opening of its socket" for side in ("left", "right") for number in (1, 4)},
}

# Matrix switch -> its placements: suffix of the placement identity and where it stands.
SWITCH_PLACES: dict[int, tuple[tuple[str, str], ...]] = {
	4: (("", "tsw4@clover"),), 5: (("", "spinner:sw5"),),
	12: (("", "bumper2@dead-right"),), 13: (("", "bumper3@dead-left"),), 14: (("", "bumper1@bumper-hole"),),
	15: (("", "opening:sling-right-2"), ("-front", "opening:sling-right-3")), 16: (("", "opening:sling-left-2"), ("-front", "opening:sling-left-3")),
	33: (("", "opening:outhole"),),
	34: (("", "sw34@lane-right-outer"),), 35: (("", "sw35@lane-left-outer"),), 36: (("", "sw36@lane-right-inner"),), 37: (("", "sw37@lane-left-inner"),),
	38: (("", "sw38@star-upper"),), 39: (("", "sw39@star-middle"),), 40: (("", "sw40@star-lower"),),
	**{address: (("", f"target:{names[0]}"),) for address, (names, _) in data.SWITCH_OBJECTS.items() if any(names[0] in bank for bank in BANKS)},
}
# Solenoid -> where it acts: the target a knock-down coil drops, the middle of the targets a reset coil raises, or the opening its part works in.
SOLENOID_PLACES: dict[int, str] = {
	1: "opening:sling-left-kicker", 2: "bumper1@bumper-hole", 10: "opening:sling-right-kicker", 15: "opening:outhole",
	3: "bank:sw19", 7: "bank:sw22", 9: "bank:sw9", 13: "bank:sw32",
	**{address: f"target:sw{spec['letter']}" for address, spec in data.SOLENOIDS.items() if "letter" in spec},
}
FLIPPER_OPENINGS = {"LeftFlipper": "flipper-left", "RightFlipper": "flipper-right", "RightFlipper001": "flipper-upper"}
# General-illumination emitter number -> where it stands. The numbers 2-17 are those the placements were published with.
GI_PLACES: dict[int, str] = {
	2: "Light017@gi-island-1", 3: "Light019@gi-island-2", 4: "Light003@gi-star-1", 5: "Light004@gi-star-2", 6: "Light005@gi-left-1", 7: "Light6@clover-rear", 8: "Light016@gi-left-2",
	9: "Light009@gi-right-1", 10: "Light015@gi-left-3", 11: "Light008@gi-right-2", 12: "Light014@gi-left-4", 13: "Light001@gi-right-3", 14: "Light012@sling-left-1", 15: "Light013@sling-right-1",
	16: "Light011@sling-left-4", 17: "Light010@sling-right-4", 18: "opening:gi-rear-left", 19: "opening:gi-rear-right", 20: "bumper1@bumper-hole",
}


def table_points() -> dict[str, tuple[float, float]]:
	"""Every table object a placement or a photograph's fit uses, normalized."""
	raw = {name: (item[1], item[2]) for name, item in data.OBJECTS.items()}
	raw.update({light: (x, y) for x, y, light in data.GI_BULBS})
	raw.update({light: (x, y) for lights in data.INSERT_LIGHTS.values() for light, x, y, _ in lights})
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
		sources = {page_source(page) for page in (*PINSIDE_PHOTOS, *IPDB_PHOTOS)}
		if not {page_source(page) for page in self.seed["pages"]} <= sources:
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
		claims = [(name, self.openings[name]["extrapolation"]) for name in names if "extrapolation" in self.openings[name]]
		if claims:
			text += "; it lies outside the controls of two of them, of different boards, which agree within " + " and ".join(f"{claim['disagreement']}" for _, claim in claims) + " (see the spatial report)"
		return text

	def point(self, name: str) -> tuple[float, float]:
		return self.openings[name]["x"], self.openings[name]["y"]

	def near(self, name: str, here: tuple[float, float], there: tuple[float, float]) -> float:
		offset = playfield_register.distance(here, there)
		if offset > self.limit:
			raise RuntimeError(f"{name} lies {offset:.4f} from its opening, more than {self.limit}")
		return offset

	def locate(self, spec: str) -> tuple[tuple[float, float], list[str], str, str]:
		"""The point, its sources, its check in short and the sentence for the device's note."""
		if spec.startswith("opening:"):
			opening = spec.removeprefix("opening:")
			self.used.add(opening)
			return self.point(opening), [page_source(page) for page in self.pages_of(opening)], f"opening {opening}", (
				f"at {OPENING_WORDS[opening]}, {self.photographs(opening)}")
		if spec.startswith("target:"):
			name = spec.removeprefix("target:")
			bank, ends = next((bank, ends) for bank, ends in BANKS.items() if name in bank)
			self.used.update(ends)
			offset = self.near(name, self.points[name], share(*(self.point(end) for end in ends), bank.index(name), len(bank)))
			return self.points[name], [TABLE_SOURCE, *(page_source(page) for page in self.pages_of(*ends))], f"share {bank.index(name) + 1} of {len(bank)} of the slot {ends[0]} to {ends[1]}: {offset:.4f}", (
				f"at the retained table's {data.OBJECTS[name][0]} `{name}`, {offset:.3f} from the middle of this target's sixth of the bank's slot, whose ends are {self.photographs(*ends)}" if len(bank) == 6 else
				f"at the retained table's {data.OBJECTS[name][0]} `{name}`, {offset:.3f} from the middle of this target's third of the bank's slot, whose ends are {self.photographs(*ends)}")
		if spec.startswith("bank:"):
			bank, ends = next((bank, ends) for bank, ends in BANKS.items() if spec.removeprefix("bank:") in bank)
			self.used.update(ends)
			middle = tuple(round(sum(self.points[name][axis] for name in bank) / len(bank), 6) for axis in (0, 1))
			offset = self.near(spec, middle, share(*(self.point(end) for end in ends), 0, 1))
			return middle, [TABLE_SOURCE, *(page_source(page) for page in self.pages_of(*ends))], f"middle of the slot {ends[0]} to {ends[1]}: {offset:.4f}", (
				f"at the mean of the retained table's {len(bank)} target walls, {offset:.3f} from the middle of the bank's slot, whose ends are {self.photographs(*ends)}")
		if spec.startswith("spinner:"):
			name = spec.removeprefix("spinner:")
			x, y = self.points[name]
			half, turn = SPINNER_LENGTH / 2, math.radians(SPINNER_ROTATION)
			left = (x - half * math.cos(turn) / data.TABLE_WIDTH, y - half * math.sin(turn) / data.TABLE_HEIGHT)
			posts = [self.point(post) for post in SPINNER_POSTS]
			middle = (sum(post[0] for post in posts) / 4, sum(post[1] for post in posts) / 4)
			self.used.update(("gi-upper-flipper", *SPINNER_POSTS))
			end, centre = self.near(name, left, self.point("gi-upper-flipper")), self.near(name, (x, y), middle)
			return (x, y), [TABLE_SOURCE, *(page_source(page) for page in self.pages_of("gi-upper-flipper", *SPINNER_POSTS))], f"left end at the switch's opening: {end:.4f}; middle of the four bracket posts: {centre:.4f}", (
				f"at the middle of the retained table's Spinner `{name}`: its left end lies {end:.3f} from the round opening through which the switch's blade reaches the spinner's wire, and its middle {centre:.3f} "
				f"from the middle of the four posts beside the lane, {self.photographs('gi-upper-flipper', *SPINNER_POSTS)}")
		name, _, opening = spec.partition("@")
		self.used.add(opening)
		offset = self.near(name, self.points[name], self.point(opening))
		kind = data.OBJECTS[name][0] if name in data.OBJECTS else "Light"
		if any(name == light for _, _, light in data.GI_BULBS):
			kind = "bulb of `layer1bulbs` under Light"
		# A baked mesh's centre comes from the world-space exports, which only the extraction source pins.
		table = [TABLE_SOURCE, EXTRACTION_SOURCE] if kind.startswith("bulb") or kind == "Primitive" else [TABLE_SOURCE]
		return self.points[name], [*table, *(page_source(page) for page in self.pages_of(opening))], f"opening {opening}: {offset:.4f}", (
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

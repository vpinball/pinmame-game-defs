"""Where The Champion Pub's playfield parts sit when the retained table does not settle it.

The frame is the table's playfield picture, a scan of a bare board whose holes and inserts show. A second scanned board checks it, and
photographs of the wired undersides of three machines are fitted to it over drilled holes. They show the general-illumination socket in
each hole and the wires that reach it, the slingshot contacts and the bulbs under the flasher inserts. The two factory location drawings
are fitted over their rear two thirds only: they draw the front of the playfield out of proportion, the life bars by up to .035.
"""

from __future__ import annotations

import functools
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import file_sha256, load_json

from build_external_evidence_manifest import check_manifest
import playfield_register

ROOT = Path(__file__).resolve().parents[1]
REGISTER_SEED = Path("tools/seeds/bally/champion-pub-1998-photo-register.json")
SOCKET_EXCERPT = Path("evidence/excerpts/bally.champion-pub.1998/gi-sockets-and-wires.md")

TABLE_SOURCE = "vpx-table.champion-pub-mfuegemann-1-2"
MANUAL_SOURCE = "manual.champion-pub.operations"
REGISTER_SOURCE = "human-review.champion-pub.photo-register"
ADVERTISEMENT_SOURCE = "photo.pinside.champion-pub-sale-advertisements"
MEASURED = (REGISTER_SOURCE, ADVERTISEMENT_SOURCE)
DRAWN = (REGISTER_SOURCE, MANUAL_SOURCE)

Point = tuple[float, float]
# (point, status, sources)
Placement = tuple[Point, str, tuple[str, ...]]

# The life bars: each lamp lights one bar insert over two diodes. Lamp 91 is the first pair of the left bar, lamp 111 of the right.
LIFE_BARS = {**{address: ("left", index) for index, address in enumerate((*range(91, 99), *range(101, 105)), 1)},
	**{address: ("right", index) for index, address in enumerate((*range(111, 119), *range(121, 125)), 1)}}
# Half the distance between the two diodes of a pair, which the component drawing of the board prints .0201 of the playfield's width apart.
DIODE_OFFSET = 0.01
# Centres of the retained table's light for each bar and of the walls it raises for the two posts, which check the inserts and holes.
TABLE_OBJECTS: dict[str, Point] = {
	"wall.PostDiverter": (0.534237, 0.027456), "wall.ForceField": (0.449831, 0.899084),
	"lamp 91": (0.395563, 0.769626), "lamp 92": (0.395556, 0.758872), "lamp 93": (0.396085, 0.747464), "lamp 94": (0.396315, 0.736526),
	"lamp 95": (0.393759, 0.724805), "lamp 96": (0.392986, 0.712849), "lamp 97": (0.392456, 0.701248), "lamp 98": (0.392972, 0.689319),
	"lamp 101": (0.392192, 0.677286), "lamp 102": (0.390659, 0.665919), "lamp 103": (0.388082, 0.653889), "lamp 104": (0.389113, 0.642097),
	"lamp 111": (0.549279, 0.770664), "lamp 112": (0.550515, 0.759447), "lamp 113": (0.550265, 0.748393), "lamp 114": (0.552069, 0.737808),
	"lamp 115": (0.553357, 0.725023), "lamp 116": (0.554897, 0.713534), "lamp 117": (0.556701, 0.702057), "lamp 118": (0.557474, 0.689643),
	"lamp 121": (0.557997, 0.677616), "lamp 122": (0.561082, 0.665491), "lamp 123": (0.562113, 0.654117), "lamp 124": (0.563402, 0.642165),
}

# The holes of the 34 general-illumination sockets, by public string. The left half of the playfield hangs on the orange pair and the
# right half on the brown pair; each list runs from the rear to the front.
GI_HOLES = {0: tuple(f"G.I. hole R{number}" for number in range(1, 19)), 1: tuple(f"G.I. hole L{number}" for number in range(1, 17))}
# Sockets whose string two machines show, by its own wire colour or by jumpers followed to a socket with that colour. The others sit under
# a harness or a lamp board, or only one machine shows their wires.
WIRED = {
	0: {5, 6, 8, 10, 11, 13, 14, 15, 17},
	1: {2, 4, 6, 7, 8, 10, 11, 12, 15},
}
FLASHERS = {
	17: ("round clear insert",), 18: ("rear blue lightning insert", "front blue lightning insert"), 20: ("flasher hole, right",), 21: ("flasher hole, left",),
	22: ("left red lightning insert", "right red lightning insert"),
}
SLING_CONTACTS = {51: ("left sling slot, rear", "left sling slot, front"), 52: ("right sling slot, rear", "right sling slot, front")}
TROUGH = (31, 32, 33, 34, 35)
# The distance between two waiting balls, a ball diameter of 1 1/16 inches on a playfield 20 1/4 inches wide.
BALL_PITCH = 0.0525
ASPECT = 2100 / 970

NOTES = {
	("switch", 73): "Placed at the tip of the switch drawing's leader, on the bracket A-22168 at the right rail; no photograph shows the switch.",
	("lamp", 32): "The insert's artwork reads \"Throw Any Punch to Win\"; the lamp table prints LEFT HOOK TO WIN, and drawings 2-45 and 2-52 show the insert there.",
	("solenoid", 2): "Placed at the middle of the trough's eject opening in the board.",
	("solenoid", 8): "The assembly A-22167 is an up/down post in the rear orbit: its hole is on both scanned boards, drawing 2-47 points callout 08 at it, and the table's SolPostDiverter raises the wall PostDiverter there. The fixed post of the danger zone, and the gate that the table offers in its place, have no coil.",
	("solenoid", 17): "One bulb stands under the round clear insert before the boxer. The other two are the reflector lamps 04-11152.1-12 beside the ramps, placed at the tips of their leaders on drawing 2-47.",
	("solenoid", 18): "One bulb under each of the two blue lightning inserts of the danger zone.",
	("solenoid", 20): "The playfield bulb stands in the dome over the hole at the right ramp; the second bulb is on the insert panel.",
	("solenoid", 21): "The playfield bulb stands in the dome over the hole at the left rail; the other two bulbs are on the insert panel.",
	("solenoid", 22): "One bulb under each of the two red lightning inserts beside the boxer; the third bulb is on the insert panel.",
	("solenoid", 26): "Placed where drawing 2-47 draws the relay board on the boxer assembly.",
	("gi", 0): "Eighteen bulbs, the right half of the playfield. The retained table's UpdateGI lights the rear bulbs with this string and the front ones with the other; the wires on three machines divide them right and left.",
	("gi", 1): "Sixteen bulbs, the left half of the playfield. The retained table's UpdateGI lights the front bulbs with this string and the rear ones with the other; the wires on three machines divide them right and left.",
}
for _address in SLING_CONTACTS:
	NOTES["switch", _address] = "Two leaf contacts stand behind the rubber, one in each outer slot; the kicker arm works in the slot between them."
for _address in TROUGH:
	NOTES["switch", _address] = "The five optos are spaced a ball apart along the trough from the middle of its eject opening toward the drain, as drawing 2-52 prints them; no picture shows them singly."
for _address in (6, 12):
	NOTES["solenoid", _address] = "Placed at the middle of the post's opening between the flippers."


def _seed() -> dict[str, Any]:
	return load_json(ROOT / REGISTER_SEED)


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(), TABLE_OBJECTS)


def _picture(name: str) -> Point:
	"""A point of the frame itself."""
	page = _seed()["pages"]["playfield-picture"]
	x, y = page["reads"][name]["pixel"]
	return round(x / page["image"]["width"], 3), round(y / page["image"]["height"], 3)


def _measured(name: str) -> Point:
	item = register()["positions"][name]
	if not item["enclosed"]:
		raise RuntimeError(f"No second picture encloses {name}")
	return item["x"], item["y"]


def _single_read(key: str, read: str) -> Point:
	"""A point that only one page shows, through that page's fit."""
	seed = _seed()
	frame, page = seed["pages"]["playfield-picture"], seed["pages"][key]
	pairs = []
	for control in page["controls"]:
		x, y = frame["reads"][control["read"]]["pixel"]
		pairs.append((tuple(control["pixel"]), (x / frame["image"]["width"], y / frame["image"]["height"])))
	x, y = playfield_register.project(playfield_register.homography(pairs), tuple(page["reads"][read]["pixel"]))
	return round(x, 3), round(y, 3)


def _trough(address: int) -> Point:
	eject, drain = _picture("trough eject opening"), _picture("drain opening")
	run, fall = drain[0] - eject[0], (drain[1] - eject[1]) * ASPECT
	steps = (address - TROUGH[0]) * BALL_PITCH / (run**2 + fall**2) ** 0.5
	return round(eject[0] + steps * run, 3), round(eject[1] + steps * fall / ASPECT, 3)


def placements(kind: str, address: int) -> list[Placement] | None:
	"""The placements of one device, or None when the retained table places it."""
	if kind == "switch":
		if address in SLING_CONTACTS:
			return [(_measured(name), "validated", MEASURED) for name in SLING_CONTACTS[address]]
		if address in TROUGH:
			return [(_trough(address), "observed", DRAWN)]
		if address == 73:
			return [(_single_read("switch-drawing", "leader 73"), "observed", DRAWN)]
	elif kind == "solenoid":
		if address == 2:
			return [(_picture("trough eject opening"), "observed", DRAWN)]
		if address in (6, 12):
			return [(_measured("ball save post opening"), "validated", (REGISTER_SOURCE, TABLE_SOURCE, MANUAL_SOURCE))]
		if address == 8:
			return [(_measured("orbit post hole"), "validated", (REGISTER_SOURCE, TABLE_SOURCE, MANUAL_SOURCE))]
		if address == 26:
			return [(_single_read("solenoid-drawing", "leader 26"), "observed", DRAWN)]
		if address in FLASHERS:
			result: list[Placement] = [(_measured(name), "validated", (*MEASURED, MANUAL_SOURCE)) for name in FLASHERS[address]]
			if address == 17:
				result += [(_single_read("solenoid-drawing", f"leader 17, {side}"), "observed", DRAWN) for side in ("left", "right")]
			return result
	elif kind == "lamp":
		if address == 32:
			return [(_measured("Throw Any Punch insert"), "validated", DRAWN)]
		if address in LIFE_BARS:
			x, y = _measured("{} life bar insert {}".format(*LIFE_BARS[address]))
			return [((round(x + offset, 3), y), "validated", (*MEASURED, MANUAL_SOURCE)) for offset in (-DIODE_OFFSET, DIODE_OFFSET)]
	elif kind == "gi" and address in GI_HOLES:
		result = []
		for number, name in enumerate(GI_HOLES[address], 1):
			item = register()["positions"][name]
			proven = item["enclosed"] and number in WIRED[address]
			result.append(((item["x"], item["y"]), "validated" if proven else "observed", MEASURED))
		return result
	return None


def report() -> dict[str, Any]:
	return {"seed": REGISTER_SEED.as_posix(), "seed_sha256": file_sha256(ROOT / REGISTER_SEED), "retained_artifacts": _seed()["retained_artifacts"], **register()}


def sources() -> list[dict[str, Any]]:
	"""Source records of the measurements and of the photographs behind them."""
	retained = _seed()["retained_artifacts"]
	return [
		{
			"id": REGISTER_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{REGISTER_SEED.as_posix()}",
			"sha256": file_sha256(ROOT / REGISTER_SEED),
			"locator": (
				"Holes and inserts read in pixels on two scanned bare boards, the retained table's playfield picture and the resource library's 600-dpi scan, "
				"sockets, contacts and bulbs on six photographs of three wired undersides, and parts of location drawings 2-47 and 2-52."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/for-sale-champion-pub-52",
			"acquired_at": "2026-12-24T22:50:25Z",
			"locator": (
				"Closed sale advertisements 116521, 174132, 180346 and 194710: the wired undersides of four machines, three of them fitted. provenance.json gives each picture's page, "
				f"address and time. Retained with the two boards and the drawings as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers of the four advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.champion-pub.gi-sockets-and-wires",
					"locator": "One row per general-illumination bulb: its hole, the pictures that show its socket and the wires there",
					"path": SOCKET_EXCERPT.as_posix(),
					"sha256": file_sha256(ROOT / SOCKET_EXCERPT),
					"method": "manual",
					"transcribed_by": "curator, read on the photographs",
					"reviewed": True,
				}
			],
		},
	]


def verify_retained() -> None:
	"""Hash the retained pictures that the configured root reaches."""
	if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		return
	review = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
	seed = _seed()
	for page in seed["pages"].values():
		if file_sha256(review / page["image"]["path"]) != page["image"]["sha256"]:
			raise ValueError(f"A retained picture changed: {page['image']['path']}")
	retained = seed["retained_artifacts"]
	if check_manifest(review / retained["directory"], "cp_16") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of The Champion Pub changed")

"""Where Jack*Bot's playfield parts sit when the retained table does not settle it.

The frame is the table's playfield picture, a scan of a bare board whose holes and inserts show. Nine photographs of a second, unused board
are fitted to it over up to 79 holes, and photographs of the wired undersides of two machines, one of them a sample game, over inserts and
sockets. They show which holes hold a general-illumination socket, a switch contact or a flash-lamp board. The two bare boards differ at
three places, and both wired machines follow the unused board there: it has a socket beside the Hit Me target, a socket in front of the
lower right flasher, and all three round flasher holes along the rails a little nearer the middle.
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
REGISTER_SEED = Path("tools/seeds/williams/jackbot-1995-photo-register.json")
SOCKET_EXCERPT = Path("evidence/excerpts/williams.jackbot.1995/gi-sockets-and-wires.md")

TABLE_SOURCE = "vpx-table.jackbot-bord-1-1-2a"
MANUAL_SOURCE = "manual.williams.jackbot.1995"
REGISTER_SOURCE = "human-review.jackbot.photo-register"
ADVERTISEMENT_SOURCE = "photo.pinside.jackbot-advertisements"
MEASURED = (REGISTER_SOURCE, ADVERTISEMENT_SOURCE)

Point = tuple[float, float]
# (point, status, sources)
Placement = tuple[Point, str, tuple[str, ...]]

# The holes of the 32 #44 sockets, by public string. 32 is also the count of playfield sockets in the factory parts list.
GI_HOLES = {
	address: tuple(f"G.I. {address + 1} hole {number}" for number in range(1, count + 1))
	for address, count in {0: 12, 1: 7, 2: 8, 3: 5}.items()
}
# The wedge lamps in the three jet bumpers, at the retained table's own bumper lights, upper, left and lower.
BUMPER_LAMPS: tuple[Point, ...] = ((0.837926, 0.258452), (0.707084, 0.335709), (0.838424, 0.416325))
# Sockets where a wire of the string's own colours can be followed to the socket on two machines. The others show it on one machine at most.
WIRED = {0: {2}, 1: {1, 4}, 2: {6, 7}, 3: {1, 2}}
CONTACTS = {
	11: ("switch hole behind the lower left rubber",), 12: ("switch hole behind the upper left rubber",), 66: ("switch hole behind the right rubber",),
	64: ("right sling contact hole, rear", "right sling contact hole, front"), 65: ("left sling contact hole, rear", "left sling contact hole, front"),
}
FLASHERS = {address: f"flasher {address} hole" for address in (15, 16, 17, 20, 21, 22)}
FLIPPERS = {45: "right flipper shaft hole", 46: "right flipper shaft hole", 47: "left flipper shaft hole", 48: "left flipper shaft hole"}
INSERTS = {
	**{column * 10 + 1: f"arrow insert {column}1" for column in range(1, 6)},
	**{column * 10 + row: f"chest insert {column}{row}" for column in range(1, 6) for row in range(2, 7)},
	67: "Hit Me insert", 85: "Cashier insert",
}

NOTES = {
	("switch", 11): "Its leaf contact stands in the hole behind the lower left rubber on two wired machines, and drawing 2-37 ends callout 11 there.",
	("switch", 12): "Its leaf contact stands in the hole behind the long rubber beside the ramp on two wired machines; drawing 2-37 ends callout 12 on that rubber, 0.02 from the hole.",
	("switch", 15): "Placed at the middle of the slot in which the ramp's lift lever works. The lift assembly carries the micro-switch below the slot, and drawing 2-37 ends callout 15 beside it; no picture shows the switch itself, so the place is a projection.",
	("switch", 66): "Its leaf contact stands in the round hole behind the right rubber; on the sample machine it has the green and white-blue wires of column 6, row 6. Drawing 2-37 ends callout 66 at that rubber and callout 67 at the slot of the Hit Me target beside it.",
	("solenoid", 6): "Both coils of the lift assembly B-11304 stand under the ramp and work the lever that comes through this slot; the coil is projected onto the middle of the slot, where it acts.",
	("solenoid", 14): "Both coils of the lift assembly B-11304 stand under the ramp and work the lever that comes through this slot; the coil is projected onto the middle of the slot, where it acts.",
	("solenoid", 15): "A single flash-lamp board stands under the hole on three wired machines. The table counts two lamps on the circuit; the second has not been found, so only this one is placed.",
	("solenoid", 16): "A single flash-lamp board stands under the hole on three wired machines. The table counts two lamps on the circuit; the second has not been found, so only this one is placed.",
	("solenoid", 17): "Its flash-lamp board stands under the hole on three wired machines.",
	("solenoid", 22): "The hole is a rounded triangle on the unused board and on both wired machines. The board of the retained table's picture has a round hole a little nearer the front instead.",
	("solenoid", 28): "Placed at the middle of the motor bracket A-20100 as drawing 2-39 draws it. The position rests on that one drawing: 30 holes fit the drawing within 0.0036 and enclose the bracket, and page 2-37 repeats the same outline.",
	("gi", 0): "Twelve sockets.",
	("gi", 1): "Seven sockets.",
	("gi", 2): "Eight sockets.",
	("gi", 3): "Five sockets and the wedge lamps of the three jet bumpers, toward which the string's green pair runs on; the bumper lamps take the places of the table's bumper lights.",
}
for _address in (64, 65):
	NOTES["switch", _address] = "Two leaf contacts stand behind the rubber, one in each outer hole; the kicker arm works in the slot between them."
for _address in FLIPPERS:
	NOTES["solenoid", _address] = "Placed at the flipper's shaft hole."
GI_NOTE = (
	" The sockets are the ones that the wired undersides of three machines show, at their holes in two bare boards; the four strings together have the 32 "
	"sockets of the factory parts list. The string of a socket is read from the wires there: a socket is validated where two machines show a wire of the string's own "
	"colours at it, and observed where only one machine does or plain jumpers alone join it to its neighbours. The retained table draws 27 lights and "
	"groups several of them under other strings."
)


def _seed() -> dict[str, Any]:
	return load_json(ROOT / REGISTER_SEED)


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(), {})


def _measured(name: str) -> Point:
	item = register()["positions"][name]
	if not item["enclosed"]:
		raise RuntimeError(f"No second picture encloses {name}")
	return item["x"], item["y"]


def placements(kind: str, address: int) -> list[Placement] | None:
	"""The placements of one device, or None when the retained table or a drawing's callout places it."""
	photographed = (*MEASURED, MANUAL_SOURCE)
	if kind == "switch":
		if address in CONTACTS:
			return [(_measured(name), "validated", photographed) for name in CONTACTS[address]]
		if address == 15:
			return [(_measured("ramp lever slot"), "observed", photographed)]
	elif kind == "solenoid":
		if address in (6, 14):
			return [(_measured("ramp lever slot"), "observed", photographed)]
		if address == 28:
			return [(_measured("visor motor bracket"), "validated", (REGISTER_SOURCE, MANUAL_SOURCE))]
		if address in FLASHERS:
			return [(_measured(FLASHERS[address]), "validated", photographed)]
		if address in FLIPPERS:
			return [(_measured(FLIPPERS[address]), "validated", (*MEASURED, TABLE_SOURCE))]
	elif kind == "lamp" and address in INSERTS:
		return [(_measured(INSERTS[address]), "validated", (*photographed, TABLE_SOURCE))]
	elif kind == "gi" and address in GI_HOLES:
		result: list[Placement] = []
		for number, name in enumerate(GI_HOLES[address], 1):
			item = register()["positions"][name]
			proven = item["enclosed"] and number in WIRED[address]
			result.append(((item["x"], item["y"]), "validated" if proven else "observed", MEASURED))
		if address == 3:
			result += [(point, "observed", (TABLE_SOURCE, ADVERTISEMENT_SOURCE)) for point in BUMPER_LAMPS]
		return result
	return None


def note(kind: str, address: int) -> str:
	text = NOTES.get((kind, address))
	if text is None:
		return ""
	return f" {text}" + (GI_NOTE if kind == "gi" else "")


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
				"Holes and inserts read in pixels on the retained table's playfield picture and on nine photographs of an unused board, sockets on four "
				"photographs of two wired undersides, and the visor motor bracket on location drawings 2-37 and 2-39."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/jackbot-nos-playfield",
			"acquired_at": "2026-12-25T01:36:19Z",
			"locator": (
				"Closed advertisements: 132679, an unused playfield from both sides; 72937, a machine sold as a sample, with WPC-95 boards and a hand-labelled program ROM of August 11, 1995; 121310, 123865 "
				"and 145963, production machines. The first three machines show their wired undersides, 145963 the ramp's lever slot from above. provenance.json gives each "
				f"picture's page, address and time. Retained with the table's picture and the drawings as external:pinmame-review-artifacts/{retained['directory']}, manifest "
				f"SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers of the five advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.jackbot.gi-sockets-and-wires",
					"locator": "One row per general-illumination socket: its hole, the pictures that show it and the wires there",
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
	if check_manifest(review / retained["directory"], "jb_10r") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of Jack*Bot changed")

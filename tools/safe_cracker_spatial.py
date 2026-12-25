"""Where Safe Cracker's playfield parts sit, from bare boards, wired undersides and the manual's drawings.

The frame is the retained table's playfield picture, a scan of a bare board whose holes and inserts show. Photographs of three more bare
boards, of the wired undersides of four machines and the three location drawings of the manual are fitted to it over holes, posts, slots
and inserts. They place the inserts, the switches of the trough under the board, the bank kick coil and the sockets of the general
illumination whose string the wires at the socket name.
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
REGISTER_SEED = Path("tools/seeds/bally/safe-cracker-1996-photo-register.json")
SOCKET_EXCERPT = Path("evidence/excerpts/bally.safe-cracker.1996/gi-sockets-and-wires.md")

TABLE_SOURCE = "vpx-table.safe-cracker-1-0"
MANUAL_SOURCE = "manual.bally.safe-cracker.1996"
CALLOUT_SOURCE = "drawing-callouts.safe-cracker.2026-10-09"
REGISTER_SOURCE = "human-review.safe-cracker.photo-register"
PHOTOGRAPH_SOURCE = "photo.pinside.safe-cracker-boards"
MEASURED = (REGISTER_SOURCE, PHOTOGRAPH_SOURCE)

Point = tuple[float, float]
# (point, status, sources)
Placement = tuple[Point, str, tuple[str, ...]]

# The sockets whose string is known, by public string, and whether a wire of the string's own colours reaches the socket on two machines.
GI_SOCKETS = {
	0: (
		("G.I. 1 socket hole behind the top left bank", True), ("G.I. 1 socket hole left of the bank", True),
		("G.I. 1 socket hole at the left slingshot", True), ("G.I. 1 inlane socket hole, left rear", False), ("G.I. 1 inlane socket hole, left front", False),
	),
	2: (
		("G.I. 3 socket hole at the bottom right bank", False), ("G.I. 3 socket hole at the right slingshot", True),
		("G.I. 3 inlane socket hole, right rear", False), ("G.I. 3 inlane socket hole, right front", False),
	),
}
INSERTS = tuple(column * 10 + row for column in range(1, 8) for row in range(1, 9))
JET_LAMPS = {81: "top jet", 82: "left jet", 83: "right jet"}
SWITCHES = {11: "switch 11 actuator", 12: "switch 12 actuator", 77: "switch 77 actuator", 42: "big kick slot", 73: "bottom left bank, front target"}
SOLENOIDS = {1: "big kick slot", 5: "bank kick coil", 25: "popper eject slot"}
# Parts that one drawing alone shows, read on it: (page, read).
DRAWN = {
	("switch", 36): ("drawing-2-43", "lock switch, front"), ("switch", 37): ("drawing-2-43", "lock switch, rear"),
	("switch", 78): ("drawing-2-43", "top right lane switch"), ("switch", 83): ("drawing-2-43", "ramp entrance switch"),
	("solenoid", 35): ("drawing-2-45", "auto plunger coil"),
}
# The middle target of each bank and the reset coil that lifts it.
BANK_RESETS = {15: (0.504832, 0.20102), 16: (0.831346, 0.167727), 27: (0.188981, 0.516582), 28: (0.746514, 0.372649)}

NOTES = {
	("switch", 11): "Placed at the bent tip of its wire actuator in the slot of the trough under the board, read on the undersides of two machines, 0.010 apart. No control encloses that corner of the pictures.",
	("switch", 12): "Placed at the bent tip of its wire actuator in the slot of the trough under the board, read on the undersides of three machines within 0.010 of each other.",
	("switch", 77): "Placed at the bent tip of its wire actuator in front of the bank kick coil, read on the undersides of two machines, 0.009 apart. The table's kicker stands 0.08 farther to the rear.",
	("switch", 42): "Placed at the slot through which the big kick coil works: drawing 2-43 ends callout 42 there, and the retained script reports the ball there. The LED and photo-transistor boards beside the slot are not placed one by one.",
	("switch", 73): "Placed at the front target of the bank as drawings 2-43 and 2-45 outline it; the table's target stands within 0.005 of it.",
	("switch", 78): "Placed at the switch that drawing 2-43 draws beside the lane. The position rests on that one drawing: 66 holes, posts and inserts fit it within 0.011 and enclose the switch, and the table's trigger stands 0.009 from it.",
	("switch", 83): "Placed at the switch that drawing 2-43 draws on the ramp. The position rests on that one drawing, and the table's trigger stands 0.07 farther to the right, so it is only observed.",
	("switch", 36): "Read where drawing 2-43 ends its callout on the lock assembly. The position rests on that one drawing and lies outside the holes that fit it, so it is only observed.",
	("switch", 37): "Read where drawing 2-43 ends its callout on the lock assembly. The position rests on that one drawing and lies outside the holes that fit it, so it is only observed.",
	("solenoid", 1): "Placed at the slot through which the coil's arm kicks the ball.",
	("solenoid", 5): "The coil stands in front of the trough's end under the board on three wired machines, within 0.007 of one place; drawing 2-45 draws it 0.010 from there.",
	("solenoid", 25): "Placed at the slot behind the top popper, where the eject arm reaches the ball; drawing 2-45 ends callout 25 in that slot. The coil itself is drawn 0.12 to the right of it.",
	("solenoid", 35): "Read where drawing 2-45 draws the kicker. The position rests on that one drawing and lies outside the holes that fit it, so it is only observed.",
}
for _address in BANK_RESETS:
	NOTES["solenoid", _address] = "The coil is part of the bank under the board; the placement is the middle target of the bank it raises."
GI_NOTE = (
	" {count} playfield sockets are placed, at their holes in the bare boards. A socket is validated where two machines show a wire of the "
	"string's own colours at it, and observed where only one does or a plain jumper alone joins it to its neighbour. The list is not complete: thirteen more "
	"holes of a socket's size stand at the rear, behind the drop targets and at the right edge, and no picture shows which string, if any, feeds them (evidence/excerpts/bally.safe-cracker.1996/"
	"gi-sockets-and-wires.md)."
)


def _seed() -> dict[str, Any]:
	return load_json(ROOT / REGISTER_SEED)


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(), {})


@functools.lru_cache(maxsize=None)
def drawn(page_key: str, read: str) -> tuple[Point, bool]:
	"""A part read on one drawing through the drawing's own fit, and whether the controls enclose it."""
	seed = _seed()
	frame = next(page for page in seed["pages"].values() if page.get("frame") == "table")
	size = frame["image"]["width"], frame["image"]["height"]
	page = seed["pages"][page_key]
	pairs = []
	for control in page["controls"]:
		x, y = frame["reads"][control["read"]]["pixel"]
		pairs.append((tuple(control["pixel"]), (x / size[0], y / size[1])))
	x, y = playfield_register.project(playfield_register.homography(pairs), tuple(page["reads"][read]["pixel"]))
	return (round(x, 3), round(y, 3)), playfield_register.inside((x, y), playfield_register.hull([target for _, target in pairs]))


def _measured(name: str, refs: tuple[str, ...]) -> list[Placement]:
	item = register()["positions"][name]
	return [((item["x"], item["y"]), "validated" if item["enclosed"] else "observed", refs)]


def placements(kind: str, address: int) -> list[Placement] | None:
	"""The placements of one device, or None when the retained table or a drawing's callout places it."""
	photographed = (*MEASURED, MANUAL_SOURCE)
	if (kind, address) in DRAWN:
		point, enclosed = drawn(*DRAWN[kind, address])
		if address == 78:
			if not enclosed:
				raise RuntimeError("The drawing's controls no longer enclose the switch of the top right lane")
			return [(point, "validated", (REGISTER_SOURCE, MANUAL_SOURCE, TABLE_SOURCE))]
		return [(point, "observed", (REGISTER_SOURCE, MANUAL_SOURCE))]
	if kind == "switch" and address in SWITCHES:
		return _measured(SWITCHES[address], (REGISTER_SOURCE, MANUAL_SOURCE) if address == 73 else MEASURED if address in (11, 77) else photographed)
	if kind == "solenoid":
		if address in SOLENOIDS:
			return _measured(SOLENOIDS[address], photographed)
		if address in BANK_RESETS:
			return [(BANK_RESETS[address], "validated", (TABLE_SOURCE, MANUAL_SOURCE, CALLOUT_SOURCE))]
	if kind == "lamp":
		if address in INSERTS:
			return _measured(f"insert {address}", (*MEASURED, TABLE_SOURCE))
		if address in JET_LAMPS:
			return _measured(JET_LAMPS[address], (REGISTER_SOURCE, MANUAL_SOURCE, TABLE_SOURCE))
	if kind == "gi" and address in GI_SOCKETS:
		result: list[Placement] = []
		for name, wired in GI_SOCKETS[address]:
			item = register()["positions"][name]
			result.append(((item["x"], item["y"]), "validated" if wired and item["enclosed"] else "observed", MEASURED))
		return result
	return None


def note(kind: str, address: int) -> str:
	if kind == "gi":
		return GI_NOTE.format(count={5: "Five", 4: "Four"}[len(GI_SOCKETS[address])])
	if kind == "lamp":
		return (
			" The lamp stands under the middle of its insert, read on the bare boards." if address in INSERTS
			else " Placed at the bumper's centre as the location drawings and the retained table agree on it."
		)
	return f" {NOTES[kind, address]}"


def report() -> dict[str, Any]:
	single = {f"{kind} {address}": dict(zip(("page", "read"), DRAWN[kind, address])) | dict(zip(("x", "y"), drawn(*DRAWN[kind, address])[0])) | {"enclosed": drawn(*DRAWN[kind, address])[1]} for kind, address in DRAWN}
	return {
		"seed": REGISTER_SEED.as_posix(), "seed_sha256": file_sha256(ROOT / REGISTER_SEED), "retained_artifacts": _seed()["retained_artifacts"],
		**register(), "read_on_one_drawing": single,
	}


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
				"Holes, slots and inserts read in pixels on the retained table's playfield picture, on five photographs of three bare boards and on four "
				"photographs of wired undersides, and holes, posts, inserts and parts read on location drawings 2-43, 2-45 and 2-47."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": PHOTOGRAPH_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/safecracker-playfield",
			"acquired_at": "2026-12-25T02:44:04Z",
			"locator": (
				"Topics safecracker-playfield (an unused board from both sides), beatles-black-rose-safe-cracker-playfields (a second bare board), mirco-safe-cracker-playfield "
				"(a reproduction board) and safe-cracker-restored (a wired underside), and the closed advertisements 146462, 155192 and 186655, each with its machine's "
				"wired underside. provenance.json gives each picture's page, address and time. Retained with the table's picture and the drawings as "
				f"external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the posters of the four topics and the sellers of the three advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.safe-cracker.gi-sockets-and-wires",
					"locator": "One row per playfield general-illumination socket: its hole, the pictures that show it and the wires there",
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
	if check_manifest(review / retained["directory"], "sc_18s11") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of Safe Cracker changed")

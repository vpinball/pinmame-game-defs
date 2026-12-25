"""Where Corvette's playfield parts sit, from bare boards, wired undersides and the manual's drawings.

The frame is the retained table's playfield picture, a scan of a bare board whose holes and inserts show. Photographs of two more bare
boards, of the wired undersides of six machines and the three location drawings of the manual are fitted to it over holes, slots and
inserts. They place the sockets of the general illumination, the flipper shafts and the pit stop popper, and they carry the parts that
only a drawing shows.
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
REGISTER_SEED = Path("tools/seeds/bally/corvette-1994-photo-register.json")
SOCKET_EXCERPT = Path("evidence/excerpts/bally.corvette.1994/gi-sockets-and-wires.md")

TABLE_SOURCE = "vpx-table.corvette-1-4-2"
MANUAL_SOURCE = "manual.bally.corvette.1994"
REGISTER_SOURCE = "human-review.corvette.photo-register"
PHOTOGRAPH_SOURCE = "photo.pinside.corvette-boards"
MEASURED = (REGISTER_SOURCE, PHOTOGRAPH_SOURCE)

Point = tuple[float, float]
# (point, status, sources)
Placement = tuple[Point, str, tuple[str, ...]]

# The sockets whose string is known, by public string, and whether a wire of the string's own colours reaches the socket on two machines.
GI_SOCKETS = {
	0: (
		("G.I. 1 socket hole beside the engine, rear left", True), ("G.I. 1 socket hole beside the engine, rear right", False),
		("G.I. 1 socket hole beside the engine, middle", False), ("G.I. 1 socket hole beside the engine, front", False),
		("G.I. 1 socket hole behind the upper left flipper", True), ("G.I. 1 socket at the front end of the oval slot", False),
	),
	1: (
		("G.I. 2 socket hole at the right standup target", True), ("G.I. 2 socket hole at the right edge, middle", False),
		("G.I. 2 socket hole at the right edge, front", True), ("G.I. 2 socket hole at the right rollover", True),
		("G.I. 2 socket hole left of the skid pad, rear", False), ("G.I. 2 socket hole left of the skid pad, front", False),
		("G.I. 2 socket hole at the middle rollover", False),
	),
	2: (
		("G.I. 3 inlane socket hole, front", True), ("G.I. 3 inlane socket hole, outer", False),
		("G.I. 3 socket hole at the left slingshot, front", False), ("G.I. 3 socket hole at the left slingshot, rear", False),
		("G.I. 3 socket hole at the left standup bank, rear", False), ("G.I. 3 socket hole at the left standup bank, front", False),
	),
	3: (
		("G.I. 4 inlane socket hole, outer", True), ("G.I. 4 inlane socket hole, front", False),
		("G.I. 4 socket hole at the right slingshot, front", False), ("G.I. 4 socket hole at the right slingshot, rear", False),
	),
}
SWITCHES = {36: "pit stop popper cut-out"}
SOLENOIDS = {
	4: "pit stop popper cut-out", 35: "upper left flipper shaft hole", 36: "upper left flipper shaft hole",
	45: "right flipper shaft hole", 46: "right flipper shaft hole", 47: "left flipper shaft hole", 48: "left flipper shaft hole",
}
# Parts that one drawing alone shows, read on it: (page, read).
DRAWN = {
	**{("switch", address): ("drawing-2-47", f"callout {address}, drawn ball") for address in (31, 32, 33, 34, 37)},
	("switch", 47): ("drawing-2-47", "middle left standup target"), ("switch", 48): ("drawing-2-47", "front left standup target"),
	**{("switch", address): ("drawing-2-47", f"callout {address}, arrow tip") for address in (71, 72, 76, 77, 78)},
	("solenoid", 26): ("drawing-2-49", "callout 26, arrow tip"),
	**{("lamp", address): ("drawing-2-45", f"callout {address}, leader end") for address in (76, 77, 78)},
}
# The parts among them that the drawing draws itself, inside its controls, and that the table's object confirms.
DRAWN_VALIDATED = frozenset({("switch", 47), ("switch", 48)})

_BALL = "Placed at the centre of the ball that drawing 2-47 draws in the trough under this number. The drawing shows the ball and not the opto beside it, and nothing else shows the trough, so the position is only observed."
_TARGET = "Placed at the target plate that drawing 2-47 draws in the bank. The position rests on that one drawing: 23 holes and slots fit it within 0.009 and enclose the target, and the table's target stands within 0.014 of it."
_ENGINE = "Read where drawing 2-47 ends its callout inside the engine. The arrow points into the assembly and the opto board itself is not drawn apart, so the position is only observed."
_LOCK = "Read where drawing 2-47 ends its callout on the lock lane beside the engine. The position rests on the arrow's end alone, so it is only observed; the table has one kicker for all three lock switches."
_PIPE = "Read where drawing 2-45 ends its callout on the side pipe at the left edge. The position rests on that one drawing's arrow end, so it is only observed. The table has no socket for this lamp."
_SHAFT = "Placed at the flipper's shaft hole, read on the bare boards."
NOTES = {
	**{("switch", address): _BALL for address in (31, 32, 33, 34, 37)},
	("switch", 47): _TARGET, ("switch", 48): _TARGET,
	("switch", 71): _ENGINE, ("switch", 72): _ENGINE, ("switch", 76): _LOCK, ("switch", 77): _LOCK, ("switch", 78): _LOCK,
	("switch", 36): "Placed at the middle of the popper's cut-out, read on the bare boards; drawing 2-47 draws the popper there. The table's kicker stands 0.03 nearer the front.",
	("solenoid", 4): "Placed at the middle of the popper's cut-out, where the coil kicks the ball, read on the bare boards; drawing 2-47 draws the popper there. The table's kicker stands 0.03 nearer the front.",
	("solenoid", 26): "Read where drawing 2-49 ends its callout under the engine. The position rests on that arrow's end alone, so it is only observed.",
	**{("lamp", address): _PIPE for address in (76, 77, 78)},
	**{("solenoid", address): _SHAFT for address in (35, 36, 45, 46, 47, 48)},
}
GI_NOTE = (
	" {count} playfield sockets are placed, at their holes in the bare boards. A socket is validated where two machines show a wire of the "
	"string's own colours at it, and observed where only one does or a plain jumper alone joins it to a socket of the string. The list is not complete: four more "
	"sockets stand in the board and no picture shows their string, and the bulbs that stand above the playfield are not placed "
	"(evidence/excerpts/bally.corvette.1994/gi-sockets-and-wires.md)."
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
	if (kind, address) in DRAWN:
		point, enclosed = drawn(*DRAWN[kind, address])
		if (kind, address) in DRAWN_VALIDATED:
			if not enclosed:
				raise RuntimeError(f"The drawing's controls no longer enclose {kind} {address}")
			return [(point, "validated", (REGISTER_SOURCE, MANUAL_SOURCE, TABLE_SOURCE))]
		return [(point, "observed", (REGISTER_SOURCE, MANUAL_SOURCE))]
	if kind == "switch" and address in SWITCHES:
		return _measured(SWITCHES[address], (*MEASURED, MANUAL_SOURCE))
	if kind == "solenoid" and address in SOLENOIDS:
		return _measured(SOLENOIDS[address], (*MEASURED, MANUAL_SOURCE) if address == 4 else MEASURED)
	if kind == "gi" and address in GI_SOCKETS:
		result: list[Placement] = []
		for name, wired in GI_SOCKETS[address]:
			item = register()["positions"][name]
			result.append(((item["x"], item["y"]), "validated" if wired and item["enclosed"] else "observed", MEASURED))
		return result
	return None


def note(kind: str, address: int) -> str:
	if kind == "gi":
		return GI_NOTE.format(count={4: "Four", 6: "Six", 7: "Seven"}[len(GI_SOCKETS[address])])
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
				"Holes, slots and inserts read in pixels on the retained table's playfield picture, on three photographs of two bare boards and on seven "
				"photographs of wired undersides, and holes and parts read on location drawings 2-45, 2-47 and 2-49."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": PHOTOGRAPH_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/nos-1994-bally-corvette-pinball-playfield",
			"acquired_at": "2026-12-25T03:52:02Z",
			"locator": (
				"Topics nos-1994-bally-corvette-pinball-playfield (an unused board from both sides) and nos-corvette-playfield-signed-by-gomez (a second unused "
				"board), and the closed advertisements 167047, 172814, 175014, 186698, 192390 and 205805, each with its machine's wired underside. "
				"provenance.json gives each picture's page, address and time. Retained with the table's picture and the drawings as "
				f"external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the posters of the two topics and the sellers of the six advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.corvette.gi-sockets-and-wires",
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
	if check_manifest(review / retained["directory"], "corv_21") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of Corvette changed")

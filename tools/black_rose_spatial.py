"""Where Black Rose's playfield parts sit when neither the retained table nor a manual drawing settles it.

The frame is the table's playfield picture, a restored scan of a real board whose lamp and shaft holes are visible. Photographs of
three wired undersides are fitted to it over drilled holes and over sockets in their holes. They show which hole carries a
general-illumination socket and which wires reach it, the flipper cranks, the trough and subway switches and the bulbs that turn with the
cannon. Two coils of the ramp lift hang far below the board, so cameras fitted to three of the photographs place them.
"""

from __future__ import annotations

import copy
import functools
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import file_sha256, load_json

from build_external_evidence_manifest import check_manifest
import photo_cameras
import playfield_register

ROOT = Path(__file__).resolve().parents[1]
REGISTER_SEED = Path("tools/seeds/bally/black-rose-1992-photo-register.json")
CAMERA_SEED = Path("tools/seeds/bally/black-rose-1992-cameras.json")
SOCKET_EXCERPT = Path("evidence/excerpts/bally.black-rose.1992/gi-sockets-and-wires.md")

VPX_TABLE_SOURCE = "vpx-table.br-vpw-1-4"
MANUAL_SOURCE = "manual.bally.black-rose.1992"
CALLOUT_SOURCE = "drawing-callouts.black-rose.2026-10-09"
REGISTER_SOURCE = "human-review.black-rose.photo-register"
CAMERA_SOURCE = "human-review.black-rose.photo-cameras"
ADVERTISEMENT_SOURCE = "photo.pinside.black-rose-sale-advertisements"

Point = tuple[float, float]
# (placement ID, point, status, sources)
Placement = tuple[str, Point, str, tuple[str, ...]]

# Centres of the table objects that the seeds are checked against or that a bulb is placed at.
TABLE_OBJECTS: dict[str, Point] = {
	"light.l14": (0.823796, 0.365898),
	"light.l15": (0.806295, 0.389258),
	"light.l16": (0.788074, 0.411939),
	"light.L17": (0.767821, 0.440112),
	"bumper.Bumper1": (0.577889, 0.126076),
	"bumper.Bumper2": (0.791029, 0.151519),
	"bumper.BumperSw48": (0.631884, 0.220227),
}
SWORD_LIGHTS = {14: ("sword lamp socket 1", "light.l14"), 15: ("sword lamp socket 2", "light.l15"), 16: ("sword lamp socket 3", "light.l16"), 17: ("sword lamp socket 4", "light.L17")}

# The place of each general-illumination bulb, by public string. The IDs were published with the retained table's lights and stay on
# their bulbs; a bulb the table does not light has a new number.
GI_HOLES: dict[int, dict[int, str]] = {
	0: {1: "a4", 2: "a3", 3: "a1", 4: "a2"},
	1: {5: "c1", 6: "d3", 7: "d1", 8: "b2", 9: "e1", 12: "h1", 13: "i1", 14: "g1", 15: "f1", 16: "j1", 17: "k1"},
	2: {12: "c2", 13: "d4", 14: "d2", 15: "b1", 16: "e2", 19: "h3", 20: "i2", 21: "g3", 22: "f2", 23: "j3", 24: "k3"},
}
# One bulb under the cap of each jet bumper.
JET_BUMPER_BULBS = {9: "bumper.Bumper1", 10: "bumper.Bumper2", 6: "bumper.BumperSw48"}
# Bulbs that turn with the cannon. A second bulb at its left has no photograph that shows its place.
CANNON_BULBS = {18: "cannon ring socket, right holder", 19: "cannon ring socket, right barrel", 20: "cannon ring socket, front left", 21: "cannon ring socket, front right"}
CANNON_LEFT_BULB = (22, "underside-101395-front", "cannon ring socket, left holder")
# Holes whose socket no photograph shows, and the one hole whose only photograph shows it outside its controls.
UNCONFIRMED_HOLES = {"a1": VPX_TABLE_SOURCE, "a2": VPX_TABLE_SOURCE, "d3": ADVERTISEMENT_SOURCE}
# Holes whose socket is confirmed but whose string rests on the wires of one machine.
ONE_WIRE_READING = {"b2", "i1", "i2"}
# Published numbers of the table's lights that stand for no bulb: glow helpers of the jet bumpers and lights without a hole in the board.
RETIRED = {
	0: {5, 7, 8, 11, 12, 13, 14, 15},
	1: {1, 2, 3, 4, 10, 11},
	2: {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 17, 18},
}

SWITCH_PARTS = {15: "outhole switch wires", 16: "right trough switch", 17: "center trough switch", 18: "left trough switch", 66: "subway bottom switch"}
FLIPPER_HOLES = {
	45: "right flipper shaft hole", 46: "right flipper shaft hole", 47: "left flipper shaft hole", 48: "left flipper shaft hole",
	33: "upper right flipper shaft hole", 34: "upper right flipper shaft hole",
}
RAMP_COILS = {10: "ramp up coil, front end", 11: "ramp down solenoid, front end"}


def _seed(relative: Path) -> dict[str, Any]:
	return load_json(ROOT / relative)


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(REGISTER_SEED), TABLE_OBJECTS)


def _cameras(seed: dict[str, Any]) -> dict[str, Any]:
	return photo_cameras.evaluate(seed, {name: tuple(point) for name, point in seed["frame_points"].items()})


@functools.lru_cache(maxsize=1)
def cameras() -> dict[str, Any]:
	return _cameras(_seed(CAMERA_SEED))


@functools.lru_cache(maxsize=1)
def camera_trials() -> dict[str, dict[str, list[float]]]:
	"""How far the two ramp coils move when a photograph is left out or every focal length is changed by six percent."""
	trials = {}
	seed = _seed(CAMERA_SEED)
	for photo in seed["photos"]:
		trial = copy.deepcopy(seed)
		for part in trial["parts"].values():
			del part["reads"][photo]
		trials[f"without {photo}"] = trial
	for scale in (0.94, 1.06):
		trial = copy.deepcopy(seed)
		for photo in trial["photos"].values():
			photo["focal"] = round(photo["start"][0] * 1000 * scale / max(photo["image"]["width"], photo["image"]["height"]), 4)
		trials[f"focal lengths times {scale}"] = trial
	return {name: {part: [item["x"], item["y"]] for part, item in _cameras(trial)["parts"].items()} for name, trial in trials.items()}


def _hole(name: str) -> Point:
	"""The centre of a hole of the board."""
	page = _seed(REGISTER_SEED)["pages"]["playfield-scan"]
	x, y = page["reads"][name]["pixel"]
	return round(x / page["image"]["width"], 3), round(y / page["image"]["height"], 3)


def _measured(name: str) -> Point:
	item = register()["positions"][name]
	if not item["enclosed"]:
		raise RuntimeError(f"No photograph encloses {name}")
	return item["x"], item["y"]


def _single_read(key: str, read: str) -> Point:
	"""A point that only one photograph shows, through that photograph's fit."""
	seed = _seed(REGISTER_SEED)
	scan, page = seed["pages"]["playfield-scan"], seed["pages"][key]
	pairs = []
	for control in page["controls"]:
		x, y = scan["reads"][control["read"]]["pixel"]
		pairs.append((tuple(control["pixel"]), (x / scan["image"]["width"], y / scan["image"]["height"])))
	x, y = playfield_register.project(playfield_register.homography(pairs), tuple(page["reads"][read]["pixel"]))
	return round(x, 3), round(y, 3)


PHOTOGRAPHED = (REGISTER_SOURCE, ADVERTISEMENT_SOURCE)


def switch(address: int) -> list[Placement] | None:
	if address not in SWITCH_PARTS:
		return None
	return [(f"switch.matrix-{address}.sensor", _measured(SWITCH_PARTS[address]), "validated", PHOTOGRAPHED)]


def solenoid(address: int, identifier: str) -> list[Placement] | None:
	placement_id = f"{identifier}.effect"
	if address in FLIPPER_HOLES:
		return [(placement_id, _measured(FLIPPER_HOLES[address]), "validated", PHOTOGRAPHED)]
	if address == 8:
		# The catapult turns with the cannon, whose axis is the middle of the round opening; the solenoid drawing checks it.
		return [(placement_id, _hole("cannon opening"), "observed", (REGISTER_SOURCE,))]
	if address in RAMP_COILS:
		part = cameras()["parts"][RAMP_COILS[address]]
		return [(placement_id, (part["x"], part["y"]), "observed", (CAMERA_SOURCE, ADVERTISEMENT_SOURCE))]
	return None


def lamp(address: int) -> list[Placement] | None:
	if address not in SWORD_LIGHTS:
		return None
	part, light = SWORD_LIGHTS[address]
	_measured(part)
	return [(f"lamp.matrix-{address}.emitter", TABLE_OBJECTS[light], "validated", (VPX_TABLE_SOURCE, *PHOTOGRAPHED))]


def gi(address: int) -> list[Placement]:
	result: dict[int, tuple[Point, str, tuple[str, ...]]] = {}
	for number, hole in GI_HOLES[address].items():
		if hole in UNCONFIRMED_HOLES:
			result[number] = (_hole(f"G.I. hole {hole}"), "observed", (REGISTER_SOURCE, UNCONFIRMED_HOLES[hole]))
		else:
			result[number] = (_measured(f"G.I. hole {hole}"), "observed" if hole in ONE_WIRE_READING else "validated", PHOTOGRAPHED)
	if address == 0:
		result |= {number: (TABLE_OBJECTS[bumper], "validated", (VPX_TABLE_SOURCE, CALLOUT_SOURCE, MANUAL_SOURCE)) for number, bumper in JET_BUMPER_BULBS.items()}
	if address == 1:
		# These hang below the board and turn with the cannon, which rested at a different angle in each photograph.
		result |= {number: (_measured(part), "observed", PHOTOGRAPHED) for number, part in CANNON_BULBS.items()}
		number, page, read = CANNON_LEFT_BULB
		result[number] = (_single_read(page, read), "observed", PHOTOGRAPHED)
	if set(result) & RETIRED[address]:
		raise RuntimeError(f"A retired emitter of public GI {address} is in use")
	return [(f"gi.string-{address + 1}.emitter.{number}", *result[number]) for number in sorted(result)]


def spatial(role: str, placements: list[Placement]) -> dict[str, Any]:
	return {
		"status": "observed" if any(status == "observed" for _, _, status, _ in placements) else "validated",
		"placements": [
			{"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": {"status": status, "source_refs": list(refs)}}
			for identifier, (x, y), status, refs in placements
		],
	}


def report() -> dict[str, Any]:
	return {
		"photo_register": {"seed": REGISTER_SEED.as_posix(), "seed_sha256": file_sha256(ROOT / REGISTER_SEED), "retained_artifacts": _seed(REGISTER_SEED)["retained_artifacts"], **register()},
		"ramp_coils": {"seed": CAMERA_SEED.as_posix(), "seed_sha256": file_sha256(ROOT / CAMERA_SEED), **cameras(), "trials": camera_trials()},
		"retired_gi_emitters": {f"gi.string-{address + 1}": sorted(numbers) for address, numbers in RETIRED.items()},
	}


def _record(identifier: str, relative: Path, locator: str) -> dict[str, Any]:
	return {
		"id": identifier,
		"kind": "human_review",
		"uri": f"internal:{relative.as_posix()}",
		"sha256": file_sha256(ROOT / relative),
		"locator": locator,
		"license": "NOASSERTION",
		"attribution": "PinMAME game definitions contributors",
	}


def sources() -> list[dict[str, Any]]:
	"""Source records of the measurements and of the photographs behind them."""
	retained = _seed(REGISTER_SEED)["retained_artifacts"]
	return [
		_record(REGISTER_SOURCE, REGISTER_SEED, "Holes of the board on the retained table's playfield picture, and sockets, switches and flipper cranks under three wired playfields, read in pixels."),
		_record(CAMERA_SOURCE, CAMERA_SEED, "Cameras fitted to three of the photographs over drilled holes, and the two coils of the ramp lift located with them."),
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/for-sale-black-rose-50",
			"acquired_at": "2026-12-24T22:30:03Z",
			"locator": (
				"Closed sale advertisements 85965, 187738, 101395 and 87802: the wired undersides of four machines, three of them fitted. provenance.json gives each picture's page, "
				f"address and time. Retained with the playfield picture as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers of the four advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.black-rose.gi-sockets-and-wires",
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
	images = [page["image"] for page in _seed(REGISTER_SEED)["pages"].values()] + [photo["image"] for photo in _seed(CAMERA_SEED)["photos"].values()]
	for image in images:
		if file_sha256(review / image["path"]) != image["sha256"]:
			raise ValueError(f"A retained picture changed: {image['path']}")
	retained = _seed(REGISTER_SEED)["retained_artifacts"]
	if check_manifest(review / retained["directory"], "br_l4") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of Black Rose changed")

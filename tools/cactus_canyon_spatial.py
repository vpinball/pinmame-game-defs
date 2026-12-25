"""Where Cactus Canyon's playfield parts sit, and how the retained table's places were checked.

The frame is a flat scan of a bare original playfield, whose edges are the table's bounds. Three photographs of wired undersides are
fitted to it over inserts, holes and edge screws; they show which hole carries a lamp socket and which wires reach it. Photographs of
assembled machines, whose cameras are fitted on the printed artwork, place what stands above the wood. Two location drawings of the
manual check the switches and coils that the table places.
"""

from __future__ import annotations

import functools
import math
import os
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import file_sha256, load_json

from build_external_evidence_manifest import check_manifest
import drawing_callouts
import photo_camera_stability
import photo_cameras
import playfield_register

ROOT = Path(__file__).resolve().parents[1]
SEED_DIRECTORY = Path("tools/seeds/bally")
REGISTER_SEED = SEED_DIRECTORY / "cactus-canyon-1998-photo-register.json"
CAMERA_SEED = SEED_DIRECTORY / "cactus-canyon-1998-cameras.json"
CALLOUT_SEED = SEED_DIRECTORY / "cactus-canyon-1998-callouts.json"

VPX_TABLE_SOURCE = "vpx-table.cc-vpw-1-0-2"
REGISTER_SOURCE = "human-review.cactus-canyon.photo-register"
CAMERA_SOURCE = "human-review.cactus-canyon.photo-cameras"
CALLOUT_SOURCE = "human-review.cactus-canyon.drawing-callouts"
ADVERTISEMENT_SOURCE = "photo.pinside.cactus-canyon-sale-advertisements"
MANUAL_SOURCE = "manual.bally.cactus-canyon.1998"

Point = tuple[float, float]
# (placement ID, point, status, sources)
Placement = tuple[str, Point, str, tuple[str, ...]]

# Centres of the table objects that the seeds are checked against.
TABLE_OBJECTS: dict[str, Point] = {
	"light.Light41": (0.611894, 0.571833),
	"light.l23": (0.668067, 0.587137),
	"light.l17": (0.184559, 0.040874),
	"light.l18": (0.276061, 0.03555),
	"light.l23a": (0.55187, 0.564662),
	"primitive.SpotP": (0.800694, 0.216224),
	"primitive.Flasherbase1": (0.109553, 0.166406),
	"primitive.Flasherbase2": (0.95042, 0.034507),
	"primitive.Flasherbase3": (0.953894, 0.367023),
	"switch.65": (0.844538, 0.131244),
	"switch.68": (0.84729, 0.536716),
	"switch.83": (0.05541, 0.627373),
	"switch.84": (0.849002, 0.041166),
}
# Two jet bumper bulbs, at the table's bumper lights.
JET_BUMPER_BULBS: dict[str, Point] = {"gi.string-3.emitter.5": (0.159938, 0.168745), "gi.string-3.emitter.9": (0.337313, 0.129635)}

# The bulb hole of each general-illumination placement, by public string. The IDs were published when the record followed the retained
# table, which has the left and the right string the other way round; every ID stays on its bulb.
GI_BULBS: dict[int, dict[str, str]] = {
	0: {
		**{f"gi.string-2.emitter.{index}": f"hole {hole}" for index, hole in ((1, 67), (2, 77), (3, 59), (4, 75), (6, 39), (7, 36), (8, 41), (9, "83a"), (10, 65), (11, 49), (12, 45))},
		"gi.string-1.emitter.11": "hole 37",
	},
	1: {f"gi.string-1.emitter.{index}": f"hole {hole}" for index, hole in ((1, 34), (2, 46), (3, 35), (4, 42), (6, 40), (7, 74), (8, 58), (9, 76), (10, 66))},
	2: {f"gi.string-3.emitter.{index}": f"hole {hole}" for index, hole in ((1, 8), (2, 0), (3, 14), (4, 28), (6, 27), (7, 5), (8, 6), (10, 19), (11, 13), (12, 1), (13, 4), (14, 7), (15, 23), (16, 15))},
}
# Holes of the bare board whose socket no underside shows.
UNSEEN_SOCKETS = {"hole 6", "hole 13", "hole 14"}
# Published IDs of two lights of the table that stand for no bulb. They are never given to another bulb.
RETIRED = {"gi.string-1.emitter.5", "gi.string-2.emitter.5"}

# Switches made of two contacts, by the hole or slot of each. The coil hides the bottom jet's second leaf switch on every underside.
CONTACTS = {
	15: (("switch.matrix-15.sensor", "reed slot, rear"), ("switch.matrix-15.sensor.2", "reed slot, front")),
	51: (("switch.matrix-51.sensor", "hole 54"), ("switch.matrix-51.sensor.2", "hole 61")),
	52: (("switch.matrix-52.sensor", "hole 56"), ("switch.matrix-52.sensor.2", "hole 62")),
	55: (("switch.matrix-55.sensor", "hole bottom jet left"), ("switch.matrix-55.sensor.2", "hole bottom jet right")),
}
UNSEEN_CONTACTS = {"hole bottom jet right"}
# Parts that the cameras locate. The mine's motor and opto board hang far below the wood, where the three undersides look in nearly
# the same direction, and the auto plunger's coil hangs almost as far below, so their places stay observed.
CAMERA_SWITCHES = {67: ("skill bowl", "switch 67", "validated"), 71: ("train", "train encoder board", "validated"), 72: ("train", "train home switch", "validated"), 77: ("mine", "mine opto board", "observed"), 78: ("mine", "mine opto board", "observed")}
CAMERA_SOLENOIDS = {1: ("auto-plunger", "auto plunger coil lug", "observed"), 17: ("mine", "mine motor", "observed"), 37: ("train", "train gear motor", "validated"), 38: ("train", "train gear motor", "validated")}
# Flashers whose bulb no photograph shows. The table's own light stays.
UNSEEN_FLASHERS = {18, 19, 20}
# The two sockets on the upright back panel. Only the table places them.
BACK_PANEL_LAMPS = {17: "light.l17", 18: "light.l18"}
MEASURED_REFS = {"validated": (CAMERA_SOURCE, ADVERTISEMENT_SOURCE), "observed": (CAMERA_SOURCE, ADVERTISEMENT_SOURCE)}


def _seed(relative: Path) -> dict[str, Any]:
	return load_json(ROOT / relative)


def _point(item: dict[str, Any]) -> Point:
	return item["x"], item["y"]


@functools.lru_cache(maxsize=1)
def measurements() -> tuple[dict[str, Any], dict[str, Any]]:
	cameras = _seed(CAMERA_SEED)
	points = {name: tuple(point) for name, point in cameras["frame_points"].items()}
	return playfield_register.evaluate(_seed(REGISTER_SEED), TABLE_OBJECTS), photo_cameras.evaluate(cameras, {**points, **TABLE_OBJECTS})


def camera_spreads() -> dict[str, Any]:
	"""How far every part that the cameras locate can lie from its recorded place over the lenses that their controls allow."""
	cameras = _seed(CAMERA_SEED)
	return photo_camera_stability.spreads(cameras, {**{name: tuple(point) for name, point in cameras["frame_points"].items()}, **TABLE_OBJECTS})


def _hole(name: str) -> Point:
	"""The centre of a hole of the bare board."""
	page = _seed(REGISTER_SEED)["pages"]["playfield-scan"]
	x, y = page["reads"][name]["pixel"]
	return round(x / page["image"]["width"], 3), round(y / page["image"]["height"], 3)


def _camera_place(identifier: str, name: str, status: str) -> Placement:
	return identifier, _point(measurements()[1]["parts"][name]), status, MEASURED_REFS[status]


def switch(address: int) -> list[Placement] | None:
	"""The measured places of a switch, or None where the table's object is used."""
	if address in CONTACTS:
		register = measurements()[0]["positions"]
		return [
			(identifier, _hole(name), "observed", (REGISTER_SOURCE,)) if name in UNSEEN_CONTACTS
			else (identifier, _point(register[name]), "validated", (REGISTER_SOURCE, ADVERTISEMENT_SOURCE))
			for identifier, name in CONTACTS[address]
		]
	if address in CAMERA_SWITCHES:
		_, name, status = CAMERA_SWITCHES[address]
		return [_camera_place(f"switch.matrix-{address}.sensor", name, status)]
	return None


def solenoid(address: int, identifier: str) -> list[Placement] | None:
	if address not in CAMERA_SOLENOIDS:
		return None
	_, name, status = CAMERA_SOLENOIDS[address]
	return [_camera_place(identifier, name, status)]


def lamp(address: int) -> list[Placement] | None:
	"""Lamp 23 has two bulbs on one board; the published ID stays on the right one."""
	if address in BACK_PANEL_LAMPS:
		return [(f"lamp.matrix-{address}.emitter", TABLE_OBJECTS[BACK_PANEL_LAMPS[address]], "observed", (VPX_TABLE_SOURCE,))]
	if address != 23:
		return None
	refs = (VPX_TABLE_SOURCE, REGISTER_SOURCE, ADVERTISEMENT_SOURCE)
	return [("lamp.matrix-23.emitter", TABLE_OBJECTS["light.l23"], "validated", refs), ("lamp.matrix-23.emitter.2", TABLE_OBJECTS["light.l23a"], "validated", refs)]


def gi(address: int) -> list[Placement]:
	result: list[Placement] = []
	for identifier, hole in GI_BULBS[address].items():
		seen = hole not in UNSEEN_SOCKETS
		result.append((identifier, _hole(hole), "validated" if seen else "observed", (REGISTER_SOURCE, ADVERTISEMENT_SOURCE) if seen else (REGISTER_SOURCE, VPX_TABLE_SOURCE)))
	if address == 2:
		result += [(identifier, point, "observed", (VPX_TABLE_SOURCE, MANUAL_SOURCE)) for identifier, point in JET_BUMPER_BULBS.items()]
	return sorted(result, key=lambda item: (item[0].rsplit(".", 1)[0], int(item[0].rsplit(".", 1)[1])))


def spatial(role: str, placements: list[Placement]) -> dict[str, Any]:
	return {
		"status": "observed" if any(status == "observed" for _, _, status, _ in placements) else "validated",
		"placements": [
			{"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": {"status": status, "source_refs": list(refs)}}
			for identifier, (x, y), status, refs in placements
		],
	}


def add_callout_source(definition: dict[str, Any]) -> None:
	"""Every placement that a location drawing confirms also cites the callouts."""
	checks = _seed(CALLOUT_SEED)["checks"]
	for device in definition["inputs"] + definition["outputs"]:
		for placement in device["spatial"].get("placements", []):
			if placement["id"] in checks:
				placement["provenance"]["source_refs"].append(CALLOUT_SOURCE)


def checked(placements: dict[str, Point]) -> dict[str, Any]:
	"""Compare the published places with the drawings and the photographs; refuse a record that one of them contradicts."""
	register, cameras = measurements()
	scan, callouts = _seed(REGISTER_SEED)["pages"]["playfield-scan"], _seed(CALLOUT_SEED)
	for page in callouts["pages"].values():
		for control in page["controls"]:
			x, y = scan["reads"][control["name"]]["pixel"]
			if math.dist(control["xy"], (x / scan["image"]["width"], y / scan["image"]["height"])) > 0.0001:
				raise RuntimeError(f"Drawing control {control['name']} is not where the bare board has it")
	drawings = drawing_callouts.evaluate(callouts, placements)
	apart = sorted(name for name, item in drawings["placements"].items() if not item["agrees"])
	if apart:
		raise RuntimeError(f"Callouts of the location drawings contradict their placements: {apart}")
	spreads = camera_spreads()
	loose = sorted(name for _, name, status in (*CAMERA_SWITCHES.values(), *CAMERA_SOLENOIDS.values()) if status == "validated" and spreads["parts"][name]["worst"] > cameras["limit"])
	if loose:
		raise RuntimeError(f"The photographs do not hold these places within the limit: {loose}")
	inserts = {}
	for name in scan["reads"]:
		kind, _, number = name.partition(" ")
		if kind == "insert" and f"lamp.matrix-{number}.emitter" in placements:
			x, y = scan["reads"][name]["pixel"]
			inserts[number] = round(math.dist(placements[f"lamp.matrix-{number}.emitter"], (x / scan["image"]["width"], y / scan["image"]["height"])), 4)
	far = sorted(number for number, offset in inserts.items() if offset > 0.02)
	if far:
		raise RuntimeError(f"Insert lamps lie off the bare board's inserts: {far}")
	return {
		"register": register,
		"cameras": cameras,
		"spreads": spreads,
		"drawings": drawing_callouts.summary(callouts, drawings, CALLOUT_SEED.as_posix(), file_sha256(ROOT / CALLOUT_SEED)),
		"photographs": photo_cameras.check_placements(_seed(CAMERA_SEED), cameras, placements),
		"inserts": inserts,
	}


def _record(identifier: str, relative: Path, locator: str) -> dict[str, Any]:
	return {
		"id": identifier,
		"kind": "human_review",
		"uri": f"internal:{relative.as_posix()}",
		"sha256": file_sha256(ROOT / relative),
		"locator": locator,
		"license": "NOASSERTION",
		"attribution": "pinmame-game-defs curation",
	}


def sources() -> list[dict[str, Any]]:
	"""Source records of the measurements and of the photographs behind them."""
	retained = _seed(REGISTER_SEED)["retained_artifacts"]
	excerpt = "evidence/excerpts/bally.cactus-canyon.1998/gi-sockets-and-wires.md"
	return [
		_record(REGISTER_SOURCE, REGISTER_SEED, "Holes and inserts of a bare original playfield, and the sockets and leaf switches under three wired playfields, read in pixels."),
		_record(CAMERA_SOURCE, CAMERA_SEED, "Cameras fitted to photographs from above and to three undersides, and the parts above and below the wood located with them."),
		_record(CALLOUT_SOURCE, CALLOUT_SEED, "The callouts of the manual's switch and solenoid/flasher location drawings (printed 2-40 and 2-37)."),
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/for-sale-cactus-canyon-28",
			"acquired_at": "2026-12-24T22:19:31Z",
			"locator": (
				"Closed sale advertisements 70375, 97879, 105034, 113701, 146093, 168304 and 198580: three wired undersides and playfields from above. provenance.json gives each picture's "
				f"page, address and time. Retained with the playfield scan as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers of the seven advertisements (Pinside); the scan's author is not recorded",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.cactus-canyon.gi-sockets-and-wires",
					"locator": "One row per general-illumination bulb: its hole, the pictures that show its socket and the wires there",
					"path": excerpt,
					"sha256": file_sha256(ROOT / excerpt),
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
	drawing_callouts.verify_retained(_seed(CALLOUT_SEED), ROOT, None, review)
	images = [page["image"] for page in _seed(REGISTER_SEED)["pages"].values()] + [photo["image"] for photo in _seed(CAMERA_SEED)["photos"].values()]
	for image in images:
		if file_sha256(review / image["path"]) != image["sha256"]:
			raise ValueError(f"A retained picture changed: {image['path']}")
	retained = _seed(REGISTER_SEED)["retained_artifacts"]
	if check_manifest(review / retained["directory"], "cc_13") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of Cactus Canyon changed")

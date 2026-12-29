"""Where WHO dunnit's playfield parts sit, and how the retained table's places were checked.

The frame is the retained table's playfield picture, a rectified photograph of an original playfield. A bare original board, two
populated playfields photographed from above and four wired undersides are fitted to it. Cameras fitted to photographs of assembled
machines place what stands above the wood, cameras fitted to five undersides what hangs below it. The trough's opto boards are located in
the same way, and the manual's drawing of the board gives the optos on them. The manual's location drawings check the rest.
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
import wiring_drawing

ROOT = Path(__file__).resolve().parents[1]
SEED_DIRECTORY = Path("tools/seeds/bally")
REGISTER_SEED = SEED_DIRECTORY / "who-dunnit-1995-photo-register.json"
CAMERA_SEEDS = {"above": SEED_DIRECTORY / "who-dunnit-1995-cameras.json", "below": SEED_DIRECTORY / "who-dunnit-1995-underside-cameras.json", "trough": SEED_DIRECTORY / "who-dunnit-1995-trough-cameras.json"}
CALLOUT_SEED = SEED_DIRECTORY / "who-dunnit-1995-callouts.json"
GI_EXCERPT = "evidence/excerpts/bally.who-dunnit.1995/gi-sockets-and-wires.md"

MANUAL_SOURCE = "manual.bally.who-dunnit.1995.ipdb-3685"
TABLE_SOURCE = "vpx-table.who-dunnit-ninuzzu-2018"
SCRIPT_SOURCE = "vpx-script.who-dunnit-ninuzzu-2018"
REGISTER_SOURCE = "human-review.who-dunnit.photo-register"
CAMERA_SOURCES = {"above": "human-review.who-dunnit.photo-cameras", "below": "human-review.who-dunnit.underside-cameras", "trough": "human-review.who-dunnit.trough-cameras"}
PHOTOGRAPH_SOURCE = "photo.pinside.who-dunnit-playfields"

Point = tuple[float, float]
# (placement ID, point, status, sources)
Placement = tuple[str, Point, str, tuple[str, ...]]

# The general-illumination bulbs of each string by their published identifiers: the first list has a feed wire of the string at the
# socket or at one that its jumpers reach, the second has not. N.M stands for gi.string-0N.candidate-M.
GI_BULBS: dict[int, tuple[str, str]] = {
	0: ("1.1 1.2 1.3 1.4 1.5 1.6 1.9 1.10 1.12 1.13 3.3 3.4", "1.7 1.8 1.11 3.5 3.6"),
	1: ("2.2 2.3 2.4 2.7 2.8 3.24 3.25 3.27 3.28", "2.1 2.5 2.6 2.9 2.10 3.2 3.26"),
	2: ("3.1 3.7 3.8 3.16", "3.9 3.10 3.11 3.12 3.13 3.14 3.15 3.17 3.18 3.19 3.20 3.21 3.22 3.23"),
}
# Two sockets that the table lacks, by the open hole of the board.
GI_HOLES = {"gi.string-01.candidate-12": "open socket hole A", "gi.string-01.candidate-13": "open socket hole B"}

# Devices whose placement comes from the photographs: (device, camera set, part, placement).
CAMERA_PLACES = (
	("switch.matrix-41", "below", "left hole opto", "switch.41.subway-opto"),
	("switch.matrix-74", "below", "lift switch", "switch.74.lift-switch"),
	("solenoid.05", "below", "ramp down coil", "output.05.ramp-down-coil"),
	("solenoid.16", "below", "ramp up coil", "output.16.ramp-up-coil"),
	("solenoid.14", "above", "telephone-c", "output.14.telephone"),
	("lamp.matrix-83", "above", "left-spot-lamp-a", "lamp.83.spot-lamp"),
	("lamp.matrix-84", "above", "right-spot-lamp-c", "lamp.84.spot-lamp"),
)
# The two leaf switches of each slingshot, by the hole they stand over.
SLING_SWITCHES = {
	"switch.matrix-61": (("switch.61.left-sling-rear", "left sling switch, rear"), ("switch.61.left-sling-front", "left sling switch, front")),
	"switch.matrix-62": (("switch.62.right-sling-rear", "right sling switch, rear"), ("switch.62.right-sling-front", "right sling switch, front")),
}
# The table's trigger at the end of the left ramp. The cameras hit the same spot, but their own error is too large to settle it.
RAMP_TRIGGER: Point = (0.148896, 0.115023)
# Placements whose table place other table parts and their own callout support, but no photograph.
CALLOUT_ONLY = {
	"switch.15.candidate-1", "switch.36.candidate-1", "switch.42.candidate-1", "switch.47.candidate-1", "switch.57.candidate-1",
	"switch.75.candidate-1", "switch.76.candidate-1", "switch.77.candidate-1", "switch.78.candidate-1",
}
# Parts of the table that the cameras check; the table keeps its place.
CAMERA_CHECKED = {"output.12.jet", "output.13.jet", "output.19.lower-left-flasher", "output.20.spinner-flasher", "output.21.lower-right-flasher", "switch.115.candidate-1"}
RETIRED = {
	"switch.61.left-sling", "switch.62.right-sling", "switch.41.candidate-1", "switch.74.up-down-ramp", "switch.37.factory-drawing",
	"output.05.ramp-down", "output.16.ramp-up", "output.14.factory-drawing", "lamp.83.candidate-1", "lamp.84.candidate-1",
	"output.01.trough", "output.02.auto-plunger", *(f"switch.{address}.trough" for address in range(31, 36)),
}

NOTES = {
	"switch.matrix-15": "The bare board has the switch's slot 0.006 from the table's trigger, but no control of that photograph lies beyond it, so the place rests on the table and on callout 15.",
	"switch.matrix-31": "The LEDs and transistors sit on two long boards, one on each side wall of the trough. Undersides of four machines show the boards, and the drawing of the board (printed 3-16) gives each opto between its screws. The pictures look in nearly the same direction, so the boards' height is not known and the place along the trough can be off by a few hundredths.",
	"switch.matrix-37": "Placed at the table's trigger at the left end of the made ramp. Cameras on assembled machines put the opto pair 0.01 from it, but it can lie 0.08 off with the readers' own points and 0.21 in the worst case, and leader 37 of drawing 2-45 ends 0.07 away on the bracket that crosses the orbit.",
	"switch.matrix-41": "Placed between the two halves of the opto pair on the subway under the top left hole, where five undersides show them.",
	"switch.matrix-51": "Two production versions of the board exist. The table and photographs of seven machines have a round hole here; a bare board and the undersides of two other machines have a long keyhole whose round end lies about 0.03 nearer the front.",
	"switch.matrix-61": "The slingshot has two leaf switches wired in parallel, one behind each end of the rubber; the callout of drawing 2-45 points at the pair.",
	"switch.matrix-74": "Placed at the small microswitch at the lift ramp's coils, where the undersides of four machines show it. The wires cover it on a fifth.",
	"solenoid.01": "The coil hangs with the trough under the apron. The placement is where its effect shows: the opening through which the ball reaches the shooter lane.",
	"solenoid.02": "The coil hangs under the apron. The placement is where its effect shows: the ball at rest in the shooter lane, at switch 15.",
	"solenoid.03": "Two production versions of the board exist; see switch 51.",
	"solenoid.05": "Placed at the green-wrapped coil under the lift ramp, where five undersides show it.",
	"solenoid.14": "The bulb stands inside the telephone, so the placement is the telephone's own place, a disclosed projection. Three pairs of photographs put it within 0.016 of each other. Leader 14 of drawing 2-47 ends on the drawn bracket next to it.",
	"solenoid.16": "Placed at the yellow-wrapped coil under the lift ramp, where five undersides show it.",
	"solenoid.20": "The dome turns with the spinner's lamp post above the wood. Four pairs of photographs put it within 0.017 of the table's dome.",
	"solenoid.21": "Photographs put the dome 0.014 to 0.022 from the table's; it stands high on the right ramp, where the cameras differ most, so the table keeps its place.",
	"lamp.matrix-83": "A spot lamp on a bracket above the left lock-up that an owner can aim. Five pairs of photographs of different machines put it within 0.015 of each other.",
	"lamp.matrix-84": "A spot lamp on a bracket at the right rail that an owner can aim. Four pairs of photographs of different machines put it within 0.018 of each other. It is on the lamp matrix, not on a G.I. string.",
	"gi.string-01": "The retained table gives the bulbs 3.3 to 3.6 at the upper left to string 3 and lacks two sockets. Brown and White-Brown feed pairs at 3.4 and the jumpers from it put them on this string.",
	"gi.string-02": "The retained table gives the bulbs 3.2 and 3.24 to 3.28 at the right to string 3. Orange feed pairs, the jumpers and an owner's dead White-Orange circuit put them on this string.",
	"gi.string-03": "The retained table drives eleven more bulbs with this string than the machine; they are on strings 1 and 2. No picture shows a wire at bulb 3.10, whose string is the table's.",
}
REEL_NOTE = "The placement is the reel's window in the wood, a disclosed projection of the assembly that hangs below it."
for _address in (12, 25, 48):
	NOTES[f"switch.matrix-{_address}"] = REEL_NOTE
for _address in (51, 81, 82):
	NOTES[f"lamp.matrix-{_address}"] = REEL_NOTE
for _address in range(23, 29):
	NOTES[f"solenoid.{_address}"] = REEL_NOTE
for _address in (32, 33, 34, 35):
	NOTES[f"switch.matrix-{_address}"] = NOTES["switch.matrix-31"]
NOTES["switch.matrix-62"] = NOTES["switch.matrix-61"]


def _seed(relative: Path) -> dict[str, Any]:
	return load_json(ROOT / relative)


def _point(item: dict[str, Any]) -> Point:
	return item["x"], item["y"]


def _camera_objects(seed: dict[str, Any], placements: dict[str, Point]) -> dict[str, Point]:
	return {**placements, **{name: tuple(point) for name, point in seed["frame_points"].items()}}


@functools.lru_cache(maxsize=1)
def _positions() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(REGISTER_SEED), {})


def _hole(name: str) -> Point:
	return _point(_positions()["positions"][name])


def _camera_part(where: str, part: str, placements: dict[str, Point]) -> Point:
	seed = _seed(CAMERA_SEEDS[where])
	return _point(photo_cameras.evaluate(seed, _camera_objects(seed, placements))["parts"][part])


def trough_optos(placements: dict[str, Point]) -> dict[int, Point]:
	"""Each trough opto between the two boards: the photographs give the boards' end and direction, the board's drawing the opto along them."""
	seed = _seed(CAMERA_SEEDS["trough"])
	parts = photo_cameras.evaluate(seed, _camera_objects(seed, placements))["parts"]
	drawing = seed["board_drawing"]
	(first, at_first), (last, at_last) = drawing["screws"].items()
	(ax, ay), (bx, by), (cx, cy) = (_point(parts[name]) for name in (first, last, "trough board corners"))
	places = {}
	for address, pixel in drawing["leds"].items():
		share = (drawing["corner"] - pixel) / (at_first - at_last)
		places[int(address)] = (round(cx + share * (bx - ax), 3), round(cy + share * (by - ay), 3))
	return places


def _refuse_moved_front_edge() -> None:
	"""The front-edge points of the trough's cameras must be the bare board's holes in the frame."""
	seed, register = _seed(CAMERA_SEEDS["trough"]), _seed(REGISTER_SEED)
	page, pixels = seed["front_edge_reads"]["page"], seed["front_edge_reads"]["pixels"]
	register["pages"][page]["reads"].update({name: {"pixel": pixel} for name, pixel in pixels.items()})
	for name in pixels:
		if math.dist(wiring_drawing.locate(register, {}, page, name)[0], seed["frame_points"][name]) > 1e-4:
			raise RuntimeError(f"{name} is not where the bare board has it")


def _gi_id(short: str) -> str:
	string, _, index = short.partition(".")
	return f"gi.string-{int(string):02d}.candidate-{index}"


def _record(role: str, placements: list[Placement]) -> dict[str, Any]:
	return {
		"status": "observed" if any(status == "observed" for _, _, status, _ in placements) else "validated",
		"placements": [
			{"id": identifier, "role": role, "space": "playfield", "x": x, "y": y, "provenance": {"status": status, "source_refs": list(refs)}}
			for identifier, (x, y), status, refs in placements
		],
	}


def place(definition: dict[str, Any]) -> None:
	"""Replace the candidate placements of the retained table by what the photographs and the drawings carry."""
	devices = {device["id"]: device for device in definition["inputs"] + definition["outputs"]}
	table = drawing_callouts.placements_of(definition)
	register, feed = _seed(REGISTER_SEED), None
	confirmed, projected = set(register["confirmed"]), {part for opening in register["openings"].values() for part in opening["parts"]}
	board = (REGISTER_SOURCE, PHOTOGRAPH_SOURCE)
	for identifier, device in devices.items():
		spatial = device.get("spatial") or {}
		for placement in spatial.get("placements", []):
			placement["role"] = "sensor" if identifier.startswith("switch.") else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
			if placement["id"] in confirmed | projected:
				placement["provenance"] = {"status": "validated", "source_refs": [TABLE_SOURCE, SCRIPT_SOURCE, *board]}
		if spatial.get("placements") and all(placement["provenance"]["status"] == "validated" for placement in spatial["placements"]):
			spatial["status"] = "validated"
	for identifier, switches in SLING_SWITCHES.items():
		devices[identifier]["spatial"] = _record("sensor", [(name, _hole(hole), "validated", board) for name, hole in switches])
	for identifier, where, part, name in CAMERA_PLACES:
		role = "sensor" if identifier.startswith("switch.") else "effect" if where == "below" else "emitter"
		devices[identifier]["spatial"] = _record(role, [(name, _camera_part(where, part, table), "validated", (CAMERA_SOURCES[where], PHOTOGRAPH_SOURCE))])
	for address, point in trough_optos(table).items():
		devices[f"switch.matrix-{address}"]["spatial"] = _record("sensor", [(f"switch.{address}.trough-opto", point, "observed", (MANUAL_SOURCE, CAMERA_SOURCES["trough"], PHOTOGRAPH_SOURCE))])
	devices["switch.matrix-37"]["spatial"] = _record("sensor", [("switch.37.ramp-opto", RAMP_TRIGGER, "observed", (TABLE_SOURCE, SCRIPT_SOURCE, CAMERA_SOURCES["above"]))])
	feed = feed_opening()
	devices["solenoid.01"]["spatial"] = _record("effect", [("output.01.trough-feed", feed, "validated", (*board, MANUAL_SOURCE))])
	devices["solenoid.02"]["spatial"] = _record("effect", [("output.02.shooter-lane", table["switch.15.candidate-1"], "validated", (TABLE_SOURCE, SCRIPT_SOURCE, MANUAL_SOURCE))])
	for address, (traced, open_) in GI_BULBS.items():
		placements: list[Placement] = []
		for status, names in (("validated", traced), ("observed", open_)):
			for short in names.split():
				name = _gi_id(short)
				placements.append((name, _hole(GI_HOLES[name]), status, board) if name in GI_HOLES else (name, table[name], status, (TABLE_SOURCE, *board)))
		placements.sort(key=lambda item: (item[0].rsplit("-", 1)[0], int(item[0].rsplit("-", 1)[1])))
		devices[f"gi.string-{address + 1:02d}"]["spatial"] = _record("emitter", placements)
		devices[f"gi.string-{address + 1:02d}"]["physical"]["quantity"] = len(placements)
	for identifier, note in NOTES.items():
		physical = devices[identifier].setdefault("physical", {})
		physical["notes"] = f"{physical.get('notes', '')} Spatial: {note}".strip()


@functools.lru_cache(maxsize=1)
def _opening_frames() -> dict[str, tuple[Point, ...]]:
	seed = _seed(REGISTER_SEED)
	return {
		name: tuple(wiring_drawing.locate(seed, {}, opening["page"], read)[0] for read in opening.get("corners") or opening["ends"])
		for name, opening in seed["openings"].items()
	}


def feed_opening() -> Point:
	corners = _opening_frames()["trough feed"]
	return round(sum(x for x, _ in corners) / len(corners), 3), round(sum(y for _, y in corners) / len(corners), 3)


def _from_segment(point: Point, ends: tuple[Point, ...]) -> float:
	(ax, ay), (bx, by) = ends
	share = max(0.0, min(1.0, ((point[0] - ax) * (bx - ax) + (point[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
	return math.dist(point, (ax + share * (bx - ax), ay + share * (by - ay)))


def _outside(point: Point, corners: tuple[Point, ...]) -> float:
	"""How far a point lies outside an opening; 0 inside it or on its rim."""
	ring = list(corners)
	centre = (sum(x for x, _ in ring) / len(ring), sum(y for _, y in ring) / len(ring))
	ring.sort(key=lambda corner: math.atan2(corner[1] - centre[1], corner[0] - centre[0]))
	if playfield_register.inside(point, ring):
		return 0.0
	return min(_from_segment(point, (a, b)) for a, b in zip(ring, ring[1:] + ring[:1]))


def checked(placements: dict[str, Point], statuses: dict[str, str]) -> dict[str, Any]:
	"""Compare the published places with the photographs and the drawings; refuse a record that one of them contradicts."""
	if RETIRED & set(placements):
		raise RuntimeError(f"Retired placement identifiers are in use: {sorted(RETIRED & set(placements))}")
	seed, callouts = _seed(REGISTER_SEED), _seed(CALLOUT_SEED)
	wiring_drawing.refuse_repeated_controls(seed)
	confirmed = wiring_drawing.confirm(seed, placements)
	openings = {}
	for name, opening in seed["openings"].items():
		frame = _opening_frames()[name]
		for part in opening["parts"]:
			distance = (_outside if "corners" in opening else _from_segment)(placements[part], frame)
			if distance > seed["limit"]:
				raise RuntimeError(f"{part} lies {distance:.4f} outside the {name}")
			openings[part] = {"opening": name, "outside": round(distance, 4)}
	_refuse_moved_front_edge()
	cameras = {}
	for where, relative in CAMERA_SEEDS.items():
		camera_seed = _seed(relative)
		objects = _camera_objects(camera_seed, placements)
		result = photo_cameras.evaluate(camera_seed, objects)
		spreads = photo_camera_stability.spreads(camera_seed, objects)
		placed = {name: part["placement"] for name, part in camera_seed["parts"].items() if "placement" in part}
		# The readers' own points decide; the report gives the worst case beside them.
		loose = sorted(
			name for name, placement in placed.items()
			if statuses[placement] == "validated" and not (spreads["parts"][name]["read_twice"] and spreads["parts"][name]["mixed"] <= camera_seed["limit"])
		)
		if loose:
			raise RuntimeError(f"The photographs do not hold these places within the limit: {loose}")
		cameras[where] = {**result, "spreads": spreads, "placement_offsets": photo_cameras.check_placements(camera_seed, result, placements)}
	drawings = drawing_callouts.evaluate(callouts, placements)
	apart = sorted(name for name, item in drawings["placements"].items() if not item["agrees"] and name in CALLOUT_ONLY)
	if apart:
		raise RuntimeError(f"Only their callouts support these placements, and the callouts contradict them: {apart}")
	return {
		"register": {"limit": seed["limit"], **_positions()}, "confirmed": confirmed, "openings": openings, "cameras": cameras,
		"drawings": drawing_callouts.summary(callouts, drawings, CALLOUT_SEED.as_posix(), file_sha256(ROOT / CALLOUT_SEED)),
	}


def _review(identifier: str, relative: Path, locator: str) -> dict[str, Any]:
	return {
		"id": identifier, "kind": "human_review", "uri": f"internal:{relative.as_posix()}", "sha256": file_sha256(ROOT / relative),
		"locator": locator, "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
	}


def sources() -> list[dict[str, Any]]:
	"""Source records of the measurements and of the photographs behind them."""
	retained = _seed(REGISTER_SEED)["retained_artifacts"]
	return [
		_review(REGISTER_SOURCE, REGISTER_SEED, "Holes, slots and inserts of a bare original board, of two populated playfields from above and of four wired undersides, read in pixels and fitted to the retained table's playfield picture."),
		_review(CAMERA_SOURCES["above"], CAMERA_SEEDS["above"], "Cameras fitted to photographs of assembled playfields over printed artwork, and the raised parts located with them."),
		_review(CAMERA_SOURCES["below"], CAMERA_SEEDS["below"], "Cameras fitted to the wired undersides of five machines over sockets and insert boards, and the parts below the wood located with them."),
		_review(CAMERA_SOURCES["trough"], CAMERA_SEEDS["trough"], "Four of the undersides once more with controls along the front edge, the opto boards of the trough located with them and the board's drawing measured."),
		{
			"id": PHOTOGRAPH_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/for-sale-who-dunnit-44", "acquired_at": "2026-12-25T22:21:02Z",
			"locator": (
				"Photographs of WHO dunnit machines and playfields in sale advertisements 137793, 143375, 146913, 147926, 151690, 166950, 174796, 208813, 210311, 211677, 216075 and 222624 and in forum posts "
				"4201767, 4227589, 6364557, 6471853, 7801383, 7838417, 8421022, 8725916 and 9105510: a bare original board, populated playfields, wired undersides, coil labels, the cabinet chart and the G.I. connectors. "
				f"provenance.json gives each picture's page and time. Retained as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION", "attribution": "the sellers and posters of the pictures (Pinside)", "rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [{
				"id": "excerpt.who-dunnit.gi-sockets-and-wires", "locator": "One row per general-illumination bulb: its place, the wires that the photographs show there and whether they name its string",
				"path": GI_EXCERPT, "sha256": file_sha256(ROOT / GI_EXCERPT), "method": "manual", "transcribed_by": "curator, read on the photographs", "reviewed": True,
			}],
		},
	]


def verify_retained() -> None:
	"""Hash the retained pictures that the configured root reaches."""
	if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		return
	review = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
	images = [page["image"] for page in _seed(REGISTER_SEED)["pages"].values()]
	images += [photo["image"] for relative in CAMERA_SEEDS.values() for photo in _seed(relative)["photos"].values()]
	for image in images:
		if file_sha256(review / image["path"]) != image["sha256"]:
			raise ValueError(f"A retained picture changed: {image['path']}")
	retained = _seed(REGISTER_SEED)["retained_artifacts"]
	if check_manifest(review / retained["directory"], "wd_12") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of WHO dunnit changed")

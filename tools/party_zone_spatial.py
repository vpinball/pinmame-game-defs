"""Where The Party Zone's playfield parts sit, and how each place was checked.

Four things place a part. The retained table's own object does where the bare boards and the manual's location drawings agree with
it. A flat scan of a bare original board places every bulb hole. Photographs of assembled machines, whose cameras are fitted on
the printed artwork, place what stands above the wood. The Switch Locations drawing places the three trough switches and, without controls around it, the back popper.
Every published place is then compared with a second reading; ``checked`` refuses the record when one of them disagrees.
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
MACHINE_ID = "bally.the-party-zone.1991"
SEED_DIRECTORY = Path("tools/seeds/bally")
GEOMETRY_SEED = SEED_DIRECTORY / "the-party-zone-1991-geometry.json"
REGISTER_SEED = SEED_DIRECTORY / "the-party-zone-1991-photo-register.json"
CAMERA_SEED = SEED_DIRECTORY / "the-party-zone-1991-cameras.json"
CALLOUT_SEED = SEED_DIRECTORY / "the-party-zone-1991-callouts.json"

VPX_TABLE_SOURCE = "vpx-table.pz-sg1bson-mod"
VPX_SCRIPT_SOURCE = "vpx-script.pz-sg1bson-mod"
REGISTER_SOURCE = "human-review.party-zone.photo-register"
CAMERA_SOURCE = "human-review.party-zone.photo-cameras"
CALLOUT_SOURCE = "human-review.party-zone.drawing-callouts"
ADVERTISEMENT_SOURCE = "photo.pinside.party-zone-sale-advertisements"
UNUSED_BOARD_SOURCE = "photo.pinside.party-zone-unused-playfield"
PARTS_LIST_SOURCE = "manual.bally.the-party-zone.1991.parts-list"
PARTS_LIST_FILE = "Bally_1991_Party_Zone_Parts_List.txt"
PARTS_LIST_SHA256 = "6420747db8d578b749a4d1cc8511ee645909294f3e086cfca5b4ff596cbc21fd"
TABLE_REFS = (VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
BALL_DIAMETER = 50.0  # in table units

Point = tuple[float, float]

# The bulb hole of each general-illumination placement, by public string. The first eleven IDs of strings 1 and 2 were published
# from the retained table's lights and stay on their bulbs; gi.1.05, gi.1.06 and gi.2.06 turned out to belong to string 0.
GI_BULBS: dict[int, dict[str, str]] = {
	0: {
		**{f"placement.gi.0.{index:02d}": f"hole {hole}" for index, hole in enumerate((2, 16, 17, 21, 25, 29, 33, 37, 39, 40, 41, 44, 47, 51, 52), start=1)},
		"placement.gi.1.05": "hole 12",
		"placement.gi.1.06": "hole 13",
		"placement.gi.2.06": "hole 5",
	},
	1: {
		**{f"placement.gi.1.{index:02d}": f"hole {hole}" for index, hole in ((1, 46), (2, 36), (3, 27), (4, 18), (7, 1))},
		**{f"placement.gi.1.{index:02d}": f"left bank notch {notch}" for index, notch in ((8, 4), (9, 3), (10, 2), (11, 1))},
		**{f"placement.gi.1.{index:02d}": f"hole {hole}" for index, hole in enumerate((6, 7, 10, 11, 32, 53, 55, 59, 62), start=12)},
	},
	2: {
		**{f"placement.gi.2.{index:02d}": f"hole {hole}" for index, hole in ((1, 48), (2, 43), (3, 35), (4, 26), (5, 14))},
		**{f"placement.gi.2.{index:02d}": f"right bank notch {notch}" for index, notch in ((7, 3), (8, 2), (9, 1))},
		"placement.gi.2.10": "rear right bank notch 2",
		"placement.gi.2.11": "rear right bank notch 1",
		**{f"placement.gi.2.{index:02d}": f"hole {hole}" for index, hole in enumerate((3, 8, 9, 28, 54, 58, 60, 61), start=12)},
	},
}
# Flash bulbs under the playfield: the register position of each.
FLASH_BULBS: dict[int, tuple[str, ...]] = {
	19: ("hole 23", "insert 19b"),
	22: ("hole 31", "hole 45"),
	25: ("insert 25",),
	26: ("hole 34", "hole 42"),
	27: ("hole 15", "hole 38"),
	28: ("keyhole stem",),
}
# Parts that two groups of photographs, which share no machine, located: the published place is the point between them.
TWO_GROUPS = {"placement.lamp.83": "comic top", "placement.lamp.84": "comic left ear", "placement.solenoid.6": "comic mouth", "placement.solenoid.17": "cottage foot"}
# Parts located by one group of photographs, and what else shows them.
ONE_GROUP = {
	"placement.lamp.85": "comic right ear",
	"placement.solenoid.20": "comic flasher socket",
	"placement.solenoid.21": "ozone lamp",
	"placement.switch.71": "cottage switch body",
	"placement.switch.72": "ramp switch body",
}
HEAD_PROJECTION = (51, 52, 53)
PROJECTIONS = {
	**{("pinmame.input.switch", address): "The three optos of board A-14766 read a disc on the head's shaft below the playfield; they are placed at the head's axis." for address in HEAD_PROJECTION},
	("pinmame.output.solenoid", 3): "The jaw's coil turns with the head and is placed at the head's axis.",
	("pinmame.output.solenoid", 23): "The head's motor hangs below the playfield and is placed at the head's axis.",
}
FLIPPER_HOLES = {"placement.solenoid.45": "hole 64", "placement.solenoid.46": "hole 64", "placement.solenoid.47": "hole 63", "placement.solenoid.48": "hole 63"}


def _seed(relative: Path) -> dict[str, Any]:
	return load_json(ROOT / relative)


def _point(item: dict[str, Any]) -> Point:
	return item["x"], item["y"]


def table_objects(geometry: dict[str, Any]) -> dict[str, Point]:
	"""The retained table's points under the names that the measurement seeds use."""
	objects = {f"switch.{address}": tuple(entry["normalized"]) for address, entry in geometry["switches"].items()}
	objects.update({f"coil.{address}": tuple(geometry["solenoids"][address]["normalized"]) for address in ("45", "47")})
	objects.update({f"light.li{address}": tuple(entry["normalized"]) for address, entry in geometry["insert_overlays"].items()})
	for string, bulbs in geometry["gi"].items():
		objects.update({f"gi.{string}.{index:02d}": tuple(bulb["normalized"]) for index, bulb in enumerate(bulbs, start=1)})
	return objects


def _drawn(callouts: dict[str, Any], page: str, label: str) -> Point:
	"""Where a location drawing puts a callout, through the drawing's own controls."""
	entry = callouts["pages"][page]
	transform = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in entry["controls"]])
	[read] = [item for item in entry["reads"] if item["label"] == label]
	return drawing_callouts.apply(transform, tuple(read["pixel"]))


def evaluate_register(seed: dict[str, Any]) -> dict[str, Any]:
	return playfield_register.evaluate(seed, table_objects(_seed(GEOMETRY_SEED)))


def evaluate_cameras(seed: dict[str, Any], callouts: dict[str, Any]) -> dict[str, Any]:
	table = table_objects(_seed(GEOMETRY_SEED))
	objects = {name: tuple(point) for name, point in seed["frame_points"].items()}
	objects.update({name: table[name] for name in seed["table_objects"]})
	objects["drawn.21"] = _drawn(callouts, "solenoids", "21")
	return photo_cameras.evaluate(seed, objects)


@functools.lru_cache(maxsize=1)
def popper_spread() -> dict[str, Any]:
	"""How far the back popper can lie from its drawn ring on the two photographs from below, which do not settle it."""
	seed, callouts = _seed(CAMERA_SEED), _seed(CALLOUT_SEED)
	objects = {name: tuple(point) for name, point in seed["frame_points"].items()}
	objects["drawn.41"] = _drawn(callouts, "switches", "41")
	spreads = photo_camera_stability.spreads({**seed, **seed["unsettled"]}, objects)
	[part] = spreads["parts"].values()
	if part["worst"] <= seed["limit"]:
		raise RuntimeError("The photographs from below hold the back popper; its place no longer has to be observed")
	return {"lenses": spreads["lenses"], "part": part}


@functools.lru_cache(maxsize=1)
def measurements() -> tuple[dict[str, Any], dict[str, Any]]:
	return evaluate_register(_seed(REGISTER_SEED)), evaluate_cameras(_seed(CAMERA_SEED), _seed(CALLOUT_SEED))


def places() -> dict[tuple[str, int], list[tuple[str, Point, tuple[str, ...]]]]:
	"""Every placement of the playfield: device -> (placement ID, point, sources)."""
	geometry, callouts = _seed(GEOMETRY_SEED), _seed(CALLOUT_SEED)
	register, cameras = measurements()
	parts = {name: _point(part) for name, part in cameras["parts"].items()}
	holes = {name: _point(item) for name, item in register["positions"].items()}
	result: dict[tuple[str, int], list[tuple[str, Point, tuple[str, ...]]]] = {}

	def put(kind: str, address: int, identifier: str, point: Point, *refs: str) -> None:
		result.setdefault((kind, address), []).append((identifier, point, refs))

	def second(identifier: str) -> tuple[str, ...]:
		return (CALLOUT_SOURCE,) if identifier in callouts["checks"] else ()

	def measured(identifier: str) -> Point:
		if identifier in TWO_GROUPS:
			first, other = (cameras["parts"][name] for name in (TWO_GROUPS[identifier], f"{TWO_GROUPS[identifier]}, other machines"))
			return round((first["x"] + other["x"]) / 2, 3), round((first["y"] + other["y"]) / 2, 3)
		return parts[ONE_GROUP[identifier]]

	for address, entry in geometry["switches"].items():
		identifier = f"placement.switch.{address}"
		if identifier in ONE_GROUP or address in ("41", "75"):
			continue
		refs = (REGISTER_SOURCE,) if any(f"{kind} {address}" in holes for kind in ("slot", "opening")) else ()
		put("switch", int(address), identifier, tuple(entry["normalized"]), *TABLE_REFS, *refs, *second(identifier))
	for address in (71, 72):
		identifier = f"placement.switch.{address}"
		put("switch", address, identifier, measured(identifier), CAMERA_SOURCE, CALLOUT_SOURCE)
	put("switch", 75, "placement.switch.75", holes["outhole actuator"], REGISTER_SOURCE, CALLOUT_SOURCE)
	for address in (76, 77, 78):
		identifier = f"placement.switch.{address}"
		put("switch", address, identifier, drawing_callouts.measured(callouts, identifier), CALLOUT_SOURCE, REGISTER_SOURCE)
	# Adding zero turns a coordinate of -0.0 into 0.0.
	x, y = drawing_callouts.measured(callouts, "placement.switch.41")
	put("switch", 41, "placement.switch.41", (x, y + 0.0), CALLOUT_SOURCE)
	put("solenoid", 1, "placement.solenoid.1", (x, y + 0.0), CALLOUT_SOURCE)

	for address in (2, 3, 4, 5, 9, 10, 11, 12, 13, 15, 16, 18, 23, 45, 46, 47, 48):
		identifier = f"placement.solenoid.{address}"
		refs = (REGISTER_SOURCE,) if identifier in FLIPPER_HOLES else (CAMERA_SOURCE,) if address == 18 else ()
		put("solenoid", address, identifier, tuple(geometry["solenoids"][str(address)]["normalized"]), *TABLE_REFS, *refs, *second(identifier))
	for address in (6, 17, 20, 21):
		identifier = f"placement.solenoid.{address}"
		put("solenoid", address, identifier, measured(identifier), CAMERA_SOURCE, *second(identifier))
	for address, names in FLASH_BULBS.items():
		for index, name in enumerate(names, start=1):
			identifier = f"placement.solenoid.{address}" + (f".{index:02d}" if len(names) > 1 else "")
			put("solenoid", address, identifier, holes[name], REGISTER_SOURCE, *second(identifier))

	for address, entry in {**geometry["insert_overlays"], **{key: geometry["lamps"][key] for key in ("75", "76", "77")}}.items():
		identifier = f"placement.lamp.{address}"
		refs = (REGISTER_SOURCE,) if f"insert {address}" in holes or address in ("75", "76", "77") else ()
		put("lamp", int(address), identifier, tuple(entry["normalized"]), *TABLE_REFS, *refs, *second(identifier))
	for address in (83, 84, 85):
		identifier = f"placement.lamp.{address}"
		put("lamp", address, identifier, measured(identifier), CAMERA_SOURCE, *second(identifier))
	for address, bulbs in GI_BULBS.items():
		for identifier, name in sorted(bulbs.items()):
			put("gi", address, identifier, holes[name], REGISTER_SOURCE, ADVERTISEMENT_SOURCE)
	return result


# Placements that nothing settles, and why. They keep the best position there is and stay ``observed``.
BACK_POPPER = ("placement.switch.41", "placement.solenoid.1")
UNSETTLED = {
	**dict.fromkeys(BACK_POPPER, (
		"The popper hangs behind the wood's rear edge. Its place is the ring that the Switch Locations drawing draws there; the Solenoid/Flasher Locations drawing puts the ring 0.003 away. "
		"The controls of both drawings are openings of the wood and end 0.1 in front of the ring, so they do not enclose it. Two photographs from below show the popper, but every lens that their "
		"controls allow and a read one pixel off can put it {worst} from the ring, against a limit of {limit}, and the table's kicker lies 0.045 from the ring. "
		"Resolution path: a photograph of the back panel from above, or an underside with known points of the cabinet behind the wood, that shows the popper and marks on both sides of it."
	)),
	"placement.solenoid.6": (
		"The Comic's mouth is measured on photographs of two groups of machines. With the best lens of each photograph the two groups put it 0.017 "
		"apart, but another lens that the photographs' controls allow, with reads one pixel off, puts them 0.032 apart, more than the limit of 0.03. "
		"Nothing else holds the place: the drawing's callout ends 0.08 away, on the box behind the Comic, and the table sets its whole Comic apart from the photographs, the "
		"mouth by 0.025 and the ears and the top by 0.02 to 0.03. "
		"Resolution path: a photograph of the back panel square on, or two photographs of one machine from above taken with one lens, that show the "
		"mouth and marks of the playfield on both sides of the Comic."
	),
}


def spatial(kind: str, address: int) -> dict[str, Any]:
	role = {"switch": "sensor", "lamp": "emitter", "gi": "emitter"}.get(kind) or ("emitter" if address in (17, 18, 20, 21, *FLASH_BULBS) else "effect")
	placements = [
		{
			"id": identifier, "role": role, "space": "playfield", "x": x, "y": y,
			"provenance": {"status": "observed" if identifier in UNSETTLED else "validated", "source_refs": list(dict.fromkeys(refs))},
		}
		for identifier, (x, y), refs in places()[(kind, address)]
	]
	return {"status": "observed" if any(item["id"] in UNSETTLED for item in placements) else "validated", "placements": placements}


# The register position of the wood's opening for each table object that is published, and how far the two may lie apart.
OPENING_LIMIT = 0.02


def opening_checks(register: dict[str, Any], placements: dict[str, Point]) -> dict[str, float]:
	"""Compare the published table places with the slots and holes that a bare board has for them."""
	pairs = {**FLIPPER_HOLES, "placement.switch.64": "hole 22", "placement.solenoid.2": "opening 42", "placement.solenoid.4": "opening 67"}
	for name in register["positions"]:
		kind, _, number = name.partition(" ")
		if kind in ("slot", "opening") and f"placement.switch.{number}" in placements:
			pairs[f"placement.switch.{number}"] = name
		elif kind == "insert" and f"placement.lamp.{number}" in placements and number != "25":
			pairs[f"placement.lamp.{number}"] = name
	pairs["placement.lamp.25"] = "insert 25"
	pairs.update({f"placement.{kind}": f"opening {number}" for kind, number in (("lamp.75", 43), ("lamp.76", 44), ("lamp.77", 45), ("solenoid.11", 43), ("solenoid.12", 44), ("solenoid.13", 45))})
	offsets = {}
	for identifier, name in sorted(pairs.items()):
		if identifier not in placements:
			continue
		offsets[identifier] = round(math.dist(placements[identifier], _point(register["positions"][name])), 4)
		if offsets[identifier] > OPENING_LIMIT:
			raise RuntimeError(f"{identifier} lies {offsets[identifier]} from the bare board's {name}")
	return offsets


def trough_checks(register_seed: dict[str, Any], register: dict[str, Any], placements: dict[str, Point]) -> dict[str, float]:
	"""The three drawn trough switches must lie in the bare board's trough opening, one ball apart."""
	page = register_seed["pages"]["playfield-scan"]
	width, height = page["image"]["width"], page["image"]["height"]
	bounds = _seed(GEOMETRY_SEED)["bounds"]

	def units(point: Point) -> Point:
		return point[0] * bounds["right"], point[1] * bounds["bottom"]

	(ax, ay), (bx, by) = (
		units((page["reads"][name]["pixel"][0] / width, page["reads"][name]["pixel"][1] / height)) for name in ("trough opening, tip", "trough opening, foot")
	)
	length = math.dist((ax, ay), (bx, by))
	points = {address: units(placements[f"placement.switch.{address}"]) for address in (76, 77, 78)}
	result = {}
	for address, (x, y) in points.items():
		along = ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / length
		aside = abs((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / length
		if not 0 <= along <= length or aside > BALL_DIAMETER / 2:
			raise RuntimeError(f"Trough switch {address} is not in the trough opening")
		result[f"switch {address}, units from the middle of the trough opening"] = round(aside, 1)
	for first, other in ((76, 77), (77, 78)):
		spacing = math.dist(points[first], points[other])
		if abs(spacing - BALL_DIAMETER) > 5:
			raise RuntimeError(f"Trough switches {first} and {other} are {spacing:.1f} units apart, not one ball")
		result[f"switches {first} and {other}, units apart"] = round(spacing, 1)
	wire = register["positions"]["trough 3"]["checks"][0]["offset"]
	result["switch 78, normalized distance to the switch wire seen in the trough"] = wire
	return result


def checked(placements: dict[str, Point]) -> dict[str, Any]:
	"""Compare every published place with its second reading; refuse a record that one of them contradicts."""
	register, cameras = measurements()
	register_seed, camera_seed, callout_seed = _seed(REGISTER_SEED), _seed(CAMERA_SEED), _seed(CALLOUT_SEED)
	scan = register_seed["pages"]["playfield-scan"]
	for page in callout_seed["pages"].values():
		for control in page["controls"]:
			x, y = scan["reads"][control["name"]]["pixel"]
			if math.dist(control["xy"], (x / scan["image"]["width"], y / scan["image"]["height"])) > 0.0001:
				raise RuntimeError(f"Drawing control {control['name']} is not where the bare board has it")
	flippers = {f"placement.solenoid.{address}" for address in (45, 46, 47, 48)}
	if not flippers & set(placements):
		callout_seed = {**callout_seed, "not_checked": {name: reason for name, reason in callout_seed["not_checked"].items() if name not in flippers}}
	callouts = drawing_callouts.evaluate(callout_seed, placements)
	apart = sorted(name for name, item in callouts["placements"].items() if not item["agrees"])
	if apart:
		raise RuntimeError(f"Callouts of the location drawings contradict their placements: {apart}")
	report = {
		"register": register,
		"cameras": cameras,
		"callouts": drawing_callouts.summary(callout_seed, callouts, CALLOUT_SEED.as_posix(), file_sha256(ROOT / CALLOUT_SEED)),
		"openings": opening_checks(register, placements),
		"trough": trough_checks(register_seed, register, placements),
		"photographs": photo_cameras.check_placements(camera_seed, cameras, placements),
	}
	seen = set(callouts["placements"]) | set(report["openings"]) | {f"placement.switch.{address}" for address in (41, 76, 77, 78)}
	seen |= {part["placement"] for part in camera_seed["parts"].values() if "placement" in part}
	seen |= {identifier for bulbs in GI_BULBS.values() for identifier in bulbs}
	unseen = set(placements) - seen - {"placement.switch.52", "placement.switch.53"}
	if unseen:
		raise RuntimeError(f"Placements without a second reading: {sorted(unseen)}")
	return report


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


def sources(excerpt: Any) -> list[dict[str, Any]]:
	"""Source records of the measurements; ``excerpt`` builds an excerpt entry from an ID, a file name and a locator."""
	manifest = _seed(REGISTER_SEED)["retained_artifacts"]["manifest_sha256"]
	retained = f"Retained with the pixel reads as external:pinmame-review-artifacts/the-party-zone-1991/photographs, manifest SHA-256 {manifest}."
	rights = {"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed"}
	return [
		_record(REGISTER_SOURCE, REGISTER_SEED, "Bulb holes, slots and openings of two bare boards, the trough of a stripped playfield and the trough of the Switch Locations drawing, read in pixels."),
		_record(CAMERA_SOURCE, CAMERA_SEED, "Cameras fitted to thirteen photographs from above, and the parts above the wood located with them; two photographs from below, which do not settle the back popper."),
		_record(CALLOUT_SOURCE, CALLOUT_SEED, "The callouts of the manual's Lamp, Switch and Solenoid/Flasher Locations drawings (printed 2-39, 2-41 and 2-43)."),
		{
			"id": PARTS_LIST_SOURCE,
			"kind": "manual",
			"uri": f"https://www.ipdb.org/files/1764/{PARTS_LIST_FILE}",
			"source_id": "1764",
			"sha256": PARTS_LIST_SHA256,
			"original_filename": PARTS_LIST_FILE,
			"acquired_at": "2026-12-16T08:32:25Z",
			"locator": "The factory's indented parts list on IPDB machine 1764: every bulb and lamp socket, and the two entrance switches.",
			"license": "NOASSERTION",
			"attribution": "WMS Games; hosted by the Internet Pinball Machine Database",
			"rights": "NOASSERTION",
			"excerpts": [excerpt("excerpt.party-zone.parts-list-lamp-sockets", "parts-list-lamp-sockets.md", "Items 26-1239, every bulb and lamp-socket row; items 971-1118, the entrance switches")],
		},
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/market/classifieds/archive/",
			"acquired_at": "2026-12-24T19:24:13Z",
			"locator": (
				"Closed sale advertisements 108223, 127601, 141072, 147520, 148078, 149202, 173190, 201745 and 213107, one page each at the address followed by its "
				f"number: a stripped playfield, wired undersides and playfields from above. {retained}"
			),
			"attribution": "the sellers of the nine advertisements (Pinside)",
			**rights,
			"excerpts": [excerpt("excerpt.party-zone.gi-sockets-and-wires", "gi-sockets-and-wires.md", "One row per general-illumination bulb: the wires at its socket and the colour of its glass")],
		},
		{
			"id": UNUSED_BOARD_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/market/classifieds/archive/99396",
			"acquired_at": "2026-12-24T19:22:59Z",
			"locator": f"Closed sale advertisement 99396, picture 8: an unused replacement playfield from above, with every hole open. {retained}",
			"attribution": "the seller of the advertisement (Pinside)",
			**rights,
		},
	]


def build_report(definition: dict[str, Any]) -> dict[str, Any]:
	checks = checked(drawing_callouts.placements_of(definition))
	geometry = _seed(GEOMETRY_SEED)
	resolved_inputs: list[int] = []
	observed_inputs: list[int] = []
	resolved_outputs: list[dict[str, Any]] = []
	observed_outputs: list[dict[str, Any]] = []
	absent: dict[str, dict[str, list[Any]]] = {"inputs": {}, "outputs": {}}
	count = 0
	for side in ("inputs", "outputs"):
		for device in definition[side]:
			address, group = int(device["binding"]["device"]), device["binding"]["group"]
			entry: Any = address if side == "inputs" else {"group": group, "address": address}
			if device["spatial"]["status"] == "not_applicable":
				if group != "pinmame.input.dip":
					absent[side].setdefault(device["spatial"]["reason"], []).append(entry)
				continue
			count += len(device["spatial"]["placements"])
			if device["spatial"]["status"] == "observed":
				(observed_inputs if side == "inputs" else observed_outputs).append(entry)
			else:
				(resolved_inputs if side == "inputs" else resolved_outputs).append(entry)
	order = lambda item: item if isinstance(item, int) else (item["group"], item["address"])  # noqa: E731
	popper = popper_spread()
	reasons: dict[str, list[str]] = {}
	for name, reason in UNSETTLED.items():
		reasons.setdefault(reason, []).append(name)
	blockers = [{"placements": names, "reason": reason.format(worst=popper["part"]["worst"], limit=_seed(CAMERA_SEED)["limit"])} for reason, names in reasons.items()]
	if "identity" in definition["coverage"]["missing"]:
		blockers.append("The record waits for an OPDB identity of its own; see its knowledge note.")
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": definition["machine"]["id"],
		"status": "partial",
		"blockers": blockers,
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": geometry["bounds"],
			"x": "x/952; 0=left, 1=right",
			"y": "y/2024; 0=rear/backglass, 1=apron/player",
		},
		"extraction": {
			"fail_closed": True,
			"file_count": geometry["extraction_file_count"],
			"manifest_algorithm": "Canonical JSON of tools/build_external_evidence_manifest.py: every extracted file as sorted relative POSIX path, byte size and SHA-256.",
			"manifest_sha256": geometry["extraction_manifest_sha256"],
			"manifest_uri": f"external:pinmame-vpx-sources/{geometry['extraction_relative_path']}/manifest.json",
			"source_ref": VPX_TABLE_SOURCE,
			"total_bytes": geometry["extraction_total_bytes"],
		},
		"source_hashes": {
			"callout_seed_sha256": file_sha256(ROOT / CALLOUT_SEED),
			"camera_seed_sha256": file_sha256(ROOT / CAMERA_SEED),
			"embedded_script_sha256": geometry["script_sha256"],
			"geometry_seed_sha256": file_sha256(ROOT / GEOMETRY_SEED),
			"photo_register_seed_sha256": file_sha256(ROOT / REGISTER_SEED),
			"photographs_manifest_sha256": _seed(REGISTER_SEED)["retained_artifacts"]["manifest_sha256"],
			"table_sha256": geometry["vpx_sha256"],
		},
		"manual_reconciliation": {"drawings": checks["callouts"]},
		"photo_register": checks["register"],
		"photo_cameras": checks["cameras"],
		"back_popper_from_below": popper,
		"second_measurements": {"openings_of_the_bare_boards": checks["openings"], "ball_trough": checks["trough"], "photographs_of_machines": checks["photographs"]},
		"placement_count": count,
		"resolved_input_addresses": sorted(resolved_inputs),
		"observed_input_addresses": sorted(observed_inputs),
		"resolved_output_bindings": sorted(resolved_outputs, key=order),
		"observed_output_bindings": sorted(observed_outputs, key=order),
		"not_applicable_inputs": {reason: sorted(items) for reason, items in sorted(absent["inputs"].items())},
		"not_applicable_outputs": {reason: sorted(items, key=order) for reason, items in sorted(absent["outputs"].items())},
		"projections": [{"group": group, "address": address, "reason": reason} for (group, address), reason in sorted(PROJECTIONS.items())],
		"coordinate_origins": {
			"object_centers": "Table objects: the standups, lanes, bumpers, slingshots, saucers, inserts, the rocket's dome, the dummy, the head and the flippers",
			"photograph_measurements": "The register: every G.I. bulb, the flash bulbs under the wood and the outhole switch. The cameras: the Comic's lamps, jaw and flasher, the cottage's and the Ozone's flashers and the switches 71 and 72",
			"drawing_measurements": "The trough switches 76-78 and the back popper",
		},
		"excluded_object_classes": [
			"The table's lights for flashers 17, 19, 20, 22 and 25-28, which are glow images away from the bulbs.",
			"The lights of the table's G.I. collections: they miss the bulbs at the holes 28 and 29 and put nine of the others in another string.",
			"The parked Flasher sprites li83, li84 and li85.",
		],
	}


def render_report(definition: dict[str, Any], report: dict[str, Any]) -> str:
	register, cameras, drawings = report["photo_register"], report["photo_cameras"], report["manual_reconciliation"]["drawings"]
	second = report["second_measurements"]
	bulbs = {name for strings in GI_BULBS.values() for name in strings.values()} | {name for names in FLASH_BULBS.values() for name in names}
	largest = max(check["offset"] for name in bulbs for check in register["positions"][name]["checks"])
	groups = {name: part["offset"] for name, part in cameras["parts"].items() if "agrees_with" in part}
	known = {name: part["offset"] for name, part in cameras["parts"].items() if "object" in part}
	photo_count = len(_seed(CAMERA_SEED)["photos"])
	lines = [
		f"# {definition['machine']['name']} (Bally, 1991) spatial review",
		"",
		f"Machine `{definition['machine']['id']}`. Status: {report['status']}. Every switch, coil, motor, lamp, flasher and G.I. bulb of the playfield is placed, the "
		"back popper (switch 41 and coil 1) and the Comic's mouth (coil 6) `observed` only; the other devices carry a controlled `not_applicable` record.",
		"",
		f"The geometry source is the retained table (SHA-256 `{report['source_hashes']['table_sha256']}`), with playfield bounds 952 by 2024. Its object places are rounded to six "
		"digits, measured places to three.",
		"",
		"## Evidence decisions",
		"",
		f"- **Bulbs under the wood.** The table's playfield picture is a flat scan of a real bare board, and an unused board in a sale advertisement checks it. The {len(bulbs)} G.I. and flash bulbs "
		f"sit in its holes; the two boards differ by at most {largest}. `gi-sockets-and-wires.md` gives the wires and glass colours that assign the {sum(len(item) for item in GI_BULBS.values())} "
		"G.I. bulbs to their strings.",
		f"- **Location drawings.** {drawings['validated']} of {drawings['checked']} callouts of the manual's three drawings agree with the published places within {drawings['limit']}.",
		f"- **Parts above the wood.** {photo_count} photographs of assembled machines carry cameras fitted on the printed artwork. Four parts were located by two groups of machines "
		f"apart, which differ by at most {max(groups.values())}. Parts whose place is known otherwise come out within {max(known.values())}. "
		"These are the figures of the best lens of each photograph. Another lens that the controls allow, with reads one pixel off, sets the two groups 0.022 apart for lamp 83 at "
		"the Comic's top and 0.026 for lamp 84 at its left ear; the callouts of both agree as well. For the Comic's mouth it is 0.032, more "
		"than the limit of 0.03, and the drawing disagrees, so the mouth is observed only.",
		"- **Trough switches 76-78** come from the Switch Locations drawing. The three labels have no leaders, but they lie in the bare board's trough opening, one ball apart, and a switch wire is visible at 78.",
		"- **The table's own places are not used** for the switches 41, 71, 72 and 75, the coils 1 and 6 and the flashers other than the rocket's. The table puts the cottage switch 71 about 0.07 from the real one.",
		"",
		"## Weaker points",
		"",
		"- One photograph, of a stripped playfield, shows the body of switch 71. It is taken at the height of the Comic's flasher socket beside it; callout 71 ends 0.03 away.",
		"- Switch 72 rests on three photographs of one machine. Callout 72 agrees with it.",
		"- The drawing puts the back-panel parts about 0.04 further right (the Comic) or left (switch 31) than photographs and table do.",
		"- The back popper hangs behind the wood's rear edge, where neither the drawings nor the photographs have a control; see the blockers. "
		+ photo_camera_stability.describe_ranges(report["back_popper_from_below"]["lenses"]),
		"- Holes 33 and 44 show no bulb on any picture. Their sockets have wires of the red string, and the parts list counts 54 sockets for the 45 holes and nine bracket bulbs.",
		"",
		"## Blockers",
		"",
	]
	for blocker in report["blockers"]:
		lines.append(f"- {blocker}" if isinstance(blocker, str) else f"- {', '.join(f'`{name}`' for name in blocker['placements'])}: {blocker['reason']}")
	lines += ["", "## Second measurements", ""]
	for title, group in (("Published place against the bare board's opening (normalized)", second["openings_of_the_bare_boards"]), ("Trough", second["ball_trough"]), ("Published place against a part located on photographs (normalized)", second["photographs_of_machines"])):
		lines += [f"### {title}", ""] + [f"- {name}: {offset}" for name, offset in group.items()] + [""]
	flippers = {f"placement.solenoid.{address}" for address in (45, 46, 47, 48)} - set(drawing_callouts.placements_of(definition))
	lines += ["## Callouts that were not checked", ""]
	lines += [f"- `{name}`: {reason}" for name, reason in sorted(_seed(CALLOUT_SEED)["not_checked"].items()) if name not in flippers]
	lines += ["", "## Explicit projections", ""]
	lines += [f"- {entry['group']} {entry['address']}: {entry['reason']}" for entry in report["projections"]]
	lines += [
		"",
		"## Counts",
		"",
		f"- Placements: {report['placement_count']}",
		f"- Input addresses with a validated place: {len(report['resolved_input_addresses'])}",
		f"- Input addresses with an observed place: {len(report['observed_input_addresses'])}",
		f"- Outputs with a validated place: {len(report['resolved_output_bindings'])}",
		f"- Outputs with an observed place: {len(report['observed_output_bindings'])}",
	]
	lines += [f"- Inputs with a controlled `{reason}` record: {len(items)}" for reason, items in report["not_applicable_inputs"].items()]
	lines += [f"- Outputs with a controlled `{reason}` record: {len(items)}" for reason, items in report["not_applicable_outputs"].items()]
	lines += [
		"",
		"## Retained evidence",
		"",
		f"- Table extraction `{report['extraction']['manifest_uri']}`, SHA-256 `{report['extraction']['manifest_sha256']}`, {report['extraction']['file_count']} files.",
		f"- Photographs and pixel reads `external:pinmame-review-artifacts/the-party-zone-1991/photographs`, manifest SHA-256 `{report['source_hashes']['photographs_manifest_sha256']}`.",
		"",
	]
	return "\n".join(lines)


def verify_retained() -> None:
	"""Hash the retained photographs, drawings and parts list that the configured roots reach."""
	manuals, review = (Path(os.environ[name]) if os.environ.get(name) else None for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT"))
	drawing_callouts.verify_retained(_seed(CALLOUT_SEED), ROOT, manuals, review)
	if manuals and file_sha256(manuals / "by-machine" / MACHINE_ID / PARTS_LIST_FILE) != PARTS_LIST_SHA256:
		raise ValueError("The Party Zone's retained parts list changed")
	roots = {"manuals": manuals, "review-artifacts": review, "vpx-sources": Path(os.environ["PINMAME_VPX_SOURCES_ROOT"]) if os.environ.get("PINMAME_VPX_SOURCES_ROOT") else None}
	images = [page["image"] for page in _seed(REGISTER_SEED)["pages"].values()] + [photo["image"] for group in (_seed(CAMERA_SEED), _seed(CAMERA_SEED)["unsettled"]) for photo in group["photos"].values()]
	for image in images:
		root = roots[image["root"]]
		if root and file_sha256(root / image["path"]) != image["sha256"]:
			raise ValueError(f"A retained picture changed: {image['path']}")
	if review:
		retained = _seed(REGISTER_SEED)["retained_artifacts"]
		check_manifest(review / retained["directory"], "pz_f4")
		if file_sha256(review / retained["directory"] / "manifest.json") != retained["manifest_sha256"]:
			raise ValueError("The Party Zone's photograph manifest changed")

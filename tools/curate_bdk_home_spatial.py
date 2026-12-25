"""Generate Batman: The Dark Knight Standard/Home Edition (Stern, 2010) with the positions that photographs of it support.

No table and no manual of this edition exist. Its playfield carries the artwork of the Pro, so a photograph can be laid over
the scan of the Pro's bare board:

- production machines, photographed from above: every insert is searched for where the Pro has it. Two photographs that
  find it validate the position. Raised parts are located from two or more photographs; one that could be validated is read a
  second time and tested over every lens that the artwork allows (``-cameras.json``).
- the factory prototype, photographed from below: the inserts fit each photograph to the board, and the coils, switches and
  sockets that a separate reading pass listed are compared with the Pro's. These positions stay observed, since it is not a production machine.

Devices that no photograph shows have no position, and the record stays partial.
"""
from __future__ import annotations

import argparse
import hashlib
import math
import os
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
from curate_bdk import CORE_SOURCE, HOME_COIL_SOURCE, HOME_KNOWLEDGE, HOME_LAMP_SOURCE, HOME_MACHINE_ID as MACHINE_ID, HOME_SWITCH_SOURCE, build  # noqa: E402
from curate_transformers_pro_spatial import _load, _locate, _not_applicable, _note, _replace_once  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes  # noqa: E402
from playfield_register import inside  # noqa: E402

SLUG = "batman-the-dark-knight-standard-home-edition-2010"
SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}-photos.json"
CAMERA_SEED_PATH = ROOT / f"tools/seeds/stern/{SLUG}-cameras.json"
DEFINITION_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
PRO_PATH = ROOT / "machines/partial/stern/batman-the-dark-knight-pro-2008.json"
BOUNDS = (952.0, 2115.0)

PHOTO_SOURCE = "photo.batman-the-dark-knight-home.machines"
PROTOTYPE_SOURCE = "photo.batman-the-dark-knight-home.prototype"
READ_SOURCE = "evidence.batman-the-dark-knight-home-photo-comparison"
SCAN_SOURCE = "scan.batman-the-dark-knight.playfield"

REVIEWED_SEED = "6a8fcbfce2398ab726d5c52fe05fccd63fe90f9a2de68e91b50c866005f327af"
RETAINED_MANIFESTS = {
	"photos": "35de29ef9752c856e4e2a01abecadd68ad662f6eeced33b5ee6abae44983cac6",
	"reads": "d2888a29e2432bcc423ec085d9b5476a69c39d3f64509c2672fb053c44b91882",
}

# An insert is found when its shape correlates this well, beats every other place in the search window by the margin, and
# lies this close to the Pro's position.
INSERT_SCORE, INSERT_MARGIN, INSERT_LIMIT = 0.35, 0.15, 0.005
# Distances are in widths of the board. The bracket or the coil body, not the hole, is what a photograph from below shows.
UNDERSIDE_LIMIT = 0.027
# A raised part is validated within less than half the width of a dome; outside the artwork a camera drifts further.
RAISED_LIMIT, RAISED_DRIFT, RAISED_PIXELS = 0.02, 0.05, 4.0
# On the Pro these flashers have two or three bulbs, and not every one was identified here.
MULTIPLE_BULBS = {("solenoid", 22), ("solenoid", 25), ("solenoid", 32)}
CABINET_OUTPUTS = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 15): "cabinet.start", ("lamp", 16): "cabinet.tournament"}

# Device, placement suffix and the raised part that stands for it.
RAISED_PARTS: dict[str, list[tuple[str, int, str]]] = {
	"left-slingshot-dome": [("solenoid", 27, "emitter")],
	"right-slingshot-dome": [("solenoid", 29, "emitter")],
	"left-standup-target": [("switch", 45, "sensor")],
	"left-pop-bumper-cap": [("switch", 19, "sensor"), ("solenoid", 9, "effect"), ("lamp", 66, "emitter")],
	"left-flipper-pivot": [("solenoid", 15, "effect")],
	"right-flipper-pivot": [("solenoid", 16, "effect")],
	"crane-front-end": [("switch", 85, "sensor")],
	"billboard-1": [("lamp", 69, "emitter")],
	"billboard-2": [("lamp", 70, "emitter")],
	"billboard-3": [("lamp", 71, "emitter")],
	"billboard-4": [("lamp", 72, "emitter")],
}
NOTES = {
	"insert-one": "One photograph of a production machine finds this insert where the Pro has it; a second is missing, so the position stays observed.",
	"insert-prototype": "Only a photograph of the factory prototype finds this insert where the Pro has it, so the position stays observed.",
	"underside": "The position is the Pro's. A photograph of the factory prototype's underside shows the part there; no photograph shows a production machine's, so the position stays observed.",
	"underside-own": "The position is the bracket of the lamp socket on a photograph of the factory prototype's underside. The mouth of the socket, with the bulb, stands about 0.04 further left, under the lens between the pop bumpers. No photograph shows a production machine's, so the position stays observed.",
	"bulbs": "Only bulbs that the photographs identify have a position; the flasher may have more.",
	"raised": "The position is measured on photographs of a production machine, but lies outside the artwork that fits them, so it stays observed.",
	"raised-pro": "The position is the Pro's. Photographs of a production machine show the part there, but outside the artwork that fits them, so it stays observed.",
	"raised-lenses": "The position is the Pro's. Two photographs of a production machine show the dome there, but over all lenses that their artwork allows and two readings of the dome it can lie {worst} of the board's width away, and {mixed} with the readers' own points; {limit} is the limit. A photograph from clearly to the side of the left slingshot, showing at least twelve inserts around it, would settle it.",
	"window": "The position is a projection: the centre of the round bat window on the back panel, measured on two photographs of a production machine. The bulb behind it is not visible. On the Pro the window stands further left, at x 0.696.",
	"gi": "Not a complete list. The positions are sockets that photographs of the factory prototype's underside show with a general-illumination wire pair; no photograph shows a production machine's sockets.",
}


# --- Evidence ------------------------------------------------------------------------------------------
def pro_placements() -> dict[str, tuple[float, float]]:
	definition = load_json(PRO_PATH)
	return {
		placement["id"]: (placement["x"], placement["y"])
		for device in [*definition["inputs"], *definition["outputs"]] for placement in device["spatial"].get("placements", [])
	}


def insert_found(match: list[float]) -> bool:
	score, second, _, _ = match
	return score >= INSERT_SCORE and round(score - second, 6) >= INSERT_MARGIN


class Evidence:
	"""The seed, what it evaluates to, and the Pro's positions that it is compared with."""

	def __init__(self) -> None:
		self.seed = _load(SEED_PATH)
		self.pro = pro_placements()
		self.cameras = _load(CAMERA_SEED_PATH)
		self.spread = self._spread()
		self.inserts = [self._insert(entry) for entry in self.seed["inserts"]]
		self.pages = {name: self._page(page) for name, page in self.seed["underside"]["pages"].items()}
		self.underside = [self._underside(read) for read in self.seed["underside"]["reads"]]
		self.raised = {name: self._raised(name, part) for name, part in self.seed["raised"].items()}

	def _machine(self, photo: str) -> str:
		return self.seed["photos"][photo]["machine"]

	def _spread(self) -> dict[str, Any]:
		"""How far the raised parts that were read twice can lie from the Pro's places over every lens that the artwork allows."""
		objects = {name: tuple(point) for name, point in self.cameras["points"].items()}
		objects.update({part["object"]: self.pro[part["object"]] for part in self.cameras["parts"].values()})
		return photo_camera_stability.spreads(self.cameras, objects)

	def _insert(self, entry: dict[str, Any]) -> dict[str, Any]:
		if self.pro[entry["pro"]] != (entry["x"], entry["y"]):
			raise ValueError(f"the Pro moved {entry['pro']}")
		found = {photo: match for photo, match in entry["matches"].items() if insert_found(match)}
		offset = max((max(abs(match[2]), abs(match[3])) for match in found.values()), default=None)
		if offset is not None and offset > INSERT_LIMIT:
			raise ValueError(f"lamp {entry['lamp']}: a photograph finds the insert {offset} away")
		production = sorted(photo for photo in found if self._machine(photo) == "production")
		prototype = sorted(photo for photo in found if self._machine(photo) == "prototype")
		if len(production) > 1:
			result = "validated"
		else:
			result = "insert-one" if production else "insert-prototype" if prototype else None
		return {"lamp": entry["lamp"], "pro": entry["pro"], "x": entry["x"], "y": entry["y"], "production": production, "prototype": prototype, "largest_offset": offset, "result": result}

	def _page(self, page: dict[str, Any]) -> dict[str, Any]:
		errors = sorted(_distance(_apply(page["matrix"], control["pixel"]), control["point"]) for control in page["controls"])
		if errors[-1] > UNDERSIDE_LIMIT:
			raise ValueError(f"an insert lies {errors[-1]:.3f} off its photograph's fit")
		return {"controls": len(errors), "median": round(errors[len(errors) // 2], 4), "largest": round(errors[-1], 4)}

	def _underside(self, read: dict[str, Any]) -> dict[str, Any]:
		x, y = _apply(self.seed["underside"]["pages"][read["photo"]]["matrix"], read["pixel"])
		result = {**{key: read[key] for key in ("kind", "device", "suffix", "pro", "photo", "item", "seen")}, "read": [round(x, 3), round(y, 3)]}
		if read["pro"] is None:
			return {**result, "x": round(x, 3), "y": round(y, 3)}
		offset = _distance((x, y), self.pro[read["pro"]])
		if offset > UNDERSIDE_LIMIT:
			raise ValueError(f"{read['pro']}: the part is read {offset:.3f} away")
		nearest = min((other for other in self.pro if _alike(other, read["pro"])), key=lambda other: _distance((x, y), self.pro[other]))
		if self.pro[nearest] != self.pro[read["pro"]]:
			raise ValueError(f"the part read for {read['pro']} lies nearer {nearest}")
		return {**result, "x": self.pro[read["pro"]][0], "y": self.pro[read["pro"]][1], "offset": round(offset, 3)}

	def _raised(self, name: str, part: dict[str, Any]) -> dict[str, Any]:
		position = [part["x"] * BOUNDS[0], part["y"] * BOUNDS[1], -part["height"]]
		pixels, enclosing = 0.0, []
		for photo, pixel in part["reads"].items():
			camera = self.seed["cameras"][photo]
			pixels = max(pixels, math.dist(photo_cameras.image_of(camera["camera"], camera["size"], position), pixel))
			if inside((part["x"], part["y"]), [tuple(corner) for corner in camera["controls_hull"]]):
				enclosing.append(photo)
		if pixels > RAISED_PIXELS:
			raise ValueError(f"{name}: the position misses its reads by {pixels:.1f} pixels")
		result = {"x": part["x"], "y": part["y"], "height": part["height"], "photos": sorted(part["reads"]), "enclosed_on": sorted(enclosing), "largest_pixels": round(pixels, 1), "result": "raised"}
		if "pro" in part:
			offset = round(_distance((part["x"], part["y"]), self.pro[part["pro"]]), 3)
			result.update(pro=part["pro"], offset=offset, measured=[part["x"], part["y"]], result="raised-pro")
			result["x"], result["y"] = self.pro[part["pro"]]
			if offset > RAISED_DRIFT:
				raise ValueError(f"{name} is measured {offset} from the Pro's")
			if offset <= RAISED_LIMIT and len(enclosing) > 1:
				reads = {photo: self.cameras["photos"][photo]["reads"][name] for photo in self.cameras["parts"][name]["reads"]}
				if reads != part["reads"] or self.cameras["parts"][name]["object"] != part["pro"]:
					raise ValueError(f"{name}: the camera seed holds other reads or another place")
				spread = self.spread["parts"][name]
				if not spread["read_twice"]:
					raise ValueError(f"{name}: read only once")
				result.update(worst=spread["worst"], mixed=spread["mixed"], read_error_pixels=spread["read_error_pixels"])
				result["result"] = "validated" if max(spread["worst"], spread["mixed"]) <= RAISED_LIMIT else "raised-lenses"
		return result


def _apply(matrix: list[list[float]], pixel: list[float]) -> tuple[float, float]:
	a, b, c = (row[0] * pixel[0] + row[1] * pixel[1] + row[2] for row in matrix)
	return a / c, b / c


def _distance(first: Any, second: Any) -> float:
	"""The distance of two normalized points in widths of the board."""
	return math.hypot(first[0] - second[0], (first[1] - second[1]) * BOUNDS[1] / BOUNDS[0])


def _alike(first: str, second: str) -> bool:
	"""Whether two of the Pro's placements belong to the same kind of part, so that a read could be mistaken for the other."""
	def kind(name: str) -> str:
		return "socket" if ".emitter" in name else name.split(".", 1)[0]
	return kind(first) == kind(second)


# --- Definition ----------------------------------------------------------------------------------------
def source_records(seed: dict[str, Any]) -> list[dict[str, Any]]:
	def files(machine: str) -> str:
		return "; ".join(f"{name}: {photo['file']}" for name, photo in seed["photos"].items() if photo["machine"] == machine)
	retained = f"Retained with their pages, addresses, times and hashes under review-artifacts/{MACHINE_ID}/photos, manifest SHA-256 {RETAINED_MANIFESTS['photos']}."
	return [
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=5583",
			"locator": f"Photographs of production machines, from the Internet Pinball Database and from https://www.pinballnews.com/news/batmanlite.html. {files('production')}. {retained}",
			"license": "NOASSERTION", "attribution": "Internet Pinball Database contributors; Pinball News", "acquired_at": "2026-12-24T14:19:17Z",
		},
		{
			"id": PROTOTYPE_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/market/classifieds/archive/170887",
			"locator": (
				"Photographs of the factory prototype. The seller calls it a Standard machine pulled off the line at Stern to build the home game that Costco sold, technically a prototype. The topic photograph shows the same machine. "
				f"Its back panel differs from the production machine's. {files('prototype')}. {retained}"
			),
			"license": "NOASSERTION", "attribution": "Pinside contributors", "acquired_at": "2026-12-24T16:49:30Z",
		},
		{
			"id": SCAN_SOURCE, "kind": "human_review", "uri": "external:pinmame-review-artifacts/stern.batman-the-dark-knight-pro.2008/scan/playfield-150dpi.jpg", "sha256": "7d7f535639f1ff67ff54494cfda746adfe9aaab14eab3a18649ce63d6d8e2939",
			"locator": "Scan of the Pro's bare playfield, whose artwork and inserts this edition's photographs share.",
			"license": "NOASSERTION", "attribution": "Community playfield scan; retained outside the repository",
		},
		{
			"id": READ_SOURCE, "kind": "human_review", "uri": f"internal:{SEED_PATH.relative_to(ROOT).as_posix()}", "sha256": file_sha256(SEED_PATH),
			"locator": f"Search for every insert on the photographs, reads of the parts on the prototype's underside and of raised parts on the production machine, and their comparison with the Pro's positions. The method and the full list of parts are retained under review-artifacts/{MACHINE_ID}/reads, manifest SHA-256 {RETAINED_MANIFESTS['reads']}. The second reads of two raised parts and the artwork that fits the photographs are in {CAMERA_SEED_PATH.relative_to(ROOT).as_posix()}, SHA-256 {file_sha256(CAMERA_SEED_PATH)}.",
			"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors",
		},
	]


def _is_cabinet(device: dict[str, Any]) -> bool:
	return any(role.startswith(("cabinet.", "service.")) or role.endswith(".button") for role in device.get("roles", []))


def positions(evidence: Evidence) -> dict[tuple[str, int], dict[str, Any]]:
	"""What the evidence says about each device: its placements, whether they are validated, the note and the sources."""
	found: dict[tuple[str, int], dict[str, Any]] = {}
	by_lamp: dict[int, list[dict[str, Any]]] = {}
	for entry in evidence.inserts:
		by_lamp.setdefault(entry["lamp"], []).append(entry)
	for lamp, entries in by_lamp.items():
		results = {entry["result"] for entry in entries}
		if None in results:
			continue
		if len(results) > 1:
			raise ValueError(f"lamp {lamp}: its sockets rest on different evidence")
		result = results.pop()
		found["lamp", lamp] = {
			"role": "emitter", "placements": [(entry["pro"].split(".emitter")[1].strip("."), entry["x"], entry["y"]) for entry in entries],
			"result": result, "refs": (READ_SOURCE, SCAN_SOURCE, PROTOTYPE_SOURCE if result == "insert-prototype" else PHOTO_SOURCE),
		}
	for name, parts in RAISED_PARTS.items():
		part = evidence.raised[name]
		for kind, address, role in parts:
			found[kind, address] = {"role": role, "placements": [("", part["x"], part["y"])], "result": part["result"], "refs": (READ_SOURCE, PHOTO_SOURCE)}
			if part["result"] == "raised-lenses":
				found[kind, address]["note"] = NOTES["raised-lenses"].format(worst=part["worst"], mixed=part["mixed"], limit=RAISED_LIMIT)
	for read in evidence.underside:
		key = (read["kind"], read["device"])
		if found.get(key, {}).get("result", "").startswith(("validated", "insert")):
			continue
		role = "sensor" if read["kind"] == "switch" else "effect" if read["pro"] is not None and read["pro"].endswith(".effect") else "emitter"
		entry = found.setdefault(key, {"role": role, "placements": [], "result": "gi" if read["kind"] == "gi" else "underside-own" if read["pro"] is None else "underside", "refs": (READ_SOURCE, PROTOTYPE_SOURCE)})
		entry["placements"].append((read["suffix"], read["x"], read["y"]))
	found["solenoid", 21] = {"role": "emitter", "placements": [("", evidence.seed["bat_window"]["x"], 0.0)], "result": "window", "refs": (READ_SOURCE, PHOTO_SOURCE)}
	return found


def build_definition(evidence: Evidence | None = None) -> dict[str, Any]:
	evidence = evidence or Evidence()
	if hashlib.sha256(canonical_bytes(evidence.seed)).hexdigest() != REVIEWED_SEED:
		raise ValueError("the seed is not the one that was reviewed")
	definition = build(True)
	definition["schema_version"] = 2
	definition["coverage"].update(status="partial", missing=["spatial_placement"])
	definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
	definition["sources"] += source_records(evidence.seed)
	found = positions(evidence)
	for collection in ("inputs", "outputs"):
		for device in definition[collection]:
			group, address = device["binding"]["group"], device["binding"]["device"]
			kind = group.rsplit(".", 1)[1]
			if group == "pinmame.input.dip":
				_not_applicable(device, "dip_switch", CORE_SOURCE)
			elif device["kind"] == "virtual":
				_not_applicable(device, "virtual", CORE_SOURCE)
			elif device["availability"] == "unused":
				_not_applicable(device, "unused", *device["provenance"]["source_refs"][:1])
			elif collection == "outputs" and (kind, address) in CABINET_OUTPUTS:
				device["roles"] = [CABINET_OUTPUTS[kind, address]]
				_not_applicable(device, "cabinet_or_service", HOME_LAMP_SOURCE if kind == "lamp" else HOME_COIL_SOURCE)
			elif collection == "inputs" and _is_cabinet(device):
				_not_applicable(device, "cabinet_or_service", HOME_SWITCH_SOURCE if 0 < address < 65 else CORE_SOURCE)
			elif (kind, address) in found:
				entry = found.pop((kind, address))
				_locate(device, entry["role"], entry["placements"], entry["refs"], "validated" if entry["result"] == "validated" else "observed")
				if entry["result"] != "validated":
					_note(device, entry.get("note", NOTES[entry["result"]]))
				if (kind, address) in MULTIPLE_BULBS:
					_note(device, NOTES["bulbs"])
	if found:
		raise ValueError(f"positions without a device: {sorted(found)}")
	for display in definition["displays"]:
		_not_applicable(display, "cabinet_or_service", CORE_SOURCE)
	return definition


def unplaced(definition: dict[str, Any]) -> list[dict[str, Any]]:
	return [device for device in [*definition["inputs"], *definition["outputs"]] if "spatial" not in device]


# --- Note ----------------------------------------------------------------------------------------------
SPATIAL_KNOWLEDGE = """## Positions, and what still blocks completion

No table and no manual of this edition was found: neither table folder, VPUniverse, VPForums, Stern's manual index, the Internet Pinball Database nor the Internet Archive has one (`external:pinmame-review-artifacts/stern/batman-the-dark-knight-standard-home-edition-2010/source-gap-report.md`). Photographs replace them. The production machine, the factory prototype and the Pro share one playfield: the same artwork, and every insert that a photograph shows lies where the Pro has it.

- Validated: {validated} devices. Two or more photographs of a production machine show the part inside the artwork that fits them, at the Pro's position. They are most of the inserts and the left standup target.
- Observed: {observed} devices. Most of them were seen only on the factory prototype, whose underside is photographed; the rest lie outside the artwork that fits the production photographs, or, like the left slingshot dome, move too far with the lenses that this artwork allows.
- Not placed: {unplaced} devices, listed in `reports/spatial/stern/batman-the-dark-knight-standard-home-edition-2010.md`. The Pro's record is the best guide to them, except for the trough, which holds three balls here instead of four.

Three things differ from the Pro where a photograph shows them. The production machine's back panel shows a skyline whose round bat window, flasher 21, stands at x 0.815 instead of 0.696. Four billboards along the left ramp carry lamps 69 to 72. The prototype's playfield leaves two of the Pro's drilled socket holes empty and has two sockets that the Pro lacks, at 0.387, 0.049 and 0.458, 0.149, around the place of the Pro's rotating Joker. The Pro's list of general-illumination sockets therefore does not hold here.

The prototype's back panel has a row of seven bulbs and two purple domes on a blue panel. The production panel is another one, and no photograph shows a lit row on it, so do not copy the prototype's.

To complete the record, find photographs of a production machine's underside and of its back panel from behind.

"""


def knowledge(definition: dict[str, Any]) -> str:
	devices = [*definition["inputs"], *definition["outputs"]]
	count = {status: sum(1 for device in devices if device.get("spatial", {}).get("status") == status) for status in ("validated", "observed")}
	text = _replace_once(
		HOME_KNOWLEDGE, "Coverage: **author-ready - complete V3.00 public I/O inventory, physical product differences, retained crane, transport corrections, and recreation behavior validated**",
		"Coverage: **partial - complete V3.00 public I/O inventory, physical product differences, retained crane, transport corrections, and recreation behavior validated; positions incomplete**",
	)
	start, end = text.index("## Exact-edition VPX search and spatial blocker"), text.index("## Balls, trough, shooter, and ejects")
	text = text[:start] + SPATIAL_KNOWLEDGE.format(**count, unplaced=len(unplaced(definition))) + text[end:]
	return _replace_once(
		text, "- `rom.stern-batman-the-dark-knight-home.bdk-300`",
		f"- `{PHOTO_SOURCE}` and `{PROTOTYPE_SOURCE}`: photographs of a production machine and of the factory prototype, retained outside the repository with their addresses and hashes.\n"
		f"- `{READ_SOURCE}`: the reads and the comparison with the Pro, `tools/seeds/stern/{SLUG}-photos.json`.\n"
		"- `rom.stern-batman-the-dark-knight-home.bdk-300`",
	)


# --- Report --------------------------------------------------------------------------------------------
def build_report(definition: dict[str, Any], evidence: Evidence) -> dict[str, Any]:
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	by_status: dict[str, int] = {}
	for device in devices:
		status = device.get("spatial", {}).get("status", "unplaced")
		by_status[status] = by_status.get(status, 0) + 1
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": BOUNDS[0], "bottom": BOUNDS[1]}, "x": "0=left, 1=right", "y": "0=rear, 1=apron/player"},
		"source_hashes": {"photo_seed_sha256": file_sha256(SEED_PATH), "camera_seed_sha256": file_sha256(CAMERA_SEED_PATH)},
		"retained_manifests": {f"review-artifacts/{MACHINE_ID}/{name}": digest for name, digest in RETAINED_MANIFESTS.items()},
		"devices_by_status": by_status, "placement_count": sum(len(device.get("spatial", {}).get("placements", [])) for device in devices),
		"limits": {"insert_score": INSERT_SCORE, "insert_margin": INSERT_MARGIN, "insert_offset": INSERT_LIMIT, "underside_offset": UNDERSIDE_LIMIT, "raised_offset": RAISED_LIMIT, "raised_drift": RAISED_DRIFT, "raised_pixels": RAISED_PIXELS},
		"photographs": evidence.seed["photos"], "read_by": evidence.seed["read_by"],
		"inserts": evidence.inserts, "underside": {"pages": evidence.pages, "reads": evidence.underside}, "raised": evidence.raised, "raised_spreads": {"lenses": evidence.spread["lenses"], "parts": {name: {key: part[key] for key in ("worst", "mixed", "read_error_pixels")} for name, part in evidence.spread["parts"].items()}},
		"projections": {device["id"]: device["physical"]["notes"] for device in devices if "projection" in device.get("physical", {}).get("notes", "")},
		"unresolved_geometry": [device["id"] for device in unplaced(definition)],
		"promotion_decision": "partial: a production machine's underside and back panel are not photographed, so its general-illumination sockets cannot be listed and the parts under the playfield have no check of their own edition.",
	}


def render_report(report: dict[str, Any]) -> str:
	status, limits = report["devices_by_status"], report["limits"]
	lines = [
		"# Batman: The Dark Knight Standard/Home Edition (Stern, 2010) spatial audit", "",
		"No table or manual of this edition exists, so photographs of it are laid over the scan of the Pro's bare playfield. "
		f"{status['validated']} devices have a validated position, {status['observed']} an observed one, {status['unplaced']} none; {status['not_applicable']} have a `not_applicable` record.", "",
		"## Photographs", "", "| Name | File | Machine |", "| --- | --- | --- |",
		*[f"| {name} | {photo['file']} | {photo['machine']} |" for name, photo in report["photographs"].items()], "",
		"## Inserts", "",
		f"{report['read_by']['insert_matches']} An insert counts as found with a correlation of {limits['insert_score']} or more, {limits['insert_margin']} above the second best, and within {limits['insert_offset']} of the Pro's position. Two photographs of a production machine validate it.", "",
		"| Lamp | x, y | Found on the production machine | Found on the prototype | Largest offset | Result |", "| --- | --- | --- | --- | --- | --- |",
		*[f"| {entry['lamp']} | {entry['x']}, {entry['y']} | {', '.join(entry['production'])} | {', '.join(entry['prototype'])} | {'' if entry['largest_offset'] is None else entry['largest_offset']} | {({'validated': 'validated', None: 'not found'}).get(entry['result'], 'observed')} |" for entry in report["inserts"]], "",
		"## Underside of the prototype", "",
		f"{report['read_by']['underside']} The inserts fit each photograph to the board. A part must lie within {limits['underside_offset']} board widths of the Pro's position, and nearer to it than to any other part of its kind. A lamp that the search above does not find may still appear here by its holder.", "",
		"| Photograph | Inserts | Median error | Largest error |", "| --- | --- | --- | --- |",
		*[f"| {name} | {page['controls']} | {page['median']} | {page['largest']} |" for name, page in report["underside"]["pages"].items()], "",
		"The five inserts of `under03` leave little to check that fit with; its slots and sockets agree with the Pro as well as those of the other two. A socket with two black wires at 0.711, 0.205 may belong to lamp 8, but it lies nearer the Pro's rear pop-bumper flasher, so lamp 8 has no position. A socket in the far left corner of `under03` was read at 0.079, 0.001, 0.030 from the Pro's nearest one, which is too far to count.", "",
		"| Device | Part as listed | Photograph and item | Read at | The Pro's part | Offset |", "| --- | --- | --- | --- | --- | --- |",
		*[f"| {read['kind']} {read['device']} {read['suffix']} | {read['seen']} | {read['photo']} {read['item']} | {read['read'][0]}, {read['read'][1]} | {'none' if read['pro'] is None else '`' + read['pro'] + '`'} | {read.get('offset', '')} |" for read in report["underside"]["reads"]], "",
		"## Raised parts of the production machine", "",
		f"{report['read_by']['raised']} Each camera is fitted to shared artwork. A part counts as validated when two photographs enclose it with that artwork and it lies within {limits['raised_offset']} board widths of the Pro's position, also over every lens that the artwork allows and between two readings.", "",
		"| Part | Published x, y | Measured x, y | Height | Photographs | Enclosed on | Largest error in pixels | Offset from the Pro | Result |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {part['x']}, {part['y']} | {', '.join(str(value) for value in part.get('measured', [part['x'], part['y']]))} | {part['height']} | {', '.join(part['photos'])} | {', '.join(part['enclosed_on'])} | {part['largest_pixels']} | {part.get('offset', '')} | {'validated' if part['result'] == 'validated' else 'observed'} |" for name, part in report["raised"].items()], "",
		f"The parts that could be validated were read again by a second reader without marks or coordinates. {photo_camera_stability.describe_spreads()} {photo_camera_stability.describe_ranges(report['raised_spreads']['lenses'])}", "",
		f"| Part | Read error in pixels | {photo_camera_stability.SPREAD_COLUMNS} |", "| --- | ---: | ---: | ---: |",
		*[f"| {name} | {part['read_error_pixels']} | {part['worst']} | {part['mixed']} |" for name, part in report["raised_spreads"]["parts"].items()], "",
		"## Projections", "", *[f"- `{identifier}`: {text}" for identifier, text in report["projections"].items()], "",
		"## Devices without a position", "", *[f"- `{identifier}`" for identifier in report["unresolved_geometry"]], "",
		"## Promotion decision", "", report["promotion_decision"], "",
	]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def artifacts() -> tuple[tuple[Path, bytes], ...]:
	evidence = Evidence()
	definition = build_definition(evidence)
	report = build_report(definition, evidence)
	return (
		(DEFINITION_PATH, canonical_bytes(definition)),
		(KNOWLEDGE_PATH, knowledge(definition).encode("utf-8")),
		(REPORT_PATH, canonical_bytes(report)),
		(REPORT_MARKDOWN_PATH, render_report(report).encode("utf-8")),
	)


def generate() -> None:
	for path, content in artifacts():
		write_bytes(path, content)


def check() -> None:
	for path, content in artifacts():
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"Batman: The Dark Knight Home Edition artifact drift: {path}")


def verify_retained(review_artifacts: Path) -> int:
	checked = 0
	for photo in _load(SEED_PATH)["photos"].values():
		if file_sha256(review_artifacts / MACHINE_ID / "photos" / photo["file"]) != photo["sha256"]:
			raise ValueError(f"retained photograph changed: {photo['file']}")
	for name, digest in RETAINED_MANIFESTS.items():
		directory = review_artifacts / MACHINE_ID / name
		if file_sha256(directory / "manifest.json") != digest:
			raise ValueError(f"retained manifest changed: {directory}")
		for entry in load_json(directory / "manifest.json")["files"]:
			if file_sha256(directory / entry["path"]) != entry["sha256"]:
				raise ValueError(f"retained file changed: {directory / entry['path']}")
			checked += 1
	return checked


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--regenerate", action="store_true", help="write the definition, knowledge note and spatial report")
	mode.add_argument("--check", action="store_true", help="refuse drift between the curator and its artifacts")
	mode.add_argument("--verify-retained", action="store_true", help="hash the retained evidence under PINMAME_REVIEW_ARTIFACTS_ROOT")
	args = parser.parse_args()
	if args.verify_retained:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		if not root:
			raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is required")
		print(f"{verify_retained(Path(root))} retained files match.")
	elif args.check:
		check()
		print("The Batman: The Dark Knight Home Edition artifacts match the curator.")
	else:
		generate()


if __name__ == "__main__":
	main()

"""Placements of Sega GoldenEye (1996) measured on the board, the manual's drawings and photographs of two undersides.

``goldeneye-1996-register.json`` holds the pages of a playfield register (``playfield_register.py``): the retained table's picture
of the board, whose holes are cut out, four location drawings of the second manual scan and five photographs of the undersides of
two machines.

``placements`` of the seed names the position of every placement. ``positions`` measures a part on one page and finds it on
another. ``confirmed`` keeps the coordinate of a table object that a drawing or an underside puts at the same place. ``loose`` holds
the parts whose place nothing settles, each with everything that shows it and the reason; their placements stay observed.
"""

from __future__ import annotations

import hashlib
import math
import os
from pathlib import Path
from typing import Any

import playfield_register as register
import wiring_drawing as wiring
from build_external_evidence_manifest import check_manifest
from pinmame_game_defs.jsonio import load_json

ROOT = Path(__file__).resolve().parents[1]
REGISTER_SEED = "tools/seeds/sega/goldeneye-1996-register.json"
DRIVER = "gldneye"

MANUAL_SOURCE = "manual.sega.goldeneye.1996.later-revision"
TABLE_SOURCE = "vpx-table.goldeneye-vpw-1-2-1"
UNDERSIDE_SOURCE = "photos.goldeneye.undersides"
REGISTER_SOURCE = "register.goldeneye.2026-12-25"

PAGES = {
	"board": "the board of the table's playfield picture", "switch-map": "the switch location drawing (PDF 33)", "coil-map": "the coil location drawing (PDF 35)",
	"flasher-map": "the flash lamp location drawing (PDF 35)", "lamp-map": "the lamp location drawing (PDF 39)", "lamp-boards": "the drawing of the underside with its sockets (PDF 76)",
	**{f"under-s{number}": "an underside photograph of machine s" for number in (1, 2, 3)}, **{f"under-t{number}": "an underside photograph of machine t" for number in (1, 2)},
}
PAGE_SOURCES = {"board": TABLE_SOURCE, **{page: UNDERSIDE_SOURCE for page in PAGES if page.startswith("under-")}}
TROUGH = "The place is the switch body under the trough."
SHOOTER = "The place is that of the ball resting on the switch in the shooter lane."
SLING = "The two contacts are the holes at the ends of the slingshot's rubber; the rear one comes first."
SLING_ARM = "The place is the kicker arm's opening behind the rubber."
SCOOP = "The place is the scoop's opening."
TANK = "The place is the switch's slot in the kick-out lane, where the ball rests. The retained table's TankKickBig kicker stands at (0.042, 0.353), further back in the same lane."
MAGNET = "The place is the magnet between the flippers, under the board."
DISH = "The place is the middle of the satellite dish, where its magnet holds a ball."
PANEL = "The back panel stands upright at the rear edge, y = 0."
# Device id prefix -> what its places are.
WHAT = {
	**{f"switch.matrix-{address}": TROUGH for address in range(10, 15)},
	"switch.matrix-15": "The place is the up-kicker, in which the ball breaks the beam.", "device.trough-up-kicker": "The place is the up-kicker.",
	"device.trough-lock-ball": "The place is the plunger's slot in the trough.",
	"switch.matrix-16": SHOOTER, "device.auto-launch": SHOOTER,
	"switch.matrix-20": "The place is the switch at the cam of the satellite's motor, under the board.",
	"switch.matrix-23": DISH, "device.satellite-magnet": DISH, "switch.matrix-24": MAGNET, "device.flipper-magnet": MAGNET,
	"switch.matrix-50": SCOOP, "device.power-scoop": SCOOP, "switch.matrix-56": TANK, "device.tank-kicker": TANK,
	"switch.matrix-61": SLING, "switch.matrix-62": SLING, "device.left-slingshot": SLING_ARM, "device.right-slingshot": SLING_ARM,
	"device.up-down-ramp-plunger": "The place is the opening through which the plunger moves the ramp.",
	"device.satellite-launch-ramp": "The place is the plunger assembly under the board that lifts the ramp.",
	"device.satellite-motor-relay": "The place is the relay board under the rear of the playfield. The coil location drawing's arrow for 21 points at the motor instead, at (0.692, 0.322).",
	"device.tank-trap-door": "The place is the opening through which the plunger works the trap door wire.",
	"device.flasher-bottom-left-and-right": "The right bulb comes first.", "device.flasher-lower-left": "The front bulb comes first.",
	"device.flasher-lower-flipper-magnet": "The bulb lies sideways at the opening of the round GoldenEye insert, beside the socket of lamp 15.",
	"device.flasher-satellite": "The bulb under the front of the dish comes first, then the one at the opening of the insert of lamp 14.",
	"device.flasher-upper-left-and-back-panel": f"The middle dome of the back panel comes first, then its left dome, then the bulb at the upper left. {PANEL}",
	"device.flasher-upper-right-and-back-panel": f"The right dome of the back panel comes first, then the bulb at the upper right. {PANEL}",
	"lamp.matrix-34": "The bulb sits in the sign over the entrance of the right ramp.", "lamp.matrix-49": "The bulb sits under the helicopter's nose.",
	"lamp.matrix-69": "The place is the reflector.",
	**{f"lamp.matrix-{address}": "The bulb sits in the bumper's cap." for address in (19, 27, 41)},
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def loose(seed: dict[str, Any], objects: dict[str, tuple[float, float]]) -> dict[str, dict[str, Any]]:
	"""Compute the places that stay observed, and how far everything else that shows the part lies from each."""
	def point(item: dict[str, Any]) -> tuple[float, float]:
		return objects[item["object"]] if "object" in item else wiring.locate(seed, objects, item["page"], item["read"])[0]

	result = {}
	for name, item in seed["loose"].items():
		x, y = point(item["at"])
		if "object" not in item["at"]:
			x, y = round(x, 3), round(y, 3)
		others = [{**other, "x": round(point(other)[0], 3), "y": round(point(other)[1], 3), "offset": round(math.dist(point(item["at"]), point(other)), 4)} for other in item["others"]]
		result[name] = {"x": x, "y": y, "at": item["at"], "others": others, "reason": item["reason"]}
	return result


def measure(objects: dict[str, tuple[float, float]], names: dict[str, str], root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails.

	``objects`` holds the normalized point of every table object, ``names`` what the table calls it.
	"""
	seed = load_json(root / REGISTER_SEED)
	wiring.refuse_repeated_controls(seed)
	pages = register.evaluate(seed, objects)
	settled = wiring.settled(seed, objects, pages["positions"])
	figures = {"pages": pages["pages"], "positions": pages["positions"], "confirmed": wiring.confirm(seed, objects), "loose": loose(seed, objects)}
	positions: dict[str, dict[str, Any]] = {}

	def seen(check: dict[str, Any]) -> str:
		where = f"the retained table's {names[check['object']]}" if "object" in check else PAGES[check["page"]]
		return f"{where} puts it {check['offset']:.3f} away"

	def add(name: str, item: dict[str, Any], uses: list[dict[str, Any]], text: str, status: str = "validated") -> None:
		if name in positions:
			raise ValueError(f"{name}: placed twice")
		found = [TABLE_SOURCE if "object" in use else PAGE_SOURCES.get(use["page"], MANUAL_SOURCE) for use in uses]
		positions[name] = {"x": item["x"], "y": item["y"], "status": status, "sources": list(dict.fromkeys([*found, REGISTER_SOURCE])), "text": text}

	for name, item in figures["positions"].items():
		if not settled[name]:
			raise ValueError(f"{name}: nothing independent shows it inside the controls")
		where = "the middle of its opening on" if item["page"] == "board" else "measured on"
		text = f"{where} {PAGES[item['page']]}; {'; '.join(map(seen, item['checks']))}"
		if "extrapolation" in item:
			beyond = item["extrapolation"]
			text += f"; it lies beyond the controls of both undersides, which put it {beyond['disagreement']:.3f} apart ({register.extrapolation_figures(beyond)})"
		add(name, item, [item, *item["checks"]], text)
	for name, item in figures["confirmed"].items():
		add(name, item, [item, *item["checks"]], f"the retained table's {names[item['object']]}; {'; '.join(map(seen, item['checks']))}")
	for name, item in figures["loose"].items():
		at = item["at"]
		where = f"the retained table's {names[at['object']]}" if "object" in at else f"measured on {PAGES[at['page']]}"
		add(name, item, [at, *item["others"]], f"{where}{''.join('; ' + seen(other) for other in item['others'])}; it stays observed, because {item['reason']}", "observed")
	planned = set(seed["placements"].values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions, "placements": seed["placements"]}


def by_device(placements: dict[str, str]) -> dict[str, list[tuple[str, str]]]:
	"""Device id -> its (placement id, position) pairs in numerical order."""
	def split(identifier: str) -> tuple[str, int]:
		head, tail = identifier.rsplit(".", 1)
		return (head.rsplit(".", 1)[0], int(tail)) if tail.isdigit() else (head, 1)

	result: dict[str, list[tuple[str, str]]] = {}
	for identifier, name in placements.items():
		result.setdefault(split(identifier)[0], []).append((identifier, name))
	return {device: sorted(pairs, key=lambda pair: split(pair[0])[1]) for device, pairs in result.items()}


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices."""
	devices = {item["id"]: item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for identifier, pairs in by_device(measured["placements"]).items():
		device = devices[identifier]
		if "spatial" in device:
			raise ValueError(f"{identifier}: it already has a spatial record")
		places = [(key, positions[name]) for key, name in pairs]
		device["spatial"] = {
			"status": "observed" if any(item["status"] == "observed" for _, item in places) else "validated",
			"placements": [
				{"id": key, "role": next(part for part in reversed(key.split(".")) if not part.isdigit()), "space": "playfield", "x": item["x"], "y": item["y"], "provenance": {"status": item["status"], "source_refs": list(item["sources"])}}
				for key, item in places
			],
		}
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [ref for _, item in places for ref in item["sources"]]))
		if identifier == "gi.relay":
			continue
		texts = [f"Placement{f' {index}' if len(places) > 1 else ''}: {item['text']}." for index, (_, item) in enumerate(places, start=1)]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"]["notes"], WHAT.get(identifier, ""), *texts) if part)


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed, figures = load_json(root / REGISTER_SEED), measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "limit": seed["limit"], "retained_artifacts": seed["retained_artifacts"], "read_by": seed["read_by"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"].get(key, {})} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "loose")},
	}


def verify_external(root: Path = ROOT) -> None:
	"""Check the pictures and the readers' lists against the retained files if their root is configured."""
	value = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if not value:
		return
	artifacts, seed = Path(value).expanduser().resolve(), load_json(root / REGISTER_SEED)
	for directory, digest in seed["retained_artifacts"].items():
		if check_manifest(artifacts / directory, DRIVER) != digest:
			raise RuntimeError(f"retained evidence changed: {directory}")
	for key, page in seed["pages"].items():
		path = artifacts / page["image"]["path"]
		if not path.is_file() or sha256(path) != page["image"]["sha256"]:
			raise RuntimeError(f"{key}: picture absent or changed: {page['image']['path']}")


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	seed = load_json(root / REGISTER_SEED)
	files = "; ".join(f"{page['image']['path'].rsplit('/', 1)[1]} SHA-256 {page['image']['sha256']}" for key, page in seed["pages"].items() if key.startswith("under-"))
	return [
		{
			"id": UNDERSIDE_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed",
			"acquired_at": "2026-12-25T00:00:00Z", "uri": "https://pinside.com/pinball/market/classifieds/ad/219697",
			"locator": f"Undersides of two machines: machine s in market ad 219697, machine t in market ad 43859. Retained under external:pinmame-review-artifacts/goldeneye-1996/photographs: {files}.",
		},
		{
			"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED),
			"locator": f"2026-12-25 register of the playfield: the board of the table's playfield picture, the location drawings on PDF 33, 35, 39 and 76 of the second manual scan, and the undersides of two machines. tools/goldeneye_register.py fits every page and refuses a position whose reads differ by more than {seed['limit']}. The pictures and the readers' lists are retained under " + " and ".join(f"external:pinmame-review-artifacts/{directory} (manifest SHA-256 {digest})" for directory, digest in seed["retained_artifacts"].items()) + ".",
		},
	]

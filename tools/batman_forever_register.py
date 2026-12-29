"""Placements of Sega Batman Forever (1995) measured on the board, the manual's drawings and photographs of three undersides.

``batman-forever-1995-register.json`` holds the pages of a playfield register (``playfield_register.py``): the retained table's
picture of the bare board, four location drawings of the manual, eight photographs of the undersides of three machines and one of a
stripped board that still carries its illumination sockets.

``placements`` of the seed names the position of every placement it settles or adds. ``positions`` measures a part on one page and
finds it on another. ``confirmed`` keeps the coordinate of a table object that a drawing or an underside puts at the same place.
``loose`` holds the parts whose place nothing settles, each with everything that shows it and the reason; their placements stay
observed. A placement that the seed leaves out keeps the coordinate and the status that the curator gave it.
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
REGISTER_SEED = "tools/seeds/sega/batman-forever-1995-register.json"
PLACES = "tools/batman_forever_places.json"
DRIVER = "batmanf"

MANUAL_SOURCE = "manual.batman-forever.production"
TABLE_SOURCE = "vpx-table.batman-forever.1-3"
PHOTO_SOURCE = "photos.batman-forever.undersides"
REGISTER_SOURCE = "register.batman-forever.2026-12-29"

PAGES = {
	"board": "the bare board of the table's playfield picture", "switch-map": "the switch location drawing (PDF 31)", "coil-map": "the coil location drawing (PDF 33)",
	"flasher-map": "the flash lamp location drawing (PDF 33)", "lamp-map": "the lamp location drawing (PDF 37)", "bare-board": "the photograph of a stripped board's underside",
	**{f"under-{machine}{number}": f"an underside photograph of machine {machine}" for machine, count in (("q", 3), ("k", 2), ("v", 3)) for number in range(1, count + 1)},
}
PAGE_SOURCES = {"board": TABLE_SOURCE, **{page: PHOTO_SOURCE for page in PAGES if page.startswith("under-") or page == "bare-board"}}
SLING_SWITCHES = "The two contacts are the holes at the ends of the slingshot's rubber; the rear one comes first."
SLING_ARM = "The place is the kicker arm's opening behind the rubber."
SAUCER = "The place is the saucer's hole."
# Device id -> what its places are.
WHAT = {
	"coil.batwing-ramp-diverter": "The place is the coil under the board, whose wrapper reads 27-1500. The bridge diverter that it moves sits on the wire ramp above, where the retained table has it at (0.408, 0.383).",
	"switch.left-slingshot": SLING_SWITCHES, "switch.right-slingshot": SLING_SWITCHES, "coil.left-slingshot": SLING_ARM, "coil.right-slingshot": SLING_ARM,
	"switch.top-eject": SAUCER, "coil.top-eject": SAUCER,
	**{f"lamp.{name}-turbo-bumper": "The bulb sits in the bumper's cap." for name in ("left", "bottom", "right")},
	"flasher.flasher-1r-4-bank-and-left-inlane": "Placements 1 and 2 are the two bulbs under the left inlane's insert, 3 and 4 those at the drop target bank.",
	"flasher.flasher-2r-left-ramp": "Two bulbs lie at each of two inserts under the ramp: placements 1 and 3 at the rear one, 2 and 4 at the front one.",
	"flasher.flasher-3r-left-orbit": "The table's only light for this circuit stood at (0.338, 0.171), where the drawing has the ramp lamp of 5R.",
	"flasher.flasher-4r-top-left-back-panel-and-insert": "Placement 1 is the bulb of the back panel, 2 and 3 are the two at the top left. The fourth bulb is in the backbox.",
	"flasher.flasher-5r-left-ramp-back-panel-and-inserts": "Placement 1 is the bulb of the back panel, 2 the one at the ramp. The other two bulbs are in the backbox.",
	"flasher.flasher-6r-mini-ramp-back-panel-and-inserts": "Placement 1 is the bulb of the back panel, 2 the one under the mini-ramp. The other two bulbs are in the backbox.",
	"flasher.flasher-7r-top-right-back-panel-and-insert": "Placement 1 is the bulb of the back panel, 2 and 3 are the two at the top right. The fourth bulb is in the backbox.",
	"flasher.flasher-8r-right-2-bank-right-inlane-and-insert": "Placements 1 and 2 are the two bulbs under the right inlane's insert, 3 the one at the 2-bank. The fourth bulb is in the backbox.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def table_objects(root: Path = ROOT) -> tuple[dict[str, tuple[float, float]], dict[str, str]]:
	"""The normalized point and the table's name of every object: ``switch 16``, or ``solenoid 26.1`` where a device has several."""
	points, names = {}, {}
	for key, hits in load_json(root / PLACES)["placements"].items():
		kind, address = key.split(".")
		for index, hit in enumerate(hits, start=1):
			name = f"{kind} {address}" + (f".{index}" if len(hits) > 1 else "")
			points[name], names[name] = (hit["x"], hit["y"]), hit["object"]
	return points, names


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


def measure(root: Path = ROOT) -> dict[str, Any]:
	"""Run every check; ``{"figures": ..., "positions": {name: {"x", "y", "status", "sources", "text"}}}``. Raises when one fails."""
	objects, names = table_objects(root)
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
		add(name, item, [item, *item["checks"]], f"{where} {PAGES[item['page']]}; {'; '.join(map(seen, item['checks']))}")
	for name, item in figures["confirmed"].items():
		add(name, item, [item, *item["checks"]], f"the retained table's {names[item['object']]}; {'; '.join(map(seen, item['checks']))}")
	for name, item in figures["loose"].items():
		at = item["at"]
		where = f"the retained table's {names[at['object']]}" if "object" in at else f"the opening on {PAGES['board']}" if at["page"] == "board" else f"measured on {PAGES[at['page']]}"
		add(name, item, [at, *item["others"]], f"{where}{''.join('; ' + seen(other) for other in item['others'])}; it stays observed, because {item['reason']}", "observed")
	planned = set(seed["placements"].values())
	if planned != set(positions):
		raise ValueError(f"measured and planned positions differ: {sorted(planned ^ set(positions))}")
	return {"figures": figures, "positions": positions, "placements": seed["placements"]}


def by_device(placements: dict[str, str]) -> dict[str, dict[str, str]]:
	"""Device id -> its placement ids, each with the name of its position."""
	result: dict[str, dict[str, str]] = {}
	for identifier, name in placements.items():
		result.setdefault(identifier.rsplit(".", 2)[0], {})[identifier] = name
	return result


def apply(definition: dict[str, Any], measured: dict[str, Any]) -> None:
	"""Put the measured placements and a sentence on each into the devices; placements that the seed leaves out stay as they are."""
	devices = {item["id"]: item for item in definition["inputs"] + definition["outputs"]}
	positions = measured["positions"]
	for identifier, planned in by_device(measured["placements"]).items():
		device = devices[identifier]
		kept = {item["id"]: item for item in device.get("spatial", {}).get("placements", []) if item["id"] not in planned}
		if any(item["provenance"]["status"] == "candidate" for item in kept.values()):
			raise ValueError(f"{identifier}: a candidate placement beside measured ones")
		new = {
			key: {
				"id": key, "role": key.split(".")[-2], "space": "playfield", "x": positions[name]["x"], "y": positions[name]["y"],
				"provenance": {"status": positions[name]["status"], "source_refs": list(positions[name]["sources"])},
			}
			for key, name in planned.items()
		}
		placements = sorted([*kept.values(), *new.values()], key=lambda item: int(item["id"].rsplit(".", 1)[1]))
		if [int(item["id"].rsplit(".", 1)[1]) for item in placements] != list(range(1, len(placements) + 1)):
			raise ValueError(f"{identifier}: the placements are not numbered from 1")
		device["spatial"] = {"status": "validated" if all(item["provenance"]["status"] == "validated" for item in placements) else "observed", "placements": placements}
		device["provenance"]["source_refs"] = list(dict.fromkeys(device["provenance"]["source_refs"] + [ref for item in new.values() for ref in item["provenance"]["source_refs"]]))
		texts = [
			f"Placement{'' if len(placements) == 1 else ' ' + item['id'].rsplit('.', 1)[1]}: {positions[planned[item['id']]]['text']}."
			for item in placements if item["id"] in planned
		]
		if len(texts) > 10:
			texts = ["Every place is that of a socket; the spatial report lists what shows each."]
		device["physical"]["notes"] = " ".join(part for part in (device["physical"]["notes"], WHAT.get(identifier, ""), *texts) if part)


def report(measured: dict[str, Any], root: Path = ROOT) -> dict[str, Any]:
	"""The report's record of the pages and every check."""
	seed, figures = load_json(root / REGISTER_SEED), measured["figures"]
	return {
		"seed": REGISTER_SEED, "seed_sha256": sha256(root / REGISTER_SEED), "limit": seed["limit"], "retained_artifacts": seed["retained_artifacts"], "read_by": seed["read_by"],
		"pages": {key: {"locator": page["locator"], "image": page["image"], **figures["pages"].get(key, {})} for key, page in seed["pages"].items()},
		**{key: figures[key] for key in ("positions", "confirmed", "loose")}, "placements": seed["placements"],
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


def sources(photo_excerpts: list[dict[str, Any]], root: Path = ROOT) -> list[dict[str, Any]]:
	seed = load_json(root / REGISTER_SEED)
	files = "; ".join(f"{page['image']['path'].rsplit('/', 1)[1]} SHA-256 {page['image']['sha256']}" for page in seed["pages"].values() if page.get("photograph"))
	return [
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "Pinside users", "rights": "Rights not asserted; retained locally for curation and not redistributed",
			"acquired_at": "2026-12-25T22:41:00Z", "uri": "https://pinside.com/pinball/market/classifieds/ad/210411", "excerpts": photo_excerpts,
			"locator": f"Undersides of three machines, q in market ad 210411, k in ad 42937 and v in ad 82071; the underside of a stripped board with its illumination sockets in post 7659188; the rear corners of a machine from above in post 2649742. Retained under external:pinmame-review-artifacts/batman-forever-1995/photographs: {files}.",
		},
		{
			"id": REGISTER_SOURCE, "kind": "human_review", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors", "uri": f"internal:{REGISTER_SEED}", "sha256": sha256(root / REGISTER_SEED),
			"locator": f"2026-12-29 register of the playfield: the bare board of the table's playfield picture, the location drawings on PDF 31, 33 and 37, the undersides of three machines and that of a stripped board. tools/batman_forever_register.py fits every page and refuses a position whose reads differ by more than {seed['limit']}. The pictures and the readers' lists are retained under " + " and ".join(f"external:pinmame-review-artifacts/{directory} (manifest SHA-256 {digest})" for directory, digest in seed["retained_artifacts"].items()) + ".",
		},
	]

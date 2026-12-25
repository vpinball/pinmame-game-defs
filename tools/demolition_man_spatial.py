"""Where Demolition Man's playfield parts sit when the retained table and the factory drawings leave it open.

The frame is a flat scan of a bare board with its drilled holes, mapped onto the table's playfield picture. Photographs of two wired
undersides are fitted to it over sockets in their holes, screw holes and corners of the board. They show the flipper cranks, two leaf
switches, two flashers, the bottom popper and one lamp-board socket, and which holes hold a general-illumination socket.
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
REGISTER_SEED = Path("tools/seeds/williams/demolition-man-1994-photo-register.json")
REGISTER_SOURCE = "human-review.demolition-man.photo-register"
ADVERTISEMENT_SOURCE = "photo.pinside.demolition-man-sale-advertisements"

Point = tuple[float, float]
# Centres of the table objects that the register is checked against.
TABLE_OBJECTS: dict[str, Point] = {
	"bottom popper kicker": (0.64427, 0.399485),
	"lamp 13 light": (0.456628, 0.791238),
	"eyeball standup wall": (0.054822, 0.362527),
}

SHAFTS = {"lower-right": "right flipper shaft hole", "lower-left": "left flipper shaft hole", "upper-left": "upper left flipper shaft hole"}
_FLIPPER = "The place is the hole of its flipper shaft in the bare board, where photographs of two wired undersides show the crank."
# Placement ID -> (measured point, what the photographs show and what the factory drawing said).
MEASURED: dict[str, tuple[str, str]] = {
	"switch.matrix-54.sensor": ("upper rebound switch hole", "The place is the hole in the bare board through which the switch's blades reach up: photographs of two wired undersides show the blade stack in it. The switch drawing prints no balloon 54."),
	"switch.matrix-77.sensor": ("eyeball standup switch", "Photographs of two wired undersides show the blade stack in its slot, within 0.003 of the table's target. The leader of the switch drawing's balloon 77 ends 0.129 away."),
	"device.bottom-popper.effect": ("bottom popper hole", "The place is the large round hole in the bare board, which photographs of two wired undersides show under the popper's cover, 0.004 from the table's kicker. The leader of the solenoid drawing's balloon 2 ends 0.077 away from that kicker."),
	"device.center-ramp-flasher.emitter": ("center ramp flasher hole", "The place is the hole in the bare board in which photographs of two wired undersides show the flasher socket. The leader of the drawing's balloon 40 ends 0.085 away from the table's light, which stands in the same hole."),
	"device.lower-rebound-flasher.emitter": ("lower rebound flasher hole", "The place is the hole in the bare board in which photographs of two wired undersides show the flasher socket. The leader of the drawing's balloon 38 ends 0.076 away from the table's light, which stands in the same hole."),
	"lamp.matrix-13.emitter": ("MUSEUM MULTI-BALL insert", "The place is the middle of the insert that the board itself letters MUSEUM MULTI-BALL; photographs of two wired undersides show a lamp-board socket behind it. The lamp drawing prints no balloon 13."),
	**{f"device.{side}-flipper-{winding}.effect": (hole, _FLIPPER) for side, hole in SHAFTS.items() for winding in ("power", "hold")},
}

# The same devices by address, whose notes do not name the table object.
MEASURED_ADDRESSES = {"switch": (54, 77), "lamp": (13,), "solenoid": (2, 35, 36, 45, 46, 47, 48, 52, 54)}

# Published numbers of table lights that stand for no general-illumination bulb.
RETIRED_GI = {
	"gi.string-3.emitter.3": "its hole at x .111, y .413 is empty on both photographed undersides",
	"gi.string-5.emitter.6": "its hole at x .060, y .611 holds the eject flasher's socket on both",
}
# Sockets that both undersides show and the table does not light: string, new number, hole and the reason for the string.
ADDED_GI = {
	4: (8, "hole at x.739 y.724", "it is wired into the chain of the sockets above and below it, which the table puts in this string"),
	5: (9, "hole at x.056 y.584", "two wires run to it from the socket at x .051, y .503, which the table lights with both string 3 and string 5, so string 5 is provisional"),
}
SHARED_GI_STRINGS = (3, 5)


def _seed() -> dict[str, Any]:
	return load_json(ROOT / REGISTER_SEED)


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(), TABLE_OBJECTS)


def measured(name: str) -> Point:
	item = register()["positions"][name]
	if not item["enclosed"] or not all(check.get("enclosed", True) for check in item["checks"]):
		raise RuntimeError(f"The controls do not enclose {name}")
	return item["x"], item["y"]


def _placement(identifier: str, role: str, point: Point, status: str, refs: tuple[str, ...]) -> dict[str, Any]:
	return {"id": identifier, "role": role, "space": "playfield", "x": point[0], "y": point[1], "provenance": {"status": status, "source_refs": list(refs)}}


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


def apply_to_definition(definition: dict[str, Any]) -> None:
	"""Put the measured places into a built definition and correct its general-illumination emitters."""
	pending = set(MEASURED)
	for device in definition["inputs"] + definition["outputs"]:
		spatial = device.get("spatial") or {}
		placements = spatial.get("placements") or []
		for placement in placements:
			if placement["id"] not in MEASURED:
				continue
			name, note = MEASURED[placement["id"]]
			placement["x"], placement["y"] = measured(name)
			placement["provenance"] = {"status": "validated", "source_refs": [REGISTER_SOURCE, ADVERTISEMENT_SOURCE]}
			spatial["status"] = "validated"
			_note(device, note)
			pending.discard(placement["id"])
		if device["kind"] != "gi" or not placements:
			continue
		string = int(device["id"].rsplit("-", 1)[1])
		for placement in list(placements):
			if placement["id"] in RETIRED_GI:
				placements.remove(placement)
				_note(device, f"Published emitter {placement['id'].rsplit('.', 1)[1]} is retired: {RETIRED_GI[placement['id']]}.")
		if string in SHARED_GI_STRINGS:
			_note(device, "The table lights the holes at x .051, y .503 and x .154, y .479 with both string 3 and string 5, but the board has one socket in each.")
		if string in ADDED_GI:
			number, hole, reason = ADDED_GI[string]
			placements.append(_placement(f"{device['id']}.emitter.{number}", "emitter", measured(hole), "observed", (REGISTER_SOURCE, ADVERTISEMENT_SOURCE)))
			_note(device, f"Emitter {number} is a socket that the table does not light but photographs of two wired undersides show in its hole; {reason}.")
	if pending:
		raise RuntimeError(f"Measured placements without a device: {sorted(pending)}")


def report() -> dict[str, Any]:
	return {
		"seed": REGISTER_SEED.as_posix(),
		"seed_sha256": file_sha256(ROOT / REGISTER_SEED),
		"retained_artifacts": _seed()["retained_artifacts"],
		**register(),
		"placements": {identifier: name for identifier, (name, _) in sorted(MEASURED.items())},
		"retired_gi_emitters": RETIRED_GI,
	}


def render(photographs: dict[str, Any]) -> list[str]:
	"""The report's section on the photographed undersides."""
	lines = [
		"",
		"## Photographed undersides",
		"",
		f"Photographs of two wired playfields are fitted to a scan of the bare board ([seed](../../../{photographs['seed']})). Every position used below is "
		"enclosed by the controls of each photograph that shows it.",
		"",
		"| Page | Controls | Largest leave-one-out error |",
		"| --- | ---: | ---: |",
	]
	lines += [f"| {name} | {page['controls']} | {page['leave_one_out_max']:.4f} |" for name, page in photographs["pages"].items() if "leave_one_out_max" in page]
	lines += ["", "| Position | x | y | Offset on each page or object that confirms it |", "| --- | ---: | ---: | --- |"]
	for name, item in photographs["positions"].items():
		checks = ", ".join(f"{check['page']} {check['offset']:.4f}" if "page" in check else f"table {check['object']} {check['offset']:.4f}" for check in item["checks"])
		lines.append(f"| {name} | {item['x']:.3f} | {item['y']:.3f} | {checks} |")
	lines += ["", "Published general-illumination emitters that are retired:", ""]
	lines += [f"- `{identifier}`: {reason}." for identifier, reason in photographs["retired_gi_emitters"].items()]
	return lines


def sources() -> list[dict[str, Any]]:
	"""Source records of the measurements and of the photographs behind them."""
	retained = _seed()["retained_artifacts"]
	return [
		{
			"id": REGISTER_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{REGISTER_SEED.as_posix()}",
			"sha256": file_sha256(ROOT / REGISTER_SEED),
			"locator": "Holes and one insert of the bare board, and sockets, switches, flipper cranks and the popper cover under two wired playfields, read in pixels (tools/playfield_register.py).",
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/for-sale-demolition-man-226",
			"acquired_at": "2026-12-24T23:16:02Z",
			"locator": (
				"Closed sale advertisements 209592 and 225848: the wired undersides of two machines. provenance.json gives each picture's page, address and time. "
				f"Retained with the scan of the bare board as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers of the two advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
		},
	]


def verify_retained() -> None:
	"""Hash the retained pictures that the configured root reaches."""
	if not os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		return
	review = Path(os.environ["PINMAME_REVIEW_ARTIFACTS_ROOT"])
	for page in _seed()["pages"].values():
		if file_sha256(review / page["image"]["path"]) != page["image"]["sha256"]:
			raise ValueError(f"A retained picture changed: {page['image']['path']}")
	retained = _seed()["retained_artifacts"]
	if check_manifest(review / retained["directory"], "dm_lx4") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of Demolition Man changed")

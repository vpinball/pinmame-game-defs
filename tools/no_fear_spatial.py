"""Where No Fear's sockets, flashers and flipper shafts sit, measured on photographs of four wired undersides.

The frame is a flat scan of a bare board with its drilled holes, mapped onto the retained table's playfield picture. Photographs of four
wired undersides are fitted to it over screw and post holes. They show which holes hold a lamp or flasher socket, the ends of the flipper
shafts, the bulbs behind the two autofire inserts and, by the wire colours, which string feeds the general-illumination chains.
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
SEEDS = Path("tools/seeds/williams")
REGISTER_SEED = SEEDS / "no-fear-dangerous-sports-1995-photo-register.json"
TABLE_SEED = SEEDS / "no-fear-dangerous-sports-1995-spatial.json"
SOCKET_EXCERPT = Path("evidence/excerpts/williams.no-fear-dangerous-sports.1995/gi-sockets-and-wires.md")
REGISTER_SOURCE = "human-review.no-fear.photo-register"
ADVERTISEMENT_SOURCE = "photo.pinside.no-fear-sale-advertisements"
VPX_TABLE_SOURCE = "vpx-table.no-fear-vpw-1-1-1"
PHOTOGRAPHED = (REGISTER_SOURCE, ADVERTISEMENT_SOURCE)

Point = tuple[float, float]

_SHAFT = "The place is the hole of its flipper shaft in the bare board, where photographs of wired undersides show the end of the shaft."
_SOCKET = "The place is the hole in the bare board in which photographs of wired undersides show the flasher's socket, within {0} of the table's light."
_BULB = "Photographs of three wired undersides show the flasher's bulb behind the middle of the insert, within 0.007 of the table's light."
_SHAFTS = {"lower-right": "lower right flipper shaft hole", "lower-left": "lower left flipper shaft hole", "upper-right": "upper right flipper shaft hole"}
_AUTOFIRE = "Its two sockets stand on brackets behind the insert, one on each side of the flasher {0}'s bulb, where photographs of wired undersides show them."

# Placement ID -> (measured point, status, what the photographs show).
MEASURED: dict[str, tuple[str, str, str]] = {
	**{f"device.{side}-flipper-{winding}.effect": (hole, "validated", _SHAFT) for side, hole in _SHAFTS.items() for winding in ("power", "hold")},
	"device.flipper-return-flasher.emitter.1": ("left return lane flasher hole", "validated", _SOCKET.format("0.003")),
	"device.flipper-return-flasher.emitter.2": ("right return lane flasher hole", "validated", _SOCKET.format("0.003")),
	"device.no-fear-flasher.emitter": ("NO FEAR flasher socket", "validated", "Photographs of three wired undersides show the flasher's own small board with its one socket, 0.02 in front of the socket of lamp 21; the table puts both lights on one spot."),
	"device.right-ramp-flasher.emitter": ("right ramp flasher hole", "validated", _SOCKET.format("0.005")),
	"device.left-ramp-flasher.emitter": ("left ramp flasher hole", "validated", _SOCKET.format("0.007")),
	"device.right-popper-flasher.emitter": ("right popper flasher hole", "validated", _SOCKET.format("0.003")),
	"device.autofire-flasher.emitter.1": ("left autofire flasher bulb", "validated", _BULB),
	"device.autofire-flasher.emitter.2": ("right autofire flasher bulb", "validated", _BULB),
	"lamp.matrix-37.emitter": ("right autofire inner lamp socket", "validated", _AUTOFIRE.format(25)),
	"lamp.matrix-48.emitter": ("left autofire inner lamp socket", "validated", _AUTOFIRE.format(25)),
}
# Second bulbs that the table does not model: lamp -> (placement ID, measured point, status, note).
ADDED_LAMPS = {
	"lamp.matrix-37": ("lamp.matrix-37.emitter.2", "right autofire outer lamp socket", "validated", ""),
	"lamp.matrix-48": ("lamp.matrix-48.emitter.2", "left autofire outer lamp socket", "observed", "The bracket of the outer socket is bent differently on each machine: two photographs agree within 0.015, a third shows it 0.021 away, so that placement stays observed."),
}

# Public G.I. address -> emitter number -> hole of the board that holds its socket.
GI_HOLES: dict[int, dict[int, str]] = {
	0: {
		1: "hole at x.815 y.190", 2: "hole at x.785 y.096", 3: "hole at x.423 y.188", 5: "hole at x.244 y.124", 9: "hole at x.195 y.171", 12: "hole at x.049 y.073", 13: "hole at x.181 y.034", 14: "hole at x.525 y.027", 15: "hole at x.948 y.042",
		16: "hole at x.902 y.019", 17: "hole at x.317 y.054", 18: "hole at x.089 y.055", 19: "hole at x.164 y.069", 20: "hole at x.800 y.166", 21: "hole at x.153 y.181",
	},
	1: {3: "hole at x.947 y.387", 4: "hole at x.692 y.822", 5: "hole at x.690 y.763", 6: "hole at x.728 y.702", 7: "hole at x.891 y.408", 8: "hole at x.862 y.457"},
	2: {1: "hole at x.214 y.823", 2: "hole at x.216 y.764", 3: "hole at x.178 y.703", 4: "hole at x.038 y.646", 5: "hole at x.041 y.346", 6: "hole at x.179 y.330", 7: "hole at x.154 y.282", 8: "hole at x.129 y.204"},
}
# Sockets that the table lights with the same string and whose feed wires two independent readings of several machines agree on.
FED_SOCKETS = {(0, 15), (1, 4), (2, 4)}
# Sockets whose string rests on the table's grouping alone, because their only wires are jumpers that go out of sight.
UNTRACED_SOCKETS = {(0, 9), (0, 21)}
# Emitters whose place is still the table's light, and why.
TABLE_LIGHTS: dict[int, dict[int, tuple[str, str]]] = {
	0: {4: ("candidate", "on all four undersides a bracket and the clear cover of the underground trough hide the board there, so no photograph shows a socket")},
	1: {
		1: ("observed", "one photograph shows a socket in the hole under the light, outside that photograph's controls"),
		2: ("observed", "one photograph shows a socket in the hole under the light, outside that photograph's controls"),
	},
}
# Published numbers of table lights that stand for no bulb of their string.
RETIRED_GI = {
	"gi.string-1.emitter.6": "its hole at x .294, y .223 is empty on all four photographed undersides",
	"gi.string-1.emitter.7": "its socket hangs on string 3's jumper chain and is that string's emitter 8",
	"gi.string-1.emitter.8": "its socket hangs on string 3's jumper chain and is that string's emitter 7",
	"gi.string-1.emitter.10": "its socket hangs on string 3's jumper chain and is that string's emitter 6",
	"gi.string-1.emitter.11": "the yellow and white-yellow wires of string 3 feed its socket, which is that string's emitter 5",
}
GI_NOTES = {
	0: (
		"Emitters 16 to 21 are sockets that the table does not light. Photographs of wired undersides show the brown and white-brown feed at "
		"emitter 15 on two machines and at emitter 16 on a third; plain yellow jumpers join the other sockets, and a jumper's colour names no string. "
		"Emitters 9 and 21 are joined to each other, not to emitter 5, and their other wires go out of sight towards string 3's emitter 8: string 3 may feed them."
	),
	1: "Emitters 7 and 8 are sockets that the table does not light; yellow jumpers join them to emitters 2 and 3. The orange and white-orange feed reaches emitters 1 and 4.",
	2: (
		"The yellow and white-yellow feed reaches emitter 4 on four machines, and emitters 5 and 8 on one. The table's light for emitter 4 stands over the "
		"neighbouring cable hole, 0.013 behind the socket. Emitters 5 to 8 are sockets that the table lights with string 1: jumpers join them in "
		"the order 5, 6, 7, 8, passing behind the harness, and the feed stands at both ends of that chain."
	),
}
GI_OPEN_NOTE = "A sleeved pair of wires also runs from under the board to its top side, so bulbs above the playfield may be missing from this list."


def _seed(relative: Path = REGISTER_SEED) -> dict[str, Any]:
	return load_json(ROOT / relative)


@functools.lru_cache(maxsize=1)
def table_objects() -> dict[str, Point]:
	"""Centres of the table objects that the register is checked against."""
	return {entry["object"]: (entry["x"], entry["y"]) for entries in _seed(TABLE_SEED)["solenoid"].values() for entry in entries}


@functools.lru_cache(maxsize=1)
def register() -> dict[str, Any]:
	return playfield_register.evaluate(_seed(), table_objects())


def measured(name: str) -> Point:
	item = register()["positions"][name]
	if not item["enclosed"] and "extrapolation" not in item:
		raise RuntimeError(f"No photograph encloses {name}")
	return item["x"], item["y"]


def _extrapolated(data: dict[str, Any]) -> str:
	return f"{playfield_register.extrapolation_figures(data)}; the photographs disagree by {data['disagreement']}"


def _placement(identifier: str, point: Point, status: str, refs: tuple[str, ...]) -> dict[str, Any]:
	return {"id": identifier, "role": "emitter", "space": "playfield", "x": point[0], "y": point[1], "provenance": {"status": status, "source_refs": list(refs)}}


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


def _weakest(placements: list[dict[str, Any]]) -> str:
	return min((item["provenance"]["status"] for item in placements), key=("candidate", "observed", "validated").index)


def _light_string(device: dict[str, Any], address: int, table: dict[str, dict[str, Any]]) -> None:
	"""Replace the table's lights of one general-illumination string with the sockets of the board."""
	placements = []
	beyond = []
	for number in sorted(GI_HOLES[address].keys() | TABLE_LIGHTS.get(address, {}).keys()):
		identifier = f"{device['id']}.emitter.{number}"
		if number in GI_HOLES[address]:
			status = "validated" if (address, number) in FED_SOCKETS else "candidate" if (address, number) in UNTRACED_SOCKETS else "observed"
			item = register()["positions"][GI_HOLES[address][number]]
			if "extrapolation" in item:
				beyond.append(f"emitter {number} ({_extrapolated(item['extrapolation'])})")
			placements.append(_placement(identifier, measured(GI_HOLES[address][number]), status, PHOTOGRAPHED))
			continue
		status, reason = TABLE_LIGHTS[address][number]
		light = table[identifier]
		refs = (VPX_TABLE_SOURCE, *PHOTOGRAPHED) if status == "observed" else tuple(light["provenance"]["source_refs"])
		placements.append(_placement(identifier, (light["x"], light["y"]), status, refs))
		_note(device, f"Emitter {number} keeps the table's place: {reason}.")
	unknown = set(table) - {item["id"] for item in placements} - set(RETIRED_GI)
	if unknown:
		raise RuntimeError(f"Published emitters without a place: {sorted(unknown)}")
	for identifier, reason in RETIRED_GI.items():
		if identifier in table:
			_note(device, f"Published emitter {identifier.rsplit('.', 1)[1]} is retired: {reason}.")
	if beyond:
		_note(device, f"Sockets behind the rearmost controls of the photographs, in the frame's units: {'; '.join(beyond)}.")
	_note(device, f"{GI_NOTES[address]} {GI_OPEN_NOTE}")
	device["spatial"] = {"status": _weakest(placements), "placements": placements}


def apply_to_definition(definition: dict[str, Any]) -> None:
	"""Put the measured places into a built definition."""
	pending = set(MEASURED) | set(ADDED_LAMPS)
	for device in definition["outputs"]:
		spatial = device.get("spatial") or {}
		placements = spatial.get("placements") or []
		if device["kind"] == "gi" and placements:
			_light_string(device, device["binding"]["device"], {item["id"]: item for item in placements})
			continue
		notes = []
		for placement in placements:
			if placement["id"] in MEASURED:
				name, status, note = MEASURED[placement["id"]]
				placement["x"], placement["y"] = measured(name)
				placement["provenance"] = {"status": status, "source_refs": list(PHOTOGRAPHED)}
				notes.append(note)
				pending.discard(placement["id"])
		if device["id"] in ADDED_LAMPS:
			identifier, name, status, note = ADDED_LAMPS[device["id"]]
			placements.append(_placement(identifier, measured(name), status, PHOTOGRAPHED))
			notes += [note] if note else []
			pending.discard(device["id"])
		if notes:
			_note(device, " ".join(dict.fromkeys(notes)))
			spatial["status"] = _weakest(placements)
	if pending:
		raise RuntimeError(f"Measured placements without a device: {sorted(pending)}")


def placed_by_photograph() -> set[str]:
	"""Placement IDs whose place does not come from the table."""
	return set(MEASURED) | {item[0] for item in ADDED_LAMPS.values()}


def report() -> dict[str, Any]:
	return {
		"seed": REGISTER_SEED.as_posix(),
		"seed_sha256": file_sha256(ROOT / REGISTER_SEED),
		"retained_artifacts": _seed()["retained_artifacts"],
		**register(),
		"placements": {identifier: item[0] for identifier, item in sorted(MEASURED.items())} | {item[0]: item[1] for item in ADDED_LAMPS.values()},
		"gi_sockets": {f"gi.string-{address + 1}.emitter.{number}": hole for address, holes in GI_HOLES.items() for number, hole in holes.items()},
		"retired_gi_emitters": RETIRED_GI,
	}


def render(photographs: dict[str, Any]) -> list[str]:
	"""The report's section on the photographed undersides."""
	lines = [
		"",
		"## Photographed undersides",
		"",
		f"Photographs of four wired playfields are fitted to a scan of the bare board ([seed](../../../{photographs['seed']})). The controls of at least one "
		"photograph enclose each position; for the five sockets behind the rearmost controls, two photographs of different machines each predict "
		"controls that were held out over a longer distance.",
		"",
		"| Page | Controls | Largest leave-one-out error |",
		"| --- | ---: | ---: |",
	]
	lines += [f"| {name} | {page['controls']} | {page['leave_one_out_max']:.4f} |" for name, page in photographs["pages"].items() if "leave_one_out_max" in page]
	lines += ["", "| Position | x | y | Offset on each page or object that confirms it |", "| --- | ---: | ---: | --- |"]
	for name, item in photographs["positions"].items():
		checks = ", ".join(f"{check['page']} {check['offset']:.4f}" if "page" in check else f"table {check['object']} {check['offset']:.4f}" for check in item["checks"])
		if "extrapolation" in item:
			checks += f" (extrapolated: {_extrapolated(item['extrapolation'])})"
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
			"locator": "Holes of the bare board, and sockets, flasher bulbs and flipper shaft ends under four wired playfields, read in pixels (tools/playfield_register.py).",
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": ADVERTISEMENT_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/forum/topic/for-sale-no-fear-dangerous-sports-117",
			"acquired_at": "2026-12-24T22:54:34Z",
			"locator": (
				"Closed sale advertisements 169130, 171874, 188052 and 214331: the wired undersides of four machines. provenance.json gives each picture's page, address and time. "
				f"Retained with the scan of the bare board as external:pinmame-review-artifacts/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}."
			),
			"license": "NOASSERTION",
			"attribution": "the sellers of the four advertisements (Pinside)",
			"rights": "Rights not asserted; retained locally for curation and not redistributed",
			"excerpts": [
				{
					"id": "excerpt.no-fear.gi-sockets-and-wires",
					"locator": "One row per general-illumination socket: its hole, the pictures that show it and the wires there, with a second independent reading of the wires",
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
	for page in _seed()["pages"].values():
		if file_sha256(review / page["image"]["path"]) != page["image"]["sha256"]:
			raise ValueError(f"A retained picture changed: {page['image']['path']}")
	retained = _seed()["retained_artifacts"]
	if check_manifest(review / retained["directory"], "nf_23x") != retained["manifest_sha256"]:
		raise ValueError("The photograph manifest of No Fear changed")

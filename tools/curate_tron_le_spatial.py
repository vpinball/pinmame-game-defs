"""Place the TRON: Legacy Limited Edition's devices and write its definition, spatial report and note.

The positions come from ``tron_le_register``, which measures every part on the machine's own drawings and
photographs and keeps a coordinate of the retained table only where the table agrees.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from collections import Counter
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[1]
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

from curate_tron import (  # noqa: E402
	CORE_SOURCE,
	LE_KNOWLEDGE,
	LE_PROBE_SOURCE,
	LE_ROM_SOURCE,
	MANUAL_SOURCE,
	VPX_SOURCE,
	build,
	provenance,
)
from pinmame_game_defs.jsonio import canonical_bytes, content_sha256, file_sha256, load_json  # noqa: E402


PARTIAL_PATH = ROOT / "machines/partial/stern/tron-legacy-limited-edition-2011.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/stern/tron-legacy-limited-edition-2011.json"
KNOWLEDGE_PATH = ROOT / "knowledge/stern/tron-legacy-limited-edition-2011.md"
REPORT_PATH = ROOT / "reports/spatial/stern/tron-legacy-limited-edition-2011.json"
SPATIAL_EVIDENCE_PATH = ROOT / "evidence/vpx/tron-legacy-limited-edition-2011-v11-spatial-candidates.json"

TABLE_SOURCE = "vpx-table.tron-legacy-le-v11"
TABLE_SHA256 = "56ad2f5318c33dbc12f3aa2515a41d819eb8b95b2ffcd94ebe1044cec4281ae5"
TABLE_SIZE = 133521408
TABLE_BOUNDS = {"left": 0.0, "top": 0.0, "right": 952.0, "bottom": 2115.0}
SPATIAL_EVIDENCE_SHA256 = "318297fb178098929d62078075f891ee301067cff58ad778f683b577f83b8ff4"
SPATIAL_EVIDENCE_VPXTOOL_VERSION = "vpxtool git:v0.33.3"
TABLE_URI = (
	"external:pinmame-vpx-sources/stern/tron-legacy-limited-edition-2011/"
	"VR Room Tron Legacy (Limited Edition) (Stern 2011) V11.vpx"
)

EXCERPTS = Path("evidence/excerpts/stern.tron-legacy-pro-limited-edition.2011")
UNDERSIDE_PHOTO = "photo.tron-legacy-limited-edition.underside"
TUBES_PHOTO = "photo.tron-legacy-limited-edition.lit-playfield"
BANK_PHOTO = "photo.tron-legacy-limited-edition.lowered-bank"
TARGETS_PHOTO = "photo.tron-legacy-limited-edition.drop-targets"


class CandidateGeometry:
	"""Resolve only direct, retained vpxtool candidate points."""

	def __init__(self, path: Path) -> None:
		if not path.is_file():
			raise ValueError(f"TRON LE spatial candidate report does not exist: {path}")
		if file_sha256(path) != SPATIAL_EVIDENCE_SHA256:
			raise ValueError(f"TRON LE spatial candidate report SHA-256 does not match the retained report: {path}")
		evidence = load_json(path)
		if evidence.get("format") != "pinmame-vpx-spatial-candidates":
			raise ValueError(f"Unexpected spatial candidate format in {path}")
		if evidence.get("version") != 2:
			raise ValueError("TRON LE candidates must use spatial candidate report version 2")
		if evidence.get("coordinate_space") != "playfield":
			raise ValueError("TRON LE candidates must use playfield coordinates")
		source = evidence.get("source")
		if not isinstance(source, dict):
			raise ValueError("TRON LE candidate report source metadata is missing")
		if source.get("vpxtool_version") != SPATIAL_EVIDENCE_VPXTOOL_VERSION:
			raise ValueError("TRON LE candidate report vpxtool version does not match the retained extraction")
		if source.get("vpx_sha256") != TABLE_SHA256:
			raise ValueError("TRON LE candidate source hash does not match the retained exact table")
		if source.get("vpx_size") != TABLE_SIZE:
			raise ValueError("TRON LE candidate source size does not match the retained exact table")
		if evidence.get("bounds") != TABLE_BOUNDS:
			raise ValueError("TRON LE candidate bounds do not match the retained exact table")
		objects = evidence.get("objects")
		if not isinstance(objects, list) or not objects:
			raise ValueError("TRON LE candidate report has no objects")
		self.points: dict[tuple[str, str], tuple[float, float]] = {}
		self.records: dict[tuple[str, str], dict[str, Any]] = {}
		for item in objects:
			name = item.get("name")
			object_type = item.get("type")
			if not isinstance(name, str) or not isinstance(object_type, str):
				raise ValueError(f"Invalid spatial candidate record: {item!r}")
			key = (object_type.casefold(), name.casefold())
			if key in self.points:
				raise ValueError(f"Duplicate or invalid spatial candidate name: {name!r}")
			self.points[key] = (round(float(item["x"]), 6), round(float(item["y"]), 6))
			self.records[key] = item

	def point(self, name: str, object_type: str | None = None) -> tuple[float, float]:
		matches = [key for key in self.points if key[1] == name.casefold() and (object_type is None or key[0] == object_type.casefold())]
		if len(matches) != 1:
			qualifier = f"{object_type}.{name}" if object_type else name
			raise ValueError(f"Missing or ambiguous exact TRON LE candidate point {qualifier!r}")
		return self.points[matches[0]]


def _source_record() -> dict[str, object]:
	return {
		"id": TABLE_SOURCE,
		"kind": "vpx_table",
		"uri": TABLE_URI,
		"sha256": TABLE_SHA256,
		"known_working": True,
		"original_filename": "VR Room Tron Legacy (Limited Edition) (Stern 2011) V11.vpx",
		"locator": (
			"Exact local LE table selected from the primary Visual Pinball/Tables folder after vpxtool identity check: "
			"Table Name Tron Legacy LE, IPDB 5707, romname trn_174h; copied unchanged and extracted "
			f"with vpxtool git:v0.33.3. Normalized candidate report SHA-256 {SPATIAL_EVIDENCE_SHA256}."
		),
		"license": "NOASSERTION",
		"attribution": "Table authors credited in the retained VPX; local evidence acquisition",
	}


GROUPS = {"pinmame.input.switch": "switch", "pinmame.output.solenoid": "solenoid", "pinmame.output.lamp": "lamp", "pinmame.output.gi": "gi"}
CABINET_ROLES = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 65): "cabinet.start", ("lamp", 66): "cabinet.tournament"}
EOS_ROLES = {81: "flipper.lower.right.eos", 83: "flipper.lower.left.eos"}
# The circuit also lights the coin door. Those bulbs count but have no playfield placement.
COIN_DOOR_GI = 2
# The published placement IDs number the general illumination by the table's lights, in this order.
GI_ORDER = [*range(1, 33), 35, 66, 67]
TUBE_LAMPS = {"left": (101, 102, 103), "right": (104, 105, 106)}


# The point of the long light at the tube's turn, where the ball leaves the ramp.
RAMP_ENDS = {"left": 19, "right": 20}


def plan() -> dict[tuple[str, int], list[str]]:
	"""Every placed device by group and public address, with the position of each of its placements."""
	import tron_le_register as register

	switches = {
		**{n: f"target-{n}" for n in (1, 2, 3, 4, 7, 8, 13, 48)}, 11: "scoop", **{n: f"slot-{n}" for n in (12, 14, 24, 25, 28, 29, 39, 43, 46)},
		18: "trough-4", 19: "trough-3", 20: "trough-2", 21: "up-kicker", 22: "up-kicker", 23: "lane-slot", 30: "bumper-left", 31: "bumper-right", 32: "bumper-bottom",
		**{n: f"ramp-{n}" for n in (34, 35, 37, 38)}, 36: "spinner-36", 44: "spinner-44", 41: "disc-opto", 49: "bank-1", 50: "bank-2", 51: "bank-3", 52: "bank-assembly", 53: "bank-assembly",
		54: "recognizer-motor", 55: "recognizer-motor", 56: "recognizer-motor", 81: "pivot-right", 83: "pivot-left",
	}
	outputs = {
		1: "up-kicker", 2: "launch", 3: "drop-bank", 4: "eject-coil", 5: "disc", 6: "relay-bank", 7: "post", 9: "bumper-left", 10: "bumper-right", 11: "bumper-bottom", 12: "pivot-upper",
		13: "sling-coil-left", 14: "sling-coil-right", 15: "pivot-left", 16: "pivot-right", 17: "zen-opening", 18: "arcade-bulb", 20: "arch-left", 21: "arch-right", 22: "relay-direction",
		23: "recognizer-motor", 26: "ring-26", 27: "ring-27", 29: "recognizer-flasher", 30: "relay-motor",
	}
	out = {("switch", n): [name] for n, name in switches.items()} | {("solenoid", n): [name] for n, name in outputs.items()}
	out["switch", 26], out["switch", 27] = ["sling-left-rear", "sling-left-front"], ["sling-right-rear", "sling-right-front"]
	out["solenoid", 19], out["solenoid", 25] = ["dome-right-rear", "dome-right-front"], ["dome-left-rear", "dome-left-front"]
	out["solenoid", 28] = ["panel-dome-right", "panel-dome-left"]
	out["solenoid", 31], out["solenoid", 32] = ["wedge-31-2", "wedge-32-2"], ["wedge-31-1", "wedge-32-1"]
	out |= {("lamp", n): [f"lamp-{n}"] for n in (*range(1, 41), 42, 43, *range(45, 65))}
	out["gi", 0] = sorted(register.GI_LIGHTS, key=lambda name: GI_ORDER.index(register.GI_LIGHTS[name]))
	return out


def placement_id(device_id: str, key: tuple[str, int], role: str, names: list[str], index: int) -> str:
	import tron_le_register as register

	if key == ("gi", 0):
		return f"{device_id}.{role}.{GI_ORDER.index(register.GI_LIGHTS[names[index]]) + 1}"
	# The rear contacts of the slingshots keep the ID that the two contacts were published under.
	if key in {("switch", 26), ("switch", 27)}:
		return f"{device_id}.{role}" + ("" if index == 0 else ".2")
	return f"{device_id}.{role}" + (f".{index + 1}" if len(names) > 1 else "")


NOTES: dict[tuple[str, int], str] = {
	("switch", 11): "The placement is the scoop in the board.",
	**{("switch", n): "Projected: the balls of the trough lie one ball diameter apart along its axis, counted from the one over the up-kicker." for n in (18, 19, 20)},
	("switch", 21): "The placement is the trough's up-kicker, over which this ball rests. The chart lists the same pair of opto boards as for the jam switch 22.",
	("switch", 22): "The placement is the trough's up-kicker, whose exit this opto watches.",
	("switch", 23): "The placement is the narrow slit in the shooter lane's ball groove.",
	**{("switch", n): "One contact stands behind each end of the slingshot rubber; both share this address." for n in (26, 27)},
	**{("switch", n): "The switch stands on a ramp." for n in (34, 35, 37, 38)},
	("switch", 41): "Projected: the opto looks across the front of the disc between the two brackets at its front corners. The placement is the middle of that beam, where the manual prints the number; it is not the disc's centre.",
	**{("switch", n): "The target is one of three that move together; the placement is its place in the raised bank." for n in (49, 50, 51)},
	**{("switch", n): "The switch belongs to the target bank's motor assembly under the board. The placement is the middle of the four fixing points at the front of that assembly; both limit switches share it." for n in (52, 53)},
	**{("switch", n): "The three position switches share a bracket with the Recognizer's motor behind the back panel. The placement is the middle of the panel's slot for the motor's arm, projected onto the rear edge of the board; the manual prints 54 to 56 on the toy itself." for n in (54, 55, 56)},
	**{("switch", n): "The normally-closed contact is part of the flipper mechanism; the placement is the flipper's pivot." for n in EOS_ROLES},
	("solenoid", 2): "The placement is the kicker's bracket under the shooter lane, just behind the lane switch.",
	("solenoid", 3): "One coil under the bank lifts all four targets; the placement is the middle of the four.",
	("solenoid", 5): "The driver runs the disc's motor through the contacts of the relays of outputs 30 and 22. The motor stands under the disc; the placement is the disc's centre.",
	("solenoid", 6): "The placement is the relay's own board under the playfield. The motor it switches belongs to the target bank's assembly, at the placement of switches 52 and 53.",
	**{("solenoid", n): "The placement is the flipper's pivot." for n in (12, 15, 16)},
	("solenoid", 17): "The bulb stands in the larger of two joined holes under the FLYNN'S plastic; the smaller holds a general illumination bulb.",
	("solenoid", 18): "The bulb is inside the arcade cabinet over the rear edge of the scoop.",
	("solenoid", 20): "The placement is the bulb drawn under the apron's left window.",
	("solenoid", 21): "The placement is the bulb drawn under the apron's right window.",
	("solenoid", 22): "The placement is the relay's own board under the playfield, behind the disc.",
	("solenoid", 23): "The relay switches the motor behind the back panel that swings the Recognizer. No source shows where the relay's own board is fixed; the placement is the motor's, projected onto the rear edge of the board.",
	("solenoid", 28): "Two blue domes on the back panel, projected onto the rear edge of the board.",
	("solenoid", 29): "The bulb stands under the RECOGNIZER insert in front of the three-target bank, which it shares with lamp 54; the placement is the insert's centre. The Limited Edition's coil chart lists one bulb, and the V11 table lights this insert.",
	("solenoid", 30): "The placement is the relay's own board under the playfield, beside the disc.",
	("lamp", 54): "The insert also holds the bulb of flasher 29.",
	**{("lamp", n): f"The lamp of the {side} bumper. The table's light {n} stands at the {other} bumper; the manual's location map (PDF page 60) prints {n} at this one, and the chart and the ROM name it so." for n, side, other in ((46, "left", "bottom"), (48, "bottom", "left"))},
	("gi", 0): "One relay on the I/O board switches four fused circuits together. 25 #44 bulbs stand in the playfield, two #555 bulbs in the light reflectors on the slingshot plastics, and six bulbs on the back panel, projected onto the rear edge of the board. "
		"The first two groups match the printed totals of circuits 1, 2 and 4 on the manual's wiring diagram (PDF page 94), and the Limited Edition's back panel drawing (PDF page 30) lists the six. The circuit also feeds the #555 bulbs in the coin door, two in the US and three in Europe, which have no playfield placement. "
		"The quantity of 35 is the US game: 33 placed bulbs and two in the coin door; a European game has 36.",
}

NEW_EXCERPTS = (
	("limited-edition-switch-table", "PDF page 55, SWITCH MATRIX GRID and Dedicated Switches, marked L/E"),
	("limited-edition-coil-table", "PDF page 57, COILS DETAILED CHART TABLE, marked L/E"),
	("limited-edition-lamp-table", "PDF page 59, LAMP MATRIX GRID, marked L/E"),
	("limited-edition-drop-target-bank", "PDF page 14 (printed b16), ASSEMBLY, 4-BANK DT, TRON PREMIUM, 500-7204-00"),
	("limited-edition-recognizer-switch-assembly", "PDF page 27 (printed b29), ASSEMBLY, RECOGNIZER SWITCH, TRON PREMIUM, 511-6932-00"),
	("limited-edition-back-panel-assembly", "PDF page 30 (printed b32), BACK PANEL ASSEMBLY, TRON PREMIUM, 500-7199-01"),
	("limited-edition-motors-and-relays-wiring", "PDF page 104 (printed y13), TRON PREMIUM, MOTORS & RELAYS WIRING"),
	("limited-edition-ramp-light-tubes", "PDF pages 106 and 107 (printed y15 and y16), DUAL TRI-COLOR LED BOARD ASSEMBLY and Fiber Optic LED wiring"),
	("playfield-rubber-parts-drawing", "PDF page 41 (printed P13), playfield drawing with the rubber chart's part keys"),
	("general-illumination-wiring", "PDF page 94 (printed Y3), General Illumination Circuit Detailed Wiring Diagram"),
)
# id -> (IPDB file name, SHA-256, photographer, what it shows)
PHOTOGRAPHS = {
	UNDERSIDE_PHOTO: ("image-15.jpg", "fffab53a0c2b7341710fce3d170009f0f1962e714abe3c31f3043e4888ecb0fb", "Rainer Höne", "Photograph of the underside of a Limited Edition's playfield, taken from below. It shows the inserts, sockets, relay boards, the two light engines of the ramps' tubes, and the red and blue openings of the two disc housings."),
	TUBES_PHOTO: ("image-9.jpg", "62cc6bfbdc5d3b1dafbf5d60c52f2275240a526797770ab3c445da462061391d", "Rainer Höne", "Photograph of a lit Limited Edition playfield. It shows the light tubes along both edges of the two crossing ramps. No position is measured on it."),
	BANK_PHOTO: ("image-A17.jpg", "bc759eaa2a70b061efc9a2d33ad5f56d7bfa139fe2c618d3508af5db158949c1", "Kim Keist", "Photograph of a Limited Edition with the three-target bank lowered. It shows the disc behind it, the brackets at the disc's front corners, the Recognizer hanging over the disc and the RECOGNIZER insert in front. No position is measured on it."),
	TARGETS_PHOTO: ("image-A18.jpg", "f57a44a8222a99c877911c9cbe3b448c0e93f7604ca452f3b2a294fba0ff60aa", "Kim Keist", "Photograph of a Limited Edition's four drop targets at the left edge, seen from the right. They read T, R, O, N from left to right, so T stands nearest the player. No position is measured on it."),
}


def _sha(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def add_sources(definition: dict[str, Any]) -> None:
	import curate_tron_pro_spatial as pro
	import tron_le_register as register

	manual = next(source for source in definition["sources"] if source["id"] == MANUAL_SOURCE)
	for stem, locator in NEW_EXCERPTS:
		path = EXCERPTS / f"{stem}.md"
		manual["excerpts"].append({"id": f"excerpt.tron.{stem}", "locator": locator, "path": path.as_posix(), "sha256": _sha(ROOT / path), "method": "manual", "transcribed_by": "curator, read from the rendered page", "reviewed": True})
	uri, acquired, path, original, attribution, shows = pro.PICTURES[pro.SCAN]
	retained = f"{pro.RETAINED}/{path}"
	definition["sources"].append({"id": pro.SCAN, "kind": "human_review", "uri": uri.format(path=retained), "acquired_at": acquired, "sha256": pro.read_seed(ROOT)["pages"]["board"]["image"]["sha256"], "original_filename": original,
		"locator": f"Bare board of the Pro, carried into this record's frame by the inserts and slots that both editions share. {shows.replace('of this record', 'of the Pro record')} Retained as external:pinmame-manuals/{retained}.", "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": attribution})
	for source_id, (name, digest, photographer, shows) in PHOTOGRAPHS.items():
		definition["sources"].append({"id": source_id, "kind": "human_review", "uri": f"https://www.ipdb.org/images/5707/{name}", "acquired_at": "2026-12-24T15:29:00Z", "sha256": digest, "original_filename": name,
			"locator": f"{shows} Shown on https://www.ipdb.org/machine.cgi?id=5707. Retained as external:pinmame-manuals/{register.RETAINED}/photographs/ipdb-5707-{name}.",
			"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": f"{photographer} / Internet Pinball Database"})
	definition["sources"].append(_source_record())


def known_positions() -> dict[str, dict[str, Any]]:
	import tron_le_register as register

	out = dict(register.positions(ROOT)["positions"])
	bank = [out[f"target-{n}"] for n in range(1, 5)]
	out["drop-bank"] = {**{axis: round(sum(target[axis] for target in bank) / 4, 6) for axis in ("x", "y")}, "basis": "the middle of the four targets", "checks": [], "sources": bank[0]["sources"]}
	return out


def rows(definition: dict[str, Any]) -> list[dict[str, Any]]:
	import tron_le_register as register

	known, out = known_positions(), []
	by_key = {(GROUPS[d["binding"]["group"]], d["binding"]["device"]): d for kind in ("inputs", "outputs") for d in definition[kind] if d["binding"]["group"] in GROUPS}

	def add(key: tuple[str, int], names: list[str], where: list[dict[str, Any]]) -> None:
		device = by_key[key]
		role = "sensor" if key[0] == "switch" else "emitter" if device["kind"] in {"lamp", "flasher", "gi"} else "effect"
		for index, (name, item) in enumerate(zip(names, where, strict=True)):
			out.append({"group": key[0], "address": key[1], "device_id": device["id"], "placement_id": placement_id(device["id"], key, role, names, index), "role": role, "position": name, "x": item["x"], "y": item["y"], "source_refs": item["sources"]})

	for key, names in sorted(plan().items()):
		add(key, names, [known[name] for name in names])
	for ramp, tubes in register.read_seed(ROOT)["ramp_tubes"].items():
		# Placement 1 was published for the long light, 2 and on for the short ones in their order; the rest of the long light follows.
		short, first, long = list(tubes["short_lights"].values()), RAMP_ENDS[ramp], tubes["long_light"]
		points = [long[first], *short, *long[:first], *long[first + 1 :]]
		where = [{"x": x, "y": y, "sources": [TABLE_SOURCE, TUBES_PHOTO]} for x, y in points]
		for address in TUBE_LAMPS[ramp]:
			add(("lamp", address), [f"tube-{ramp}"] * len(where), where)
	return out


def _append_note(device: dict[str, Any], note: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{str(physical.get('notes', '')).strip()} {note}".strip()


def apply_spatial(definition: dict[str, Any]) -> None:
	if any("spatial" in device for collection in (definition["inputs"], definition["outputs"]) for device in collection):
		raise ValueError("TRON LE spatial curation requires an unspatialized base definition")
	placed: dict[tuple[str, int], list[dict[str, Any]]] = {}
	for row in rows(definition):
		placed.setdefault((row["group"], row["address"]), []).append(row)
	for device in [*definition["inputs"], *definition["outputs"]]:
		group = device["binding"]["group"]
		key = (GROUPS.get(group, group), device["binding"]["device"])
		if key in CABINET_ROLES:
			device["roles"] = [CABINET_ROLES[key]]
		if key[0] == "switch" and key[1] in EOS_ROLES:
			device["roles"] = [EOS_ROLES[key[1]]]
		if key in placed:
			if device["availability"] == "unused":
				raise ValueError(f"{device['id']}: an unused device has no placement")
			device["spatial"] = {"status": "validated", "placements": [
				{"id": row["placement_id"], "role": row["role"], "space": "playfield", "x": row["x"], "y": row["y"], "provenance": provenance(*row["source_refs"])} for row in placed[key]]}
			if device["kind"] in {"lamp", "flasher", "gi"}:
				physical = device.setdefault("physical", {})
				physical["quantity"] = physical.get("shared_physical_quantity") or len(placed[key]) + (COIN_DOOR_GI if key == ("gi", 0) else 0)
		else:
			roles = [str(role) for role in device.get("roles", [])]
			if group == "pinmame.input.dip":
				reason, refs = "dip_switch", (MANUAL_SOURCE,)
			elif device["kind"] == "virtual":
				reason, refs = "virtual", (CORE_SOURCE, VPX_SOURCE)
			elif device["availability"] == "unused":
				reason, refs = "unused", (MANUAL_SOURCE,)
			elif any(role.startswith(("cabinet.", "service.")) or role.endswith(".button") for role in roles):
				reason, refs = "cabinet_or_service", (MANUAL_SOURCE,)
			else:
				raise ValueError(f"TRON LE device {device['id']} has no reviewed spatial disposition")
			device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}
		if key in NOTES:
			_append_note(device, NOTES[key])


SPATIAL_KNOWLEDGE = LE_KNOWLEDGE.rstrip() + f"""

## Placements

Coordinates use the frame of the retained Limited Edition table, 952 by 2115: x=0 is left, x=1 is right, y=0 is the rear and y=1 the front. The table supplies most of them, but only where the machine's own drawings or photographs put the same part. Where they do not, the measured place replaces the table's.

The measurement starts from the bare board of the Pro, which both editions share but for a few parts. The inserts and slots that the board and the table have in common carry it into this frame. The location drawings for this edition (PDF pages 56, 58 and 60) are the Pro's artwork with other numbers, so every part is looked up again on them; a photograph of the underside of a Limited Edition is a second witness for inserts, sockets and relays. The three inserts 51 to 53 exist only on this edition, and the table, the drawing and the photograph agree on them. The spatial report lists every check.

What the table has in another place than the machine:

- Lights 46 and 48 are swapped: lamp 46 is the left bumper, 48 the bottom one.
- Lights 39, 40, 42 and 45, trigger 43, and the lights of flasher 26, of the left rear dome and of several general illumination bulbs stand beside their part.
- The three targets of the Recognizer bank stand .05 apart, not .006.
- The disc's opto looks across the front of the disc; it is not at the disc's centre. The relays of outputs 6, 22 and 30 have their own boards behind and beside the disc.
- The lights for flashers 31 and 32 stand over the disc, not at the two housings at its front corners.

The ramps' tubes are placed as rows of points along the outlines that the table draws for them, down both sides of each ramp to the turn at its end, as a photograph of a lit Limited Edition shows them. The ramp switches lie between the two sides. The points show where the tube glows; they are not separate lamps, and the LEDs that feed the tubes stand under the board, near (.23, .29) for the left ramp and (.64, .30) for the right.

Projected places: trough balls 2 to 4, the disc's opto, and everything on the back panel, which is drawn at the rear edge of the board. The board of the Recognizer's relay is shown by no source, so output 23 has the place of its motor.

The retained table is `{TABLE_URI}`, SHA-256 `{TABLE_SHA256}`. Its geometry is in `evidence/vpx/tron-legacy-limited-edition-2011-v11-spatial-candidates.json`.
"""


def definition() -> dict[str, Any]:
	out = build(True)
	add_sources(out)
	out["schema_version"] = 2
	out["coverage"]["status"], out["coverage"]["missing"] = "author_ready", []
	out["coverage"]["dimensions"]["spatial_placement"] = "validated"
	for device in out["inputs"]:
		if device["binding"] in [{"group": "pinmame.input.switch", "device": n} for n in range(1, 5)]:
			device["provenance"]["source_refs"].append(TARGETS_PHOTO)
	for device in out["outputs"]:
		if device["binding"] in [{"group": "pinmame.output.solenoid", "device": n} for n in (31, 32)]:
			device["provenance"]["source_refs"].append(UNDERSIDE_PHOTO)
	apply_spatial(out)
	return out


def report(built: dict[str, Any]) -> dict[str, Any]:
	import tron_le_register as register

	seed, measured, placed = register.read_seed(ROOT), register.positions(ROOT), rows(built)
	return {
		"format": "pinmame-spatial-audit", "version": 1, "machine_id": built["machine"]["id"], "status": "author_ready", "definition_sha256": content_sha256(built),
		"promotion_decision": "Author ready: every playfield device has a placement that this edition's own drawings or photographs confirm, or a stated reason where they cannot, and nothing authoring-relevant is open.",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view",
		"frame": "The playfield of the retained Limited Edition table, 952 by 2115 units.",
		"table": {"uri": TABLE_URI, "sha256": TABLE_SHA256, "geometry_sha256": SPATIAL_EVIDENCE_SHA256},
		"register": {"seed": register.REGISTER.as_posix(), "sha256": register.REGISTER_SHA, "limits": seed["limits"], "match_score": seed["match_score"], "fits": measured["fits"],
			"images": {key: {field: image[field] for field in ("path", "sha256")} for key, image in {**{key: page["image"] for key, page in seed["pages"].items()}, "underside photograph": seed["photograph"]["image"], "back panel": seed["back_panel"]["image"]}.items()},
			"limits_meaning": "A table object within keep_insert (inserts and sockets) or keep_part (other parts) of the measurement keeps its coordinate. A part on this edition's drawings or photograph may lie at most check away, a printed number at most number."},
		"retained_pictures": {"directory": register.RETAINED, "manifest_sha256": register.RETAINED_SHA}, "retained_reads": seed["retained_reads"], "read_by": seed["read_by"],
		"positions": {name: {key: value for key, value in item.items() if key != "sources"} for name, item in sorted(known_positions().items())},
		"disc_lenses": measured["disc_lenses"], "ramp_light_engines": measured["light_engines"], "ramp_switches_off_the_middle_of_the_tubes": measured["ramp_switches_off_the_middle_of_the_tubes"],
		"placements": placed, "placement_count": len(placed),
		"placed_devices": dict(sorted(Counter(group for group, _ in {(row["group"], row["address"]) for row in placed}).items())),
		"not_applicable": {d["id"]: d["spatial"]["reason"] for kind in ("inputs", "outputs", "displays") for d in built[kind] if d["spatial"]["status"] == "not_applicable"},
		"observations": [
			"The manual's switch map prints 54 to 56 and its coil map 23 on the Recognizer toy over the disc. The parts drawings put the motor and its switches behind the back panel, so the printed numbers are not used as a check.",
			"The lamp map prints 4 .019 from its insert and 52 and 53 a little beside theirs; all lie within the limit.",
			"The table has 35 general illumination lights, and nine of them stand for no socket. Two of their placement numbers, .29 and .33, are withdrawn. The other seven name bulbs that the table leaves out: .9, .10, .15, .16, .30 and .32 are the back panel's six, and .31 is the socket at the right edge behind the arcade.",
			"The table lights the tubes with chains of lights whose centres stand up to .04 beside the tubes they draw. The placements follow the drawn outlines: the middle of each short light, and points along the long light that runs down to the end of the ramp.",
			"The back panel's two views agree within .002 on the six sockets.",
		],
		"unresolved": [],
	}


def artifacts() -> dict[Path, bytes]:
	built = definition()
	return {AUTHOR_READY_PATH: canonical_bytes(built), REPORT_PATH: canonical_bytes(report(built)), KNOWLEDGE_PATH: (SPATIAL_KNOWLEDGE.rstrip() + "\n").encode("utf-8")}


def promote() -> None:
	if PARTIAL_PATH.exists():
		raise RuntimeError(f"Refusing to promote TRON LE while the stale partial artifact exists: {PARTIAL_PATH}")
	built = artifacts()
	stale = [str(path) for path, data in built.items() if path.is_file() and path.read_bytes() != data]
	if stale:
		raise RuntimeError(f"Refusing to overwrite existing generated artifact {stale}; verify the source inputs, remove this generated output, and rerun tools/curate_tron.py")
	for path, data in built.items():
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(data)


def check() -> None:
	stale = [str(path) for path, data in artifacts().items() if not path.is_file() or path.read_bytes() != data]
	if stale or PARTIAL_PATH.exists():
		raise SystemExit(f"TRON: Legacy Limited Edition artifacts differ from their curator: {stale or PARTIAL_PATH}")


if __name__ == "__main__":
	import tron_le_register

	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="compare the committed artifacts instead of writing them")
	checking = parser.parse_args().check
	tron_le_register.verify_external(ROOT)
	if checking:
		check()
		print("TRON: Legacy Limited Edition artifacts are current")
	else:
		promote()
		print(f"wrote {AUTHOR_READY_PATH.relative_to(ROOT)}")

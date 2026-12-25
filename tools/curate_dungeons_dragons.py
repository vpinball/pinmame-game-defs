#!/usr/bin/env python3
"""Deterministic curator for Bally Dungeons & Dragons (1987).

Regenerates the definition, its knowledge note, its table-geometry excerpt and its spatial report from
``tools/dungeons_dragons_data.py``, the tables below and the pinned seeds.

    python tools/curate_dungeons_dragons.py                    # write the artifacts
    python tools/curate_dungeons_dragons.py --check            # refuse drift, write nothing
    python tools/curate_dungeons_dragons.py --verify-evidence  # also rebuild the seeds' facts from the retained evidence

Authority follows the runbook: the operating, preliminary and parts manuals for construction, wiring and
location, the ROM's own coil, lamp and switch tests for the printed-to-public pairing, the known-working
v2.4 script for runtime bindings and pinned PinMAME for topology. Coordinates come from the v2.4 table's
objects, checked against the manual's location drawings and against a photograph of a bare reproduction
playfield, or from ``tools/dungeons_dragons_register.py``, which measures bare boards, undersides and Figure IIa. ``--verify-evidence`` finds the retained files through PINMAME_VPX_SOURCES_ROOT,
PINMAME_MANUALS_ROOT and PINMAME_REVIEW_ARTIFACTS_ROOT, names a root that is not set and needs at least one.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

import drawing_callouts  # noqa: E402
import dungeons_dragons_register as register  # noqa: E402
import photo_fit  # noqa: E402
from build_external_evidence_manifest import check_manifest  # noqa: E402
from dungeons_dragons_data import (  # noqa: E402
	CABINET, CABINET_RETURNS, CABINET_STROBES, CAPACITOR, COIL_TEST, KEYPAD, LAMPS, MACHINE_ID, PLAYFIELD_RETURNS, PLAYFIELD_STROBES,
	PUBLIC_LAMPS, RELAY_LAMPS, SOLENOIDS, SWITCH_QUANTITIES, SWITCHES, UNFITTED_LAMPS, colour,
)
from pinmame_game_defs.jsonio import file_sha256  # noqa: E402

SLUG = "dungeons-dragons-1987"
PARTIAL_PATH = ROOT / "machines" / "partial" / "bally" / f"{SLUG}.json"
AUTHOR_READY_PATH = ROOT / "machines" / "author-ready" / "bally" / f"{SLUG}.json"
SEEDS = ROOT / "tools" / "seeds" / "bally"
GEOMETRY_SEED, CALLOUT_SEED, PHOTO_SEED, KNOWLEDGE_SEED = (SEEDS / f"{SLUG}-{name}" for name in ("geometry.json", "callouts.json", "photo.json", "knowledge.md"))
KNOWLEDGE_PATH = ROOT / "knowledge" / "bally" / f"{SLUG}.md"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / f"{SLUG}.md"
RUNTIME_SUMMARY = f"evidence/runtime/by6803/{SLUG}-harness.json"
EXCERPT_DIR = f"evidence/excerpts/{MACHINE_ID}"
TABLE_EXCERPT = ROOT / EXCERPT_DIR / "vpx-table.md"

PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CORPUS_FILE = "Dungeons and Dragons (Bally 1987) v.2.3.1.vbs"
CORPUS_URI = f"https://github.com/sverrewl/vpxtable_scripts/blob/{CORPUS_REVISION}/{quote(CORPUS_FILE)}"
CORPUS_SHA256 = "3b4dee007c47816a6fa616dacf5ab5f14a5ebc2d566198b9410a073b41ab7cc2"
TABLE_FILE = "Dungeons and Dragons (Bally 1987) v.2.4.vpx"
OPERATING_FILE, OPERATING_SHA256 = "Bally_1987_Dungeons_Dragons_Manual.pdf", "e7246f3234bc964c74ebcac5422b3dd76d12d031266b51de16dfacc581bcf8ce"
PRELIMINARY_FILE, PRELIMINARY_SHA256 = "Bally_1987_Dungeons_Dragons_Operating_Manual_PRELIMINARY_with_paginated_schematics.pdf", "e434414a296c5530abd5cd7c5ecd6547205f3f3c7a5ee4985dd6d14727d6f290"
PARTS_FILE, PARTS_SHA256 = "Bally_1987_Dungeons_Dragons_Parts_Manual.pdf", "c343695991d7f18bd9b890b223bc2dce201b2418079f8ce4e81ae6b36387746a"
IPDB_SHA256 = "be89bedec6466ef0a8034cb12cbe284ecb2dfbe2e88da9e12f34938fcc863e22"

CORE = "pinmame.core.46e1a01a0f73"
IPDB = "ipdb.743"
MANUAL = "manual.bally.dungeons-dragons.1987.operating"
PRELIMINARY = "manual.bally.dungeons-dragons.1987.preliminary"
PARTS = "manual.bally.dungeons-dragons.1987.parts"
SCRIPT = "vpx-script.91dd57ecd10d4d9b"
CORPUS_SCRIPT = "vpx-script.3b4dee007c47816a"
TABLE = "vpx-table.ab66d26a385e9d35"
RUNTIME = "runtime.dungeons-dragons.harness"
CALLOUTS = "review.dungeons-dragons.drawing-callouts"
REPRODUCTION = "photo.dungeons-dragons.reproduction-playfield"
OWNER_PHOTOS = "photo.dungeons-dragons.owner-photographs"
BOARD_PHOTOS = "photo.dungeons-dragons.board-photographs"
REGISTER = "review.dungeons-dragons.photo-register"

CONTROL_BOARD = "A084-91786 control board"
SWITCH_PARTS = {
	**{n: "A967-00076-0100, yellow face A653-R0306-F013" for n in (1, 2, 3, 4)}, **{n: "A967-00076-0100, blue face A365-R0307-F012" for n in (25, 26, 27)},
	**{n: "A967-00076-0100, red face A365-R0307-F011" for n in (28, 29, 30)}, **{n: "A967-00053-0100" for n in (17, 18, 19, 20)}, 21: "A967-00059-0000", 22: "A967-00059-0000",
	**{n: "A365-00374-0100" for n in (31, 32, 39, 40)}, **{n: "AH06-00042-0000" for n in (33, 34, 35)}, **{n: "A084-91894-B000 detector board with A084-91895-B000 emitter board" for n in (46, 47, 48)},
}
SOLENOID_PARTS = {
	**{n: "A967-00053-0100" for n in (1, 2, 3, 4)}, 5: "A967-00059-0000", 6: "A967-00059-0000", 7: "AH06-00042-0000", 8: "AH06-00045-0000", 10: "A365-00374-0100", 11: "A365-00374-0100",
	12: "AH01-00027-0000", 15: "A360-00235-0000", 18: "AE94-00041-0000", 20: "AE94-00040-0000",
}
SWITCH_NOTES = {
	5: "The lower button on the left side of the cabinet, below the flipper button. PinMAME does not copy the flipper column into this position on this game, so write it directly; it is separate from the flipper button at 84.",
	7: "The lower button on the right side of the cabinet, below the flipper button. PinMAME does not copy the flipper column into this position on this game, so write it directly; it is separate from the flipper button at 82.",
	8: "The harness holds it closed until the outhole kicker (14) fires.",
	11: "The cabinet sheet marks it EUROPE ONLY.",
	12: "Two star rollovers in series along the lane, wired in parallel. While the Auto Saver is active, a closure fires the left ball saver (20).",
	13: "Two star rollovers in series along the lane, wired in parallel. While the Auto Saver is active, a closure fires the right ball saver (18).",
	21: "Two contacts in parallel, one near each end of the slingshot's rubber. Each stands at the inner end of its own oval opening, where Figure IIa draws the contact against the rubber.",
	22: "Two contacts in parallel, one near each end of the slingshot's rubber. Each stands at the inner end of its own oval opening, where Figure IIa draws the contact against the rubber.",
	23: "Under the ball that rests against the left kicker (8).",
	24: "Under the ball that rests against the right kicker (9). The position is the front end of the kicker's slot, where Figure IIa draws the plunger's tip; the table's rollover lies 0.021 in front of it.",
	31: "Closed while the target block is down. The manual and the ROM call it EMPTY; the switch sheet prints LEFT HIDE A BALL UP. The harness settles the sense: closed alone, the ROM fires the left teleport coil (10) again and again until it opens; closed together with 32 it reports a captured ball.",
	32: "Closed by a ball trapped in the lowered block. Closed on its own, the ROM keeps serving balls.",
	33: "Front target of three in line. A ball can reach it only while the right teleport is down, which lowers the ramp in front of it.",
	36: "First rollover of the inclined lane at the upper left.",
	37: "Second rollover of the inclined lane at the upper left.",
	38: "Wire gate at the hole through which the inclined lane passes the back panel. A ball that closes it and then rolls back down the lane earns the skill shot. The manual calls it SKILL 3 TOP, after its place above the two rollovers. Figure IIa prints 38 over the upper rollover slot, which belongs to 37, so the number does not settle this position. The gate hangs behind the upright back panel: no photograph found shows it together with enough of the playfield to measure it.",
	39: "Closed while the target block is down. The manual and the ROM call it EMPTY; the switch sheet prints RIGHT HIDE A BALL UP. The harness settles the sense: closed alone, the ROM fires the right teleport coil (11) again and again until it opens; closed together with 40 it reports a captured ball.",
	40: "Closed by a ball trapped in the lowered block. Closed on its own, the ROM keeps serving balls.",
	41: "Gate at the lower end of the left wire ramp, which the ball leaves toward the playfield. The identification table prints LEFT RETURN LANE, the switch sheet LEFT BOTTOM GATE and the ROM LEFT GATE. Owners place the gate at the left teleport, with its contact below the board (Pinside posts 7498751 and 8237716); no photograph found shows it fitted. The two leaf contacts beside the teleport on the undersides carry the wires of 31 and 32.",
	42: "Gate at the exit of the plastic ramp behind the back panel. The Dungeon Level, the release of the teleports and the Million Shot follow its closing. The rules say the ball breaks this switch; the wiring sheet draws it normally open and the ROM acts when it closes.",
	43: "Gate at the left of the three drop targets, near the rear of the Bell Tower. Figure IIa draws its slanting bracket, and the position is the middle of it. Its closing, after the drop targets, qualifies the Million Shot and starts that shot's timer. In the harness it scored nothing without a right teleport capture; the drop targets scored either way.",
	46: "Optical trough position, left; the ball there is the last to be served. Public 1 is a ball present: the detector closes the matrix contact when its beam is broken.",
	47: "Optical trough position, middle. Public 1 is a ball present: the detector closes the matrix contact when its beam is broken.",
	48: "Optical trough position in front of the trough eject (12). Public 1 is a ball present: the detector closes the matrix contact when its beam is broken.",
}
SOLENOID_NOTES = {
	5: "The self-test number is 5. Q16 and Q15 cross between 5 and 6.",
	7: "Resets the three in-line drop targets.",
	8: "Throws a ball in the left Dragon's Lair up into the wire ramp. Parts list: knocker assembly.",
	9: "Throws a ball in the right Dragon's Lair up into the wire ramp. Parts list: knocker assembly A360-00235-0000.",
	10: "Frees a ball held in the left teleport: after a pulse the block stands above the playfield again. No source shows which way the energised plunger moves; the retained tables lower the block while the coil is on and raise it when it goes off. Sheet 1 misprints its connection as CJ6-9; the driver listing and the ROM's coil test give CJ9-3.",
	11: "Frees a ball held in the right teleport: after a pulse the block stands above the playfield again and the Bell Tower ramp is up. No source shows which way the energised plunger moves; the retained tables lower the block while the coil is on and raise it when it goes off.",
	12: "Serves the ball at 48 to the shooter lane.",
	14: "Kicks a ball from the outhole into the trough. The position is the centre of the slanting opening through which the ball drops.",
	15: "Bolted under the front left corner of the playfield. The position is the middle of the coil on the undersides of two machines.",
	18: "Turns the gate at the end of the right return lane so that a ball there returns to the flipper; without current the lane is an outlane. The manual calls it FLEXSAVE RIGHT, the ROM RIGHT GATE. In the harness each firing lasted about 1.6 seconds with the factory settings; the manual's initial setting is 1.50 seconds and adjustable.",
	20: "Turns the gate at the end of the left return lane so that a ball there returns to the flipper; without current the lane is an outlane. The manual calls it FLEXSAVE LEFT, the ROM LEFT GATE. The ROM's coil test shows J07-03 for it, the driver listing and sheet 1 CJ9-10. In the harness each firing lasted about 1.6 seconds with the factory settings; the manual's initial setting is 1.50 seconds and adjustable.",
}
SELF_TEST_NUMBERS = {18: 16, 20: 17, 19: 18}
# Public address -> fuse and output pin of the bright light fuse board, playfield sheet 3.
BRIGHT_FUSES = {
	14: ("F15", 9), 62: ("F16", 10), 45: ("F13", 7), 93: ("F14", 8), 29: ("F11", 12), 77: ("F12", 11), 13: ("F9", 14), 61: ("F10", 13),
	44: ("F7", 16), 92: ("F8", 15), 28: ("F5", 6), 76: ("F6", 17), 12: ("F3", 3), 60: ("F4", 4), 43: ("F1", 1), 91: ("F2", 2),
}
# The four bright lights whose fuse board pins backbox sheet 1 prints exchanged.
BACKBOX_SHEET_PINS = {29: 11, 77: 12, 13: 13, 61: 14}
LAMP_NOTES = {
	29: "The rear one of the three bulbs behind the Shield targets, measured on Figure IIa and on two undersides. The table lights it on the rear illumination socket instead, 0.03 away.",
	13: "At the centre of the back panel; it flashes while the Million Shot is open.",
	19: "The insert between the flippers. The identification table adds (BACK PANEL), which belongs to number 72: the rules, a photograph and the reproduction playfield all put EXTRA LIFE between the flippers.",
	93: "Behind the back panel at the right; it shows that Extra Life is qualified. The manual calls it BRITE EXTRA BALL and marks it SHOOT-AGAIN.",
	78: "At the left end of the back panel, over the entrance gate of the inclined lane.",
	94: "On the back panel, right of the left Dragon's Lair.",
}
BACK_PANEL = {13, 56, 78, 87, 93, 94}
DISPLAYS = [
	("Module 1, characters 1-7", 9, 7), ("Module 1, characters 8-14", 2, 7), ("Module 2, characters 1-7", 28, 7), ("Module 2, character 8", 35, 1), ("Module 2, characters 9-14", 22, 6),
]
GI_LABELS = {
	"upper-left-lane-slot": "between the inclined lane and the left bumper", "upper-right": "between the top and right bumpers", "right-ramp-upper": "beside the Bell Tower ramp, rear", "right-ramp-lower": "beside the Bell Tower ramp, front",
	"behind-dust-bank": "behind the Dust targets, in the post area", "left-edge-1": "left edge, rear", "left-edge-2": "left edge, middle", "left-edge-3": "left edge, front", "right-edge-1": "right edge, first from the rear",
	"right-edge-2": "right edge, second", "right-edge-3": "right edge, third", "right-edge-4": "right edge, fourth", "left-return-upper": "behind the rebound rubber, rear", "left-return-lower": "behind the rebound rubber, front",
	"left-return-outer": "left edge at the return lane", "left-lane": "left lane, rear", "right-return": "between the upper right flipper and the right return lane", "left-slingshot": "left slingshot", "right-slingshot": "right slingshot", "million-lane-rear": "Bell Tower, right rear corner", "million-lane-side": "Bell Tower, left of the drop targets",
	"dust-bank-1": "Dust targets, left", "dust-bank-2": "Dust targets, middle", "dust-bank-3": "Dust targets, right", "shield-bank-1": "Shield targets, rear", "shield-bank-2": "Shield targets, front",
	"sword-bank-1": "Sword targets, rear", "sword-bank-2": "Sword targets, front",
}
GI_PRINTED = 27


def provenance(*refs: str, status: str = "candidate") -> dict:
	return {"source_refs": list(dict.fromkeys(refs)), "status": status}


def not_applicable(reason: str, *refs: str, status: str = "validated") -> dict:
	return {"provenance": provenance(*refs, status=status), "reason": reason, "status": "not_applicable"}


def legacy(address: int) -> list[str]:
	return list(dict.fromkeys([str(address), "%02d" % address, "%03d" % address]))


def device(group: str, address: int, slug: str, label: str, kind: str, availability: str, prov: dict) -> dict:
	namespace, binding_group = {
		"switch": ("pinmame.switch", "pinmame.input.switch"),
		"solenoid": ("pinmame.solenoid", "pinmame.output.solenoid"),
		"lamp": ("pinmame.lamp", "pinmame.output.lamp"),
	}[group]
	return {
		"aliases": [{"namespace": namespace, "value": str(address)}], "availability": availability, "binding": {"device": address, "group": binding_group},
		"id": f"{group}.{slug}", "kind": kind, "label": label, "provenance": prov,
	}


class Placer:
	"""Placements from the pinned seeds: table objects, drawing measurements and photograph positions."""

	def __init__(self) -> None:
		self.geometry, self.callouts, self.photo = (json.loads(path.read_text(encoding="utf-8")) for path in (GEOMETRY_SEED, CALLOUT_SEED, PHOTO_SEED))
		for seed in (self.geometry, self.callouts, self.photo):
			if seed["machine_id"] != MACHINE_ID:
				raise ValueError("a seed belongs to another machine")
		points = {name: (item["x"], item["y"]) for name, item in self.geometry["objects"].items()}
		self.points = points
		for page in self.callouts["pages"].values():
			for control in page["controls"]:
				if tuple(control["xy"]) != points[control["object"]]:
					raise ValueError(f"drawing control {control['object']} differs from the table object")
		self.controls = [(tuple(item["pixel"]), points[item["object"]]) for item in self.photo["controls"]]
		self.homography = photo_fit.fit(self.controls)
		self.photo_error = max(photo_fit.leave_one_out(self.controls))
		page = self.callouts["pages"][self.photo["drawing_page"]]
		self.drawing = drawing_callouts.fit([(tuple(c["pixel"]), tuple(c["xy"])) for c in page["controls"]])
		# A pixel outside the hull of its page's controls is extrapolated and validates nothing.
		self.photo_hull = photo_fit.convex_hull(tuple(item["pixel"]) for item in self.photo["controls"])
		self.drawing_hull = photo_fit.convex_hull(tuple(c["pixel"]) for c in page["controls"])
		self.register = json.loads(register.SEED.read_text(encoding="utf-8"))
		self.photo_checks: dict[str, dict] = {}
		self.used: set[str] = set()

	def spatial(self, placements: list[dict]) -> dict:
		rank = {"observed": 1, "validated": 2}
		return {"placements": placements, "status": min((p["provenance"]["status"] for p in placements), key=rank.__getitem__)}

	def device(self, group: str, address: int, role: str) -> dict:
		key = f"{group}.{address}"
		measured = sorted(pid for pid in self.callouts["measurements"] if pid.startswith(f"placement.{key}."))
		if measured:
			self.used.update(measured)
			source = PRELIMINARY
			return self.spatial([
				{"id": pid, "provenance": provenance(source, CALLOUTS, status="observed"), "role": role, "space": "playfield", "x": xy[0], "y": xy[1]}
				for pid in measured for xy in [drawing_callouts.measured(self.callouts, pid)]
			])
		names = self.geometry["bindings"][key]
		self.used.add(key)
		placements = []
		for index, name in enumerate(names, 1):
			pid = f"placement.{key}.{index}"
			x, y = self.points[name]
			refs, status = [TABLE, SCRIPT], "observed"
			check = self.photo["checks"].get(pid)
			if check:
				offset = photo_fit.distance(photo_fit.apply(self.homography, check["pixel"]), (x, y))
				agrees = offset <= self.photo["limit"]
				enclosed = photo_fit.inside(tuple(check["pixel"]), self.photo_hull)
				self.photo_checks[pid] = {"feature": check["feature"], "offset": round(offset, 4), "agrees": agrees, "enclosed": enclosed}
				if agrees and enclosed:
					refs.append(REPRODUCTION)
					status = "validated"
			placements.append({"id": pid, "provenance": provenance(*refs, status=status), "role": role, "space": "playfield", "x": x, "y": y})
		return self.spatial(placements)

	def general_illumination(self) -> tuple[dict, dict[str, dict]]:
		"""Hole centres on the photograph where it shows one, checked by the drawing; the drawing elsewhere, checked by the table's light.

		Every page that takes part has to enclose the socket in its controls, or the socket stays observed.
		"""
		limit = self.photo["limit"]
		placements, rows = [], {}
		for item in self.photo["general_illumination"]:
			drawn = drawing_callouts.apply(self.drawing, item["drawing_pixel"])
			enclosed = photo_fit.inside(tuple(item["drawing_pixel"]), self.drawing_hull) and ("photo_pixel" not in item or photo_fit.inside(tuple(item["photo_pixel"]), self.photo_hull))
			if "photo_pixel" in item:
				point, method, refs = photo_fit.apply(self.homography, item["photo_pixel"]), "routed hole on the photograph", [REPRODUCTION, PRELIMINARY, CALLOUTS]
				offset = photo_fit.distance(point, drawn)
			else:
				point, method, refs = drawn, "drawn socket", [PRELIMINARY, CALLOUTS]
				offset = photo_fit.distance(point, self.points[item["table_light"]]) if "table_light" in item else None
				if offset is not None:
					refs.append(TABLE)
				if "-bank-" in item["name"]:
					refs.append(OWNER_PHOTOS)
			if offset is not None and offset > limit:
				raise ValueError(f"general illumination socket {item['name']} is {offset:.4f} from its check")
			status = "validated" if offset is not None and enclosed else "observed"
			x, y = round(point[0], 3), round(point[1], 3)
			placements.append({"id": f"placement.gi.playfield.{item['name']}", "provenance": provenance(*refs, status=status), "role": "emitter", "space": "playfield", "x": x, "y": y})
			rows[item["name"]] = {"x": x, "y": y, "method": method, "check": "drawing" if "photo_pixel" in item else item.get("table_light", "none"), "offset": None if offset is None else round(offset, 4), "enclosed": enclosed, "status": status}
		for name in GI_LABELS:
			if name not in rows:
				# The drawing leaves these circles unshaded; the bare boards place them in ``apply_register``.
				placements.append({"id": f"placement.gi.playfield.{name}", "provenance": provenance(status="observed"), "role": "emitter", "space": "playfield", "x": 0.0, "y": 0.0})
				rows[name] = {"x": 0.0, "y": 0.0, "method": "", "check": "", "offset": None, "enclosed": False, "status": "observed"}
		return self.spatial(placements), rows


PAGE_SOURCES = {"reproduction": REPRODUCTION, "bell-tower-reproduction": REPRODUCTION, "figure-iia": PRELIMINARY}


def apply_register(definition: dict, placer: Placer, gi_rows: dict[str, dict]) -> dict:
	"""Give the placements that the register supports their coordinate, their sources and their status."""
	seed = placer.register
	points = {p["id"]: (d, p) for d in definition["inputs"] + definition["outputs"] for p in d["spatial"].get("placements", [])}
	measured = {name for name in seed["positions"] if name in points}
	recorded = {name: (p["x"], p["y"]) for name, (_, p) in points.items()}
	if measured != set(seed["positions"]) or not set(seed["drawn"]) <= set(points):
		raise ValueError("the photo register measures placements that the definition lacks")
	for name, (x, y) in register.place(seed, recorded, placer.points).items():
		points[name][1].update(x=x, y=y)
	result = register.verify(definition, seed, placer.points)
	for name, item in {**result["positions"], **result["drawn"]}.items():
		pages = [item["page"], *(check["page"] for check in item["checks"] if "page" in check)] if "page" in item else ["figure-iia"]
		table = [TABLE] if item["keeps_table"] or name in result["drawn"] else []
		d, placement = points[name]
		placement["provenance"] = provenance(*table, *(PAGE_SOURCES.get(page, BOARD_PHOTOS) for page in pages), REGISTER, status="validated")
		d["spatial"] = Placer.spatial(placer, d["spatial"]["placements"])
		short = name.removeprefix("placement.gi.playfield.")
		if short in gi_rows:
			offset = max(check["offset"] for check in item["checks"] if "page" in check)
			gi_rows[short].update(x=item["x"], y=item["y"], method=item["page"].replace("-", " "), check=", ".join(page.replace("-", " ") for page in pages[1:]), offset=offset, enclosed=item["enclosed"], status="validated")
	return result


def build_inputs(placer: Placer) -> list[dict]:
	inputs = []
	d = device("switch", -7, "self-test", "Self Test", "switch", "used", provenance(CORE, PRELIMINARY, RUNTIME, status="validated"))
	d["normally_closed"] = False
	d["physical"] = {"switch_type": "button", "notes": "Coin-door TEST button. It opens the ROM's registers; the coin-door keypad then steps through them: A moves on, ENTER opens a register and GAME leaves."}
	d["wiring"] = {"drive_wire": colour("10"), "drive_connection": "CJ3-1", "return_wire": colour("70"), "return_connection": "PJ2-5"}
	d["spatial"] = not_applicable("cabinet_or_service", PRELIMINARY)
	inputs.append(d)
	d = device("switch", -6, "sound-diagnostic", "Sound Diagnostic", "virtual", "used", provenance(CORE, status="validated"))
	d["physical"] = {"notes": "PinMAME drives interrupt 3 of the Sounds Deluxe board's CPU from this position, which starts the sound board's own test. The game's wiring sheets draw no such button."}
	d["spatial"] = not_applicable("virtual", CORE)
	inputs.append(d)
	for address, (slug, label, rom_name, switch_type) in SWITCHES.items():
		strobe, row = divmod(address - 1, 8)
		keypad = f"The coin-door keypad's {KEYPAD[address]} key closes the same matrix position." if address in KEYPAD else None
		if address == 45:
			d = device("switch", address, slug, label, "virtual", "unused", provenance(MANUAL, PRELIMINARY, RUNTIME, status="validated"))
			d["physical"] = {"notes": "The identification table prints NOT USED. The switch sheet draws the contact without a name and the ROM's switch test shows only SWITCH 45."}
			d["spatial"] = not_applicable("unused", MANUAL, PRELIMINARY)
			inputs.append(d)
			continue
		cabinet = address in CABINET
		refs = [MANUAL, PRELIMINARY, RUNTIME, CORE] + ([] if cabinet and address not in (5, 7) else [SCRIPT])
		d = device("switch", address, slug, label, "switch", "used", provenance(*refs, status="validated"))
		d["aliases"] += [{"namespace": "vpe-legacy.switch", "value": value} for value in legacy(address)]
		d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % address})
		d["normally_closed"] = False
		(drive_pin, drive), (return_pin, back) = (CABINET_STROBES[strobe], CABINET_RETURNS[row]) if cabinet else (PLAYFIELD_STROBES[strobe], PLAYFIELD_RETURNS[row])
		d["wiring"] = {"board": f"{CONTROL_BOARD} switch matrix", "drive_connection": drive_pin, "drive_wire": colour(drive), "return_connection": return_pin, "return_wire": colour(back)}
		physical: dict = {"switch_type": switch_type}
		if address in SWITCH_PARTS:
			d["provenance"]["source_refs"].append(PARTS)
			physical["assembly_part_number"] = SWITCH_PARTS[address]
		if address in SWITCH_QUANTITIES:
			physical["quantity"] = SWITCH_QUANTITIES[address]
		notes = [SWITCH_NOTES.get(address), "A 0.05 uF capacitor is wired across the contact." if address in CAPACITOR else None, keypad]
		if any(notes):
			physical["notes"] = " ".join(note for note in notes if note)
		d["physical"] = physical
		d["spatial"] = not_applicable("cabinet_or_service", PRELIMINARY) if cabinet else placer.device("switch", address, "sensor")
		inputs.append(d)
	for address in range(81, 89):
		if address in (82, 84):
			side, pin, wire, pair = ("Right", "CJ7-8", "10", "45 and 46") if address == 82 else ("Left", "CJ7-7", "20", "47 and 48")
			d = device("switch", address, f"{side.lower()}-flipper-button", f"{side} Flipper Button", "switch", "used", provenance(CORE, PRELIMINARY, RUNTIME, SCRIPT, status="validated"))
			d["normally_closed"] = False
			d["physical"] = {"switch_type": "button", "notes": f"The upper button on the {side.lower()} side of the cabinet, at PinMAME's synthetic flipper column. It is not in the switch matrix and the ROM never reads it. With the flipper enable (19) on, holding it raises {pair}."}
			d["wiring"] = {"board": CONTROL_BOARD, "drive_connection": pin, "drive_wire": colour(wire), "return_connection": "PJ2-5", "return_wire": colour("70")}
			d["spatial"] = not_applicable("cabinet_or_service", PRELIMINARY)
		else:
			d = device("switch", address, f"flipper-column-{address}", f"Unused Flipper Column Bit {address}", "virtual", "unused", provenance(CORE, RUNTIME, status="validated"))
			d["physical"] = {"notes": "PinMAME publishes its whole synthetic flipper column at 81-88. This game declares only the two lower flippers, and the ROM's switch test shows nothing here."}
			d["spatial"] = not_applicable("unused", CORE)
		inputs.append(d)
	return inputs


def build_solenoids(placer: Placer) -> list[dict]:
	outputs = []
	power = {"power_wire": colour("60"), "power_connection": "PJ1-7", "nominal_voltage_v": 43, "voltage_type": "dc"}
	for address in (*range(1, 16), 17, 18, 19, 20, 45, 46, 47, 48):
		if address in SOLENOIDS and address != 19:
			slug, label, transistor, pin, wire = SOLENOIDS[address]
			d = device("solenoid", address, slug, label, "coil", "used", provenance(MANUAL, PRELIMINARY, RUNTIME, *([] if address < 7 else [SCRIPT]), status="validated"))
			d["aliases"] += [{"namespace": "vpe-legacy.coil", "value": value} for value in legacy(address)]
			d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % SELF_TEST_NUMBERS.get(address, address)})
			d["wiring"] = {"board": CONTROL_BOARD, "driver_transistor": transistor.replace("Q0", "Q"), "drive_connection": pin, "drive_wire": colour(wire), **power}
			physical = {}
			if address in SOLENOID_PARTS:
				d["provenance"]["source_refs"].append(PARTS)
				physical["assembly_part_number"] = SOLENOID_PARTS[address]
			notes = [SOLENOID_NOTES.get(address), "A 1 A slow-blow fuse under the playfield feeds " + ("the two ball savers." if address in (18, 20) else "it together with the other coils except the flippers and the ball savers.")]
			physical["notes"] = " ".join(note for note in notes if note)
			d["physical"] = physical
			d["spatial"] = placer.device("solenoid", address, "effect")
		elif address == 13:
			d = device("solenoid", 13, "coin-pulse", "Reserved for German Use (Coin Pulse)", "virtual", "unused", provenance(MANUAL, PRELIMINARY, PARTS, RUNTIME, status="validated"))
			d["aliases"].append({"namespace": "manual.self-test", "value": "13"})
			d["wiring"] = {"board": CONTROL_BOARD, "driver_transistor": "Q38", "drive_connection": "CJ9-7", "drive_wire": colour("57")}
			d["physical"] = {"notes": "Unused on the machine the parts manual describes: it lists no coil for this output, and the ROM's coil test skips the number. The manual prints RESERVED FOR GERMAN USE and sheet 1 draws a coil and diode under that name, so a German export machine may carry one; no source here shows such a machine or says what the coil does. The ROM pulses the output once for every coin, which explains the state PinMAME publishes."}
			d["spatial"] = not_applicable("no_physical_device", MANUAL, RUNTIME)
		elif address == 17:
			d = device("solenoid", 17, "switch-strobe-5", "Sixth Switch Strobe", "control_signal", "used", provenance(CORE, PRELIMINARY, RUNTIME, status="validated"))
			d["physical"] = {"notes": "The line that strobes switch column 6 at CJ4-1. PinMAME publishes it here, so it reads asserted while the ROM scans; ignore it. The retained tables switch their general illumination with it, which is their own choice: the machine's illumination has no controlled output."}
			d["spatial"] = not_applicable("internal_nonvisual", CORE, PRELIMINARY)
		elif address == 19:
			slug, label, transistor, pin, wire = SOLENOIDS[19]
			d = device("solenoid", 19, slug, label, "relay", "used", provenance(MANUAL, PRELIMINARY, RUNTIME, CORE, SCRIPT, status="validated"))
			d["aliases"].append({"namespace": "manual.self-test", "value": "18"})
			d["wiring"] = {"board": CONTROL_BOARD, "driver_transistor": transistor.replace("Q0", "Q")}
			d["physical"] = {"notes": "One output that gives all three flippers their ground: CJ6-8 (GRY) returns the left flipper and CJ6-9 (GRY/WHT) the two right ones. It comes on once a ball has been served and drops at the tilt and at the end of the game. The ROM's coil test shows CJ6-8."}
			d["spatial"] = not_applicable("cabinet_or_service", PRELIMINARY)
		elif address in (45, 47):
			side = "Right" if address == 45 else "Left"
			d = device("solenoid", address, f"{side.lower()}-flipper-duplicate", f"{side} Flipper Duplicate", "virtual", "used", provenance(CORE, RUNTIME, status="validated"))
			d["physical"] = {"notes": f"PinMAME raises {address} together with {address + 1} from the enabled button; it carries no separate winding."}
			d["spatial"] = not_applicable("virtual", CORE)
		else:
			right = address == 46
			d = device("solenoid", address, "right-flippers" if right else "left-flipper", "Right Flippers (Lower and Upper)" if right else "Left Flipper", "coil", "used", provenance(CORE, RUNTIME, PRELIMINARY, PARTS, SCRIPT, status="validated"))
			d["wiring"] = {"board": CONTROL_BOARD, **power, "return_connection": "CJ6-9" if right else "CJ6-8", "return_wire": colour("95" if right else "90")}
			d["physical"] = {
				"quantity": 2 if right else 1, "assembly_part_number": "AC70-00023-0100 (lower), AC70-00022-0100 (upper)" if right else "AC70-00022-0200",
				"notes": "Synthetic flipper output: PinMAME derives it from the button while the flipper enable (19) is on." + (" Two coils. A contact on the lower flipper connects the upper one's ground (wire 98), so the upper flipper moves only after the lower one." if right else ""),
			}
			d["spatial"] = placer.device("solenoid", address, "effect")
		outputs.append(d)
	return outputs


def build_lamp(address: int, placer: Placer) -> dict:
	if address in RELAY_LAMPS:
		phase = "A" if address == 47 else "B"
		d = device("lamp", address, f"solid-state-relay-phase-{phase.lower()}", f"Solid State Relay, Phase {phase}", "control_signal", "unused", provenance(PRELIMINARY, MANUAL, RUNTIME, BOARD_PHOTOS, status="validated"))
		d["wiring"] = {"board": CONTROL_BOARD, "driver_transistor": "Q69", "drive_connection": "CJ13-7", "drive_wire": colour("91")}
		d["physical"] = {"notes": f"No load is fitted. Playfield sheet 3 prints SOLID STATE RELAY on phase {phase} of CJ13-7 and draws nothing behind it, backbox sheet 2 leaves the pin's name blank, and the driver listing, the parts manual and the ROM's single lamps test do not mention it. On the control boards of two machines the plug at J13 has no wire in way 7. The ROM flashes the address in its all lamps test, which drives every output of the board except the bright lights, and never in the scripted play."}
		d["spatial"] = not_applicable("no_physical_device", PRELIMINARY, MANUAL, BOARD_PHOTOS)
		return d
	if address in UNFITTED_LAMPS:
		d = device("lamp", address, f"unfitted-{address}", f"Unfitted Lamp Output {address}", "virtual", "unused", provenance(PRELIMINARY, MANUAL, RUNTIME, status="validated"))
		d["physical"] = {"notes": "Playfield sheet 3 draws this half-wave without a name, backbox sheet 2 leaves its name blank, the driver listing leaves it out and the ROM's single lamps test skips it. The ROM flashes it in its all lamps test, which drives every output of the board except the bright lights."}
		d["spatial"] = not_applicable("no_physical_device", PRELIMINARY, MANUAL)
		return d
	printed = PUBLIC_LAMPS[address]
	_, slug, label, pin, scr, wire, kind = LAMPS[printed]
	bright = kind != "standard"
	d = device("lamp", address, slug, label, "flasher" if bright else "lamp", "used", provenance(MANUAL, PRELIMINARY, RUNTIME, SCRIPT, status="validated"))
	d["aliases"].append({"namespace": "manual.self-test", "value": "%02d" % printed})
	phase = ("D" if address > 48 else "C") if bright else ("B" if address > 48 else "A")
	d["wiring"] = {"board": CONTROL_BOARD, "driver_transistor": scr, "drive_connection": pin, "drive_wire": colour(wire)}
	notes = [LAMP_NOTES.get(address)]
	if bright:
		fuse, output = BRIGHT_FUSES[address]
		notes.append(f"Bright light behind a diode on phase {phase}, one half of a 48 V centre-tapped winding whose centre is grounded, through fuse {fuse} and pin J2-{output} of the fuse board in the backbox. The lamp test names it; the all lamps test leaves it out.")
		if address in BACKBOX_SHEET_PINS:
			notes.append(f"The power distribution sheet prints J2-{BACKBOX_SHEET_PINS[address]} for it; playfield sheet 3 and the fuse board drawing agree on J2-{output}.")
	else:
		notes.append(f"Phase {phase} of its connection.")
	physical = {"part_number": "912" if bright else "555"}
	if printed in (40, 41):
		physical["quantity"] = 2
	physical["notes"] = " ".join(note for note in notes if note)
	if address in BACK_PANEL:
		physical["location"] = "Back panel"
	d["physical"] = physical
	d["provenance"]["source_refs"].append(PARTS)
	if kind == "topbox":
		physical["location"] = "Top box above the backbox"
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
	else:
		d["spatial"] = placer.device("lamp", address, "emitter")
	return d


def build_illumination(placer: Placer) -> tuple[list[dict], dict[str, dict]]:
	spatial, rows = placer.general_illumination()
	ac = {"nominal_voltage_v": 5.9, "voltage_type": "ac"}
	board = "A084-91785-D000 power module, uncontrolled"
	base = "It is on whenever the game is on: no relay, transistor or PinMAME address switches it, so the binding is this record's own."
	return [
		{"aliases": [], "availability": "used", "binding": {"device": 1, "group": "physical.output.gi"}, "id": "gi.playfield", "kind": "gi", "label": "Playfield General Illumination",
		 "physical": {"location": "Playfield", "part_number": "555", "quantity": len(rows),
		  "notes": f"{base} {len(rows)} sockets are placed. The bare boards show the routed hole of every one outside the three target banks and the Bell Tower. The manual shades {GI_PRINTED} circles on Figure IIb: the sockets of the left lane and beside the upper right flipper are drawn there without shading although machines have them, and one shaded circle is not identified. The front circle of the Sword bank is shaded too, but no photograph found shows a socket there. The power sheet prints 32 GI LAMPS for the same two pins without listing them. The power module sheet returns this string on J1-5 and J1-6, but the power distribution sheet marks both pins N/U, so the return pins stay open."},
		 "provenance": provenance(MANUAL, PRELIMINARY, PARTS, REPRODUCTION, OWNER_PHOTOS, BOARD_PHOTOS, status="validated"),
		 "wiring": {"board": board, "power_connection": "PJ1-9, PJ1-11", "power_wire": colour("43"), **ac}, "spatial": spatial},
		{"aliases": [], "availability": "used", "binding": {"device": 2, "group": "physical.output.gi"}, "id": "gi.backbox", "kind": "gi", "label": "Backbox Lamp",
		 "physical": {"location": "Backbox", "quantity": 1, "notes": "One 34 W miser lamp lights the backglass from its own 120 V winding of the transformer. " + base},
		 "provenance": provenance(PRELIMINARY, PARTS, OWNER_PHOTOS, status="validated"), "wiring": {"board": "Power transformer", "nominal_voltage_v": 120, "voltage_type": "ac"},
		 "spatial": not_applicable("cabinet_or_service", PRELIMINARY)},
		{"aliases": [], "availability": "used", "binding": {"device": 4, "group": "physical.output.gi"}, "id": "gi.coin-door", "kind": "gi", "label": "Coin Door Lights",
		 "physical": {"location": "Coin door", "quantity": 2, "notes": base + " The cabinet sheet prints wire 38 at PJ2-6, the power sheet 36."}, "roles": ["cabinet.coin-door"],
		 "provenance": provenance(PRELIMINARY, status="validated"), "wiring": {"board": board, "power_connection": "PJ2-6", "power_wire": colour("38"), "return_connection": "PJ2-4", "return_wire": colour("41"), **ac},
		 "spatial": not_applicable("cabinet_or_service", PRELIMINARY)},
	], rows


def build_mechanisms(ids: dict[tuple[str, int], str]) -> list[dict]:
	s = lambda *numbers: [ids["switch", n] for n in numbers]  # noqa: E731
	c = lambda *numbers: [ids["solenoid", n] for n in numbers]  # noqa: E731
	proven = provenance(MANUAL, PARTS, SCRIPT, RUNTIME, status="observed")
	rows = [
		("trough", "Outhole and Ball Trough", "kicker", c(14, 12), s(8, 46, 47, 48), "AH01-00027-0000",
		 "Balls rest on 46, 47 and 48, the last of these in front of the eject. 12 serves the ball at 48 to the shooter lane and the others roll down. A drained ball closes 8 and 14 kicks it into the trough. The manual supplies four balls for three trough positions; the fourth waits in the outhole. The ROM serves the next ball about as soon as 46-48 are closed again."),
		("ball-savers", "Ball Saver Lanes", "gate", c(18, 20), s(5, 7, 12, 13), None,
		 "Each return lane is an outlane until its coil turns a gate against a spring-steel guide, which sends the ball to the flipper. The lower cabinet button of a side (5 left, 7 right) fires its gate, 20 left and 18 right. That lasted about 1.6 seconds in the harness; the manual sets 1.50 seconds at first, adjustable, and shortens it after a number of manual uses. While the lane's lights flash, the Auto Saver fires the gate from the rollovers (12, 13). In single-ball play it is on from the start of each ball until the score passes an adjustable limit, 200,000 from the factory; in multi-ball play only if MULTI-BALL SAVERS is set, which the factory leaves off. After the limit, completed Shield targets earn the left lane one save and completed Dust targets the right one. A spring opens the lane again. After a tilt the buttons do nothing."),
		("left-lair", "Left Dragon's Lair", "kicker", c(8), s(23), "AH06-00045-0000",
		 "A ball rolls against the kicker and closes 23; 8 throws it up into a wire ramp that turns round and drops it at the left. It collects the Dragon's Flame. If the left teleport holds a ball, 10 releases that ball first."),
		("right-lair", "Right Dragon's Lair", "kicker", c(9), s(24), "A360-00235-0000",
		 "A ball rolls against the kicker and closes 24; 9 throws it up into a wire ramp. It collects the Dragon's Flame. If the right teleport holds a ball, 11 releases that ball first."),
		("left-teleport", "Left Teleport", "other", c(10), s(31, 32), "A365-00374-0100",
		 "A square block with a round opening in its face stands above the playfield. A ball that rolls into the opening is trapped, and the block drops with it until its flat top is level with the playfield, so later balls roll over it. 31 closes with the lowered block and 32 with the trapped ball. The ROM then serves another ball. After a pulse of 10 the block stands up again, the ball is free and both contacts are open. If 31 stays closed the ROM repeats the pulse about every 0.7 seconds. With Shield completed, the capture relights it. At the end of a game the RETAIN BALLS setting decides whether a held ball stays: the factory setting keeps one ball and ejects the other."),
		("right-teleport", "Right Teleport", "other", c(11), s(39, 40), "A365-00374-0100",
		 "The same assembly at the right: 39 closes with the block and 40 with the ball, and 11 frees the ball. With Dust completed, the capture relights it. The lowered block also lowers the ramp to the Bell Tower, and the raised block lifts that ramp again. No output of its own moves the ramp."),
		("bell-tower", "Bell Tower Drop Targets", "drop_target_bank", c(7), s(33, 34, 35, 43), "AH06-00042-0000",
		 "Three drop targets stand one behind the other on a raised playfield at the upper right, with a gate (43) behind them. The ramp that leads up is down only while a ball sits in the right teleport. The ROM scores the targets, 10,000, 25,000 and 50,000, whether or not the teleport holds a ball; only the ramp keeps other balls away. The gate scores 100,000 and, after the targets, qualifies the Million Shot, but scored nothing in the harness without a capture. Extra Life is qualified and collected by the third target and the gate on ball 1, the second and third target on ball 2 and the first and second target on ball 3, within a time limit; a player who earned one keeps the same requirement on the next ball. 7 resets the bank at the next ball."),
		("back-panel-ramp", "Inclined Lane and Back Panel Ramp", "other", [], s(36, 37, 38, 42, 41), "AH06-00048-0000",
		 "The plunged ball, or a later shot, climbs the inclined lane at the upper left over 36 and 37 and passes the entrance gate (38) in the back panel. A ball plunged from the shooter lane that makes 38 and rolls back down scores the 100,000 skill shot; the award belongs to the plunge only. A ball that goes on round the plastic ramp behind the panel leaves through the exit gate (42) into the left lair's wire ramp and past 41 to the playfield. In play, the closing of 42 raises the Dungeon Level by one step; going through off the plunger does not. The in-play ramp also ejects a ball held in a teleport, or both balls when three-ball play is qualified: that takes one capture in each teleport the first time and more alternating captures every later time. The Million Shot starts at the Bell Tower gate (43): within three seconds, by the manual, the ball must pass 38 and 42 for 1,000,000. The ROM pays when 42 closes. In the harness the gate opened the shot only once the three targets were down. With the Extra Life award shown at the same gate, 42 still paid 5.2 seconds after 43 and no longer 6.2 seconds after it."),
		("flippers", "Flippers", "other", c(19, 46, 48), s(82, 84), None,
		 "Two lower flippers and one upper right flipper. 19 gives all three their ground and drops at the tilt and at the end of the game. The upper right flipper gets its ground through a contact on the lower right one, so a full stroke of the button raises both, the lower one first."),
	]
	result = []
	for slug, label, kind, actuators, sensors, part, behavior in rows:
		item = {"id": f"mechanism.{slug}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": json.loads(json.dumps(proven))}
		if part:
			item["assembly_part_number"] = part
		result.append(item)
	return result


def excerpt(name: str, locator: str, *, data: bytes | None = None, derivation: str | None = None, method: str = "manual", transcribed_by: str = "curator, checked against the rendered page") -> dict:
	path = f"{EXCERPT_DIR}/{name}.md"
	result = {"id": f"excerpt.dungeons-dragons.{name}", "locator": locator, "method": method, "path": path, "reviewed": True,
		"sha256": hashlib.sha256(data).hexdigest() if data is not None else file_sha256(ROOT / path), "transcribed_by": transcribed_by}
	if derivation:
		image = f"{EXCERPT_DIR}/{name}.webp"
		result.update({"image": image, "image_sha256": file_sha256(ROOT / image), "image_derivation": derivation})
	return result


def build_sources(placer: Placer, table_excerpt: bytes) -> list[dict]:
	geometry, photo = placer.geometry, placer.photo
	manual = lambda source_id, name, sha256, locator, excerpts: {  # noqa: E731
		"id": source_id, "kind": "manual", "uri": "https://www.ipdb.org/files/743/" + name, "source_id": "743", "sha256": sha256, "original_filename": name, "acquired_at": "2026-12-23T12:00:00Z",
		"locator": locator, "license": "NOASSERTION", "attribution": "Bally Midway Mfg. Co.; Internet Pinball Database", "excerpts": excerpts}
	crop = lambda page, box, size, quality: f"300 dpi render of {PRELIMINARY_FILE} page {page} (pdftoppm, 2550x3300, SHA-256 in the callout seed), pixels {box}, grayscale, resized to {size} with Pillow 12.3.0 LANCZOS, WebP quality {quality}"  # noqa: E731
	return [
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
		 "locator": "src/wpc/by6803games.c:19-26 (dispBy104) and 285-296 (Dungeons & Dragons); src/wpc/by6803.c (switch, solenoid and lamp publication); src/wpc/by35snd.c:912 and 971 (Sounds Deluxe diagnostic)",
		 "license": "BSD-3-Clause", "attribution": "PinMAME contributors", "excerpts": [excerpt("pinmame-source", "by6803games.c display layout and game block; by35snd.c sound diagnostic")]},
		{"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=743", "source_id": "743", "sha256": IPDB_SHA256, "acquired_at": "2026-12-23T12:00:00Z",
		 "locator": "Machine page 743, retained from https://web.archive.org/web/20250116052400id_/https://www.ipdb.org/machine.cgi?id=743", "license": "NOASSERTION", "attribution": "Internet Pinball Database",
		 "excerpts": [excerpt("ipdb-identity", "Identity, production and notable features", transcribed_by="curator, copied from the retained page")]},
		manual(MANUAL, OPERATING_FILE, OPERATING_SHA256, "Operating manual 0H06-00300-0100, 90 pages: PDF pages 5 (balls), 10-12 (registers), 16-17 (switch, solenoid and lamp tables, Figures IIa and IIb), 22-28 (rules), 86 (fuse board M051-00114-A212) and 87-88 (driver listing M051-00H06-A012)", [
			excerpt("solenoid-tables", "PDF page 16 (printed 1-10): solenoid table; PDF pages 87-88: solenoid driver locations; preliminary manual PDF page 43 (printed 2-2): solenoid wiring"),
			excerpt("lamp-tables", "PDF page 17 (printed 1-11): feature lites table; PDF pages 86-88: fuse board and lamp driver locations; preliminary manual PDF pages 45 and 47 (printed 2-4 and 2-6): lamp and fuse wiring"),
			excerpt("rules", "PDF pages 5, 10-12 and 22-28: balls, registers and rules, condensed"),
		]),
		manual(PRELIMINARY, PRELIMINARY_FILE, PRELIMINARY_SHA256, "Preliminary operating manual with paginated schematics, 73 pages: PDF pages 25-26 (Figures IIa and IIb), 42 (cabinet), 43-45 (playfield sheets 1-3), 46-48 (backbox sheets) and 52 (power module)", [
			excerpt("switch-tables", "PDF pages 42 and 44 (printed 2-1 and 2-3): cabinet and playfield switches; operating manual PDF page 16 (printed 1-10): switch table"),
			excerpt("power-and-illumination", "PDF pages 42, 46 and 52: general illumination, power distribution and fuse board"),
			excerpt("switch-and-coil-locations", "PDF page 25, Figure IIa", derivation=crop(25, "60,170 to 1130,2320", "770x1548", 40)),
			excerpt("lamp-locations", "PDF page 26, Figure IIb", derivation=crop(26, "150,120 to 1260,2320", "799x1584", 50)),
		]),
		manual(PARTS, PARTS_FILE, PARTS_SHA256, "Parts manual 0H06-00300-0200, 60 pages: PDF pages 10-12 (back cabinet), 14-24 (playfield), 40-48 (ball savers, multi-ball kicker, drop targets), 54-55 (teleport) and 56-58 (sockets and spares)", [
			excerpt("assemblies", "PDF pages 10-24, 40-48 and 54-58: assemblies, condensed")]),
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/extracted-vpxtool/script.vbs", "sha256": geometry["script_sha256"], "known_working": True, "acquired_at": "2026-12-24T00:00:00Z",
		 "locator": f"Script of {TABLE_FILE}: domes and topper 216-223, lamp mapping 337, trough 339-347, keys 591-655, solenoid callbacks 667-684, kickers and teleports 859-1007, ball savers 1016-1034, switch handlers 1051-1190",
		 "license": "NOASSERTION", "attribution": "RobbyKingPin and the authors credited in the script", "excerpts": [excerpt("runtime-bindings", "Solenoid, switch, lamp and trough bindings", transcribed_by="curator, read in the extracted script")]},
		{"id": CORPUS_SCRIPT, "kind": "vpx_script", "uri": CORPUS_URI, "revision": CORPUS_REVISION, "sha256": CORPUS_SHA256, "known_working": True,
		 "locator": "vpxtable_scripts: version 2.3.1 of the same table; solenoid callbacks 507-533", "license": "NOASSERTION", "attribution": "Authors credited in the script and repository contributors"},
		{"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/bally/{SLUG}/source/{TABLE_FILE}", "original_filename": TABLE_FILE, "sha256": geometry["table_sha256"], "known_working": True, "acquired_at": "2026-12-24T00:00:00Z",
		 "locator": f"Version 2.4, https://vpuniverse.com/files/file/26242-dungeons-and-dragons-bally-1987/; vpxtool git:v0.33.3 extraction, manifest {geometry['extraction_manifest_sha256']}. Playfield bounds 0,0 to {geometry['bounds']['right']:g},{geometry['bounds']['bottom']:g}. The objects used are frozen in {GEOMETRY_SEED.relative_to(ROOT).as_posix()}.",
		 "license": "NOASSERTION", "attribution": "RobbyKingPin", "excerpts": [excerpt("vpx-table", "Object positions", data=table_excerpt, method="mixed", transcribed_by="tools/curate_dungeons_dragons.py from the frozen geometry seed")]},
		{"id": REPRODUCTION, "kind": "human_review", "uri": "https://classicplayfields.com/wp-content/uploads/2022/10/dungeons01.jpg", "original_filename": "dungeons01.jpg", "sha256": photo["image"]["sha256"], "acquired_at": "2026-12-24T00:00:00Z",
		 "locator": f"Bare reproduction playfield of https://classicplayfields.com/shop/pinball-playfields/dungeons/; hole, insert and slot pixels in {PHOTO_SEED.relative_to(ROOT).as_posix()}", "license": "NOASSERTION", "attribution": "Classic Playfield Reproductions",
		 "excerpts": [excerpt("playfield-photographs", "What the reproduction playfield and the owners' photographs show", transcribed_by="curator, read on enlargements of the photographs")]},
		{"id": OWNER_PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/official-dungeons-and-dragons-dd-club-all-welcome", "sha256": photo["photographs"]["pinside-photos"], "acquired_at": "2026-12-24T00:00:00Z",
		 "locator": f"Photographs of posts 1221828, 6811854, 6819810, 6906288 and 8237716; the hash is that of manifest.json beside the retained copies in external:pinmame-review-artifacts/{SLUG}/pinside-photos", "license": "NOASSERTION", "attribution": "Pinside members"},
		{"id": BOARD_PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/dungeons-and-dragons-rebuild", "sha256": photo["photographs"]["board-photographs-2026-12-25"], "acquired_at": "2026-12-25T00:00:00Z",
		 "locator": f"Two factory playfields (post 1714471 and topic bally-midway-dungens-and-dragons-pinball-machine-playfield-w), the undersides, Bell Tower and control boards of Pinside ads 94171, 145827, 194774, 221033 and 226561, and posts 7500212 and 8237716; the hash is that of manifest.json beside the retained copies in external:pinmame-review-artifacts/{SLUG}/board-photographs-2026-12-25, whose README.md names the source of each file", "license": "NOASSERTION", "attribution": "Pinside members"},
		{"id": REGISTER, "kind": "human_review", "uri": f"internal:{register.SEED.relative_to(ROOT).as_posix()}", "sha256": file_sha256(register.SEED), "acquired_at": "2026-12-25T00:00:00Z",
		 "locator": "Pixel readings of the boards, the undersides, the Bell Tower playfields and Figure IIa with their controls; the raw readings are retained outside the repository", "license": "MIT", "attribution": "This repository"},
		{"id": CALLOUTS, "kind": "human_review", "uri": f"internal:{CALLOUT_SEED.relative_to(ROOT).as_posix()}", "sha256": file_sha256(CALLOUT_SEED), "acquired_at": "2026-12-24T00:00:00Z",
		 "locator": "Independent readings of Figures IIa and IIb with their control fits; renders, reads and overlays are retained outside the repository", "license": "MIT", "attribution": "This repository"},
		{"id": RUNTIME, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY}", "revision": PINMAME_REVISION, "sha256": file_sha256(ROOT / RUNTIME_SUMMARY), "acquired_at": "2026-12-24T00:00:00Z",
		 "locator": "Pinned LibPinMAME harness runs from empty NVRAM: the ROM's lamp, coil and switch tests paired with the names, transistors and connector pins it displays, and scripted games covering the playfield, the lairs, the teleports, the savers, the back panel ramp and the end of a game. Raw runs and scenario hashes are listed in the summary.",
		 "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
	]


def build_definition(placer: Placer, table_excerpt: bytes) -> tuple[dict, dict]:
	inputs = build_inputs(placer)
	illumination, gi_rows = build_illumination(placer)
	lamps = [build_lamp(address, placer) for address in sorted({*PUBLIC_LAMPS, *UNFITTED_LAMPS, *RELAY_LAMPS})]
	outputs = build_solenoids(placer) + lamps + illumination
	expected = set(placer.geometry["bindings"]) | set(placer.callouts["measurements"])
	replaced = {pid.rsplit(".", 1)[0].removeprefix("placement.") for pid in placer.callouts["measurements"]}
	if placer.used != expected - replaced:
		raise ValueError(f"the seeds and the definition disagree: {sorted(placer.used ^ (expected - replaced))}")
	ids = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d["id"] for d in inputs + outputs}
	definition = {
		"conflicts": [],
		"controller": {"inversion_applied_by_emulator": True, "platform": "pinmame.by6803"},
		"coverage": {
			"dimensions": {
				"address_enumeration": "validated", "catalog_identity": "validated", "display_inventory": "validated", "mechanisms": "observed", "physical_wiring": "validated",
				"recreation_knowledge": "observed", "semantic_naming": "validated", "spatial_placement": "observed", "variant_coverage": "validated",
			},
			"missing": ["spatial_placement"], "status": "partial",
		},
		"displays": [{
			"controller_index": index, "id": f"display.{index + 1}", "kind": "segment", "label": label, "physical_location": "cabinet_or_service", "provenance": provenance(CORE, RUNTIME, PARTS, status="validated"),
			"segment_start": start, "spatial": not_applicable("cabinet_or_service", CORE, PARTS), "width": width,
		} for index, (label, start, width) in enumerate(DISPLAYS)],
		"drivers": [{"id": "dungdrag", "description": "Dungeons & Dragons", "year": "1987", "manufacturer": "Bally", "flags": 0, "physical_compatibility": "identical"}],
		"format": "pinmame-machine-definition",
		"inputs": inputs,
		"knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "partial"},
		"machine": {"id": MACHINE_ID, "ipdb_id": 743, "kind": "physical_pinball", "manufacturer": "Bally", "model_number": "0H06", "name": "Dungeons & Dragons", "opdb_id": "G4JBP-MJ6jr", "year": 1987},
		"mechanisms": build_mechanisms(ids),
		"outputs": outputs,
		"relationships": [
			{"id": f"relationship.enable-gates-{side}", "kind": "relay_gated", "source": ids["solenoid", 19], "destination": ids["solenoid", number], "provenance": provenance(PRELIMINARY, RUNTIME, status="observed")}
			for side, number in (("right-flippers", 46), ("left-flipper", 48))
		],
		"schema_version": 2,
		"sources": build_sources(placer, table_excerpt),
	}
	decisions = drawing_callouts.apply_to_definition(definition, placer.callouts, CALLOUTS)
	measured = apply_register(definition, placer, gi_rows)
	return definition, {"decisions": decisions, "gi": gi_rows, "register": measured}


def render_json(document: dict) -> bytes:
	return (json.dumps(document, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def render_table_excerpt(geometry: dict) -> bytes:
	users: dict[str, list[str]] = {}
	for key, names in geometry["bindings"].items():
		for name in names:
			users.setdefault(name, []).append(key)
	order = lambda key: (key.split(".")[0], int(key.split(".")[1]))  # noqa: E731
	lines = [
		"# Dungeons & Dragons - table geometry", "",
		f"Objects of `{TABLE_FILE}` (SHA-256 `{geometry['table_sha256']}`), frozen in `{GEOMETRY_SEED.relative_to(ROOT).as_posix()}`. Normalized: x = raw x / {geometry['bounds']['right']:g}, y = raw y / {geometry['bounds']['bottom']:g}, rounded to six places.", "",
		"| Object | Devices | Raw x | Raw y | x | y |", "|---|---|---:|---:|---:|---:|",
	]
	for name, item in sorted(geometry["objects"].items()):
		role = ", ".join(sorted(users.get(name, []), key=order)) or ("general illumination light" if name in geometry["gi_lights"] else "control")
		lines.append(f"| {name} | {role} | {item['raw_x']:.4f} | {item['raw_y']:.4f} | {item['x']:.6f} | {item['y']:.6f} |")
	return ("\n".join(lines) + "\n").encode("utf-8")


def build_report(definition: dict, definition_bytes: bytes, placer: Placer, results: dict) -> dict:
	statuses: dict[str, int] = {}
	reasons: dict[str, int] = {}
	open_items = []
	for d in definition["inputs"] + definition["outputs"]:
		spatial = d["spatial"]
		if spatial["status"] == "not_applicable":
			reasons[spatial["reason"]] = reasons.get(spatial["reason"], 0) + 1
			continue
		for placement in spatial["placements"]:
			status = placement["provenance"]["status"]
			statuses[status] = statuses.get(status, 0) + 1
			if status != "validated":
				open_items.append(placement["id"])
	seed_path = CALLOUT_SEED.relative_to(ROOT).as_posix()
	return {
		"coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
		"coverage": {"missing": definition["coverage"]["missing"], "status": definition["coverage"]["status"]},
		"definition_sha256": hashlib.sha256(definition_bytes).hexdigest(),
		"drawing_callouts": drawing_callouts.summary(placer.callouts, results["decisions"], seed_path, file_sha256(CALLOUT_SEED)),
		"format": "pinmame-spatial-blockers",
		"general_illumination": {"printed_count": GI_PRINTED, "placed": len(results["gi"]), "sockets": results["gi"]},
		"machine_id": MACHINE_ID,
		"not_applicable_counts": dict(sorted(reasons.items())),
		"photograph_fit": {
			"seed": PHOTO_SEED.relative_to(ROOT).as_posix(), "seed_sha256": file_sha256(PHOTO_SEED), "image": placer.photo["image"], "controls": len(placer.controls), "largest_leave_one_out": round(placer.photo_error, 4),
			"limit": placer.photo["limit"], "checks": placer.photo_checks,
		},
		"photo_register": {"seed": register.SEED.relative_to(ROOT).as_posix(), "seed_sha256": file_sha256(register.SEED), **register.report(placer.register, results["register"])},
		"placement_status_counts": dict(sorted(statuses.items())),
		"projection_disclosures": [
			{"class": "slingshot wall centre: the kicker arm works through it", "devices": ["solenoid.left-slingshot", "solenoid.right-slingshot"]},
			{"class": "opening of the board or table kicker at the ball the coil moves; the coil sits below or beside it", "devices": ["solenoid.left-lair-kicker", "solenoid.left-teleport", "solenoid.outhole-kicker", "solenoid.right-lair-kicker", "solenoid.right-teleport", "solenoid.trough-eject"]},
			{"class": "inner end of the oval opening through which the contact reaches the rubber", "devices": ["switch.left-slingshot", "switch.right-slingshot"]},
			{"class": "middle target of the bank its coil resets", "devices": ["solenoid.drop-target-reset"]},
			{"class": "pivot hole of the saver gate; the coil sits beside it", "devices": ["solenoid.left-ball-saver", "solenoid.right-ball-saver"]},
			{"class": "flipper pivot; the coil sits beside it", "devices": ["solenoid.left-flipper", "solenoid.right-flippers"]},
			{"class": "middle of the coil on the undersides, below the board", "devices": ["solenoid.knocker"]},
			{"class": "middle of the gate's bracket", "devices": ["switch.million-gate"]},
			{"class": "bulb circle on Figure IIa, measured", "devices": ["lamp.shield-flash"]},
			{"class": "insert, dome or bulb light of the table; the drawing confirms the numbered insert or bulb", "devices": sorted(d["id"] for d in definition["outputs"] if d["id"].startswith("lamp.") and d["id"] != "lamp.shield-flash" and d["spatial"]["status"] != "not_applicable")},
		],
		"promotion_decision": "Not promotable: spatial placement is open. The gates 38 and 42 hang behind the upright back panel and 41 hangs at the left teleport; the table alone places them. Two photographs of one machine from different directions, taken from above or behind the panel, that show each gate's wire and at least twelve identifiable points of the playfield would settle 38 and 42, and one plan view of a machine with its left gate fitted would settle 41. The front lamp of the Sword bank is shaded on Figure IIb, but no photograph found shows its socket; an unobstructed view of that bank from above would settle it. The rear lamp of the Bell Tower is measured on the drawing and the table alone: the controls of the two photographs that show its hole predict one another within 0.021, more than the limit of 0.02, so a sharper plan view of a Bell Tower playfield would settle it.",
		"open_placements": sorted(open_items),
		"source_hashes": {
			"extraction_manifest_sha256": placer.geometry["extraction_manifest_sha256"], "geometry_seed_sha256": file_sha256(GEOMETRY_SEED), "operating_manual_sha256": OPERATING_SHA256,
			"preliminary_manual_sha256": PRELIMINARY_SHA256, "vpx_table_sha256": placer.geometry["table_sha256"],
		},
		"transformation": placer.geometry["transformation"],
		"version": 1,
	}


def render_report_md(report: dict) -> bytes:
	drawing, photo, gi = report["drawing_callouts"], report["photograph_fit"], report["general_illumination"]
	lines = [
		"# Dungeons & Dragons spatial report", "",
		f"Machine `{MACHINE_ID}`, coverage `{report['coverage']['status']}`, missing {', '.join('`' + m + '`' for m in report['coverage']['missing'])}.", "",
		f"Most coordinates come from the v2.4 table (SHA-256 `{report['source_hashes']['vpx_table_sha256']}`), whose objects are listed in `{EXCERPT_DIR}/vpx-table.md`. {len(report['photo_register']['measured_positions'])} positions are measured on bare boards, undersides and Figure IIa instead (`{report['photo_register']['seed']}`), where the table has no object, a wrong one or one no other source shows. Two sources check the table's: the manual's location drawings (`{drawing['seed']}`) and a photograph of a bare reproduction playfield (`{photo['seed']}`).", "",
		"Placements: " + ", ".join(f"{v} {k}" for k, v in report["placement_status_counts"].items()) + ". Not applicable: " + ", ".join(f"{v} {k}" for k, v in report["not_applicable_counts"].items()) + ".", "",
		"## Drawings", "", f"{drawing['rule']} The limit is {drawing['limit']}. {drawing['validated']} of {drawing['checked']} checked placements agree.", "",
		"| Page | Controls | Largest control error | Pairs |", "|---|---:|---:|---:|",
	]
	lines += [f"| {page['locator']} | {page['controls']} | {page['control_loo_max']} | {page['callout_pairs']} |" for page in drawing["pages"].values()]
	lines += ["", "Checked and not confirmed: " + ", ".join(f"`{pid}` ({item.get('control_offset')} by the controls, {item.get('callout_offset')} by the other callouts)" for pid, item in drawing["not_validated"].items()) + ".", "",
		"A square stands beside its coil rather than on it, so the numbers of 5, 7 and 8 confirm nothing. The reproduction playfield confirms 5 and 6, the drawn target slots 7 and the kicker's slot 8.", "",
		"The number 38 stands over the upper rollover slot of the inclined lane. That slot lies 0.0005 from the table's 37, and the rules put 38 beyond both rollovers, so the number confirms neither. The drawn slot confirms 37; 38 stays open.", "",
		"Figure IIa's squares 16 to 19 do not follow the solenoid table's numbers, so they check nothing.", "",
		"## Reproduction playfield against the table", "", f"{photo['controls']} controls fit the photograph to the table; the largest leave-one-out error is {photo['largest_leave_one_out']}. A placement agrees within {photo['limit']}. A feature outside the outline of the controls is extrapolated: its offset is printed, but it validates nothing. The openings that it cannot settle are measured in the next section.", "",
		"| Placement | Feature | Offset | Agrees | Inside the controls |", "|---|---|---:|---|---|"]
	lines += [f"| `{pid}` | {item['feature'].replace('-', ' ')} | {item['offset']} | {'yes' if item['agrees'] else 'no'} | {'yes' if item['enclosed'] else 'no'} |" for pid, item in sorted(photo["checks"].items())]
	boards = report["photo_register"]
	pages = [f"{key} ({page['controls']} controls, leave-one-out error at most {page['leave_one_out_max']})" for key, page in boards["pages"].items() if page.get("controls")]
	lines += ["", "## Boards, undersides and Figure IIa", "",
		f"`{boards['seed']}` holds pixel readings of three bare boards, two undersides, two photographs of the Bell Tower playfield and Figure IIa, and `tools/dungeons_dragons_register.py` checks every position against them with a limit of {boards['limit']}. The table's playfield picture is the frame: points of the printed artwork fit the boards to it, and the undersides, the drawing and the Bell Tower are fitted by parts that the boards and the table place. The pages are {', '.join(pages)}. No two pages differ by more than {boards['worst_page_offset']} on any position. {len(boards['measured_positions'])} positions are measured and {len(boards['confirmed_table_positions'])} confirm the table's coordinate.", "",
		"These lie outside the controls of a photograph and are accepted by the extrapolation rule of `docs/SPATIAL.md`:", ""]
	lines += [f"- `{name}`: {text}." for name, text in boards["extrapolated"].items()]
	lines += ["", "Two holes near the front corners, measured by the same rule, are controls of the undersides:", ""]
	lines += [f"- `{name}` {text}." for name, text in boards["landmarks"].items()]
	lines += ["", "These parts are drawn on Figure IIa inside its controls, and a table object agrees:", "", "| Placement | Drawn at x | y | Table object | Offset |", "|---|---:|---:|---|---:|"]
	lines += [f"| `{name}` | {item['x']} | {item['y']} | {'its own' if item['object'] == name else item['object']} | {item['offset']} |" for name, item in boards["drawn"].items()]
	lines += ["", "## General illumination", "", f"{gi['placed']} sockets are placed. The manual shades {gi['printed_count']} circles on Figure IIb; it draws the sockets of the left lane and beside the upper right flipper without shading, and one shaded circle is not identified. A socket is validated when at least two sources agree and either their controls enclose it or the extrapolation rule accepts it.", "", "| Socket | x | y | Position from | Checked by | Offset | Inside the controls | Status |", "|---|---:|---:|---|---|---:|---|---|"]
	lines += [f"| {GI_LABELS[name]} | {row['x']} | {row['y']} | {row['method']} | {row['check']} | {'' if row['offset'] is None else row['offset']} | {'yes' if row['enclosed'] else 'no'} | {row['status']} |" for name, row in gi["sockets"].items()]
	lines += ["", "## Projections", ""]
	lines += [f"- {item['class']}: {', '.join('`' + d + '`' for d in item['devices'])}" for item in report["projection_disclosures"]]
	lines += ["", "## Open placements", "", ", ".join(f"`{pid}`" for pid in report["open_placements"]) + ".", "", "## Decision", "", report["promotion_decision"], ""]
	return "\n".join(lines).encode("utf-8")


def artifacts() -> dict[Path, bytes]:
	placer = Placer()
	table_excerpt = render_table_excerpt(placer.geometry)
	definition, results = build_definition(placer, table_excerpt)
	definition_bytes = render_json(definition)
	report = build_report(definition, definition_bytes, placer, results)
	return {TABLE_EXCERPT: table_excerpt, PARTIAL_PATH: definition_bytes, KNOWLEDGE_PATH: KNOWLEDGE_SEED.read_bytes(), REPORT_JSON: render_json(report), REPORT_MD: render_report_md(report)}


def geometry_object(extraction: Path, name: str, bounds: dict) -> dict:
	"""The seed record of one extracted table object."""
	from pinmame_game_defs.spatial import _item_point
	kind = name.split(".", 1)[0]
	file = f"gameitems/{name}.json"
	path = extraction / file
	x, y, method = _item_point(kind, json.loads(path.read_text(encoding="utf-8"))[kind])[:3]
	return {"file": file, "file_sha256": file_sha256(path), "method": method, "raw_x": round(x, 4), "raw_y": round(y, 4), "x": round(x / bounds["right"], 6), "y": round(y / bounds["bottom"], 6)}


def verify_evidence(vpx: Path | None, manuals: Path | None, review: Path | None) -> list[str]:
	"""Rebuild the seeds' facts from the retained files; a root that is None is skipped."""
	placer = Placer()
	geometry, photo = placer.geometry, placer.photo
	done = []
	if vpx:
		home = vpx / "bally" / SLUG
		extraction = home / "extracted-vpxtool"
		if file_sha256(home / "source" / TABLE_FILE) != geometry["table_sha256"] or file_sha256(extraction / "script.vbs") != geometry["script_sha256"]:
			raise ValueError("the retained table or its script changed")
		if check_manifest(extraction, "dungdrag") != geometry["extraction_manifest_sha256"]:
			raise ValueError("the extraction differs from its manifest")
		data = json.loads((extraction / "gamedata.json").read_text(encoding="utf-8"))
		if geometry["bounds"] != {side: data[side] for side in ("left", "top", "right", "bottom")}:
			raise ValueError("the table bounds differ from the seed")
		rebuilt = {name: geometry_object(extraction, name, geometry["bounds"]) for name in geometry["objects"]}
		if rebuilt != geometry["objects"]:
			raise ValueError(f"table objects differ from the seed: {sorted(n for n in rebuilt if rebuilt[n] != geometry['objects'][n])}")
		lights = {name: json.loads((extraction / "gameitems" / f"{name}.json").read_text(encoding="utf-8"))["Light"]["timer_interval"] for key, names in geometry["bindings"].items() if key.startswith("lamp.") for name in names if name.startswith("Light.")}
		wrong = [name for key, names in geometry["bindings"].items() if key.startswith("lamp.") for name in names if name in lights and lights[name] != int(key.split(".")[1])]
		if wrong:
			raise ValueError(f"lights whose timer interval names another lamp: {wrong}")
		done.append(f"{len(rebuilt)} table objects")
	if manuals:
		home = manuals / "by-machine" / MACHINE_ID
		for name, sha256 in ((f"ipdb/{OPERATING_FILE}", OPERATING_SHA256), (f"ipdb/{PRELIMINARY_FILE}", PRELIMINARY_SHA256), (f"ipdb/{PARTS_FILE}", PARTS_SHA256), ("ipdb-743.html", IPDB_SHA256)):
			if file_sha256(home / name) != sha256:
				raise ValueError(f"retained manual changed: {name}")
		done.append("4 manual files")
	if manuals or review:
		done.append(f"{drawing_callouts.verify_retained(placer.callouts, ROOT, manuals, review)} drawing files")
	if review:
		home = review / SLUG
		if file_sha256(home / "cpr-playfield" / "dungeons01.jpg") != photo["image"]["sha256"]:
			raise ValueError("the reproduction playfield photograph changed")
		for name, sha256 in photo["photographs"].items():
			if check_manifest(home / name, "dungdrag") != sha256:
				raise ValueError(f"retained photographs differ from their manifest: {name}")
		import dungeons_dragons_runtime_summary as runtime
		if runtime.render(runtime.build(home / "harness")).encode("utf-8") != (ROOT / RUNTIME_SUMMARY).read_bytes():
			raise ValueError("the runtime summary differs from the retained runs")
		done.append("photographs and harness runs")
	return done


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true", help="refuse drift and write nothing")
	parser.add_argument("--verify-evidence", action="store_true", help="also compare the seeds with the retained evidence; writes nothing")
	args = parser.parse_args()
	if AUTHOR_READY_PATH.exists():
		raise SystemExit("Refusing to run: an author-ready Dungeons & Dragons definition exists")
	outputs = artifacts()
	if args.check or args.verify_evidence:
		drift = [path for path, data in outputs.items() if not path.is_file() or path.read_bytes() != data]
		if drift:
			raise SystemExit("Dungeons & Dragons artifact drift: " + ", ".join(p.relative_to(ROOT).as_posix() for p in drift))
		print("Dungeons & Dragons artifacts are current")
		if args.verify_evidence:
			names = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")
			roots = [Path(os.environ[name]) if os.environ.get(name) else None for name in names]
			if not any(roots):
				raise SystemExit("--verify-evidence needs at least one of " + ", ".join(names))
			print("Verified: " + ", ".join(verify_evidence(*roots)))
			skipped = [name for name, root in zip(names, roots) if root is None]
			if skipped:
				print("Skipped, not set: " + ", ".join(skipped))
		return 0
	for path, data in outputs.items():
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_bytes(data)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

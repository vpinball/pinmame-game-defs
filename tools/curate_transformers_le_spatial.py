#!/usr/bin/env python3
"""Build the Transformers Limited Edition definition: the shared inventory plus a position for every playfield device.

No table of the Limited Edition exists. Its positions are measured on its own evidence: a scan of its bare playfield, its factory
drawings, and photographs by owners. The retained Pro table serves as a ruler only: the scan and the drawings are fitted to the
table objects of the holes, inserts and flippers that both editions share, and every such fit is checked by the objects left out.
Four seeds hold the reads:

- ``-sockets.json``: the board scan, the drawing of the playfield bottom and the lighting diagram (``tools/lamp_sockets.py``);
- ``-cameras.json``: photographs of parts above the playfield, with cameras fitted to artwork that the scan shows
  (``tools/photo_cameras.py``);
- ``-callouts.json``: the callouts of the three factory location drawings (``tools/drawing_callouts.py``), the parts read on the
  drawing of the ramps and assemblies, the openings of the mini-playfield and the bulb holes of the back panel;
- ``-photographs.json``: the back panel and the flasher caps of the slingshots on photographs of four machines, fitted with several lenses
  (``tools/transformers_le_photographs.py``).

The coils and the launcher under the playfield are also measured on photographs of a Pro's underside, whose board and assemblies there
are the same (``tools/transformers_pro_underside.py``).

``PLACES`` says how each device is placed. A placement that no callout beside its part confirms needs an entry in ``OTHER_CHECKS``.

    python tools/curate_transformers_le_spatial.py --regenerate | --check | --verify-retained
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import curate_transformers_pro_spatial as pro  # noqa: E402
import drawing_callouts  # noqa: E402
import lamp_sockets  # noqa: E402
import photo_cameras  # noqa: E402
import transformers_le_photographs as photographs  # noqa: E402
import transformers_pro_underside as underside  # noqa: E402
from curate_transformers import CORE_SOURCE, LE_KNOWLEDGE, MANUAL_SOURCE, REVIEW_SOURCE, build  # noqa: E402
from curate_transformers_pro_spatial import _load, _locate, _not_applicable, _note, _replace_once  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes  # noqa: E402
from playfield_register import distance, homography, hull, inside, project  # noqa: E402

MACHINE_ID = "stern.transformers-limited-edition.2011"
SLUG = "transformers-limited-edition-2011"
SEEDS = ROOT / "tools/seeds/stern"
CALLOUT_SEED_PATH = SEEDS / f"{SLUG}-callouts.json"
CAMERA_SEED_PATH = SEEDS / f"{SLUG}-cameras.json"
SOCKET_SEED_PATH = SEEDS / f"{SLUG}-sockets.json"
PHOTOGRAPH_SEED_PATH = ROOT / photographs.SEED
DEFINITION_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
STALE_AUTHOR_READY_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
BOUNDS = pro.BOUNDS

RULER_SOURCE = pro.TABLE_SOURCE
CALLOUT_SOURCE = "evidence.transformers-le-drawing-callouts"
CAMERA_SOURCE = "evidence.transformers-le-photo-cameras"
SOCKET_SOURCE = "evidence.transformers-le-lamp-sockets"
PHOTO_SOURCE = "photo.transformers-le.pinside-club"
SALE_PHOTO_SOURCE = "photo.transformers-le.sale-advertisements"
PHOTOGRAPH_SOURCE = "evidence.transformers-le-photographs"
SCAN_SOURCE = pro.SCAN_SOURCE
UNDERSIDE_SOURCE = pro.PHOTO_SOURCE
# Three photographs of another Pro's underside, and the reads on them.
COIL_SOURCES = (pro.SALE_PHOTO_SOURCE, pro.UNDERSIDE_SOURCE)

REVIEWED_SEEDS = {
	CALLOUT_SEED_PATH: "a6742737203d91a1ef20cb563f27023b08bfcdfcd650088ec62e299305226041",
	CAMERA_SEED_PATH: "3e1c8b729a39ef96f97294ab0431bd1d82a23a2fe8d0d583d67d2c142ce6c0ce",
	SOCKET_SEED_PATH: "ee9c10bbec3ac19ab1a7cf84d3c004d4d0c4ee3779e291d427991646cdbb6d85",
	PHOTOGRAPH_SEED_PATH: "30241cb10fcef8c732d0a9984963f7730acbe5f7139cc78f4959efc3c7b05ea3",
}
RETAINED_MANIFESTS = {
	"photos": "5e94d8eb00f2aa6efe6dd3fdb8d23ce2c18cc49d3e0d73a211672bb52e0bc2b3",
	"photo-reads": "1252cb6a9f0821b93de4fac88cb6689677271f5b6026299ec5a2fa9aad0f2e5c",
	"callout-check": "1ee81c98d03577d016c485dd4618635ef812c3986e29f0441b9047cb3b224f43",
}

# How each device is placed: (kind, address) -> [(suffix, method, name)]. ``board`` is a read of the board scan, ``photo`` a part of the
# camera seed, ``drawn`` a part of the assembly drawing (PDF page 46), ``point`` a place on the drawing of the playfield bottom or the
# lighting diagram, ``measured`` a part on a location drawing, ``mini`` the openings of the mini-playfield.
PLACES: dict[tuple[str, int], list[tuple[str, str, str]]] = {
	**{("switch", address): [("", "photo", name)] for address, name in {
		1: "bumblebee-target", 2: "energon-left-target", 4: "left-ramp-gate", 10: "left-ramp-exit-gate", 34: "spinner", 35: "right-ramp-gate", 46: "energon-right-target",
		49: "energon-centre-target", 51: "optimus-chest", 52: "right-ramp-exit-gate", 54: "left-ramp-opto", 64: "drop-target",
	}.items()},
	**{("switch", address): [("", "board", name)] for address, name in {
		3: "eject-left", 5: "slot-left-orbit-low", 6: "slot-left-orbit-rear", 7: "slot-top-lane-right", 8: "slot-top-lane-left", 12: "slot-right-orbit", 13: "slot-behind-megatron",
		23: "lane-slot", 24: "slot-left-outlane", 25: "slot-left-return", 28: "slot-right-return", 29: "slot-right-outlane", 30: "bumper-1", 31: "bumper-2", 32: "bumper-3",
		45: "slot-centre-lane", 81: "flipper-hole-right", 83: "flipper-hole-left",
	}.items()},
	("switch", 11): [("", "drawn", "centre-lane-slot")], ("switch", 53): [("", "drawn", "starscream-platform")],
	**{("switch", address): [("", "point", name)] for address, name in {
		18: "switch.trough-4-left", 19: "switch.trough-3", 20: "switch.trough-2", 21: "switch.trough-1-right", 22: "drawn.trough-exit",
		38: "switch.megatron-lock-4", 39: "switch.megatron-lock-3", 40: "switch.megatron-lock-2", 41: "switch.megatron-lock-1", 42: "switch.megatron-lock-jam",
		43: "drawn.ramp-motor", 44: "drawn.ramp-motor", 47: "drawn.megatron-motor", 48: "drawn.megatron-motor", 71: "drawn.starscream-motor", 72: "drawn.starscream-motor",
	}.items()},
	**{("switch", address): [(end, "point", f"switch.{side}-slingshot.{end}") for end in ("upper", "lower")] for address, side in ((26, "left"), (27, "right"))},
	("switch", 37): [("", "measured", "switch.right-two-bank-bottom-target.sensor")], ("switch", 50): [("", "measured", "switch.right-two-bank-top-target.sensor")],
	**{("switch", address): [("", "mini", "optos")] for address in (56, 57, 59, 62)},
	**{("solenoid", address): [("", "board", name)] for address, name in {
		3: "megatron-opening", 6: "opening-drop-target", 7: "opening-drop-target", 9: "bumper-1", 10: "bumper-2", 11: "bumper-3", 15: "flipper-hole-left", 16: "flipper-hole-right",
		21: "bumper-art", 22: "eject-left", 25: "optimus-challenge",
	}.items()},
	("solenoid", 1): [("", "point", "drawn.trough-exit")], ("solenoid", 2): [("", "point", "drawn.auto-launch-housing")],
	("solenoid", 4): [("", "drawn", "left-orbit-gate")], ("solenoid", 5): [("", "drawn", "right-orbit-gate")],
	("solenoid", 12): [("", "photo", "mini-gate-box")], ("solenoid", 13): [("", "point", "drawn.left-slingshot-coil")], ("solenoid", 14): [("", "point", "drawn.right-slingshot-coil")],
	("solenoid", 17): [("", "photo", "left-ramp-emblem")], ("solenoid", 18): [("", "photo", "left-ramp-reflector")], ("solenoid", 19): [("", "socket", "device.right-side-flasher.emitter")],
	("solenoid", 20): [("", "photo", "right-ramp-emblem")], ("solenoid", 23): [("", "photo", "back-panel-dome")], ("solenoid", 26): [("", "point", "drawn.megatron-motor")],
	("solenoid", 27): [("left", "drawn", "left-slingshot-dome"), ("right", "drawn", "right-slingshot-dome")],
	("solenoid", 28): [("", "photo", "megatron-dome")], ("solenoid", 29): [("", "photo", "car-bulb")], ("solenoid", 30): [("", "point", "drawn.ramp-motor")],
	("solenoid", 31): [("rear", "measured", "device.optimus-prime-flasher.emitter.rear"), ("front", "measured", "device.optimus-prime-flasher.emitter.front")],
	("solenoid", 32): [("", "photo", "allspark-cube")], ("solenoid", 59): [("", "point", "drawn.starscream-motor")], ("solenoid", 60): [("", "point", "drawn.starscream-direction-relay")],
	("solenoid", 61): [("", "photo", "cannon-muzzle")], ("solenoid", 62): [("", "underside", "bash-coil-winding")],
	("solenoid", 63): [("", "mini", "posts")], ("solenoid", 64): [("", "mini", "posts")],
	**{("lamp", address): [("", "board", name)] for address, name in {
		17: "ratchet", 18: "mudflap-skids", 19: "ironhide", 20: "bumblebee", 21: "optimus-prime", 22: "megatron", 23: "starscream", 24: "shockwave", 25: "blackout", 26: "devastator",
		27: "right-outlane", 28: "right-return-lane", 29: "mudflap", 30: "skids", 31: "sentinel-prime", 32: "roll-out",
		33: "arrow6-orange", 34: "arrow6-red", 35: "arrow6-purple", 36: "arrow6-x", 37: "arrow5-x", 38: "arrow5-purple", 39: "arrow5-red", 40: "arrow5-orange",
		41: "arrow4-x", 42: "arrow4-purple", 43: "arrow4-red", 44: "arrow4-orange", 45: "target-light-right", 46: "yellow-insert", 47: "target-light-centre",
		49: "arrow1-orange", 50: "arrow1-red", 51: "arrow1-purple", 52: "arrow1-x", 53: "arrow3-x", 54: "arrow3-purple", 55: "arrow3-red", 56: "arrow3-orange",
		61: "left-outlane", 62: "left-return-lane", 63: "target-light-left", 64: "challenge-megatron", 65: "arrow2-x", 66: "arrow2-purple", 67: "arrow2-red", 68: "arrow2-orange",
		69: "top-lane-left-far", 70: "top-lane-left-near", 71: "top-lane-right-far", 72: "top-lane-right-near", 73: "optimus-challenge", 77: "bumper-1", 78: "bumper-3", 79: "bumper-2",
	}.items()},
	**{("lamp", address): [("", "mini", "lamps")] for address in (57, 58, 59)},
	("lamp", 48): [("", "photo", "megatron-lamp")], ("lamp", 74): [("", "photo", "sign-special")], ("lamp", 75): [("", "photo", "sign-extra-ball")],
}
METHOD_SOURCES = {
	"board": (SCAN_SOURCE, RULER_SOURCE, SOCKET_SOURCE), "photo": (PHOTO_SOURCE, CAMERA_SOURCE), "drawn": (MANUAL_SOURCE, CALLOUT_SOURCE), "point": (MANUAL_SOURCE, SOCKET_SOURCE),
	"measured": (MANUAL_SOURCE, CALLOUT_SOURCE), "mini": (PHOTO_SOURCE, MANUAL_SOURCE, CALLOUT_SOURCE), "socket": (SCAN_SOURCE, MANUAL_SOURCE, SOCKET_SOURCE),
	"underside": (*COIL_SOURCES, SCAN_SOURCE, MANUAL_SOURCE),
}

# Placements that no callout beside their part confirms, each with the check that settles it: the spread of its reads over the
# ``photographs``, the ``label`` printed nearest to it, a second ``place`` that another source gives,
# the drawing's parts list that ``named`` it, its parts on the photographs of a Pro's ``underside``, or a ``projection`` that the device's note must disclose.
OTHER_CHECKS: dict[str, tuple[str, Any]] = {
	**{identifier: ("photographs", None) for identifier in (
		"switch.energon-left-target.sensor", "switch.energon-center-target.sensor", "switch.left-ramp-entrance.sensor", "switch.left-ramp-exit.sensor", "switch.right-ramp-exit.sensor",
		"switch.left-ramp-entrance-top.sensor", "switch.megatron-drop-target.sensor", "device.left-ramp-flasher.emitter", "device.right-ramp-flasher.emitter", "device.backpanel-right-flasher.emitter",
		"device.megatron-flasher.emitter", "device.bumblebee-flasher.emitter", "device.allspark-flasher.emitter", "lamp.special-74.emitter", "lamp.extra-ball-75.emitter",
	)},
	"switch.right-orbit-spinner.sensor": ("label", ("p61", "34")), "switch.right-ramp-entrance.sensor": ("label", ("p61", "35")),
	"device.megatron-lock-eject.effect": ("label", ("p64", "3")), "device.left-orbit-gate.effect": ("label", ("p64", "4")), "device.right-orbit-gate.effect": ("label", ("p64", "5")),
	"device.ironhide-mini-playfield-control-gate.effect": ("label", ("p64", "12")), "device.decepticon-flasher.emitter": ("label", ("p64", "17")), "device.center-lane-arrow-flasher.emitter": ("label", ("p64", "25")),
	"device.slingshot-flasher.emitter.left": ("photographs", None), "device.slingshot-flasher.emitter.right": ("photographs", None),
	**{f"lamp.{name}-{address}.emitter": ("label", ("p66", str(address))) for address, name in {
		27: "right-outlane", 28: "right-return-lane", 31: "sentinel-prime", 61: "left-outlane", 62: "left-return-lane",
		69: "top-lane-purple-top", 70: "top-lane-purple-bottom", 71: "top-lane-red-top", 72: "top-lane-red-bottom",
	}.items()},
	"switch.right-two-bank-bottom-target.sensor": ("place", ("table", "sw37")), "switch.right-two-bank-top-target.sensor": ("place", ("table", "sw50")),
	**{f"device.{name}.effect": ("underside", None) for name in ("auto-launch", "left-slingshot", "right-slingshot", "optimus-prime-bash-solenoid")},
	"device.optimus-prime-flasher.emitter.rear": ("place", ("board", "opening-optimus-rear")), "device.optimus-prime-flasher.emitter.front": ("place", ("board", "opening-optimus-front")),
	**{f"switch.{side}-slingshot.sensor.{end}": ("label", ("p61", label)) for side, label in (("left", "26"), ("right", "27")) for end in ("upper", "lower")},
	"device.starscream-platform-motor.effect": ("named", "item 39 of PDF page 47, MOTORIZED ASSEMBLY-STARSCREAM"),
	"device.starscream-motor-direction-relay.effect": ("named", "item 31 of PDF page 47, 511-6970-00, which PDF page 118 names DISK DIR RELAY ASSY"),
	"device.trough-up-kicker.effect": ("place", ("table", "BallRelease")), "switch.trough-jam.sensor": ("place", ("table", "BallRelease")),
	**{identifier: ("projection", None) for identifier in (
		"switch.trough-1-right.sensor", "switch.trough-2.sensor", "switch.trough-3.sensor", "switch.trough-4-left.sensor",
		"switch.megatron-lock-jam.sensor", "switch.megatron-lock-1.sensor", "switch.megatron-lock-2.sensor", "switch.megatron-lock-3.sensor", "switch.megatron-lock-4.sensor",
		"switch.optimus-ramp-up.sensor", "switch.optimus-ramp-down.sensor", "switch.megatron-down.sensor", "switch.megatron-up.sensor", "switch.optimus-prime-target.sensor", "switch.starscream-target.sensor",
		"switch.ironhide-mini-playfield-opto-1.sensor", "switch.ironhide-mini-playfield-opto-2.sensor", "switch.ironhide-mini-playfield-opto-3.sensor", "switch.ironhide-mini-playfield-opto-4.sensor",
		"switch.starscream-left-limit.sensor", "switch.starscream-right-limit.sensor", "switch.left-flipper-end-of-stroke.sensor", "switch.right-flipper-end-of-stroke.sensor",
		"device.megatron-drop-target-down.effect", "device.megatron-drop-target-up.effect", "device.left-flipper.effect", "device.right-flipper.effect", "device.megatron-figure-motor-relay.effect",
		"device.optimus-prime-ramp-motor-relay.effect", "device.megatron-cannon-recoil.effect",
		"device.ironhide-mini-playfield-left.effect", "device.ironhide-mini-playfield-right.effect",
		"lamp.megatron-top-48.emitter", "lamp.ironhide-mini-playfield-1-59.emitter", "lamp.ironhide-mini-playfield-2-58.emitter", "lamp.ironhide-mini-playfield-3-57.emitter",
	)},
}
# Parts that only the manual draws; its pages are one drawing, so its labels confirm the number and not the place.
ONE_DRAWING = {
	"device.left-orbit-gate.effect", "device.right-orbit-gate.effect", "device.starscream-platform-motor.effect", "device.starscream-motor-direction-relay.effect",
}
ONE_DRAWING_NOTE = " This place rests on one factory drawing alone."
PANEL_DOME = "device.backpanel-right-flasher.emitter"
# The positions without the evidence that a finished record needs, each with what is missing.
UNRESOLVED = {
	"gi.master.emitter.g1": "The bulb is hidden behind the Starscream platform on every photograph. Its place follows from the even row on the drawing of the panel.",
	"gi.master.emitter.g2": "Two photographs of machine 1 hold it within the limit along the panel, and the drawing and two more machines agree. With the read error its depth reaches just beyond the panel's.",
	"gi.master.emitter.g6": "Machine 1 shows it on one photograph only. The two photographs of machine 2 do not hold it within the limit along the panel, nor on the panel's depth.",
	PANEL_DOME: "The two photographs of machine 2 do not hold it within the limit along the panel, nor on the panel's depth; those of machine 1 cut it off or show it once.",
}
UNRESOLVED_NEED = "Photographs of one machine from clearly different heights that show the whole row of bulbs, the dome and the inserts of the playfield, with the Starscream platform turned away or taken off, or the bare panel photographed with a ruler."
REASONS = {
	"photographs": "Its label is a box set aside in free space, or stands clear of the part.", "label": "Its label is a box, or stands clear of the part, so it shows the neighbourhood only.",
	"place": "The place was read on a drawing or on the scan; a second source checks it.", "named": "The label is a box in free space; the drawing of the playfield bottom shows the part under its item number.", "projection": "No source gives the exact place of the part; the note of its device discloses the projection.",
	"underside": "Its label shows the assembly only. The drawing of the playfield bottom and photographs of a Pro's underside show the part.",
}

_TROUGH = "The four balls lie along the trough that the factory drawing of the playfield bottom shows; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one box for switches 18 to 22."
_LOCK = "The drawing of the playfield bottom shows the ball trap but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter."
_STARSCREAM = "The switch drawing prints the box \"55,61 MOTOR SWITCHES\", which follows an older address plan, in the margin and draws no contact. The position is a projection onto the motor that turns the platform, which the drawing of the playfield bottom shows; uncertainty about 0.05."
_MEGATRON = "The switch drawing prints one box, \"47,48\", in free space. The position is a projection onto the motor under the Megatron figure, which the drawing of the playfield bottom shows and whose cam works both contacts; uncertainty about 0.05."
_RAMP = "The end switch sits on the motor assembly that raises the ramp. The switch drawing prints one box over it for both. The position is a projection onto the motor on the drawing of the playfield bottom, with an uncertainty of about 0.05."
_OPTO = "The mini-playfield stands about 0.17 of the playfield width above the board. A photograph from above shows four small openings in one row from front to back in the middle of its plate, at y 0.069, 0.094, 0.119 and 0.143, and the switch drawing prints one box for the four contacts. Which opening belongs to which address is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.04 along it."
_TILT = "Neither the location drawing, which prints a box beside the row of openings, nor a photograph shows the solenoid. The position is a projection onto the middle of the mini-playfield, between its six posts, with an uncertainty of about 0.06."
_DROP = "The coil hangs under the drop target. The position is a projection onto the opening of the board through which the target rises; the photographs place the target itself 0.009 from it."
_BUMPER = "The position is the centre of the bumper on the scan of the board."
SWITCH_NOTES = {
	**{address: _TROUGH for address in (18, 19, 20, 21)}, **{address: _LOCK for address in (38, 39, 40, 41, 42)}, 43: _RAMP, 44: _RAMP, 47: _MEGATRON, 48: _MEGATRON, 71: _STARSCREAM, 72: _STARSCREAM,
	**{address: _OPTO for address in (56, 57, 59, 62)},
	1: "Placed from three photographs of the target's face. The opening of the board behind it lies 0.009 from it.",
	11: "Read on the assembly drawing, which shows a slanted slot across the lane behind the Optimus figure. The Pro table has the lane's switch 0.016 from it.",
	13: "The manual's chart names this contact MEGATRON BACK DOOR. It is a rollover slot in the lane behind the Megatron figure.",
	22: "The jam contact sits at the exit of the trough, where the drawing of the playfield bottom shows the up-kicker.",
	26: "Two leaf contacts behind the slingshot's rubber share the address. Each stands in a routed opening of the board; the positions are the ends of the two openings nearest the rubber.",
	27: "Two leaf contacts behind the slingshot's rubber share the address. Each stands in a routed opening of the board; the positions are the ends of the two openings nearest the rubber.",
	51: "The target is the figure's left leg. The position is the figure's chest, placed from four photographs: a projection onto the figure, with an uncertainty of about 0.05. The photographs do not show the target itself.",
	53: "The target stands between the figure's legs and turns with the platform. The position is a projection onto the centre of the platform's disc on the assembly drawing. On five photographs, which show the platform at rest, the target lies at 0.146, 0.026.",
	54: "One of the two opto units on the walls of the ramp's entrance, the right-hand one, placed from four photographs. The ramp's assembly drawing (PDF page 34) shows the other unit opposite; no photograph shows it.",
	64: "The switch of the motorized drop target in front of Megatron's ball trap, placed from two photographs of the target. The opening of the board lies 0.009 from it.",
	81: "The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.",
	83: "The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.",
}
OUTPUT_NOTES = {
	1: "The up-kicker at the exit of the trough, on the drawing of the playfield bottom.",
	2: "The launcher at the lower end of the shooter lane, on the drawing of the playfield bottom. The coil drawing prints the number 0.035 from it, on the same launcher. Photographs of a Pro's underside, which is the same there, show the foot plate beside it within 0.02 of its drawn place.",
	3: "The position is the opening of the board at the exit of Megatron's ball trap, through which the ball is ejected.",
	4: "The gate over the entrance of the left top lane, read on the assembly drawing. The coil drawing prints the number beside it.",
	5: "The gate over the rear of the right orbit, read on the assembly drawing. The coil drawing prints the number beside it.",
	6: _DROP, 7: _DROP, 9: _BUMPER, 10: _BUMPER, 11: _BUMPER,
	12: "The control gate stands in a metal box at the front of the mini-playfield. Two photographs place the nut in the middle of the box; the assembly drawing shows the box 0.004 from it.",
	13: "The body of the coil under the playfield, on the drawing of the playfield bottom. The coil drawing prints the number on it. Photographs of a Pro's underside, which is the same there, show the bracket over the coil within 0.01 of its drawn place.",
	14: "The body of the coil under the playfield, on the drawing of the playfield bottom. The coil drawing prints the number on it. Photographs of a Pro's underside, which is the same there, show the bracket over the coil within 0.01 of its drawn place.",
	15: "The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.17, 0.86.",
	16: "The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.70, 0.82.",
	17: "The lamp behind the Decepticon emblem that is cut out of the left ramp. Five photographs place the emblem; the bulb behind it is hidden.",
	18: "The lamp sits in a chrome cone reflector above the left side ramp. The position is the top of the hexagonal post that carries it, which four photographs place; the middle of the cone lies about 0.03 further to the rear. The assembly drawing shows the wall of the ramp beside the post. The uncertainty is about 0.03. The coil drawing prints the label in the rear left corner.",
	19: "The drilled hole of the board, with the socket that the drawing of the playfield bottom shows in it.",
	20: "The lamp behind the Autobot emblem that is cut out of the right ramp. Three photographs place the emblem; the bulb behind it is hidden.",
	21: "A flasher under the board between the three bumpers. The position is the centre of the round artwork that it lights.",
	23: "The red dome on the back panel, about 0.3 of the playfield width above the board. It is mounted on the panel, just behind the rear edge, and is placed at y 0. The photographs put it near x 0.813, but the two of one machine that show all of it leave its place along the panel and its depth open by more than the limit, so it stays observed. The coil drawing prints the label 0.14 to the right of it.",
	25: "A flasher under the OPTIMUS PRIME CHALLENGE insert, which it shares with lamp 73. The position is the centre of the insert.",
	26: "The drawing of the playfield bottom shows two identical relays, at 0.383, 0.164 and 0.817, 0.150, and does not say which one this is. The position is a projection onto the motor under the Megatron figure that the relay switches, on the drawing of the playfield bottom.",
	27: "Two ribbed plastic caps, a purple one on the left slingshot and a red one on the right, share the output. They are read on the assembly drawing, and photographs of three machines show the middle of each cap within 0.007 of that place, whatever the lens. The coil drawing prints one box with the number 27 beside each.",
	28: "The purple dome on the ramp behind Megatron, placed from five photographs.",
	29: "A wedge-base bulb behind the rear of the Bumblebee car. Two photographs place it; one shows it dark while the general illumination around it is lit, the other shows it lit. The label on the coil drawing stands 0.13 from it, where the board has no opening.",
	30: "The drawing of the playfield bottom shows two identical relays, at 0.383, 0.164 and 0.817, 0.150, and does not say which one this is. The position is a projection onto the ramp motor that the relay switches.",
	31: "Two bulbs share the output. The coil drawing prints the number 31 twice, over the two openings of the board beside the ramp to Optimus Prime.",
	32: "The lamp inside the Allspark cube. The position is the middle of the cube, between two opposite corners read on four photographs.",
	59: "The motor that turns the platform, on the drawing of the playfield bottom.",
	60: "The drawing of the playfield bottom shows the relay as item 31, part 511-6970-00, which the wiring diagram on PDF page 118 names the disc direction relay.",
	61: "The coil sits behind the barrel of the cannon beside the figure (PDF page 10, cannon recoil) and pulls the barrel back. The position is a projection onto the muzzle, placed from four photographs; the coil lies up to about 0.09 to the rear of it.",
	62: "The coil sits under the board on the side of the figure's right foot, which is the left one as the player sees it. Item 13 on the drawing of the playfield bottom shows it, a 30 degree eject assembly for Optimus in the parts list (PDF page 47). The position is the middle of its winding, measured on two photographs of the underside of a Pro, which has the same assembly; the two screws of its flange lie there within 0.025 of their places on this edition's drawing. The label A4 of the coil drawing stands 0.03 from it.",
	63: _TILT, 64: _TILT,
}
_MINI_LAMP = "The mini-playfield's lamp board shows three groups of light-emitting diodes in one row from front to back, at y 0.081, 0.109 and 0.135."
LAMP_NOTES = {
	48: "The bulb in the wedge socket at the top of the plate behind the Megatron figure (PDF page 26, Megatron body assembly). One photograph shows it, behind the figure's left shoulder as the player sees it. Its height is taken from the figure's head, which two photographs measure, and it moves with the figure, so the position is a projection with an uncertainty of about 0.04. Figures that owners have fitted in place of the original can hide it. The lamp drawing prints its box in free space.",
	57: f"{_MINI_LAMP} The lamp drawing prints one box for the three lamps. Whether 57 or 59 is the front one is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.027 along it.",
	58: f"{_MINI_LAMP} The lamp drawing prints one box for the three lamps, in the order of their numbers, so 58 is taken as the middle one: a projection, since no source names the groups.",
	59: f"{_MINI_LAMP} The lamp drawing prints one box for the three lamps. Whether 57 or 59 is the front one is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.027 along it.",
	74: "The upper right bulb of the sign beside the right orbit, placed from three photographs.",
	75: "The left bulb of the sign beside the right orbit, placed from four photographs.",
}
BUMPER_LAMP_NOTE = "The lamp sits in the bumper; the position is the bumper's centre on the scan of the board."
GI_SOCKETS = tuple(f"{circuit}{number}" for circuit, count in (("b", 10), ("y", 7), ("v", 13)) for number in range(1, count + 1))
COIN_DOOR_BULBS = 2
PANEL_BULBS = 6
GI_NOTE = (
	"One relay switches four fused 5.7 V AC circuits, so all of them follow public 0 together. The manual's lighting page prints circuit B (F1) with ten bulbs at the upper left and middle of the playfield, "
	"circuit Y (F2) with seven at the lower left, circuit V (F4) with ten on the right, and circuit G (F3) with ten on the back panel and the #555 bulbs in the coin door: two on machines for the United States and three on "
	"machines for Europe. The quantity counts the two. The page notes that quantities may change during production. "
	"The placements are numbered per circuit. Ten and seven sockets are placed for B and Y, as printed. Thirteen are placed for V: nine in the row beside the right orbit, two at the right slingshot and two at the right return lane; "
	"the drawing of the Limited Edition's playfield bottom shows eleven of them. "
	".y4, .y5, .v8 and .v9 stand in the slingshot openings, which that drawing leaves blank; a photographed underside of a Pro, whose lower playfield is the same, shows them. "
	".x1 is a red bulb beside the captive-ball lane that no page draws; it is lit on four photographs together with the general illumination, and its circuit is not known. "
	"The back panel has six bulbs, not ten: its assembly drawing (PDF page 39) lists and draws six and the photographs show them. .g3, .g4 and .g5 are held by two photographs of one machine, and by the drawing of the panel and photographs of two more machines, which agree with their places along the panel. "
	".g1, .g2 and .g6 stay observed: .g1 is hidden behind the Starscream platform on every photograph and follows, like .g6, from the even row on the drawing; the photographs leave the depth of .g2 and the place of .g6 open. "
	"The panel stands just behind the rear edge, so they are placed at y 0. The coin-door bulbs have no playfield position."
)
CABINET_OUTPUTS = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 76): "cabinet.tournament", ("lamp", 80): "cabinet.start"}
CORNER_LIMIT = 0.015


class Evidence:
	"""The three seeds and what they evaluate to."""

	def __init__(self) -> None:
		self.callouts, self.camera_seed, self.socket_seed = _load(CALLOUT_SEED_PATH), _load(CAMERA_SEED_PATH), _load(SOCKET_SEED_PATH)
		self.table = pro.table_objects()
		self.sockets = lamp_sockets.evaluate(self.socket_seed, self.table)
		board = self.socket_seed["pages"]["board"]
		self.board_fit = homography([(tuple(control["pixel"]), self.table[control["object"]]) for control in board["controls"]])
		self.board_hull = hull([self.table[control["object"]] for control in board["controls"]])
		self.drawing = self._fit_drawing(self.callouts["pages"]["p46"])
		self.objects = {
			**self.table,
			**{f"art.{name}": project(self.board_fit, tuple(pixel)) for name, pixel in self.camera_seed["scan_points"].items()},
			**{f"p46.{name}": self.drawn(name) for name in self.callouts["pages"]["p46"]["parts"]},
		}
		self.cameras = photo_cameras.evaluate(self.camera_seed, self.objects)
		self.mini = self._mini_playfield()
		self.panel = self._back_panel()
		dome = self.cameras["parts"]["back-panel-dome"]["x"]
		published = {**{f"gi.master.emitter.g{number}": (x, 0.0) for number, x in self.panel["x"].items()}, PANEL_DOME: (dome, 0.0)}
		self.photographs = photographs.measure(lambda pixel: project(self.board_fit, pixel), self.drawn, published, ROOT)
		bottom = homography([(tuple(control["pixel"]), lamp_sockets.CORNERS[control["corner"]] if "corner" in control else self.table[control["object"]]) for control in self.socket_seed["pages"]["bottom"]["controls"]])
		self.underside = underside.measure(lambda pixel: project(self.board_fit, pixel), lambda pixel: project(bottom, pixel), ROOT)
		for key, page in self.callouts["pages"].items():
			for control in page["controls"]:
				target = lamp_sockets.CORNERS[control["corner"]] if "corner" in control else self.table[control["table_object"]]
				if max(abs(a - b) for a, b in zip(control["xy"], target)) > 0.0001:
					raise ValueError(f"{key}: a control does not lie at {control['feature']}")

	def _fit_drawing(self, page: dict[str, Any]) -> Any:
		"""The assembly drawing by the corners of its outline alone; every other control tests that fit."""
		fit = homography([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"] if "corner" in control])
		tested = [distance(project(fit, tuple(control["pixel"])), tuple(control["xy"])) for control in page["controls"] if "corner" not in control]
		if len(tested) < 15 or max(tested) > CORNER_LIMIT:
			raise ValueError(f"the corners of the assembly drawing do not predict its other controls: {max(tested):.4f}")
		self.drawing_offset = round(max(tested), 4)
		return fit

	def _mini_playfield(self) -> dict[str, Any]:
		"""The openings of the raised mini-playfield, by the posts that the photograph and the assembly drawing both show."""
		seed, parts = self.callouts["mini_playfield"], self.callouts["pages"]["p46"]["parts"]
		fit = homography([(tuple(pixel), self.drawn(name)) for name, pixel in seed["controls"].items()])
		held = {name: distance(project(fit, tuple(pixel)), self.drawn(name)) for name, pixel in seed["held_out"].items()}
		if len(seed["controls"]) < 6 or not held or max(held.values()) > seed["limit"]:
			raise ValueError(f"the posts of the mini-playfield do not predict those left out: {held}")
		result: dict[str, Any] = {"held_out_max": round(max(held.values()), 4), "posts": tuple(sum(self.drawn(name)[axis] for name in seed["controls"]) / len(seed["controls"]) for axis in (0, 1))}
		posts = hull([self.drawn(name) for name in seed["controls"]])
		for name, count in (("optos", 4), ("lamps", 3)):
			row = [project(fit, tuple(pixel)) for pixel in seed[name]]
			if len(row) != count or [y for _, y in row] != sorted(y for _, y in row) or not all(inside(point, posts) for point in row):
				raise ValueError(f"the row of {name} on the mini-playfield is not the one reviewed")
			result[name] = (sum(x for x, _ in row) / count, sum(y for _, y in row) / count)
			result[f"{name}_row"] = [[round(value, 3) for value in point] for point in row]
		return result

	def _back_panel(self) -> dict[str, Any]:
		"""The x of the six bulbs, by the even row on the panel's assembly drawing and the four bulbs and the dome that photographs place."""
		holes = self.callouts["back_panel"]["holes"]
		if len(holes) != PANEL_BULBS:
			raise ValueError("the back panel has six bulb holes")
		start, end = holes[0], holes[-1]
		length = distance(start, end)
		along = [((x - start[0]) * (end[0] - start[0]) + (y - start[1]) * (end[1] - start[1])) / length ** 2 for x, y in holes]
		seen = {number: self.cameras["parts"][f"back-panel-bulb-{number}"]["x"] for number in range(2, 6)}

		def line(numbers: list[int]) -> tuple[float, float]:
			u, v = [along[number - 1] for number in numbers], [seen[number] for number in numbers]
			mu, mv = sum(u) / len(u), sum(v) / len(v)
			slope = sum((a - mu) * (b - mv) for a, b in zip(u, v)) / sum((a - mu) ** 2 for a in u)
			return slope, mv - slope * mu

		errors = []
		for number in seen:
			slope, base = line([other for other in seen if other != number])
			errors.append(abs(slope * along[number - 1] + base - seen[number]))
		slope, base = line(list(seen))
		places = {number: seen.get(number, round(slope * along[number - 1] + base, 3)) for number in range(1, PANEL_BULBS + 1)}
		# The drawing shows the dome's hole straight below the sixth bulb.
		dome = abs(places[PANEL_BULBS] - self.cameras["parts"]["back-panel-dome"]["x"])
		if max(errors) > 0.01 or dome > 0.015:
			raise ValueError(f"the row of the back panel does not fit the photographs: {errors} {dome:.3f}")
		return {"x": places, "left_out_max": round(max(errors), 4), "sixth_bulb_to_dome": round(dome, 3)}

	def drawn(self, name: str) -> tuple[float, float]:
		return project(self.drawing, tuple(self.callouts["pages"]["p46"]["parts"][name]))

	def on_board(self, name: str) -> tuple[float, float]:
		return project(self.board_fit, tuple(self.socket_seed["pages"]["board"]["reads"][name]))

	def measured(self, identifier: str) -> tuple[float, float]:
		page = self.callouts["pages"][self.callouts["measurements"][identifier]["page"]]
		place = drawing_callouts.measured(self.callouts, identifier)
		if not inside(place, hull([tuple(control["xy"]) for control in page["controls"]])):
			raise ValueError(f"{identifier}: it lies outside the controls of its drawing")
		return place

	def entry(self, kind: str, name: str) -> tuple[float, float]:
		table = self.cameras["parts"] if kind == "photo" else self.underside["parts"] if kind == "underside" else self.sockets["points"] if kind == "point" else self.sockets["sockets"]
		return table[name]["x"], table[name]["y"]

	def at(self, method: str, name: str) -> tuple[float, float]:
		if method == "board":
			place = self.on_board(name)
		elif method == "drawn":
			place = self.drawn(name)
		elif method == "measured":
			place = self.measured(name)
		elif method == "mini":
			place = self.mini[name]
		else:
			place = self.entry(method, name)
		return round(place[0], 3), round(place[1], 3)


# --- Placements ----------------------------------------------------------------------------------------
def _place(device: dict[str, Any], kind: str, address: int, evidence: Evidence) -> None:
	if (kind, address) not in PLACES:
		raise ValueError(f"{kind} {address} has no reviewed position")
	entries = PLACES[kind, address]
	role = "sensor" if kind == "switch" else "emitter" if kind == "lamp" or device["kind"] == "flasher" else "effect"
	methods = {method for _, method, _ in entries}
	on_scan = methods == {"point"} and all(evidence.sockets["points"][name]["page"] == "board" for _, _, name in entries)
	refs = METHOD_SOURCES["board"] if on_scan else tuple(dict.fromkeys(source for method in sorted(methods) for source in METHOD_SOURCES[method]))
	_locate(device, role, [(suffix, *evidence.at(method, name)) for suffix, method, name in entries], refs)
	if len(entries) > 1:
		device.setdefault("physical", {})["quantity"] = len(entries)
	note = {"switch": SWITCH_NOTES, "solenoid": OUTPUT_NOTES, "lamp": LAMP_NOTES}[kind].get(address)
	if kind == "lamp" and address in (77, 78, 79):
		note = BUMPER_LAMP_NOTE
	if any(f"{device['id']}.{role}" == identifier for identifier in ONE_DRAWING):
		note += ONE_DRAWING_NOTE
	if note:
		_note(device, note)


def _place_gi(device: dict[str, Any], evidence: Evidence) -> None:
	sockets = {name: entry for name, entry in evidence.sockets["sockets"].items() if name in evidence.socket_seed["sockets"]}
	if tuple(sockets) != GI_SOCKETS:
		raise ValueError(f"the sockets are not those reviewed: {sorted(set(sockets) ^ set(GI_SOCKETS))}")
	placements = [(name, entry["x"], entry["y"]) for name, entry in sockets.items()]
	placements.append(("x1", *evidence.at("photo", "lane-bulb")))
	placements += [(f"g{number}", x, 0.0) for number, x in evidence.panel["x"].items()]
	_locate(device, "emitter", placements, (MANUAL_SOURCE, SCAN_SOURCE, RULER_SOURCE, SOCKET_SOURCE))
	for placement in device["spatial"]["placements"]:
		name = placement["id"].rsplit(".", 1)[1]
		if name == "x1":
			placement["provenance"]["source_refs"] = [PHOTO_SOURCE, CAMERA_SOURCE]
		elif name.startswith("g"):
			placement["provenance"]["source_refs"] = [MANUAL_SOURCE, PHOTO_SOURCE, SALE_PHOTO_SOURCE, CAMERA_SOURCE, CALLOUT_SOURCE, PHOTOGRAPH_SOURCE]
		elif "bottom_offset" not in sockets[name]:
			placement["provenance"]["source_refs"] = [SCAN_SOURCE, RULER_SOURCE, UNDERSIDE_SOURCE, SOCKET_SOURCE]
	physical = device.setdefault("physical", {})
	physical["quantity"] = len(placements) + COIN_DOOR_BULBS
	physical["location"] = "playfield, back panel and coin door"
	_note(device, GI_NOTE)


def place(definition: dict[str, Any], evidence: Evidence) -> None:
	used = set()
	for device in definition["inputs"]:
		group, address = device["binding"]["group"], device["binding"]["device"]
		if group == "pinmame.input.dip":
			_not_applicable(device, "dip_switch", MANUAL_SOURCE)
		elif device["availability"] == "unused":
			_not_applicable(device, "unused", MANUAL_SOURCE)
		elif address in (15, 16, 82, 84) or address <= 0 or 65 <= address <= 69:
			_not_applicable(device, "cabinet_or_service", MANUAL_SOURCE)
		else:
			_place(device, "switch", address, evidence)
			used.add(("switch", address))
	for device in definition["outputs"]:
		group, address = device["binding"]["group"], device["binding"]["device"]
		kind = group.rsplit(".", 1)[1]
		if device["kind"] == "virtual":
			_not_applicable(device, "virtual", CORE_SOURCE)
		elif device["availability"] == "unused":
			_not_applicable(device, "unused", MANUAL_SOURCE)
		elif kind == "gi":
			_place_gi(device, evidence)
		elif (kind, address) in CABINET_OUTPUTS:
			device["roles"] = [CABINET_OUTPUTS[kind, address]]
			_not_applicable(device, "cabinet_or_service", MANUAL_SOURCE)
		else:
			_place(device, kind, address, evidence)
			used.add((kind, address))
	if used != set(PLACES):
		raise ValueError(f"places without a device: {sorted(set(PLACES) - used)}")
	for display in definition["displays"]:
		_not_applicable(display, "cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE)


def _label_offsets(identifiers: list[tuple[str, tuple[str, str]]], evidence: Evidence, placements: dict[str, tuple[float, float]]) -> dict[str, float]:
	"""Distance from each placement to the nearest label of its number. A label serves one placement, or the contacts of one switch."""
	result, measured = {}, []
	taken: dict[tuple[str, tuple[int, int]], str] = {}
	for identifier, (key, label) in identifiers:
		page = evidence.callouts["pages"][key]
		fit = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]])
		reads = [tuple(read["pixel"]) for read in page["reads"] if read["label"] == label]
		if not reads:
			raise ValueError(f"{identifier}: {key} prints no label {label}")
		pixel = min(reads, key=lambda read: distance(drawing_callouts.apply(fit, read), placements[identifier]))
		owner = taken.setdefault((key, pixel), identifier)
		if owner != identifier and (len(reads) > 1 or owner.rsplit(".sensor.", 1)[0] != identifier.rsplit(".sensor.", 1)[0]):
			raise ValueError(f"{identifier}: its label already belongs to {owner}")
		at = drawing_callouts.apply(fit, pixel)
		measured.append((identifier, at))
		result[identifier] = distance(at, placements[identifier])
	photo_cameras.refuse_swaps(measured, placements)
	return result


def confirm_unsettled(definition: dict[str, Any], evidence: Evidence) -> dict[str, dict[str, Any]]:
	"""Settle every placement that no callout beside its part confirms by the check that OTHER_CHECKS names; returns the results."""
	placements = drawing_callouts.placements_of(definition)
	notes = {placement["id"]: device.get("physical", {}).get("notes", "") for device in [*definition["inputs"], *definition["outputs"]] for placement in device["spatial"].get("placements", [])}
	if set(evidence.callouts["excluded_checks"]) != set(OTHER_CHECKS):
		raise ValueError(f"placements without another check, or with one too many: {sorted(set(evidence.callouts['excluded_checks']) ^ set(OTHER_CHECKS))}")
	parts = {part["placement"]: name for name, part in evidence.camera_seed["parts"].items() if "placement" in part}
	pro_places = drawing_callouts.placements_of(load_json(pro.DEFINITION_PATH))
	labels = _label_offsets([(identifier, spec) for identifier, (kind, spec) in OTHER_CHECKS.items() if kind == "label"], evidence, placements)
	limit, results = evidence.callouts["limit"], {}
	for identifier, (kind, spec) in OTHER_CHECKS.items():
		result: dict[str, Any] = {"check": kind}
		offset = None
		if kind == "photographs" and identifier in parts:
			entry = evidence.cameras["parts"][parts[identifier]]
			result["photographs"], result["largest_pixels"] = entry["photos"], entry["largest_pixels"]
			offset = distance((entry["x"], entry["y"]), placements[identifier])
			if "object" in entry:
				offset, result["against"] = max(offset, entry["offset"]), entry["object"]
		elif kind == "photographs" and identifier in evidence.photographs["caps"]:
			entry = evidence.photographs["caps"][identifier]
			result["photographs"], result["largest_pixels"] = entry["photographs"], entry["largest_pixels_off"]
			offset, result["against"] = entry["worst_offset"]["lenses_and_read_error"], "the assembly drawing"
		elif kind == "label":
			offset, result["against"] = labels[identifier], "{} label {}".format(*spec)
		elif kind == "place":
			where, name = spec
			second = evidence.table[name] if where == "table" else pro_places[name] if where == "pro" else evidence.at(where, name)
			offset, result["against"] = distance(second, placements[identifier]), f"{where} {name}"
		elif kind == "underside":
			parts = [evidence.underside["parts"][name] for name in pro.UNDERSIDE_PARTS[identifier]]
			if not all(part["holds"] for part in parts):
				raise ValueError(f"{identifier}: the photographs of the underside do not hold it")
			result["photographs"] = len({key for part in parts for key in part["photographs"]})
			offset, result["against"] = max(part["worst_offset"]["lenses_and_read_error"] for part in parts), "the drawing of the playfield bottom"
		elif kind == "named":
			results[identifier] = {**result, "against": spec}
			continue
		elif kind == "projection" and "projection" in notes[identifier]:
			results[identifier] = result
			continue
		if offset is None or offset > limit:
			raise ValueError(f"{identifier}: its check on the {kind} fails ({offset})")
		results[identifier] = {**result, "offset": round(offset, 3)}
	return results


# --- Sources -------------------------------------------------------------------------------------------
def source_records() -> list[dict[str, Any]]:
	seed = lambda path: {"uri": f"internal:{path.relative_to(ROOT).as_posix()}", "sha256": file_sha256(path)}  # noqa: E731
	contributors = {"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors"}
	shared = {source["id"]: source for source in pro.source_records()}
	ruler, scan, lit = shared[RULER_SOURCE], shared[SCAN_SOURCE], shared[UNDERSIDE_SOURCE]
	ruler["locator"] = "A table of the Pro, used here as a ruler only: its frame and the objects of holes, inserts, bumpers and flippers that both editions share calibrate the scan and the drawings of the Limited Edition. No device of the Limited Edition takes its position from it. " + ruler["locator"]
	scan["locator"] = "Scan of the bare Limited Edition playfield, reduced from 600 to 150 dpi: holes, routed openings, slots and inserts."
	lit["locator"] = "A photographed underside of a Transformers Pro, pinside-1184-c07d52e56560.jpg, lamps on. It serves the four sockets in the slingshot openings only, on the part of the playfield that both editions share. " + f"Retained under review-artifacts/{pro.MACHINE_ID}/photos."
	coils = shared[pro.SALE_PHOTO_SOURCE]
	coils["locator"] = "The underside of a Transformers Pro, for the slingshot coils, the launcher and the coil under Optimus Prime, which both editions share. " + coils["locator"]
	sale = _load(PHOTOGRAPH_SEED_PATH)["retained_artifacts"]
	photos = "; ".join(f"{key}: {photo['image']['path'].rsplit('/', 1)[1]}" for key, photo in _load(CAMERA_SEED_PATH)["photos"].items())
	return [
		ruler, scan, lit, coils, shared[pro.UNDERSIDE_SOURCE],
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/transformers-club",
			"locator": f"Photographs of Transformers Limited Edition machines by their owners. Fitted with a camera: {photos}. pinside-club-926c1d20bf8d.jpg shows the mini-playfield from above. Retained with their pages, addresses, times and hashes under review-artifacts/{MACHINE_ID}/photos, manifest SHA-256 {RETAINED_MANIFESTS['photos']}.",
			"license": "NOASSERTION", "attribution": "Pinside contributors", "acquired_at": "2026-12-24T12:54:20Z",
		},
		{
			"id": SALE_PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/market/classifieds/ad/182912",
			"locator": f"Photographs of two more Transformers Limited Edition machines in the sale advertisements 182912 and 186397. Retained with their addresses and hashes under manuals/{sale['directory']}, manifest SHA-256 {sale['manifest_sha256']}.",
			"license": "NOASSERTION", "attribution": "Pinside contributors", "acquired_at": "2026-12-25T00:30:00Z",
		},
		{
			"id": PHOTOGRAPH_SOURCE, "kind": "human_review", **seed(PHOTOGRAPH_SEED_PATH),
			"locator": "Reads by two readers of the back panel's lights and of the two flasher caps on the slingshots on photographs of four machines, and the cameras fitted to artwork that each shares with the scan of the board (tools/transformers_le_photographs.py).",
			**contributors,
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", **seed(CALLOUT_SEED_PATH),
			"locator": f"Reads of every callout on the Limited Edition location drawings, PDF pages 61, 64 and 66, and the check of the placements against them (tools/drawing_callouts.py); parts read on the assembly drawing, PDF page 46, and on the back panel, PDF page 39; and the openings of the mini-playfield. Renders and reads are retained under review-artifacts/{MACHINE_ID}/callout-check and review-artifacts/{pro.MACHINE_ID}/callout-check.",
			**contributors,
		},
		{
			"id": CAMERA_SOURCE, "kind": "human_review", **seed(CAMERA_SEED_PATH),
			"locator": f"Reads of raised parts on six photographs and the cameras fitted to artwork that each shares with the scan of the board (tools/photo_cameras.py). Reads and the matching method are retained under review-artifacts/{MACHINE_ID}/photo-reads.",
			**contributors,
		},
		{
			"id": SOCKET_SOURCE, "kind": "human_review", **seed(SOCKET_SEED_PATH),
			"locator": "Reads of the board scan and of the drawing of the playfield bottom, PDF page 48, which place the general-illumination sockets, the inserts, slots and openings, the motors and the relays; and of the lighting drawing, PDF page 102, for the trough and the ball trap (tools/lamp_sockets.py).",
			**contributors,
		},
	]


# --- Build ---------------------------------------------------------------------------------------------
def _open_places(definition: dict[str, Any], evidence: Evidence) -> None:
	"""Take the status of a finished position from every place in ``UNRESOLVED``, which must be those that the evidence leaves open."""
	loose = {identifier for identifier, light in evidence.photographs["panel"].items() if not light["holds"]}
	if loose != set(UNRESOLVED) - {"gi.master.emitter.g1"}:
		raise ValueError(f"the photographs leave other lights of the back panel open than those reviewed: {sorted(loose)}")
	if set(UNRESOLVED) & ONE_DRAWING:
		raise ValueError("an open position cannot count as validated by one drawing")
	for device in definition["outputs"]:
		for placement in device["spatial"].get("placements", []):
			if placement["id"] in UNRESOLVED:
				placement["provenance"]["status"] = device["spatial"]["status"] = "observed"


def check_seeds() -> None:
	digests = {**REVIEWED_SEEDS, pro.SPATIAL_SEED_PATH: pro.REVIEWED_SEEDS[pro.SPATIAL_SEED_PATH]}
	changed = [path.name for path, digest in digests.items() if hashlib.sha256(canonical_bytes(_load(path))).hexdigest() != digest]
	if changed:
		raise ValueError(f"seeds other than those reviewed: {changed}")


def build_definition() -> dict[str, Any]:
	evidence = Evidence()
	definition = build(True)
	definition["schema_version"] = 2
	definition["coverage"] |= {"status": "partial", "missing": ["spatial_placement"]}
	definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
	definition["sources"] += source_records()
	place(definition, evidence)
	for device in [*definition["inputs"], *definition["outputs"]]:
		for placement in device["spatial"].get("placements", []):
			if placement["id"] in evidence.callouts["checks"]:
				placement["provenance"]["status"] = "observed"
				device["spatial"]["status"] = "observed"
	decisions = drawing_callouts.apply_to_definition(definition, evidence.callouts, CALLOUT_SOURCE)
	beside = sorted(identifier for identifier, decision in decisions["placements"].items() if decision["point"] not in pro.PART_POINTS)
	if beside:
		raise ValueError(f"a label that marks no part cannot confirm {beside}")
	placements = drawing_callouts.placements_of(definition)
	photo_cameras.check_placements(evidence.camera_seed, evidence.cameras, placements)
	for key, page in decisions["pages"].items():
		if "callout_fit" in page:
			photo_cameras.refuse_swaps([
				(identifier, drawing_callouts.apply(page["callout_fit"], decision["pixel"]))
				for identifier, decision in decisions["placements"].items() if decision["page"] == key and decision["read"] is not None
			], placements)
	confirm_unsettled(definition, evidence)
	_open_places(definition, evidence)
	for device in [*definition["inputs"], *definition["outputs"]]:
		for placement in device["spatial"].get("placements", []):
			if placement["id"] in evidence.photographs["caps"] or placement["id"] == PANEL_DOME:
				placement["provenance"]["source_refs"] += [PHOTO_SOURCE, SALE_PHOTO_SOURCE, PHOTOGRAPH_SOURCE] if PHOTO_SOURCE not in placement["provenance"]["source_refs"] else [SALE_PHOTO_SOURCE, PHOTOGRAPH_SOURCE]
			if OTHER_CHECKS.get(placement["id"], ("", None))[0] == "underside":
				placement["provenance"]["source_refs"] += [source for source in COIL_SOURCES if source not in placement["provenance"]["source_refs"]]
			if MANUAL_SOURCE not in placement["provenance"]["source_refs"]:
				placement["provenance"]["source_refs"].append(MANUAL_SOURCE)
	checked = set(evidence.callouts["checks"]) | set(OTHER_CHECKS)
	unreviewed = sorted(identifier for identifier in set(placements) ^ checked if not identifier.startswith("gi.master."))
	disagreeing = sorted(identifier for identifier, decision in decisions["placements"].items() if not decision["agrees"])
	unvalidated = [device["id"] for device in [*definition["inputs"], *definition["outputs"], *definition["displays"]] if device["spatial"]["status"] not in ("validated", "not_applicable")]
	unvalidated = sorted(set(unvalidated) ^ {identifier.split(".emitter")[0].split(".effect")[0] for identifier in UNRESOLVED})
	if unreviewed or disagreeing or unvalidated:
		raise RuntimeError(f"unconfirmed placements: {unreviewed} {disagreeing} {unvalidated}")
	check_seeds()
	return definition


SPATIAL_KNOWLEDGE = """## Spatial coordinate model

Positions are normalized: x 0 is left and 1 right, y 0 the rear and 1 the apron. No table of the Limited Edition exists, so its own evidence places every device: a scan of its bare playfield, its factory drawings and its owners' photographs. The VPW table of the Pro serves as a ruler only. Fifteen of its slots, holes and inserts lie on the scan, and the corners of the outline on the Limited Edition's assembly drawing predict 21 of its objects within 0.005, so both editions share one board outline and one frame.

- Inserts, slots, openings, bumpers and saucers: the scan of the board. The callouts of the three location drawings check them.
- Parts above the board: six photographs, with cameras fitted to artwork that each photograph shares with the scan. That covers the ramp gates, the targets, the drop target, the two ramp emblems, the domes, the reflector on the left side ramp, the Bumblebee flasher, the sign lamps and the Allspark cube. Three of the six photographs show another Megatron figure than the original, so no position rests on that figure in them.
- Motors, the trough, the ball trap and the disc relay: the drawing of the playfield bottom.
- Slingshot coils, the launcher and the coil that rocks Optimus Prime: the same drawing, and three photographs of the underside of a Pro, which has the same assemblies there. The last coil sits at about 0.45, 0.14, under the figure's foot at the left as the player sees it.
- Orbit gates, the flasher caps of the slingshots, the centre-lane slot and the Starscream platform: the assembly drawing (PDF page 46). Photographs of three machines confirm the caps.
- Back panel: photographs of machines of four owners, two of them from sale advertisements, and the drawing of the panel (PDF page 39).

Four parts are shown by nothing but the manual, whose pages are one drawing: the two orbit gates, and the motor and direction relay of the Starscream platform. Each stands inside the controls of its page, and its note says so.

Four positions on the back panel are open and keep the record partial: the bulbs .g1, .g2 and .g6 and the red dome. .g1 is hidden on every photograph, and the photographs of one machine do not hold the others in place.

Several positions are projections, and each device's note says so. The four optos and the three lamps of the Ironhide mini-playfield stand in one row from front to back, but no source says which is which. The two tilt solenoids are not drawn. The limits of the Megatron figure, the Starscream platform and the Optimus ramp stand at their motors. Two identical AC relays switch the Megatron and Optimus motors, and the drawing does not say which is which; each stands at the motor it switches.

`reports/spatial/stern/transformers-limited-edition-2011.md` lists every offset and every reason.

## Lighting notes

One relay switches the whole general illumination (public GI 0) with its four fused circuits B, Y, V and G. The definition places 30 numbered playfield sockets, a red bulb beside the captive-ball lane that no page draws, and six back-panel bulbs. The lighting page prints ten bulbs for the back panel, but the panel's own assembly drawing and parts list (PDF page 39) and the photographs show six.

Four lights around the Megatron figure are easily confused: lamp 48 stands behind the figure's shoulder and moves with it, flasher 28 is a purple dome on the ramp behind it, flasher 17 lights the Decepticon emblem in the left ramp, and flasher 18 sits in a chrome cone above the left side ramp. Flasher 27 has two ribbed caps, a purple one on the left slingshot and a red one on the right, and flasher 31 has two bulbs beside the ramp to Optimus Prime.

The switch-location drawing prints two callouts that belong to no contact of this edition's chart: "14 RT RAMP MADE", although cell 14 is blank, and "55,61 MOTOR SWITCHES" for the Starscream limits, which the chart puts on the dedicated inputs D7 and D8. The definition follows the chart.

"""


def knowledge() -> str:
	text = _replace_once(
		LE_KNOWLEDGE, "**author-ready - physical inventory, PinMAME bindings, custom mechanisms, and recreation behavior validated**",
		"**partial - physical inventory, PinMAME bindings, custom mechanisms, and recreation behavior validated; four of the playfield positions are open**",
	)
	text = _replace_once(text, "## Author construction checklist", SPATIAL_KNOWLEDGE + "## Author construction checklist")
	return _replace_once(
		text, "- `review.pinball-news.transformers.2011`",
		f"- `{SCAN_SOURCE}` and `{PHOTO_SOURCE}`: a scan of the bare playfield and photographs by owners of the machine, retained outside the repository with their addresses and hashes.\n"
		f"- `{RULER_SOURCE}`: the VPW Pro table 2.3.1, SHA-256 `{pro.TABLE_SHA256}`, used as a ruler.\n"
		f"- `{SALE_PHOTO_SOURCE}`: photographs of two more machines in sale advertisements, retained in the same way.\n"
		f"- `{pro.SALE_PHOTO_SOURCE}` and `{pro.UNDERSIDE_SOURCE}`: photographs of the underside of a Pro and the reads on them, shared with that record.\n"
		f"- `{CALLOUT_SOURCE}`, `{CAMERA_SOURCE}`, `{SOCKET_SOURCE}` and `{PHOTOGRAPH_SOURCE}`: the reads and checks behind the positions, under `tools/seeds/stern/`.\n"
		"- `review.pinball-news.transformers.2011`",
	)


# --- Report --------------------------------------------------------------------------------------------
def build_report(definition: dict[str, Any]) -> dict[str, Any]:
	evidence = Evidence()
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if device["spatial"]["status"] != "not_applicable"]
	placements = drawing_callouts.placements_of(definition)
	decisions = drawing_callouts.evaluate(evidence.callouts, placements, evidence.callouts["limit"])
	projections = {device["id"]: device["physical"]["notes"] for device in placed if "projection" in device.get("physical", {}).get("notes", "")}
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": BOUNDS[0], "bottom": BOUNDS[1]}, "x": "0=left, 1=right", "y": "0=rear, 1=apron/player"},
		"source_hashes": {
			"ruler_table_sha256": pro.TABLE_SHA256, "ruler_spatial_seed_sha256": file_sha256(pro.SPATIAL_SEED_PATH),
			**{f"{path.stem.removeprefix(SLUG + '-')}_seed_sha256": file_sha256(path) for path in (CALLOUT_SEED_PATH, CAMERA_SEED_PATH, SOCKET_SEED_PATH, PHOTOGRAPH_SEED_PATH)},
			"underside_seed_sha256": file_sha256(pro.UNDERSIDE_SEED_PATH),
		},
		"retained_manifests": {f"review-artifacts/{MACHINE_ID}/{name}": digest for name, digest in RETAINED_MANIFESTS.items()},
		"placed_device_count": len(placed), "placement_count": sum(len(device["spatial"]["placements"]) for device in placed), "not_applicable_device_count": len(devices) - len(placed),
		"drawing_callout_check": drawing_callouts.summary(evidence.callouts, decisions, CALLOUT_SEED_PATH.relative_to(ROOT).as_posix(), file_sha256(CALLOUT_SEED_PATH)),
		"other_checks": {identifier: {"reason": REASONS[result["check"]], **result} for identifier, result in confirm_unsettled(definition, evidence).items()},
		"placed_by": {identifier: f"{method} {name}" for identifier, method, name in _methods(definition)},
		"assembly_drawing": {"tested_controls": sum("corner" not in control for control in evidence.callouts["pages"]["p46"]["controls"]), "largest_offset": evidence.drawing_offset, "limit": CORNER_LIMIT},
		"mini_playfield": {key: evidence.mini[key] for key in ("held_out_max", "optos_row", "lamps_row")},
		"back_panel": evidence.panel, "photo_cameras": evidence.cameras, "lamp_sockets": evidence.sockets,
		"photographs": photographs.report(evidence.photographs, ROOT), "underside": underside.report(evidence.underside, ROOT), "single_drawing": sorted(ONE_DRAWING), "projections": projections,
		"unresolved_geometry": [{"placement": identifier, "reason": reason, "needed": UNRESOLVED_NEED} for identifier, reason in UNRESOLVED.items()],
		"promotion_decision": f"partial: {len(UNRESOLVED)} positions stay observed (see unresolved_geometry). Every other used or optional playfield device has a position measured on the Limited Edition's own board, drawings or photographs, or on a coil that a Pro's underside shows where this edition's drawing has it, or a disclosed projection onto its own assembly; every other device has a controlled not-applicable record.",
	}


def _methods(definition: dict[str, Any]) -> list[tuple[str, str, str]]:
	rows = []
	for device in [*definition["inputs"], *definition["outputs"]]:
		key = (device["binding"]["group"].rsplit(".", 1)[1], device["binding"]["device"])
		if device["spatial"]["status"] != "not_applicable" and key in PLACES:
			rows += [(placement["id"], method, name) for placement, (_, method, name) in zip(device["spatial"]["placements"], PLACES[key])]
	return rows


def render_report(report: dict[str, Any]) -> str:
	check, cameras, sockets, panel = report["drawing_callout_check"], report["photo_cameras"], report["lamp_sockets"], report["back_panel"]
	drawing, mini, seen = report["assembly_drawing"], report["mini_playfield"], report["photographs"]
	lines = [
		"# Transformers Limited Edition (Stern, 2011) spatial audit", "",
		f"No table of the Limited Edition exists. The Pro table (SHA-256 `{pro.TABLE_SHA256}`, playfield 952 by 2164 units) is a ruler for the scan and the drawings of the Limited Edition; no position comes from it. {report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a `not_applicable` record.", "",
		"## Why the ruler holds", "",
		f"- Board scan: {sockets['pages']['board']['controls']} objects of the Pro table lie on the holes and inserts of the Limited Edition's own board; each is predicted within {sockets['pages']['board']['leave_one_out_max']} when it is left out.",
		f"- Assembly drawing, PDF page 46: the four corners of its outline alone predict {drawing['tested_controls']} inserts, slots, flippers and a bumper within {drawing['largest_offset']} (limit {drawing['limit']}).",
		f"- Drawing of the playfield bottom, PDF page 48: {sockets['pages']['bottom']['controls']} controls, {sockets['pages']['bottom']['leave_one_out_max']} at most when one is left out.", "",
		"## Drawing callout check", "",
		f"{check['rule']} It validates {check['validated']} of the {check['checked']} placements it checks ([seed](../../../{check['seed']})).", "",
		"A label in a box, or one that stands clear of any part, confirms nothing by itself. Each of those placements needs the check named here:", "",
		"| Placement | Why the callout does not settle it | Check | Against | Offset |", "| --- | --- | --- | --- | --- |",
		*[f"| `{identifier}` | {entry['reason']} | {entry['check']} | {entry.get('against', '')}{', ' if 'against' in entry and 'photographs' in entry else ''}{str(entry['photographs']) + ' photographs' if 'photographs' in entry else ''} | {entry.get('offset', '') if 'against' in entry else ''} |" for identifier, entry in report["other_checks"].items()], "",
		"## Parts above the playfield", "",
		"Six photographs by owners of the machine. The controls of each camera are points of the playfield artwork that the photograph shares with the scan of the board. Parts with an object of the table (`Flasherbase6`, `sw…`) or a part of the assembly drawing (`p46.…`) check the fit, with a limit of {limit}; the others are measured inside the ground that those cover.".format(limit=cameras["limit"]), "",
		"| Photograph | Controls | Largest control error in pixels |", "| --- | --- | --- |",
		*[f"| {key} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in cameras["photos"].items()], "",
		"| Part | x, y | Height above the playfield | Photographs | Largest distance between the reads and the part, pixels | Compared with | Offset |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {part['x']}, {part['y']} | {part['height']} | {part['photos']} | {part['largest_pixels']} | {part.get('object') or ('height of ' + part['level_with'] if 'level_with' in part else None) or ('rear edge' if 'located_y' in part else 'measured')} | {part.get('offset', abs(part['located_y']) if 'located_y' in part else '')} |" for name, part in cameras["parts"].items()], "",
		_load(CAMERA_SEED_PATH)["read_by"]["notes"], "",
		"## Ironhide mini-playfield", "",
		f"A photograph from above is fitted by six posts of the mini-playfield that the assembly drawing also shows; two posts left out are predicted within {mini['held_out_max']}. Four small openings lie at {', '.join(f'{x}, {y}' for x, y in mini['optos_row'])} and three groups of light-emitting diodes at {', '.join(f'{x}, {y}' for x, y in mini['lamps_row'])}.", "",
		"## Back panel", "",
		f"The assembly drawing shows six bulb holes in an even row. The published places of the bulbs 2 to 5 come from three photographs of two machines; each is predicted within {panel['left_out_max']} by the drawing and the other three. The row puts the bulbs 1 and 6 at x {panel['x'][1]} and {panel['x'][6]}; the drawing shows the sixth above the red dome, which the photographs place {panel['sixth_bulb_to_dome']} from it.", "",
		f"The photographs below test these places. Each camera is fitted with {len(seen['lenses'])} lenses, because artwork on the flat board fixes a lens only loosely. A light is validated when the two photographs of machine 1 hold it within {seen['panel_limit']} along the panel and within {photo_cameras.PANEL_DEPTH} of the rear edge, whatever the lens and with the read error at its worst, and when all other sources agree within {seen['panel_limit']}: one photograph each of the machines 2 and 3, for any depth within {photo_cameras.PANEL_DEPTH} of the rear edge, and the drawing. "
		f"The drawing gives the holes as shares of the printed sheet, which stands centred on the board; its width is taken from {seen['panel_drawing']['sheet_width'][0]} of the board's, the least that its right end on two photographs of machine 2 allows, to the whole board's. That end was read once.", "",
		"| Photograph | Machine | Shows | Controls | Root mean square in pixels |", "| --- | --- | --- | --- | --- |",
		*[f"| {key} | {photo['machine']} | {photo['locator']} | {photo['controls']} | {photo['rms_pixels']} |" for key, photo in seen["photos"].items()], "",
		"| Light | Published x | Photographs | Farthest along the panel, all lenses and read error | Depth range (y) | Lines of sight miss by, pixels | Holds |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| `{name}` | {light['published_x']} | {machine} | {pair['worst_x_offset']['lenses_and_read_error']} | {pair['y_range']['lenses_and_read_error'][0]} to {pair['y_range']['lenses_and_read_error'][1]} | {pair['largest_pixels_off']} | {'yes' if pair['holds'] else 'no'} |" for name, light in seen["panel"].items() for machine, pair in light["pairs"].items()], "",
		"| Light | Published x | " + " | ".join(f"Photograph {key} alone, x" for key in next(iter(seen["panel"].values()))["alone"]) + " | Drawing, x | Validated |", "| --- | --- | --- | --- | --- | --- |",
		*[f"| `{name}` | {light['published_x']} | " + " | ".join(f"{low} to {high}" for low, high in light["alone"].values()) + f" | {'{} to {}'.format(*light['drawing']) if 'drawing' in light else ''} | {'yes' if light['holds'] else 'no'} |" for name, light in seen["panel"].items()], "",
		"The two photographs of machine 2 were both taken from low in front, so they leave the depth open, and with it the place along the panel. Machine 1 was photographed once from low in front and once from beside the right rail and nearly twice as high, which holds both, although their lines of sight pass each other by the distance shown.", "",
		"## Flasher caps of the slingshots", "",
		"The middle of each cap's flat top on photographs of three machines, against its place on the assembly drawing:", "",
		"| Cap | Photographs | Place on the photographs | Drawn | Farthest offset, all lenses | With the read error |", "| --- | --- | --- | --- | --- | --- |",
		*[f"| `{name}` | {entry['photographs']} | {entry['x']}, {entry['y']} | {entry['drawn'][0]}, {entry['drawn'][1]} | {entry['worst_offset']['lenses']} | {entry['worst_offset']['lenses_and_read_error']} |" for name, entry in seen["caps"].items()], "",
		seen["read_by"]["method"], "",
		"## Coils under the playfield", "",
		"Three photographs of the underside of a Pro, fitted to the holes of the Limited Edition's own board, against the drawing of the playfield bottom (PDF page 48). The Transformers Pro report describes the method. The last column gives the largest distance from the drawing with every lens and with the readers' largest disagreement; the limit is {limit}. The winding is not drawn by itself, so it is compared with its own middle place.".format(limit=report["underside"]["limit"]), "",
		"| Part | x, y | Drawn | Farthest offset |", "| --- | --- | --- | --- |",
		*[f"| {part['what']} | {part['x']}, {part['y']} | {', '.join(map(str, part['drawn'])) if 'drawn' in part else 'not by itself'} | {part['worst_offset']['lenses_and_read_error']} |" for name, part in report["underside"]["parts"].items() if any(name in pro.UNDERSIDE_PARTS[identifier] for identifier, entry in report["other_checks"].items() if entry["check"] == "underside")], "",
		"## General-illumination sockets", "",
		f"The limit is {sockets['limit']}. The holes of the board place the sockets, and the drawing of the playfield bottom shows a socket in them. The four sockets in the slingshot openings are not on that drawing; a photographed underside of a Pro shows them.", "",
		"| Socket | x, y | Placed by | Bottom drawing offset | Underside offset | Surrounded fit | Beyond the controls |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {entry['x']}, {entry['y']} | {entry['placed_by']} | {entry.get('bottom_offset', '')} | {entry.get('underside_offset', '')} | {entry.get('bracket_offset', '')} | {', '.join(f'{page} {beyond}' for page, beyond in entry['beyond_controls'].items())} |" for name, entry in sockets["sockets"].items()], "",
		"## What places each device", "", "| Placement | Read |", "| --- | --- |",
		*[f"| `{identifier}` | {text} |" for identifier, text in report["placed_by"].items()], "",
		"## Projections", "",
		"The published position of each of these devices stands for something else than the part itself:", "",
		*[f"- `{identifier}`: {text}" for identifier, text in report["projections"].items()], "",
		"## Places that rest on one factory drawing alone", "",
		"Nothing but the manual shows these parts, and its pages are one drawing. Each part is drawn itself and stands inside the controls of its page:", "",
		*[f"- `{identifier}`" for identifier in report["single_drawing"]], "",
		"## Open positions", "",
		*[f"- `{entry['placement']}`: {entry['reason']} Needed: {entry['needed']}" for entry in report["unresolved_geometry"]], "",
		"## Promotion decision", "", report["promotion_decision"], "",
	]
	return "\n".join(lines)


# --- Generation ----------------------------------------------------------------------------------------
def artifacts() -> tuple[tuple[Path, bytes], ...]:
	definition = build_definition()
	report = build_report(definition)
	return (
		(DEFINITION_PATH, canonical_bytes(definition)),
		(KNOWLEDGE_PATH, knowledge().encode("utf-8")),
		(REPORT_PATH, canonical_bytes(report)),
		(REPORT_MARKDOWN_PATH, render_report(report).encode("utf-8")),
	)


def generate() -> None:
	for path, content in artifacts():
		write_bytes(path, content)


def check() -> None:
	if STALE_AUTHOR_READY_PATH.exists():
		raise RuntimeError(f"stale finished definition: {STALE_AUTHOR_READY_PATH}")
	for path, content in artifacts():
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"Transformers Limited Edition artifact drift: {path}")


def verify_retained(review_artifacts: Path) -> int:
	"""Hash every retained file that the seeds and sources rest on."""
	callouts = _load(CALLOUT_SEED_PATH)
	checked = drawing_callouts.verify_retained(callouts, ROOT, None, review_artifacts)
	images = [photo["image"] for photo in _load(CAMERA_SEED_PATH)["photos"].values()] + [page["image"] for page in _load(SOCKET_SEED_PATH)["pages"].values()]
	for image in [*images, callouts["mini_playfield"]["image"], callouts["back_panel"]["image"]]:
		if file_sha256(review_artifacts / image["path"]) != image["sha256"]:
			raise ValueError(f"retained image changed: {image['path']}")
		checked += 1
	for name, digest in RETAINED_MANIFESTS.items():
		directory = review_artifacts / MACHINE_ID / name
		if file_sha256(directory / "manifest.json") != digest:
			raise ValueError(f"retained manifest changed: {directory}")
		for entry in load_json(directory / "manifest.json")["files"]:
			if file_sha256(directory / entry["path"]) != entry["sha256"]:
				raise ValueError(f"retained file changed: {directory / entry['path']}")
			checked += 1
	return checked + (4 if photographs.verify_external(ROOT) else 0) + (3 if underside.verify_external(ROOT) else 0)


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
		print("The Transformers Limited Edition artifacts match the curator.")
	else:
		generate()


if __name__ == "__main__":
	main()

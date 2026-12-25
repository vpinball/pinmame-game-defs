#!/usr/bin/env python3
"""Build the Transformers Pro definition: the shared physical inventory plus a position for every playfield device.

The inventory comes from ``tools/curate_transformers.py``. The positions come from the retained Pro table, frozen in
``tools/seeds/stern/transformers-pro-2011-spatial.json``, and from four seeds that check or measure them:

- ``-callouts.json``: the callouts of the three factory location drawings (``tools/drawing_callouts.py``);
- ``-cameras.json``: photographs of two machines and the factory flyer, which place the parts that stand above the playfield
  (``tools/photo_cameras.py``);
- ``-sockets.json``: a scan of the bare playfield, photographs of two lit undersides and two factory drawings, which
  place the general-illumination sockets (``tools/lamp_sockets.py``);
- ``-underside.json``: photographs of the underside of another machine, which hold the coils and the ramp motor's switches
  (``tools/transformers_pro_underside.py``).

The geometry seed also holds which object the table's script or its lamp numbers tie to each address. A device placed on another
object needs an entry in ``BINDING_OVERRIDES``, and a device whose callout marks no part needs the check that ``OTHER_CHECKS`` names.
The positions in ``UNRESOLVED`` lack that check. They stay observed and keep the record partial.

    python tools/curate_transformers_pro_spatial.py --regenerate | --check | --verify-retained
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Callable

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import drawing_callouts  # noqa: E402
import lamp_sockets  # noqa: E402
import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
import transformers_pro_underside as underside  # noqa: E402
from curate_transformers import CORE_SOURCE, MANUAL_SOURCE, PRO_KNOWLEDGE, PRO_VPX_SOURCE, REVIEW_SOURCE, build  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes  # noqa: E402
from playfield_register import distance, homography, hull, inside, project  # noqa: E402

MACHINE_ID = "stern.transformers-pro.2011"
SLUG = "transformers-pro-2011"
BOUNDS = (952.0, 2164.0)
TABLE_SHA256 = "e33eea31994e327bc11dec5348e66618f7713486680e302f3e87a7cbdde67469"
TABLE_BYTES = 206766080
TABLE_NAME = "Transformers Pro (Stern 2011) v.2.3.1.vpx"
TABLE_DIRECTORY = "stern/transformers-pro-2011/vpw-2.3.1"
EMBEDDED_SCRIPT_SHA256 = "9233c306cce78e9cd7848aab7fc10fb11b348c02f837437c3eb537b736c13e86"
EXTRACTION_MANIFEST_SHA256 = "6977294e5af1a052c381730fa09815bae9519336cc75293c17a183f0edd48fcb"

SEEDS = ROOT / "tools/seeds/stern"
SPATIAL_SEED_PATH = SEEDS / f"{SLUG}-spatial.json"
CALLOUT_SEED_PATH = SEEDS / f"{SLUG}-callouts.json"
CAMERA_SEED_PATH = SEEDS / f"{SLUG}-cameras.json"
SOCKET_SEED_PATH = SEEDS / f"{SLUG}-sockets.json"
UNDERSIDE_SEED_PATH = ROOT / underside.SEED
DEFINITION_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
STALE_AUTHOR_READY_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")

TABLE_SOURCE = "vpx-table.transformers-pro-vpw-2.3.1"
CALLOUT_SOURCE = "evidence.transformers-pro-drawing-callouts"
CAMERA_SOURCE = "evidence.transformers-pro-photo-cameras"
SOCKET_SOURCE = "evidence.transformers-pro-lamp-sockets"
PHOTO_SOURCE = "photo.transformers-pro.pinside-1184"
SCAN_SOURCE = "scan.transformers-playfield"
UNDERSIDE_SOURCE = "evidence.transformers-pro-underside"
SALE_PHOTO_SOURCE = "photo.transformers-pro.pinside-sale-207562"
PHOTO_DIRECTORY = f"{MACHINE_ID}/photos"
PHOTOS = {
	"pinside-1184-c5738108fe93.jpg": "the playfield from above, lamps off",
	"pinside-1184-445e01898367.jpg": "the playfield from above, lamps on",
	"pinside-1184-5c54f798d6d7.jpg": "the playfield from the front, lamps on",
	"pinside-1184-c07d52e56560.jpg": "the underside, lamps on",
	"pinside-1184-67dee74be961.jpg": "the underside, lamps off",
	"pinside-1184-483e29596093.png": "the factory flyer of the Pro",
	"pinside-club-7505955d8730.jpg": "the Megatron figure and the ramps of a second Pro, lamps on",
	"pinside-club-6a579bbb7400.jpg": "the whole playfield of a third Pro, lamps on; read but not used",
}
RETAINED_MANIFESTS = {
	"photos": "ca86f2cba3210797cf3dbea63373922c7e8df71fc4007fc1f0badddf4c6cd365",
	"photo-reads": "8811c55dc3d13967ad3af90f5115a0c6793be02b100d8f88d09a1be1b587255d",
	"callout-check": "3a9136cbe07e428a431c43d3eec86bdf269d5a75726087db558f7c6f24d9f102",
	"scan": "97895dc3a93f796e92fd8468e43b8a3189312814bd20afe5da9a9e2a41e8eecc",
	"pinball-news": "2d34c60c4b698ad80b21659636c8b25ab8f28b0dfa6e725c7db48ad2c758fc2b",
}
SECOND_READS = (f"{MACHINE_ID}-second-reads", "48ef76eef12e156751bcf3adc5df4c746b5250f96d4e6988f7441bae012d9fae")

BACK_PANEL_BULBS = tuple(f"CabLightR{number:03d}" for number in range(1, 7))

# Public address -> table object, for the switches whose own part the table models.
SWITCH_OBJECTS = {
	1: "sw1p", 2: "sw2", 3: "sw3", 4: "sw4", 5: "sw5", 6: "sw6", 7: "sw7", 8: "sw8", 10: "sw10", 11: "sw11", 12: "sw12", 13: "sw13", 14: "sw14",
	22: "sw22", 23: "sw23", 24: "sw24", 25: "sw25", 28: "sw28", 29: "sw29", 30: "Bumper1", 31: "Bumper2", 32: "Bumper3", 34: "sw34", 35: "sw35",
	37: "sw37", 45: "sw45", 46: "sw46", 49: "sw49", 50: "sw50", 51: "sw51", 81: "RightFlipper", 83: "LeftFlipper",
}
OUTPUT_OBJECTS = {
	1: "BallRelease", 3: "KickerMegaTron", 5: "RGate", 9: "Bumper1", 10: "Bumper2", 11: "Bumper3", 15: "LeftFlipper", 16: "RightFlipper",
	17: "f17", 18: "Flasherbase3", 21: "Flasherbase5", 22: "sw3", 23: "Flasherbase4", 25: "f25", 26: "Flasherbase2", 27: "Flasherbase1",
	31: "f31", 32: "Flasherbase6",
}
# The figure that the table's script rocks for output 12; the coil itself is measured on the photographs of the underside.
FIGURE_OBJECT = "OptimusPrime"
# Lamp address -> table object; the bulbs of the lit sign and the light at the top of the figure are measured on the photographs instead.
LAMP_OBJECTS = {address: f"li{address}" for address in [*range(3, 53), 54, 57, *range(59, 63)]}
# Devices placed on another object than the one the table ties to their address: the object each must stand on, and why.
BINDING_OVERRIDES = {
	("switch", 1): ("sw1p", "the script's hit wall sw1 stands for this drawn target"),
	("switch", 81): ("RightFlipper", "the table has no end-of-stroke contact; the flipper stands for it"),
	("switch", 83): ("LeftFlipper", "the table has no end-of-stroke contact; the flipper stands for it"),
	("solenoid", 9): ("Bumper1", "the script fires no coil; the bumper of switch 30 stands for it"),
	("solenoid", 10): ("Bumper2", "the script fires no coil; the bumper of switch 31 stands for it"),
	("solenoid", 11): ("Bumper3", "the script fires no coil; the bumper of switch 32 stands for it"),
	("solenoid", 26): ("Flasherbase2", "the script drives the two slingshot domes the wrong way round"),
	("solenoid", 27): ("Flasherbase1", "the script drives the two slingshot domes the wrong way round"),
}
# Address -> part of the camera seed that places it.
CAMERA_OUTPUTS = {20: "right-ramp-spotlight", 28: "megatron-lamp"}
CAMERA_LAMPS = {53: "sign-special", 55: "sign-extra-ball", 58: "megatron-head"}
# The photographs on which a reader found each part that no table object stands for; no other view of it is accepted.
MEASURED_VIEWS = {"megatron-head": "BC", "sign-special": "ABC", "sign-extra-ball": "ABC", "right-ramp-spotlight": "AC", "megatron-lamp": "PR"}
# The playfield sockets found fitted, by circuit; ``x`` is the bulb whose circuit is unknown.
GI_SOCKETS = tuple(f"{circuit}{number}" for circuit, count in (("b", 10), ("y", 7), ("v", 11), ("x", 1)) for number in range(1, count + 1))
# Distance in plan between neighbouring balls, in table units: those of the trough touch, those in the ball trap rest on its slope.
BALL_PITCH = {"trough": 50.0, "ball-trap": 29.0}
# What a callout read must point at to confirm a part.
PART_POINTS = {"symbol_centre", "label_beside_part"}
# The seeds as reviewed, by the digest of their canonical content: a changed read has to be read again on its photograph or drawing.
REVIEWED_SEEDS = {
	SPATIAL_SEED_PATH: "2046ee9a74524f8387c4714c8b8b0c4c229375ce736e1f8bae94a51a2bc64b62",
	CALLOUT_SEED_PATH: "ecf9ab55926eb81c4b8b223f6105add217451e16ca29992070b3ba7c7e0b17cc",
	CAMERA_SEED_PATH: "ba08e0e603c36270e937f980ac109e3d6782cb9a1c4e47844d6caf872769b1cf",
	SOCKET_SEED_PATH: "060e81cd3911f690a2e66b21d733e7cdf36ea74f506803bd2e54dc50d1a88d6c",
	UNDERSIDE_SEED_PATH: "d09ed8f56149876fdaf412951713eadb8012fdb0c72f47bcb64f1e0fa8188303",
}
# Placement -> the parts on the photographs of the underside that must hold for it. The coils of the slingshots and the launcher take
# the drawn place, and the coil under the figure its measured winding. The two switches of the ramp motor and its relay share the point
# midway between the measured switches.
UNDERSIDE_PARTS = {
	"device.auto-launch.effect": ("launcher-foot-left", "launcher-foot-right"), "device.left-slingshot.effect": ("left-slingshot-coil",), "device.right-slingshot.effect": ("right-slingshot-coil",),
	"device.optimus-prime-bash-solenoid.effect": ("bash-coil-winding", "bash-coil-screw-front", "bash-coil-screw-rear"),
	"switch.optimus-ramp-up.sensor": ("ramp-switch-left", "ramp-switch-right"), "switch.optimus-ramp-down.sensor": ("ramp-switch-left", "ramp-switch-right"),
}
UNDERSIDE_OUTPUTS = (2, 12, 13, 14)
UNDERSIDE_SWITCHES = (43, 44)
# The contacts of the trough and the ball trap, each measured under its own device ID.
SOCKET_SWITCHES = (18, 19, 20, 21, 38, 39, 40, 41, 42)
ROWS = ["switch.trough-1-right", "switch.trough-2", "switch.trough-3", "switch.trough-4-left", "switch.megatron-lock-jam", "switch.megatron-lock-1", "switch.megatron-lock-2", "switch.megatron-lock-3", "switch.megatron-lock-4"]
# Placement measured on one drawing -> the same assembly on the drawing of the playfield bottom.
DRAWN_TWICE = {
	"switch.trough-1-right.sensor": "drawn.trough-exit", "switch.megatron-lock-2.sensor": "drawn.ball-trap",
}
# Placements that a callout does not settle: it stands clear of any part, serves several parts or is not printed. Each names the
# check that settles it instead: a part on the ``photographs``, a ``socket`` seen on an underside, a feature of the ``board``,
# a place measured on a ``drawing``, a part on the photographs of the ``underside``, a ``point`` of the socket seed, or a
# ``projection`` that the device's note must disclose. An ``open`` position has none and is listed in UNRESOLVED.
OTHER_CHECKS = {
	**{identifier: ("photographs", None) for identifier in (
		"device.allspark-flasher.emitter", "device.left-slingshot-flasher.emitter", "device.megatron-flasher.emitter",
		"device.right-slingshot-flasher.emitter", "lamp.extra-ball-55.emitter", "lamp.megatron-top-58.emitter", "lamp.special-53.emitter",
		"switch.energon-center-target.sensor", "switch.energon-left-target.sensor", "switch.left-ramp-entrance.sensor",
		"switch.right-orbit-spinner.sensor", "switch.right-ramp-entrance.sensor",
	)},
	**{identifier: ("open", None) for identifier in (
		"device.bumblebee-flasher.emitter", "device.decepticon-flasher.emitter", "device.left-ramp-flasher.emitter", "device.optimus-prime-flasher.emitter", "device.right-ramp-flasher.emitter",
		"switch.left-ramp-exit.sensor", "switch.optimus-prime-target.sensor", "switch.right-ramp-exit.sensor",
	)},
	**{identifier: ("underside", None) for identifier in UNDERSIDE_PARTS},
	**{identifier: ("socket", None) for identifier in ("device.right-side-flasher.emitter", "lamp.megatron-bottom-57.emitter")},
	**{identifier: ("board", None) for identifier in (
		"device.center-lane-arrow-flasher.emitter", "device.megatron-lock-eject.effect", "switch.shooter-lane.sensor", "lamp.bumblebee-captive-ball-30.emitter",
		"lamp.left-outlane-8.emitter", "lamp.left-return-lane-9.emitter", "lamp.right-return-lane-10.emitter", "lamp.right-outlane-11.emitter",
		"lamp.top-lane-red-bottom-49.emitter", "lamp.top-lane-purple-bottom-50.emitter", "lamp.top-lane-purple-top-51.emitter", "lamp.top-lane-red-top-52.emitter",
	)},
	"device.orbit-control-gate.effect": ("drawing", None),
	**{f"switch.{side}-slingshot.sensor.{end}": ("point", f"switch.{side}-slingshot.{end}") for side in ("left", "right") for end in ("upper", "lower")},
	"device.trough-up-kicker.effect": ("point", "drawn.trough-exit"), "switch.trough-jam.sensor": ("point", "drawn.trough-exit"),
	**{identifier: ("projection", None) for identifier in (
		"device.left-flipper.effect", "device.right-flipper.effect", "device.optimus-prime-ramp-motor-relay.effect",
		"switch.left-flipper-end-of-stroke.sensor", "switch.right-flipper-end-of-stroke.sensor",
		"switch.trough-1-right.sensor", "switch.trough-2.sensor", "switch.trough-3.sensor", "switch.trough-4-left.sensor",
		"switch.megatron-lock-jam.sensor", "switch.megatron-lock-1.sensor", "switch.megatron-lock-2.sensor", "switch.megatron-lock-3.sensor", "switch.megatron-lock-4.sensor",
	)},
}
# Controller group and address -> role of the outputs that stand in the cabinet.
CABINET_ROLES = {
	("pinmame.output.solenoid", 8): "cabinet.shaker", ("pinmame.output.solenoid", 24): "cabinet.coin-meter",
	("pinmame.output.lamp", 1): "cabinet.start", ("pinmame.output.lamp", 2): "cabinet.tournament",
}

CHECK_SOURCES = {
	"photographs": (PHOTO_SOURCE, CAMERA_SOURCE), "socket": (PHOTO_SOURCE, SOCKET_SOURCE), "board": (MANUAL_SOURCE, SCAN_SOURCE, SOCKET_SOURCE),
	"drawing": (MANUAL_SOURCE, CALLOUT_SOURCE), "point": (MANUAL_SOURCE, SOCKET_SOURCE), "projection": (MANUAL_SOURCE,),
	"underside": (SALE_PHOTO_SOURCE, SCAN_SOURCE, MANUAL_SOURCE, UNDERSIDE_SOURCE), "open": (MANUAL_SOURCE,),
}
# The positions without the evidence that a finished record needs: what is missing, and the part of the camera seed whose reads do not hold.
_PANEL = "Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs."
UNRESOLVED = {
	**{f"gi.master.emitter.g{number}": (_PANEL, None) for number in range(1, 7)},
	"device.bumblebee-flasher.emitter": ("The second reader could not make out the reflector with confidence on either photograph, and the two reads lie 15 pixels apart on one.", "right-ramp-spotlight"),
	"device.decepticon-flasher.emitter": ("The place is the table's light. The second reader found the emblem in front of the lamp on one photograph only, so nothing measures it.", None),
	"device.optimus-prime-flasher.emitter": ("The place is the table's light. No photograph shows the bulb, and the box of the coil drawing marks no part.", None),
	"device.left-ramp-flasher.emitter": ("Two photographs of one machine and two of others show the dome near the table's, but over the lenses that their controls allow neither pair holds it within the limit.", "left-ramp-dome"),
	"device.right-ramp-flasher.emitter": ("Three photographs show the dome, but with other lenses and the read error it can lie beyond the limit from the table's dome.", "right-ramp-dome"),
	"switch.left-ramp-exit.sensor": ("The two readers read the wire on photograph C 18 pixels apart, too far to hold the table's place.", "left-ramp-exit-gate"),
	"switch.right-ramp-exit.sensor": ("The two readers read the wire up to 26 pixels apart, too far to hold the table's place.", "right-ramp-exit-gate"),
	"switch.optimus-prime-target.sensor": ("The place is the table's target. The photographs show the figure's chest and not the target, and the two readers read the chest 11 pixels apart on one of them.", "optimus-chest"),
}
UNRESOLVED_NEEDS = {
	"gi": "Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.",
	"device": "Sharp photographs of one machine from two sides that show the bulb or its reflector, or an underside that shows its holder and the colours of its wires.",
	"switch": "Sharp photographs of one machine from two sides that show the switch or its wire.",
}

PROJECTIONS = {
	**{address: "The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22." for address in (18, 19, 20, 21)},
	**{address: "The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter." for address in (38, 39, 40, 41, 42)},
	**{address: "The ramp motor carries a limit switch on each side. Photographs of the underside place the left one at {left} and the right one at {right}, below the board. Their wires do not tell which is the upper and which the lower limit, so both positions are a projection onto the point between the two switches, with an uncertainty of about 0.06." for address in (43, 44)},
	22: "No source shows the contact itself. The position is the table's, a projection onto the exit of the trough that the drawing of the playfield bottom shows there; the uncertainty is about 0.04.",
	10: "The position is the table's gate. On two photographs the wire lies near it, but two readers read it too far apart to hold the place, so the position stays observed.",
	14: "The position is the table's gate. On three photographs the wire lies near it, but two readers read it too far apart to hold the place, so the position stays observed.",
	51: "The target is the figure's left leg. The position is the centre of the table's target, a wall across the front of the figure; it is a projection onto the figure, with an uncertainty of about 0.05 across the playfield. Three photographs show the figure's chest near it but not the target, and two readers read the chest too far apart to hold the place, so the position stays observed.",
	81: "The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.",
	83: "The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.",
}
OUTPUT_NOTES = {
	2: "The coil of the launcher at the lower end of the shooter lane, on the drawing of the playfield bottom. Photographs of the underside show the foot plate beside it within 0.02 of its drawn place. The coil drawing prints the number 0.03 nearer the player, on the same launcher.",
	1: "The position is the table's. The drawing of the playfield bottom shows the exit of the trough, where the kicker works, 0.02 from it.",
	13: "The coil under the playfield, on the drawing of the playfield bottom. Photographs of the underside show the bracket over it within 0.01 of the drawn place. The coil drawing prints the number on the same assembly.",
	14: "The coil under the playfield, on the drawing of the playfield bottom. Photographs of the underside show the bracket over it within 0.01 of the drawn place. The coil drawing prints the number on the same assembly.",
	15: "The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.17, 0.86.",
	16: "The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.70, 0.82.",
	12: "The coil sits under the board on the side of the figure's right foot, which is the left one as the player sees it, and pushes a metal plate on the foot upwards, which rocks the figure back. The position is the middle of its winding, measured on two photographs of the underside. The two screws of its flange lie within 0.022 of their marks on the drawing of the playfield bottom, whose parts list calls it a 30 degree eject assembly for Optimus.",
	17: "The lamp behind the Decepticon emblem that is cut out of the left ramp. No photograph shows the bulb: the position is the table's light, a projection with an uncertainty of about 0.04, and stays observed. An opening for the wires lies 0.02 from it.",
	18: "The red dome beside the left ramp. The position is the table's dome; two photographs of one machine show the dome 0.015 from it, but do not hold it within the limit with every lens, so the position stays observed.",
	19: "The table's light, the drilled hole of the bare playfield and a lit opening on the photograph of the underside agree within 0.03.",
	20: "A chrome cone reflector on a clear post beside the entrance of the right ramp, pointed left at Bumblebee; the bulb is dark on photographs that show the general illumination lit. The position is the centre of the reflector's front rim, placed from two photographs about 0.18 of the playfield width above the surface; the bulb sits deeper in the cone, to the right of it. The table lights the car at 0.781, 0.187 instead, and the drawing's box lies in the right-hand channel at 0.90, 0.28 with no part under it. A second reader could not make out the reflector with confidence, so the position stays observed.",
	25: "A flasher under the OPTIMUS PRIME CHALLENGE insert, which it shares with lamp 59. The position is the centre of the insert, 0.002 from its place on the scan of the bare board: a projection, since the photographs of the undersides show two bulb holders there and do not tell which is the flasher.",
	31: "No photograph shows this bulb. The position is the table's light beside the figure: a projection with an uncertainty of about 0.05, which stays observed. The box of the coil drawing lies 0.02 from it but has no leader to a part. The board has an opening there; on the photographed undersides no flasher holder can be told in it.",
	23: "The red dome at the rear right. The position is the table's dome; three photographs show the dome 0.026 from it, but do not hold it within the limit with every lens and read, so the position stays observed.",
	26: "The dome over the left slingshot. The table's script drives the right-hand dome from output 26 and the left-hand one from output 27; the chart, the location drawing and both labels say the reverse, so the position follows the manual.",
	27: "The dome over the right slingshot. The table's script drives the left-hand dome from output 27; the chart, the location drawing and both labels say the reverse, so the position follows the manual.",
	28: "A single lamp directly behind the Megatron figure, which lights the back of it. Placed on the factory flyer and on a photograph of another machine, which both show it lit, about 0.17 of the playfield width above the surface; its holder is not visible, and the uncertainty is about 0.03. The coil drawing prints the label 0.04 to the left of it. The table's own light for this output is a pool on the playfield in front of the figure.",
	30: "The relay's own position is not documented: the drawing's box stands clear of any part at 0.67, 0.23. The position is a projection onto the ramp motor that the relay switches, between its two limit switches.",
}
LAMP_NOTES = {
	53: "The upper right bulb of the sign beside the right orbit, a red #555; placed from three photographs because the table's light is a pool under the sign.",
	55: "The left bulb of the sign beside the right orbit; placed from three photographs because the table's light is a pool under the sign.",
	57: "A red #555 bulb at the exit of the ball trap, under the figure's platform. The position is the table's light, a projection with an uncertainty of about 0.03: the photograph of the underside shows a lit holder with a red glow 0.012 from it, beside a second red opening, and does not tell which bulb is this lamp.",
	58: "The light at the top of the figure. The position is the figure's head, measured on two photographs, which do not show the lamp itself, so this is a projection onto the figure. On the Limited Edition the bulb stands on a plate behind the figure (PDF page 26). The table's light is a glow on the playfield 0.03 from it.",
}
GI_NOTE = (
	"One relay switches four fused 5.7 V AC circuits, so all of them follow public 0 together. Circuit B (F1) lights ten #44 bulbs at the upper left and middle of the "
	"playfield, circuit Y (F2) seven at the lower left, circuit V (F4) those on the right, and circuit G (F3) the back panel and the #555 bulbs in the coin door: two on machines for "
	"the United States and three on machines for Europe. The quantity counts the two. "
	"The placements are numbered per circuit. Ten and seven sockets were found for B and Y, as printed. For V the page prints ten and eleven were found: seven in the row beside the right orbit, two "
	"at the right slingshot and two at the right return lane; the page notes that quantities may change during production. The row has two more holes, at 0.896, 0.414 and 0.896, 0.458, where the Limited Edition's drawing shows sockets and "
	"the table has lights. On the photographed undersides of two Pros wiring covers both places, so neither is counted; a recreation may light them. "
	".x1 is a bulb that no page draws: it is lit on the undersides of two machines under the opening beside the captive ball, and has no lamp address; its circuit is not known. "
	"{seen} of the {total} playfield sockets are lit on the photographed undersides. The others, {unseen}, are hidden there by the flipper mechanisms and "
	"rest on the drawing of the playfield bottom, the drilled holes and the table's lights; a photograph from above shows the return-lane guides over them lit. The page also says that one bulb of Y and one of V stand above the playfield and are #555; which "
	"sockets those are is not settled. The Pro's back panel has six bulbs on the panel assembly drawing, the front photograph and the table; the lighting drawing, shared with the Limited Edition, prints ten. "
	"They stand on the back panel, just behind the rear edge, and are placed at y 0. Their places along the panel come from the table alone, because only one photograph shows them, so .g1 to .g6 stay observed. The coin-door bulbs have no playfield position."
)
COIN_DOOR_BULBS = 2


def _load(path: Path) -> dict[str, Any]:
	return json.loads(path.read_text(encoding="utf-8"))


def needed_objects() -> list[str]:
	"""Every table object that a placement, a control or a check names, back-panel bulbs aside."""
	names = {*SWITCH_OBJECTS.values(), *OUTPUT_OBJECTS.values(), *LAMP_OBJECTS.values(), FIGURE_OBJECT}
	names.update(control["table_object"] for page in _load(CALLOUT_SEED_PATH)["pages"].values() for control in page["controls"] if "table_object" in control)
	cameras = _load(CAMERA_SEED_PATH)
	names.update(name for photo in cameras["photos"].values() for name in photo["controls"].values())
	names.update(part["object"] for part in cameras["parts"].values() if "object" in part)
	sockets = _load(SOCKET_SEED_PATH)
	names.update(control["object"] for page in sockets["pages"].values() for control in page["controls"] if "object" in control)
	for socket in [*sockets["sockets"].values(), *sockets["other_sockets"].values()]:
		names.update(socket[key] for key in ("object", "table_light") if key in socket)
	return sorted(names)


def table_objects() -> dict[str, tuple[float, float]]:
	seed = _load(SPATIAL_SEED_PATH)
	if seed["table_sha256"] != TABLE_SHA256 or tuple(seed["bounds"]) != BOUNDS:
		raise ValueError("the geometry seed belongs to another table")
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def check_seeds() -> None:
	changed = [path.name for path, digest in REVIEWED_SEEDS.items() if hashlib.sha256(canonical_bytes(_load(path))).hexdigest() != digest]
	if changed:
		raise ValueError(f"seeds other than those reviewed: {changed}")


def check_bindings() -> None:
	"""Every device must stand on the object that the table ties to its address, or say why not."""
	bound = _load(SPATIAL_SEED_PATH)["bindings"]
	used = set()
	for kind, objects in (("switch", SWITCH_OBJECTS), ("solenoid", OUTPUT_OBJECTS), ("lamp", LAMP_OBJECTS)):
		for address, name in objects.items():
			tied = bound[kind].get(str(address), [])
			if name in tied:
				continue
			if BINDING_OVERRIDES.get((kind, address), ("",))[0] != name:
				raise ValueError(f"{kind} {address} stands on {name}, but the table ties it to {tied or 'nothing'}")
			used.add((kind, address))
	if used != set(BINDING_OVERRIDES):
		raise ValueError(f"binding overrides without a use: {sorted(set(BINDING_OVERRIDES) - used)}")


# --- Placements ----------------------------------------------------------------------------------------
def _provenance(refs: tuple[str, ...], status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(refs)}


def _locate(device: dict[str, Any], role: str, positions: list[tuple[str, float, float]], refs: tuple[str, ...], status: str = "validated") -> None:
	device["spatial"] = {"status": status, "placements": [
		{"id": ".".join(filter(None, (device["id"], role, suffix))), "role": role, "space": "playfield", "x": x, "y": y, "provenance": _provenance(refs, status)}
		for suffix, x, y in positions
	]}


def _not_applicable(device: dict[str, Any], reason: str, *refs: str) -> None:
	device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": _provenance(refs)}


def _note(device: dict[str, Any], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


class Evidence:
	"""The five seeds and what they evaluate to."""

	def __init__(self) -> None:
		check_bindings()
		self.objects = table_objects()
		self.callouts = _load(CALLOUT_SEED_PATH)
		camera_seed = _load(CAMERA_SEED_PATH)
		views = {name: "".join(sorted(part["reads"])) for name, part in camera_seed["parts"].items() if "object" not in part and "agrees_with" not in part}
		if views != MEASURED_VIEWS:
			raise ValueError(f"parts measured on other photographs than those reviewed: {views}")
		self.cameras = photo_cameras.evaluate(camera_seed, self.objects)
		self.socket_seed = _load(SOCKET_SEED_PATH)
		self.sockets = lamp_sockets.evaluate(self.socket_seed, self.objects)
		self.photograph_stability = self._stability(camera_seed)
		self.underside = underside.measure(self._page("board"), self._page("bottom"), ROOT)
		for key, page in self.callouts["pages"].items():
			for control in page["controls"]:
				name = control.get("corner") or control["table_object"]
				target = lamp_sockets.CORNERS[name] if "corner" in control else self.objects[name]
				if max(abs(a - b) for a, b in zip(control["xy"], target)) > 0.0001:
					raise ValueError(f"{key}: a control does not lie at {name}")
		for identifier, name in DRAWN_TWICE.items():
			offset = distance(self.drawn(identifier), self.point(name))
			if offset > self.callouts["limit"]:
				raise ValueError(f"{identifier}: the drawing of the playfield bottom shows it {offset:.3f} away")

		for name, pitch in BALL_PITCH.items():
			ends = [self.point(self.socket_seed["rows"][name]["points"][i]) for i in (0, -1)]
			spacing = distance(*[(x * BOUNDS[0], y * BOUNDS[1]) for x, y in ends]) / (len(self.socket_seed["rows"][name]["points"]) - 1)
			if abs(spacing - pitch) > 1:
				raise ValueError(f"{name}: its balls would lie {spacing:.1f} units apart")
		if [name for row in self.socket_seed["rows"].values() for name in row["points"]] != ROWS:
			raise ValueError("the rows do not list the contacts of the trough and the ball trap in order")

	def _page(self, key: str) -> Callable[[tuple[float, float]], tuple[float, float]]:
		"""The fit that turns a pixel of a page of the socket seed into a point of the playfield."""
		controls = self.socket_seed["pages"][key]["controls"]
		fit = homography([(tuple(control["pixel"]), self.objects[control["object"]] if "object" in control else lamp_sockets.CORNERS[control["corner"]]) for control in controls])
		return lambda pixel: project(fit, tuple(pixel))

	def _stability(self, seed: dict[str, Any]) -> dict[str, Any]:
		"""How far each part that stands for a placement can move over all lenses that the controls allow and with other reads."""
		parts = {name: part for name, part in seed["parts"].items() if "agrees_with" not in part and all(read in seed["photos"][key].get("second_reads", {}) for key, read in part["reads"].items())}
		unread = {part["placement"] for part in seed["parts"].values() if "placement" in part} - {part.get("placement") for part in parts.values()}
		if unread:
			raise ValueError(f"placements whose part no second reader has read: {sorted(unread)}")
		return photo_camera_stability.spreads({**seed, "parts": parts}, self.objects)

	def under_board(self, identifier: str) -> tuple[float, float]:
		"""The place of a part that the photographs of the underside hold; the largest offset must stay within their limit."""
		parts = [self.underside["parts"][name] for name in UNDERSIDE_PARTS[identifier]]
		if not all(part["holds"] for part in parts):
			raise ValueError(f"{identifier}: the photographs of the underside do not hold it")
		if identifier == "device.auto-launch.effect":
			return self.point("drawn.auto-launch-housing")
		if identifier == "device.optimus-prime-bash-solenoid.effect":
			return parts[0]["x"], parts[0]["y"]
		if len(parts) == 1:
			return tuple(parts[0]["drawn"])
		return tuple(round(sum(part[axis] for part in parts) / len(parts), 3) for axis in ("x", "y"))

	def measured(self, identifier: str) -> tuple[float, float]:
		"""A place measured on a location drawing, inside the hull of that page's controls."""
		page = self.callouts["pages"][self.callouts["measurements"][identifier]["page"]]
		place = drawing_callouts.measured(self.callouts, identifier)
		if not inside(place, hull([tuple(control["xy"]) for control in page["controls"]])):
			raise ValueError(f"{identifier}: it lies outside the controls of its drawing")
		return place

	def drawn(self, identifier: str) -> tuple[float, float]:
		return self.measured(identifier) if identifier in self.callouts["measurements"] else self.point(identifier.removesuffix(".sensor"))

	def part(self, name: str) -> tuple[float, float]:
		entry = self.cameras["parts"][name]
		return entry["x"], entry["y"]

	def on_board(self, identifier: str) -> tuple[float, float]:
		"""Where the board scan shows the feature that ``board_checks`` names for a placement."""
		return self._page("board")(self.socket_seed["pages"]["board"]["reads"][self.socket_seed["board_checks"][identifier]["read"]])

	def point(self, name: str) -> tuple[float, float]:
		entry = self.sockets["points"][name]
		return entry["x"], entry["y"]


def _place_switch(device: dict[str, Any], address: int, evidence: Evidence) -> None:
	if address in (26, 27):
		side = "left" if address == 26 else "right"
		_locate(device, "sensor", [(end, *evidence.point(f"switch.{side}-slingshot.{end}")) for end in ("upper", "lower")], (MANUAL_SOURCE, SCAN_SOURCE, SOCKET_SOURCE))
		device.setdefault("physical", {})["quantity"] = 2
		_note(device, "Two leaf contacts behind the slingshot's rubber share the address. Each stands in a routed opening of the bare playfield; the positions are the ends of the two openings nearest the rubber.")
	elif address in SOCKET_SWITCHES:
		_locate(device, "sensor", [("", *evidence.point(device["id"]))], (MANUAL_SOURCE, SOCKET_SOURCE))
	elif address in UNDERSIDE_SWITCHES:
		_locate(device, "sensor", [("", *evidence.under_board(f"{device['id']}.sensor"))], (SALE_PHOTO_SOURCE, SCAN_SOURCE, MANUAL_SOURCE, UNDERSIDE_SOURCE))
	elif address in SWITCH_OBJECTS:
		refs = (TABLE_SOURCE, PRO_VPX_SOURCE)
		if address in (2, 4, 10, 14, 34, 35, 46, 49, 51):
			refs = (*refs, PHOTO_SOURCE, CAMERA_SOURCE)
		_locate(device, "sensor", [("", *evidence.objects[SWITCH_OBJECTS[address]])], refs, _initial(device, "sensor", evidence))
	else:
		raise ValueError(f"switch {address} has no reviewed position")
	if address in PROJECTIONS:
		_note(device, _switch_note(address, evidence))


def _switch_note(address: int, evidence: Evidence) -> str:
	sides = {side: "{x:.3f}, {y:.3f}".format(**evidence.underside["parts"][f"ramp-switch-{side}"]) for side in ("left", "right")}
	return PROJECTIONS[address].format(**sides)


def _initial(device: dict[str, Any], role: str, evidence: Evidence) -> str:
	"""A placement that a callout checks starts as observed and is validated by that check alone."""
	return "observed" if f"{device['id']}.{role}" in evidence.callouts["checks"] else "validated"


def _place_output(device: dict[str, Any], address: int, evidence: Evidence) -> None:
	role = "emitter" if device["kind"] == "flasher" else "effect"
	if address in UNDERSIDE_OUTPUTS:
		_locate(device, role, [("", *evidence.under_board(f"{device['id']}.{role}"))], (MANUAL_SOURCE, SALE_PHOTO_SOURCE, SCAN_SOURCE, UNDERSIDE_SOURCE))
	elif address in CAMERA_OUTPUTS:
		_locate(device, role, [("", *evidence.part(CAMERA_OUTPUTS[address]))], (PHOTO_SOURCE, REVIEW_SOURCE, CAMERA_SOURCE), _initial(device, role, evidence))
	elif address == 19:
		entry = evidence.sockets["sockets"][f"{device['id']}.emitter"]
		_locate(device, role, [("", entry["x"], entry["y"])], (TABLE_SOURCE, SCAN_SOURCE, PHOTO_SOURCE, SOCKET_SOURCE))
	elif address == 30:
		_locate(device, role, [("", *evidence.under_board("switch.optimus-ramp-down.sensor"))], (MANUAL_SOURCE, SALE_PHOTO_SOURCE, SCAN_SOURCE, UNDERSIDE_SOURCE))
	else:
		refs = (TABLE_SOURCE, PRO_VPX_SOURCE)
		if address in (18, 23, 26, 27, 32):
			refs = (*refs, PHOTO_SOURCE, CAMERA_SOURCE)
		_locate(device, role, [("", *evidence.objects[OUTPUT_OBJECTS[address]])], refs, _initial(device, role, evidence))
	if address in OUTPUT_NOTES:
		_note(device, OUTPUT_NOTES[address])


def _place_lamp(device: dict[str, Any], address: int, evidence: Evidence) -> None:
	if address in CAMERA_LAMPS:
		_locate(device, "emitter", [("", *evidence.part(CAMERA_LAMPS[address]))], (PHOTO_SOURCE, CAMERA_SOURCE), _initial(device, "emitter", evidence))
	else:
		refs = (TABLE_SOURCE, PRO_VPX_SOURCE)
		_locate(device, "emitter", [("", *evidence.objects[LAMP_OBJECTS[address]])], refs, _initial(device, "emitter", evidence))
	if address in LAMP_NOTES:
		_note(device, LAMP_NOTES[address])


def _place_gi(device: dict[str, Any], evidence: Evidence) -> None:
	sockets = {name: entry for name, entry in evidence.sockets["sockets"].items() if name in evidence.socket_seed["sockets"]}
	if tuple(sockets) != GI_SOCKETS:
		raise ValueError(f"the sockets are not those found fitted: {sorted(set(sockets) ^ set(GI_SOCKETS))}")
	placements = [(name, entry["x"], entry["y"]) for name, entry in sockets.items()]
	placements += [(f"g{number}", evidence.objects[name][0], 0.0) for number, name in enumerate(BACK_PANEL_BULBS, start=1)]
	_locate(device, "emitter", placements, (MANUAL_SOURCE, TABLE_SOURCE, SCAN_SOURCE, SOCKET_SOURCE))
	for placement in device["spatial"]["placements"]:
		name = placement["id"].rsplit(".", 1)[1]
		if name.startswith("g"):
			placement["provenance"]["source_refs"] = [MANUAL_SOURCE, TABLE_SOURCE, PHOTO_SOURCE]
		elif "unseen" not in sockets[name]:
			placement["provenance"]["source_refs"].append(PHOTO_SOURCE)
		if name == "x1":
			placement["provenance"]["source_refs"] = [SCAN_SOURCE, PHOTO_SOURCE, REVIEW_SOURCE, SOCKET_SOURCE]
	physical = device.setdefault("physical", {})
	physical["quantity"] = len(placements) + COIN_DOOR_BULBS
	physical["location"] = "playfield, back panel and coin door"
	unseen = [name for name, entry in sockets.items() if entry.get("unseen")]
	_note(device, GI_NOTE.format(seen=len(sockets) - len(unseen), total=len(sockets), unseen=", ".join(f".{name}" for name in unseen)))


def place(definition: dict[str, Any], evidence: Evidence) -> None:
	for device in definition["inputs"]:
		group, address = device["binding"]["group"], device["binding"]["device"]
		if group == "pinmame.input.dip":
			_not_applicable(device, "dip_switch", MANUAL_SOURCE)
		elif device["availability"] == "unused":
			_not_applicable(device, "unused", MANUAL_SOURCE)
		elif address in (15, 16) or address <= 0 or 65 <= address <= 72 or address in (82, 84):
			_not_applicable(device, "cabinet_or_service", MANUAL_SOURCE)
		else:
			_place_switch(device, address, evidence)
	for device in definition["outputs"]:
		group, address = device["binding"]["group"], device["binding"]["device"]
		if device["kind"] == "virtual":
			_not_applicable(device, "virtual", CORE_SOURCE)
		elif device["availability"] == "unused":
			_not_applicable(device, "unused", MANUAL_SOURCE)
		elif group == "pinmame.output.gi":
			_place_gi(device, evidence)
		elif (group, address) in CABINET_ROLES:
			device["roles"] = [CABINET_ROLES[group, address]]
			_not_applicable(device, "cabinet_or_service", MANUAL_SOURCE)
		elif group == "pinmame.output.lamp":
			_place_lamp(device, address, evidence)
		else:
			_place_output(device, address, evidence)
	for display in definition["displays"]:
		_not_applicable(display, "cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE)


# --- Sources -------------------------------------------------------------------------------------------
def source_records() -> list[dict[str, Any]]:
	seed = lambda path: {"uri": f"internal:{path.relative_to(ROOT).as_posix()}", "sha256": file_sha256(path)}  # noqa: E731
	contributors = {"license": "NOASSERTION", "attribution": "PinMAME game definitions contributors"}
	photos = "; ".join(f"{name} ({text})" for name, text in PHOTOS.items())
	retained = _load(UNDERSIDE_SEED_PATH)["retained_artifacts"]
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLE_DIRECTORY}/{TABLE_NAME}", "sha256": TABLE_SHA256, "original_filename": TABLE_NAME,
			"locator": (
				f"VPW table 2.3.1 for tf_180, {TABLE_BYTES} bytes, playfield {BOUNDS[0]:g} by {BOUNDS[1]:g}, from https://vpuniverse.com/files/file/15565-transformers-pro-stern-2011/. Its embedded script (SHA-256 {EMBEDDED_SCRIPT_SHA256}) differs from the "
				f"pinned script source in one comment and two kicker-force values only. Geometry and script extracted with vpxtool v0.33.3; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}."
			),
			"license": "NOASSERTION", "attribution": "RobbyKingPin, VPW and the authors credited in the table", "known_working": True, "acquired_at": "2026-12-24T11:43:17Z",
		},
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/transformers/gallery/archive",
			"locator": f"Photographs of Transformers Pro machines in the Pinside game archive: {photos}. The last two come from the owners' thread https://pinside.com/pinball/forum/topic/transformers-club. Retained with their addresses and hashes under review-artifacts/{PHOTO_DIRECTORY}, manifest SHA-256 {RETAINED_MANIFESTS['photos']}. The machine on the first five carries two cone spotlights, at the left slingshot and on the right side, that neither the factory flyer nor the contemporaneous review shows; they are not recorded.",
			"license": "NOASSERTION", "attribution": "Pinside contributors", "acquired_at": "2026-12-24T12:31:00Z",
		},
		{
			"id": SCAN_SOURCE, "kind": "human_review", "uri": f"external:review-artifacts/{MACHINE_ID}/scan/transformers-le-playfield-150dpi.jpg", "sha256": _load(SOCKET_SEED_PATH)["pages"]["board"]["image"]["sha256"],
			"locator": "Scan of a bare Limited Edition playfield, reduced from 600 to 150 dpi. Both editions use the same board pattern here: fifteen slots and holes agree with the Pro table's own objects within 0.003, and the lit sockets on the Pro's underside fall on its holes. It is used for holes, openings and inserts only, never as proof that a part is fitted.",
			"license": "NOASSERTION", "attribution": "Community playfield scan",
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", **seed(CALLOUT_SEED_PATH),
			"locator": f"Reads of every callout on the Pro location drawings, PDF pages 130, 132 and 134, and the check of the placements against them (tools/drawing_callouts.py). Renders and reads are retained under review-artifacts/{MACHINE_ID}/callout-check.",
			**contributors,
		},
		{
			"id": CAMERA_SOURCE, "kind": "human_review", **seed(CAMERA_SEED_PATH),
			"locator": f"Reads of raised parts on three photographs of one Pro, on the factory flyer and on a photograph of another machine, and the cameras fitted to their insert lamps (tools/photo_cameras.py), with the second reads and how far other lenses and reads move each part (tools/photo_camera_stability.py). Reads are retained under review-artifacts/{MACHINE_ID}/photo-reads and review-artifacts/{SECOND_READS[0]}.",
			**contributors,
		},
		{
			"id": SOCKET_SOURCE, "kind": "human_review", **seed(SOCKET_SEED_PATH),
			"locator": "General-illumination sockets placed by the holes of the bare playfield and checked on the lit underside of a Pro, for three bulbs on that of a second Pro in the Pinball News review (review.pinball-news.transformers.2011, page image 099), and on the drawing of the playfield bottom, PDF page 48 (tools/lamp_sockets.py); the inserts and openings of the board that stand for a position; and the places read on the lighting drawing, PDF page 102, for the balls of the trough and the ball trap, and on the scan for the slingshot contacts.",
			**contributors,
		},
		{
			"id": SALE_PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/market/classifieds/ad/207562",
			"locator": f"Three photographs of the raised playfield's underside in a sale advertisement for a Transformers Pro, 2250 by 3000 pixels: the whole board, its rear half and its front half. Retained under manuals/{retained['directory']}, manifest SHA-256 {retained['manifest_sha256']}.",
			"license": "NOASSERTION", "attribution": "Pinside contributors", "acquired_at": "2026-12-25T00:00:00Z",
		},
		{
			"id": UNDERSIDE_SOURCE, "kind": "human_review", **seed(UNDERSIDE_SEED_PATH),
			"locator": f"Reads by two readers of the drilled holes and of nine parts under the board on the three photographs of the underside, and of the same parts on the drawing of the playfield bottom, PDF page 48 (tools/transformers_pro_underside.py). Reads are retained under review-artifacts/{SECOND_READS[0]}, manifest SHA-256 {SECOND_READS[1]}.",
			**contributors,
		},
	]


def refuse_misplaced(definition: dict[str, Any], evidence: Evidence, decisions: dict[str, Any]) -> None:
	"""Compare the published positions with the photographs, and refuse two placements that fit better the other way round."""
	placements = drawing_callouts.placements_of(definition)
	photo_cameras.check_placements(_load(CAMERA_SEED_PATH), evidence.cameras, placements)
	for key, page in decisions["pages"].items():
		measured = [
			(identifier, drawing_callouts.apply(page["callout_fit"], decision["pixel"]))
			for identifier, decision in decisions["placements"].items() if decision["page"] == key and decision["read"] is not None
		]
		photo_cameras.refuse_swaps(measured, placements)


def confirm_unsettled(definition: dict[str, Any], evidence: Evidence) -> dict[str, dict[str, Any]]:
	"""Settle every placement that no callout beside its part confirms by the check that OTHER_CHECKS names; returns the results."""
	placements = drawing_callouts.placements_of(definition)
	records = {placement["id"]: (placement, device.get("physical", {}).get("notes", "")) for device in [*definition["inputs"], *definition["outputs"]] for placement in device["spatial"].get("placements", [])}
	board = lamp_sockets.check_board(evidence.socket_seed, evidence.objects, placements)
	photo_cameras.refuse_swaps([(identifier, evidence.on_board(identifier)) for identifier in board], placements)
	parts = {part["placement"]: name for name, part in reversed(_load(CAMERA_SEED_PATH)["parts"].items())}
	if set(evidence.callouts["excluded_checks"]) != set(OTHER_CHECKS):
		raise ValueError(f"placements without another check, or with one too many: {sorted(set(evidence.callouts['excluded_checks']) ^ set(OTHER_CHECKS))}")
	results = {}
	for identifier, (kind, name) in OTHER_CHECKS.items():
		offset, place = None, placements[identifier]
		extra = {}
		if kind == "photographs" and identifier in parts:
			entry = evidence.cameras["parts"][parts[identifier]]
			offset, limit = distance((entry["x"], entry["y"]), place), evidence.cameras["limit"]
			extra = {"worst_offset": evidence.photograph_stability["parts"][parts[identifier]]["worst"]}
			if extra["worst_offset"] > limit:
				raise ValueError(f"{identifier}: other lenses and reads move it {extra['worst_offset']} away")
		elif kind == "underside":
			evidence.under_board(identifier)
			offset, limit = max(evidence.underside["parts"][name]["worst_offset"]["lenses_and_read_error"] for name in UNDERSIDE_PARTS[identifier]), evidence.underside["limit"]
		elif kind == "open" and identifier in UNRESOLVED:
			offset, limit = 0.0, 0.0
		elif kind == "socket" and "underside_offset" in evidence.sockets["sockets"].get(identifier, {}):
			offset, limit = evidence.sockets["sockets"][identifier]["underside_offset"], evidence.sockets["limit"]
		elif kind == "board" and identifier in board:
			offset, limit = board[identifier], evidence.sockets["limit"]
		elif kind == "drawing" and identifier in evidence.callouts["measurements"]:
			offset, limit = distance(evidence.measured(identifier), place), evidence.callouts["limit"]
		elif kind == "point" and name in evidence.sockets["points"]:
			offset, limit = distance(evidence.point(name), place), evidence.callouts["limit"]
		elif kind == "projection" and "projection" in records[identifier][1]:
			offset, limit = 0.0, 0.0
		if offset is None or offset > limit:
			raise ValueError(f"{identifier}: its check on the {kind} fails")
		refs = records[identifier][0]["provenance"]["source_refs"]
		refs += [source for source in CHECK_SOURCES[kind] if source not in refs]
		results[identifier] = {"check": kind} if kind in ("projection", "open") else {"check": kind, "offset": round(offset, 3), **extra}
	return results


# --- Build ---------------------------------------------------------------------------------------------
def _open_places(definition: dict[str, Any], evidence: Evidence) -> None:
	"""Take the status of a finished position from every place in ``UNRESOLVED``, which must be those that the evidence leaves open."""
	loose = {part for part, moves in evidence.photograph_stability["parts"].items() if moves["worst"] > evidence.cameras["limit"] and "placement" in _load(CAMERA_SEED_PATH)["parts"][part]}
	if loose != {part for _, part in UNRESOLVED.values() if part}:
		raise ValueError(f"the photographs leave other parts open than those reviewed: {sorted(loose)}")
	named = {identifier for identifier in UNRESOLVED if not identifier.startswith("gi.")}
	if named != {identifier for identifier, (kind, _) in OTHER_CHECKS.items() if kind == "open"}:
		raise ValueError("the open positions are not those that OTHER_CHECKS names")
	for device in [*definition["inputs"], *definition["outputs"]]:
		for placement in device["spatial"].get("placements", []):
			if placement["id"] in UNRESOLVED:
				placement["provenance"]["status"] = device["spatial"]["status"] = "observed"


def build_definition() -> dict[str, Any]:
	evidence = Evidence()
	definition = build(False)
	definition["schema_version"] = 2
	definition["coverage"] |= {"status": "partial", "missing": ["spatial_placement"]}
	definition["coverage"]["dimensions"]["spatial_placement"] = "observed"
	definition["sources"] += source_records()
	place(definition, evidence)
	decisions = drawing_callouts.apply_to_definition(definition, evidence.callouts, CALLOUT_SOURCE)
	beside = sorted(identifier for identifier, decision in decisions["placements"].items() if decision["point"] not in PART_POINTS)
	if beside:
		raise ValueError(f"a label that marks no part cannot confirm {beside}")
	refuse_misplaced(definition, evidence, decisions)
	confirm_unsettled(definition, evidence)
	for device in [*definition["inputs"], *definition["outputs"]]:
		for placement in device["spatial"].get("placements", []):
			decision = decisions["placements"].get(placement["id"])
			if decision and decision["agrees"] and MANUAL_SOURCE not in placement["provenance"]["source_refs"]:
				placement["provenance"]["source_refs"].append(MANUAL_SOURCE)
	placements = drawing_callouts.placements_of(definition)
	unreviewed = set(placements) - set(evidence.callouts["checks"]) - set(evidence.callouts["excluded_checks"])
	if any(not identifier.startswith("gi.master.") for identifier in unreviewed):
		raise RuntimeError(f"placements without a check or a reason: {sorted(unreviewed)}")
	unknown = set(evidence.callouts["excluded_checks"]) - set(placements)
	disagreeing = sorted(identifier for identifier, decision in decisions["placements"].items() if not decision["agrees"])
	_open_places(definition, evidence)
	unvalidated = sorted({device["id"] for device in [*definition["inputs"], *definition["outputs"], *definition["displays"]] if device["spatial"]["status"] not in ("validated", "not_applicable")} ^ {re.split(r"\.(?:emitter|sensor)", identifier)[0] for identifier in UNRESOLVED})
	if unknown or disagreeing or unvalidated:
		raise RuntimeError(f"unconfirmed placements: {sorted(unknown)} {disagreeing} {unvalidated}")
	check_seeds()
	return definition


SPATIAL_KNOWLEDGE = """## Lighting

One relay switches the whole general illumination (public GI 0). The lighting page of the manual (PDF page 102) splits it into four fused circuits: B at the upper left and middle (ten #44 bulbs), Y at the lower left (six #44 and one #555), V on the right (nine #44 and one #555) and G on the back panel, with #555 bulbs in the coin door, two for the United States and three for Europe. The definition places 29 playfield sockets and the Pro's six back-panel bulbs. It finds ten sockets for B and seven for Y, as printed, and eleven for V, where the page prints ten; the page itself warns that quantities may change during production. A further bulb, which no page draws, shines up through the opening beside the captive ball on the undersides of two machines. The row beside the right orbit has two more holes, at 0.896, 0.414 and 0.896, 0.458, that carry sockets on the Limited Edition and lights in the table; wiring hides both on the photographs of the Pro, so the definition does not count them. The page is shared with the Limited Edition and draws ten back-panel bulbs. It says that the #555 bulbs of Y and V stand above the playfield but not where, so the definition does not say which sockets carry them.

Three lamps stand behind or inside the Megatron figure and are easily confused: lamp 58 lights the head from inside, lamp 57 is a red #555 at the exit of the ball trap under the figure, and flasher 28 is a bulb behind the figure. Flasher 20 is a chrome cone spotlight on a clear post beside the right ramp entrance, aimed left at Bumblebee; its position is the rim of the reflector. Flasher 17 lights the Decepticon emblem cut out of the left ramp from behind, and flasher 25 shares the OPTIMUS PRIME CHALLENGE insert with lamp 59. Flashers 18, 23, 26 and 27 are domes on the ramps and slingshots, and flasher 32 lights the Allspark cube.

## Spatial coordinate model

Positions are normalized: x 0 is left and 1 right, y 0 the rear and 1 the apron. Most come from the VPW table, whose playfield measures 952 by 2164 units, and are confirmed by the callouts of the three factory location drawings. Four kinds of part needed other evidence:

- Parts above the playfield whose drawing label is a box set aside in free space: photographs of one Pro from three directions, the factory flyer and a photograph of another machine place them. That covers the entries of the ramps, the spinner, the Energon targets, the slingshots' domes, the Allspark cube, the sign lamps 53 and 55, the light at the top of Megatron (58) and flasher 28. For lamp 58 the position is the figure's head; the photographs do not show the lamp itself.
- General-illumination sockets: the drilled holes of a bare playfield place them. The photographed undersides of two Pros show 25 of the 29 lit; the other four, at the return lanes, rest on the factory drawing of the playfield bottom, the holes and the table.
- Coils and motors under the playfield: the drawing of the playfield bottom shows both slingshot coils, the launcher and the coil under Optimus Prime, and three photographs of the underside of one machine agree with it within 0.03. That last coil sits at about 0.45, 0.14, on the side of the foot at the left as the player sees it, and not at the middle of the figure.
- Parts no source draws individually: the trough and ball-trap contacts are spread along the drawn assemblies, the end switches of the ramp stand between the two switches that the photographs of the underside show on its motor, because nothing tells which is which, and the end-of-stroke contacts at the flipper pivots. Where the ramp's relay is mounted is not documented; its position is a projection onto the motor it switches, not a mounting place.

Fourteen positions are open and keep the record partial: the six bulbs of the back panel, which only one photograph shows; flashers 17, 18, 20, 23 and 31; the exits of both ramps (switches 10 and 14); and the target in Optimus Prime's leg (switch 51). They keep the best place at hand, most of them the table's.

`reports/spatial/stern/transformers-pro-2011.md` lists every offset and every reason.

Two table details not to copy: the script drives the right-hand slingshot dome from output 26 and the left-hand one from 27, the reverse of the manual, and the table's lights for lamps 53, 55 and 58 and flashers 20 and 28 are pools of light on the playfield, not the bulbs.

"""


def _replace_once(text: str, old: str, new: str) -> str:
	if text.count(old) != 1:
		raise ValueError(f"the knowledge note must hold this text once: {old!r}")
	return text.replace(old, new)


def knowledge() -> str:
	text = _replace_once(PRO_KNOWLEDGE, "**author-ready - physical inventory, PinMAME bindings, mechanism behavior, and edition differences validated**", "**partial - physical inventory, PinMAME bindings, mechanism behavior, and edition differences validated; fourteen of the playfield positions are open**")
	text = _replace_once(text, "## Author construction checklist", SPATIAL_KNOWLEDGE + "## Author construction checklist")
	return _replace_once(
		text, "- `review.pinball-news.transformers.2011`",
		f"- `{TABLE_SOURCE}`: the VPW Pro table 2.3.1, SHA-256 `{TABLE_SHA256}`, retained outside the repository.\n"
		f"- `{PHOTO_SOURCE}` and `{SCAN_SOURCE}`: photographs of a Pro and a scan of the bare playfield, retained outside the repository with their addresses and hashes.\n"
		f"- `{SALE_PHOTO_SOURCE}`: three photographs of the underside of another Pro, retained outside the repository.\n"
		f"- `{CALLOUT_SOURCE}`, `{CAMERA_SOURCE}`, `{SOCKET_SOURCE}` and `{UNDERSIDE_SOURCE}`: the reads and checks behind the positions, under `tools/seeds/stern/`.\n"
		"- `review.pinball-news.transformers.2011`",
	)


# --- Report --------------------------------------------------------------------------------------------
def build_report(definition: dict[str, Any]) -> dict[str, Any]:
	evidence = Evidence()
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if device["spatial"]["status"] != "not_applicable"]
	seed = evidence.callouts
	decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": BOUNDS[0], "bottom": BOUNDS[1]}, "x": "x/952; 0=left, 1=right", "y": "y/2164; 0=rear, 1=apron/player"},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "extraction_manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			**{f"{path.stem.removeprefix(SLUG + '-')}_seed_sha256": file_sha256(path) for path in (SPATIAL_SEED_PATH, CALLOUT_SEED_PATH, CAMERA_SEED_PATH, SOCKET_SEED_PATH, UNDERSIDE_SEED_PATH)},
		},
		"retained_manifests": {**{f"review-artifacts/{MACHINE_ID}/{name}": digest for name, digest in RETAINED_MANIFESTS.items()}, f"review-artifacts/{SECOND_READS[0]}": SECOND_READS[1]},
		"placed_device_count": len(placed), "placement_count": sum(len(device["spatial"]["placements"]) for device in placed), "not_applicable_device_count": len(devices) - len(placed),
		"drawing_callout_check": drawing_callouts.summary(seed, decisions, CALLOUT_SEED_PATH.relative_to(ROOT).as_posix(), file_sha256(CALLOUT_SEED_PATH)),
		"other_checks": {identifier: {"reason": seed["excluded_checks"][identifier], **result} for identifier, result in confirm_unsettled(definition, evidence).items()},
		"board_offsets": lamp_sockets.check_board(evidence.socket_seed, evidence.objects, drawing_callouts.placements_of(definition)),
		"photo_cameras": evidence.cameras, "photograph_stability": evidence.photograph_stability, "underside": underside.report(evidence.underside, ROOT),
		"photo_placement_offsets": photo_cameras.check_placements(_load(CAMERA_SEED_PATH), evidence.cameras, drawing_callouts.placements_of(definition)),
		"drawn_twice": {identifier: {"part": name, "offset": round(distance(evidence.drawn(identifier), evidence.point(name)), 3)} for identifier, name in DRAWN_TWICE.items()},
		"binding_overrides": {f"{kind} {address}": text for (kind, address), (_, text) in BINDING_OVERRIDES.items()},
		"lamp_sockets": evidence.sockets,
		"projections": {
			**{f"{kind} {address}": text for kind, notes in (("switch", PROJECTIONS), ("output", OUTPUT_NOTES), ("lamp", LAMP_NOTES)) for address, text in sorted({key: _switch_note(key, evidence) if notes is PROJECTIONS else value for key, value in notes.items()}.items())},
			"public GI 0, back panel": "The six bulbs stand on the panel, just behind the rear edge; x comes from the table and y is set to 0.",
		},
		"unresolved_geometry": [{"placement": identifier, "reason": reason, "needed": UNRESOLVED_NEEDS[identifier.split(".")[0]]} for identifier, (reason, _) in UNRESOLVED.items()],
		"promotion_decision": f"partial: {len(UNRESOLVED)} positions stay observed (see unresolved_geometry). Every other used or optional playfield device has a position confirmed on a factory drawing or on photographs of the Pro, or a disclosed projection onto its own assembly; every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	check, cameras, sockets = report["drawing_callout_check"], report["photo_cameras"], report["lamp_sockets"]
	lines = [
		"# Transformers Pro (Stern, 2011) spatial audit", "",
		f"Table SHA-256 `{TABLE_SHA256}`, playfield 952 by 2164 units; extraction manifest `{EXTRACTION_MANIFEST_SHA256}`. {report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a `not_applicable` record.", "",
		"## Drawing callout check", "",
		f"{check['rule']} It validates {check['validated']} of the {check['checked']} placements it checks ([seed](../../../{check['seed']})).", "",
		"A label that stands clear of any part, serves several parts or is not printed confirms nothing. Each of those placements needs the check named here:", "",
		"| Placement | Why the callout does not settle it | Check | Offset |", "| --- | --- | --- | --- |",
		*[f"| `{identifier}` | {entry['reason']} | {entry['check']} | {entry.get('offset', '')} |" for identifier, entry in report["other_checks"].items()], "",
		"## Inserts and openings of the bare board", "",
		f"The scan of the bare board shows {len(report['board_offsets'])} inserts, slots and openings that stand for a published position; the largest offset is {max(report['board_offsets'].values())}, with a limit of {report['lamp_sockets']['limit']}. Two positions that fit better the other way round are refused.", "",
		"## Open positions", "", *[f"- `{entry['placement']}`: {entry['reason']} Needed: {entry['needed']}" for entry in report["unresolved_geometry"]], "",
		"## Parts above the playfield", "",
		"Five photographs are fitted to the table's insert lamps: A, B and C show one Pro, P is the factory flyer, and R shows another machine. Parts with a table object check the fit, and parts seen on both sets of photographs check one set against the other, with a limit of {limit}; the others are measured. The last column compares each part with the published position it stands for. Two placements that fit better the other way round are refused.".format(limit=cameras["limit"]), "",
		"| Photograph | Controls | Largest control error in pixels |", "| --- | --- | --- |",
		*[f"| {key} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in cameras["photos"].items()], "",
		"| Part | x, y | Height above the playfield | Photographs | Compared with | Offset | From the published position |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {part['x']}, {part['y']} | {part['height']} | {part['photos']} | {part.get('object') or part.get('agrees_with') or 'measured'} | {part.get('offset', '')} | {report['photo_placement_offsets'][name]} |" for name, part in cameras["parts"].items() if name in report["photo_placement_offsets"]], "",
		f"Two readers read every part that stands for a position. {photo_camera_stability.describe_spreads()} A part counts only if the first stays within the limit. {photo_camera_stability.describe_ranges(report['photograph_stability']['lenses'])}", "",
		f"| Part | Read error in pixels | Lowest and highest | {photo_camera_stability.SPREAD_COLUMNS} |", "| --- | --- | --- | --- | --- |",
		*[f"| {name} | {moves['read_error_pixels']} | {moves['lowest']} to {moves['highest']} | {moves['worst']} | {moves['mixed']} |" for name, moves in report["photograph_stability"]["parts"].items()], "",
		"## Parts under the playfield", "",
		"Three photographs of the underside of one machine are fitted to {holes} holes of the bare board. They look almost square on to the board, which leaves the focal length open, so every part is located with {lenses} lenses, the same for all three photographs: {focal} of the picture's long side, each with and without distortion. The last three columns give the largest distance from the drawing of the playfield bottom (PDF page 48), or from the part's own middle place where it is not drawn: over the lenses, with every read moved by the readers' largest disagreement, and over every mixture of their reads. The limit is {limit}.".format(
			holes=len(_load(UNDERSIDE_SEED_PATH)["holes"]), lenses=2 * len(report["underside"]["focal_lengths"]), focal=", ".join(map(str, report["underside"]["focal_lengths"])), limit=report["underside"]["limit"]), "",
		"| Part | x, y | x over the lenses | y over the lenses | Drawn | Lenses | With read error | Mixed reads |", "| --- | --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {part['what']} | {part['x']}, {part['y']} | {part['x_range'][0]} to {part['x_range'][1]} | {part['y_range'][0]} to {part['y_range'][1]} | {', '.join(map(str, part['drawn'])) if 'drawn' in part else 'not by itself'} | {part['worst_offset']['lenses']} | {part['worst_offset']['lenses_and_read_error']} | {part['worst_offset']['lenses_and_mixed_reads']} |" for part in report["underside"]["parts"].values()], "",
		"The lamp behind Megatron is hidden or unlit on A, B and C; P and R show it lit. {notes}".format(notes=_load(CAMERA_SEED_PATH)["read_by"]["notes"]) + " With the first of the two photographs that were left out, the lamp would lie 0.014 further to the front.", "",
		"## Assemblies drawn on two factory drawings", "",
		"A second drawing, of the playfield bottom, shows some of the assemblies that were measured on another drawing. It belongs to the Limited Edition, whose board and lower playfield agree with the Pro's. The trough and the ball trap were measured on the lighting diagram, which repeats the same artwork, so for these two the comparison is a second reading and not a second source.", "",
		*[f"- `{identifier}`: {entry['offset']} from `{entry['part']}`." for identifier, entry in report["drawn_twice"].items()], "",
		"## Bindings", "",
		"Every device stands on the object that the table's script or its lamp numbers tie to the same address, except:", "",
		*[f"- {name}: {text}." for name, text in report["binding_overrides"].items()], "",
		"## General-illumination sockets", "",
		f"The limit is {sockets['limit']}. The last column says how far a socket lies outside the controls of each page, where the fit is extrapolated. The photograph of the first underside has no control in the rear quarter. The sockets there, and those along the edges of the board, are therefore also read on the drawing of the playfield bottom, whose controls include the corners of the playfield. A socket that no drawing shows has to lie inside the controls of the board, and a photograph has to predict it by a fit over its controls and the drawn sockets around it; the column before the last gives that offset. Sockets hang below the board, towards that camera, so their images lie slightly outward of their holes. The second underside is a small photograph of another machine and is used for three bulbs in the middle of the playfield.", "",
		"| Socket | x, y | Placed by | Underside offset | Second underside | Bottom drawing offset | Table light offset | Surrounded fit | Beyond the controls |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {entry['x']}, {entry['y']} | {entry['placed_by']} | {entry.get('underside_offset', 'not seen')} | {entry.get('underside-2_offset', '')} | {entry.get('bottom_offset', '')} | {entry.get('table_offset', '')} | {entry.get('bracket_offset', '')} | {', '.join(f'{page} {beyond}' for page, beyond in entry['beyond_controls'].items())} |" for name, entry in sockets["sockets"].items()], "",
		"The drawing of the playfield bottom shows a socket as a disc with a square bracket and a fixing as a plain disc. The seed lists both kinds as they were read, and a socket names its symbol. The lighting diagram repeats this artwork at a smaller size and is not cited as a further source. Three holes stay without a socket: the one at 0.049, 0.355, where the drawing shows none and circuit Y is complete without it, and those at 0.896, 0.414 and 0.896, 0.458, where the Limited Edition's drawing and the table show sockets but wiring hides the places on both photographed undersides of a Pro. A red spot 0.03 from the second was read among the wires; it is not at the socket's place and is not used.", "",
		"## Anchors and projections", "",
		"What the published position of each of these devices stands for, and the limits of its evidence:", "",
		*[f"- {name}: {text}" for name, text in report["projections"].items()], "",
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
			raise RuntimeError(f"Transformers Pro artifact drift: {path}")


def verify_retained(review_artifacts: Path) -> int:
	"""Hash every retained file that the seeds and sources rest on."""
	checked = drawing_callouts.verify_retained(_load(CALLOUT_SEED_PATH), ROOT, None, review_artifacts)
	images = [photo["image"] for photo in _load(CAMERA_SEED_PATH)["photos"].values()] + [page["image"] for page in _load(SOCKET_SEED_PATH)["pages"].values()]
	for image in images:
		if file_sha256(review_artifacts / image["path"]) != image["sha256"]:
			raise ValueError(f"retained image changed: {image['path']}")
		checked += 1
	underside.verify_external(ROOT)
	for name, digest in [*((f"{MACHINE_ID}/{name}", digest) for name, digest in RETAINED_MANIFESTS.items()), SECOND_READS]:
		directory = review_artifacts / name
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
		print("The Transformers Pro artifacts match the curator.")
	else:
		generate()


if __name__ == "__main__":
	main()

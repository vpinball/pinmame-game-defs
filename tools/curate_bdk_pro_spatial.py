#!/usr/bin/env python3
"""Build the Batman: The Dark Knight Pro definition: the shared inventory plus a position for every playfield device.

Four seeds hold the evidence:

- ``-spatial.json``: the objects of a table of this edition, with the addresses that its script ties them to;
- ``-sockets.json``: a scan of the bare playfield, the factory lighting drawing, a photograph of the underside and one of the
  Home Edition's prototype, which shares the board (``tools/lamp_sockets.py``);
- ``-cameras.json``: nine photographs of parts above the playfield, with cameras fitted to artwork that the scan shows
  (``tools/photo_cameras.py``) and with the reads of a second reader (``tools/photo_camera_stability.py``);
- ``-callouts.json``: the callouts of the three factory location drawings (``tools/drawing_callouts.py``), the gates, the spinner and
  the slots read on the coil drawing, the parts of the crane's opto board and the bulbs drawn on the back panel.

``PLACES`` says how each device is placed. A placement that no callout beside its part confirms needs an entry in ``OTHER_CHECKS``.
The positions in ``UNRESOLVED`` lack a check that holds. They stay observed and keep the record partial.

    python tools/curate_bdk_pro_spatial.py --regenerate | --check | --verify-retained
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path
from typing import Any

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import drawing_callouts  # noqa: E402
import lamp_sockets  # noqa: E402
import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
from curate_bdk import CORE_SOURCE, MANUAL_SOURCE, PRO_KNOWLEDGE, PRO_MACHINE_ID as MACHINE_ID, build  # noqa: E402
from curate_transformers_le_spatial import _label_offsets  # noqa: E402
from curate_transformers_pro_spatial import PART_POINTS, _load, _locate, _not_applicable, _note, _replace_once  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes  # noqa: E402
from playfield_register import distance, homography, hull, inside, project  # noqa: E402

SLUG = "batman-the-dark-knight-pro-2008"
SEEDS = ROOT / "tools/seeds/stern"
SPATIAL_SEED_PATH = SEEDS / f"{SLUG}-spatial.json"
CALLOUT_SEED_PATH = SEEDS / f"{SLUG}-callouts.json"
CAMERA_SEED_PATH = SEEDS / f"{SLUG}-cameras.json"
SOCKET_SEED_PATH = SEEDS / f"{SLUG}-sockets.json"
DEFINITION_PATH = ROOT / f"machines/partial/stern/{SLUG}.json"
STALE_AUTHOR_READY_PATH = ROOT / f"machines/author-ready/stern/{SLUG}.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/stern/{SLUG}.md"
REPORT_PATH = ROOT / f"reports/spatial/stern/{SLUG}.json"
REPORT_MARKDOWN_PATH = REPORT_PATH.with_suffix(".md")
BOUNDS = (952.0, 2115.0)

TABLE_NAME = "Batman [The Dark Knight] (Stern 2008).vpx"
TABLE_DIRECTORY = f"stern/{SLUG}/table-1.0.5"
TABLE_SHA256 = "7bcb72629dea94436275bcd9f9de2a882e39fb9aae62d9f3c0f29c51a16513de"
TABLE_BYTES = 297562112
EMBEDDED_SCRIPT_SHA256 = "b3b24e70ffcb3c96d4eebeaec39c1efe3517a019a66c70c5fff4319f891806ad"
EXTRACTION_MANIFEST_SHA256 = "c6678baa84ea15da6436d7d00d44fdf7f32f8946a79f6e8e087c8444dcd03eb7"
SCAN_ORIGINAL_SHA256 = "4340714f9944ac12bcfee750d328ffca412bc50d43c88e0c7fb432f92b8ac19d"

TABLE_SOURCE = "vpx-table.batman-the-dark-knight-pro-1.0.5"
SCAN_SOURCE = "scan.batman-the-dark-knight.playfield"
PHOTO_SOURCE = "photo.batman-the-dark-knight-pro.owners"
PROTOTYPE_SOURCE = "photo.batman-the-dark-knight-home.prototype"
CALLOUT_SOURCE = "evidence.batman-the-dark-knight-pro-drawing-callouts"
CAMERA_SOURCE = "evidence.batman-the-dark-knight-pro-photo-cameras"
SOCKET_SOURCE = "evidence.batman-the-dark-knight-pro-lamp-sockets"

REVIEWED_SEEDS = {
	SPATIAL_SEED_PATH: "6471d14fc3097b60c20bf2714cf9cb8e905578395e9b5660ca40f39ee11fe897",
	CALLOUT_SEED_PATH: "715f8b350d20a81e8909e5354d305011f6c2eccdd132b6f048bbe01c3ac1fd30",
	CAMERA_SEED_PATH: "865c7af265a13bf0870851a98a5fd58061aae58153cc90d47b2b8c5392ece1b3",
	SOCKET_SEED_PATH: "d33de965c5931e7a046d5947252b570141649e6ebd2937eced17f962139ec4db",
}
RETAINED_MANIFESTS = {
	"photos": "ff5f91da9fabc1aa46a2e00b9fb179145e0922ba76ff9019ecf50a1ad75118f5",
	"scan": "18507132c41af6b5fa4f6cc85a6e7ba22e5fe05897f947ec8d71eef47cd5e5cf",
	"callout-check": "5e0d03df037bad85ece47b877486488a78f1d915b7ebf0dd80f773dea372b647",
	"photo-reads": "b0bd37db78e1143b46c3b9c9ed60c3c0ed918ce0669ac855f7bf7966adbbd596",
}
SECOND_READS = (f"{MACHINE_ID}-second-reads", "d910ecfb7f174fffa31140f8770c161c3cd705b81e22ffa2f7b124c202430ea9")

# The table object of each device that the table models. It places the device, or it checks the scan or the photographs that do.
SWITCH_OBJECTS = {
	1: "tsw1", 2: "tsw2", 3: "tsw3", 4: "tsw4", 5: "tsw5", 6: "tsw6", 11: "tsw11", 12: "sw12", 13: "sw13", 14: "sw14", 23: "sw23", 34: "sw34", 35: "sw35", 36: "sw36", 37: "sw37", 38: "tsw38",
	39: "sw39", 41: "sw41", 42: "sw42", 44: "sw44", 45: "psw45", 46: "sw46", 47: "BallDestroy", 48: "sw48", 49: "tsw49", 53: "Sw53", 54: "Sw54", 55: "Sw55", 63: "Sw63", 64: "sw64", 85: "wallcrane1",
}
_LOWER_CASE_LIGHTS = {*range(3, 20), 26, 27, 28, 29, 31, 32, 40, 42, 43, 44, 45, 50, 51, 52, 53, 57}
INSERT_OBJECTS = {
	address: f"{'l' if address in _LOWER_CASE_LIGHTS else 'L'}{address}"
	for address in (*range(3, 30), *range(31, 46), *range(47, 59), *range(63, 68), *range(69, 75), 76, 77, 86, 87, 88)
}
# The script lights the lamp of the first BATMAN letter for three addresses.
BINDING_OVERRIDES = {
	("lamp", 24): ("L24", "the script ties lamps 24 and 25 to the object of lamp 20; the lamp drawing prints 24 at this insert"),
	("lamp", 25): ("L25", "the script ties lamps 24 and 25 to the object of lamp 20; the lamp drawing prints 25 at this insert"),
	("lamp", 77): ("L77", "the script assigns no object to lamp 77; the lamp drawing prints 77 inside this lens"),
}
INSERT_LIMIT = 0.012

# How each device is placed: (kind, address) -> [(suffix, method, name)]. ``table`` is an object of the table, ``board`` a read of the
# scan, ``photo`` a part of the camera seed, ``point`` a place on a photograph of the underside or on the lighting drawing, ``crane`` an
# opto of the crane's board.
PLACES: dict[tuple[str, int], list[tuple[str, str, str]]] = {
	**{("switch", address): [("", "table", SWITCH_OBJECTS[address])] for address in (1, 2, 3, 4, 5, 6, 11, 12, 13, 23, 35, 38, 41, 42, 44, 46, 47, 53, 54, 55, 63, 64)},
	**{("switch", address): [("", "board", f"slot-{address}")] for address in (7, 8, 9, 24, 25, 28, 29, 33)},
	**{("switch", address): [("", "board", f"opening.{name}")] for address, name in {
		30: "pop-left", 31: "pop-right", 32: "pop-front", 36: "joker-opening-left", 37: "joker-opening-rear", 48: "joker-opening-right", 81: "flipper-hole-right", 83: "flipper-hole-left",
	}.items()},
	**{("switch", address): [("", "photo", name)] for address, name in {
		14: "right-standup-target", 34: "left-loop-spinner", 39: "bumper-spinner", 45: "joker-drop-target", 49: "left-standup-target", 85: "crane-front",
	}.items()},
	**{("switch", address): [("", "point", f"trough-{number}")] for address, number in ((18, 4), (19, 3), (20, 2), (21, 1))},
	("switch", 22): [("", "table", "sw21")], ("switch", 52): [("", "point", "joker-shaft")],
	**{("switch", address): [(end, "board", f"opening.sling-{side}-{end}") for end in ("upper", "lower")] for address, side in ((26, "left"), (27, "right"))},
	("switch", 50): [("", "point", "joker-opto-50")], ("switch", 51): [("", "point", "joker-opto-51")],
	**{("switch", address): [("", "crane", str(address))] for address in range(56, 62)},
	**{("solenoid", address): [("", "board", f"opening.{name}")] for address, name in {
		4: "lock-opening", 5: "joker-opening-front", 6: "scarecrow-opening", 7: "joker-opening-front", 9: "pop-left", 10: "pop-right", 11: "pop-front", 13: "left-opening-2", 15: "flipper-hole-left", 16: "flipper-hole-right",
	}.items()},
	**{("solenoid", address): [("", "table", name)] for address, name in {1: "sw21", 3: "sw44", 12: "LGate", 14: "RGate", 23: "F23"}.items()},
	("solenoid", 2): [("", "point", "drawn.auto-launch")],
	("solenoid", 17): [("", "point", "drawn.left-slingshot-coil")], ("solenoid", 18): [("", "point", "drawn.right-slingshot-coil")],
	("solenoid", 19): [("", "board", "arc-end")], ("solenoid", 21): [("", "photo", "back-panel-window")],
	("solenoid", 22): [("left", "board", "hole-11"), ("right", "board", "hole-12"), ("front", "board", "joker-round")],
	("solenoid", 25): [("left", "point", "pop-bumper-bulb-front"), ("rear", "point", "pop-bumper-bulb-rear-left"), ("right", "point", "pop-bumper-bulb-rear-right")],
	("solenoid", 26): [("", "point", "joker-motor")], ("solenoid", 30): [("", "point", "joker-motor")],
	("solenoid", 28): [("", "point", "crane-motor")], ("solenoid", 31): [("", "point", "crane-motor")],
	("solenoid", 27): [("", "photo", "left-dome")], ("solenoid", 29): [("", "photo", "right-dome")],
	("solenoid", 32): [("rear", "board", "hole-31"), ("front", "board", "hole-32")],
	**{("lamp", address): [("", "board", f"insert-{address}")] for address in INSERT_OBJECTS if address != 76},
	("lamp", 60): [("", "board", "opening.pop-left")], ("lamp", 61): [("", "board", "opening.pop-right")],
	**{("lamp", address): [("", "photo", f"back-panel-lamp-{address}")] for address in (59, 62, 68, 75)},
	("lamp", 76): [("left", "point", "bat-symbol-left"), ("right", "point", "bat-symbol-right")],
	("lamp", 78): [("", "photo", "left-drum-reflector")], ("lamp", 79): [("", "photo", "right-drum-reflector")], ("lamp", 80): [("", "photo", "corner-post-reflector-upper")],
}
# The page of the socket seed on which a ``point`` was read -> the sources of the place.
POINT_SOURCES = {"bottom": (MANUAL_SOURCE, SOCKET_SOURCE), "underside": (PHOTO_SOURCE, SOCKET_SOURCE), "underside-2": (PROTOTYPE_SOURCE, SCAN_SOURCE, SOCKET_SOURCE)}
METHOD_SOURCES = {
	"table": (TABLE_SOURCE,), "board": (SCAN_SOURCE, TABLE_SOURCE, SOCKET_SOURCE), "photo": (PHOTO_SOURCE, CAMERA_SOURCE),
	"crane": (MANUAL_SOURCE, SCAN_SOURCE, CALLOUT_SOURCE),
}
GI_REFLECTORS = {
	"y9": "left-slingshot-reflector-outer", "y10": "left-slingshot-reflector-inner", "v12": "right-slingshot-reflector", "b14": "bumper-reflector", "b15": "corner-post-reflector-lower",
}

# Placements that no callout beside their part confirms, each with the check that settles it: the spread of its reads over the
# ``photographs``, the ``label`` printed nearest to it, a ``callout`` on it, the label and the table's light of an ``insert``, a second ``place`` that another source gives, the ``crane`` board's fit, or a
# ``projection`` that the device's note must disclose. A part that nothing but one ``drawing`` shows must stand inside its controls, and its note must say so. An ``open`` position has no check and is
# listed in UNRESOLVED.
OTHER_CHECKS: dict[str, tuple[str, Any]] = {
	**{f"switch.{address}-batman-{letter}-target.sensor": ("label", ("p7", str(address))) for address, letter in ((1, "b"), (2, "a"), (3, "t"), (4, "m"), (5, "a2"), (6, "n"))},
	"switch.7-left-top-lane.sensor": ("label", ("p7", "7")), "switch.8-middle-top-lane.sensor": ("label", ("p7", "8")), "switch.9-right-top-lane.sensor": ("label", ("p7", "9")),
	"switch.11-alfred-target.sensor": ("place", ("board", "opening.right-small-opening")), "switch.12-scarecrow-vuk.sensor": ("place", ("drawn", "scarecrow-kicker")),
	"switch.13-center-ramp-entrance.sensor": ("place", ("drawn", "centre-ramp-gate")), "switch.35-left-loop.sensor": ("place", ("drawn", "left-loop-gate")),
	"switch.36-left-joker-target.sensor": ("place", ("table", "sw36")), "switch.37-center-joker-target.sensor": ("place", ("table", "sw37")), "switch.48-right-joker-target.sensor": ("place", ("table", "sw48")),
	"switch.38-pop-bumper-target.sensor": ("place", ("board", "opening.bumper-opening-a")), "switch.41-right-loop.sensor": ("place", ("drawn", "right-loop-gate")),
	"switch.42-scarecrow-vuk-exit.sensor": ("place", ("drawn", "vuk-exit-gate")), "switch.44-top-right-eject.sensor": ("place", ("board", "opening.rear-right-opening")),
	"switch.46-joker-lockup.sensor": ("place", ("board", "opening.lock-opening")), "switch.47-batmobile-crash-target.sensor": ("place", ("board", "opening.left-opening-3")),
	"switch.53-mini-playfield-top-left.sensor": ("place", ("drawn", "mini-slot-rear-left")), "switch.54-mini-playfield-top-right.sensor": ("place", ("drawn", "mini-slot-rear-right")),
	"switch.55-mini-playfield-bottom-left.sensor": ("place", ("drawn", "mini-slot-front-left")), "switch.63-mini-playfield-bottom-right.sensor": ("place", ("drawn", "mini-slot-front-right")),
	**{f"switch.{address}-{side}-slingshot.sensor.{end}": ("label", ("p7", str(address))) for address, side in ((26, "left"), (27, "right")) for end in ("upper", "lower")},
	"switch.50-joker-position-1-home.sensor": ("label", ("p7", "50")), "switch.51-joker-position-2-middle.sensor": ("label", ("p7", "51")), "switch.64-batmobile-ramp-eject.sensor": ("label", ("p7", "64")),
	**{identifier: ("photographs", None) for identifier in (
		"switch.14-right-standup-target.sensor", "switch.34-left-loop-spinner.sensor", "switch.39-pop-bumper-spinner.sensor", "switch.45-joker-drop-target.sensor", "switch.49-left-standup-target.sensor",
		"device.27-left-slingshot-flasher.emitter", "device.29-right-slingshot-flasher.emitter",
	)},
	**{identifier: ("open", None) for identifier in (
		"switch.d16-scarecrow-crane-hit.sensor", "device.21-back-panel-flasher.emitter", *(f"device.25-pop-bumpers-flasher-x3.emitter.{end}" for end in ("left", "rear", "right")),
		"lamp.59-mini-playfield-bottom-left.emitter", "lamp.62-mini-playfield-top-left.emitter", "lamp.68-mini-playfield-bottom-right.emitter", "lamp.75-mini-playfield-top-right.emitter",
		"lamp.78-batmobile-illumination.emitter", "lamp.79-joker-illumination.emitter", "lamp.80-scarecrow-illumination.emitter",
	)},
	**{f"switch.{address}-crane-position-{position}.sensor": ("crane", str(address)) for address, position in ((56, "6-away"), (57, "5"), (58, "4"), (59, "3"), (60, "2"), (61, "1-home"))},
	**{identifier: ("projection", None) for identifier in (
		"switch.18-trough-4-left.sensor", "switch.19-trough-3.sensor", "switch.20-trough-2.sensor", "switch.21-trough-1-right.sensor", "switch.22-trough-jam.sensor", "switch.52-joker-position-3-away.sensor",
		"switch.d10-left-flipper-end-of-stroke.sensor", "switch.d12-right-flipper-end-of-stroke.sensor", "device.15-left-flipper.effect", "device.16-right-flipper.effect",
	)},
	"device.2-auto-launch.effect": ("drawing", None), "device.3-top-right-eject.effect": ("place", ("board", "opening.rear-right-opening")),
	"device.9-left-pop-bumper.effect": ("place", ("table", "sw30")),
	"device.12-left-control-gate.effect": ("callout", ("p11-top", "12")), "device.14-batmobile-ramp-control-gate.effect": ("callout", ("p11-top", "14")), "device.23-scarecrow-flasher.emitter": ("callout", ("p11-top", "23")),
	"device.17-left-slingshot.effect": ("place", ("point", "underside.left-slingshot-coil")), "device.18-right-slingshot.effect": ("place", ("point", "underside.right-slingshot-coil")),
	"device.19-scarecrow-home-flasher.emitter": ("place", ("table", "F19a")),
	"device.22-joker-flasher-x3.emitter.left": ("place", ("table", "F22c")), "device.22-joker-flasher-x3.emitter.right": ("place", ("table", "F22b")), "device.22-joker-flasher-x3.emitter.front": ("place", ("table", "F22a")),
	**{f"device.32-batmobile-crash-flasher-x2.emitter.{end}": ("label", ("p11-bottom", "32")) for end in ("rear", "front")},
	"lamp.76-bat-symbol.emitter.left": ("place", ("table", "L76")), "lamp.76-bat-symbol.emitter.right": ("place", ("table", "L76")),
	**{f"lamp.{name}.emitter": ("insert", ("p9", name.split("-")[0])) for name in (
		"3-shoot-again", "4-left-outlane", "5-left-return-lane", "9-joker-multiplier", "10-right-return-lane", "11-right-outlane", "12-bruce-wayne", "13-commissioner-gordon", "14-rachel-dawes", "15-the-scarecrow",
		"16-the-joker", "17-harvey-dent", "18-lucius-fox", "19-alfred-pennyworth", "20-batman-b", "21-batman-a", "22-batman-t", "23-batman-m", "24-batman-a2", "25-batman-n", "26-impostors", "27-extricate-lau",
		"28-rescue-rachel", "29-locate-the-joker", "31-left-loop-multiplier", "32-crane-position-6-away", "33-bat-missions", "34-mystery", "39-left-gordon-target", "40-left-multiplier-target", "42-crane-position-5",
		"43-crane-position-4", "44-crane-position-3", "45-crane-position-2", "50-center-ramp-multiplier", "51-scarecrow-vuk-multiplier", "52-right-loop-multiplier", "53-right-multiplier-target", "55-super-jackpot",
		"56-scarecrow", "57-extra-ball", "63-right-loop-arrow", "64-bat-pod", "65-grappling-hook", "66-machine-gun", "67-cannon", "69-scarecrow-skill-shot", "70-batmobile-skill-shot", "71-joker-skill-shot",
		"72-left-top-lane", "73-middle-top-lane", "74-right-top-lane", "87-scarecrow-crane-board-white-led-1",
	)},
}
REASONS = {
	"photographs": "Its label is a box in free space or beside another part.", "label": "Its label is a box, or stands clear of the part, so it shows the neighbourhood only.",
	"insert": "Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows.",
	"callout": "Its callout stands on the part, but the view of the top has only three of those, too few for a fit of their own; its distance is taken by the view's controls.",
	"place": "Its label marks no part; a second source shows the part itself.", "crane": "One box serves the six optos of the crane's board; the board's own layout places them.",
	"projection": "No source gives the exact place of the part; the note of its device discloses the projection.",
	"drawing": "Its label marks no part. The factory drawing of the playfield bottom draws the part itself; nothing else confirms it.", "open": "No source holds the place within the limit.",
}

# The positions without the evidence that a finished record needs: what is missing, and the part of the camera seed whose reads do not hold.
_PANEL = "Photographs of two machines place it together. With other lenses and the read error the place moves along the back panel by more than the 0.02 that is allowed there."
_PANEL_HIDDEN = "The raised ramps hide the lower row on every photograph. Its place is carried over from the upper row by the lighting drawing, which alone shows it."
_BETWEEN_BUMPERS = "One photograph shows the three bulbs, and on the underside of the Home Edition's prototype, whose board has the same holes. Wires hide them on the photographs of the Pro."
_UNSTEADY = "With other lenses and the read error its place moves beyond the limit from the table's light."
UNRESOLVED: dict[str, tuple[str, str | None]] = {
	**{f"gi.master.emitter.g{number}": (_PANEL, f"back-panel-bulb-{number}") for number in range(1, 9)},
	**{f"gi.master.emitter.g{number}": (_PANEL_HIDDEN, None) for number in range(9, 15)},
	"gi.master.emitter.v12": (_UNSTEADY, "right-slingshot-reflector"),
	"gi.master.emitter.b14": ("The second reader could not make out the reflector on either photograph.", "bumper-reflector"),
	"gi.master.emitter.b15": ("The second reader could not make out the reflector on one of the two photographs.", "corner-post-reflector-lower"),
	"lamp.59-mini-playfield-bottom-left.emitter": (_PANEL, "back-panel-lamp-59"), "lamp.62-mini-playfield-top-left.emitter": (_PANEL, "back-panel-lamp-62"),
	"lamp.68-mini-playfield-bottom-right.emitter": (_PANEL, "back-panel-lamp-68"), "lamp.75-mini-playfield-top-right.emitter": (_PANEL, "back-panel-lamp-75"),
	"device.21-back-panel-flasher.emitter": (_PANEL, "back-panel-window"),
	"lamp.78-batmobile-illumination.emitter": (_UNSTEADY, "left-drum-reflector"), "lamp.79-joker-illumination.emitter": (_UNSTEADY, "right-drum-reflector"),
	"lamp.80-scarecrow-illumination.emitter": (_UNSTEADY, "corner-post-reflector-upper"),
	"switch.d16-scarecrow-crane-hit.sensor": ("With other lenses and the read error the front of the arm moves beyond the limit from the table's crane.", "crane-front"),
	**{f"device.25-pop-bumpers-flasher-x3.emitter.{end}": (_BETWEEN_BUMPERS, None) for end in ("left", "rear", "right")},
}


def _needed(identifier: str) -> str:
	if UNRESOLVED[identifier][0] in (_PANEL, _PANEL_HIDDEN):
		return (
			"The bare back panel photographed square on with a ruler, or a camera that is fixed better: photographs of one machine from clearly different heights that show the panel together with the inserts of the whole playfield. "
			f"Photographs of one more machine under review-artifacts/{SECOND_READS[0]} show the upper row from three places, but only the rear of the board with it, which leaves their lens too loose."
		)
	if UNRESOLVED[identifier][0] == _BETWEEN_BUMPERS:
		return "A photograph of a Pro's underside between the three pop bumpers with the wires held aside."
	return "Sharp photographs of one machine from two sides that show the part."

_TROUGH = "The four balls lie along the trough, which the lighting drawing (PDF page 121) shows from below. No source shows the contact itself, so this position is a projection: the ball that rests there, one ball diameter from the next along the drawn trough, with an uncertainty of about 0.03."
_TROUGH_JAM = "The opto of this number looks across the exit of the trough, where the switch drawing prints it once on each side. No source shows the part itself, so the position is a projection onto the exit, where the table releases the ball; the uncertainty is about 0.04."
_SLING = "Two leaf contacts behind the slingshot's rubber share the address. The positions are the board's two routed openings for them; the switch drawing prints the number beside each, up to {} away."
_CRANE = "The six position optos stand in an arc on the crane's board 520-5290-00, whose layout is on PDF page 159. That page names its three light-emitting diodes as lamps 86 to 88. They shine through the inserts of those lamps, which fixes the board in the playfield; the centre of the arc then falls on the crane's pivot."
_JOKER_OPTO = "The opto sits on the driver-disc board 520-5291-00, whose layout is on PDF page 157. A photograph of the underside shows the four corners of the board, and the layout places the opto between them."
_DROP = "The coil hangs under the drop target. The position is the opening of the board in front of the Joker, through which the target rises; the coil drawing shows the coil 0.05 to the front and right of it."
_BUMPER = "The position is the centre of the bumper on the scan of the board."
SWITCH_NOTES = {
	**{address: _TROUGH for address in (18, 19, 20, 21)}, 22: _TROUGH_JAM, 26: _SLING.format("0.032"), 27: _SLING.format("0.018"), **{address: _CRANE for address in range(56, 62)}, 50: _JOKER_OPTO, 51: _JOKER_OPTO,
	14: "Placed from seven photographs of the target's face.", 34: "Placed from six photographs of the spinner.", 39: "Placed from six photographs of the spinner.", 45: "Placed from five photographs of the target's face.", 49: "Placed from six photographs of the target's face.",
	35: "A gate at the rear of the left loop carries the contact.", 41: "A gate at the rear of the right loop carries the contact.",
	47: "The target that the Batmobile strikes at the end of its travel. The table pulses it where the moving car reaches the end of its path; the routed opening of the board is 0.007 from it.",
	52: "The opto sits on the idler-disc board 520-5292-00 (PDF page 160). The assembly drawing (PDF page 94) shows both of the Joker's discs on one shaft, and no source shows where the board stands beside it. The position is a projection onto that shaft, on a photograph of the underside, with an uncertainty of about 0.05.",
	64: "The contact sits on the moving Batmobile ramp, at the rear end where it holds the ball.",
	81: "The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.", 83: "The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.",
	85: "The leaf contact sits in the front of the crane's arm and travels with it. The position is the front end of the arm in the home position, on three photographs of three machines; it stays observed, because other lenses and reads move it by up to 0.054. The switch drawing prints the label at 0.729, 0.538, where the arm stands in another of its six positions.",
}
OUTPUT_NOTES = {
	1: "The up-kicker at the exit of the trough. The position is the table's ball release; the coil drawing shows the coil 0.02 from it.",
	2: "The housing of the launcher at the end of the shooter lane, on the drawing of the playfield bottom (PDF page 121). It rests on this one drawing alone. A photograph of the underside shows the housing 0.03 from it, but beyond the points that fix the photograph.",
	3: "The kicker of the saucer behind the right rear corner of the bumpers. The coil drawing prints no number 3.",
	4: "The kicker of the Joker lock; the position is its opening in the board.", 5: _DROP, 7: _DROP, 6: "The position is the opening of the board under the Scarecrow kicker.", 9: _BUMPER, 10: _BUMPER, 11: _BUMPER,
	12: "The gate at the rear of the left loop.", 13: "The solenoid that lowers the Batmobile ramp; the position is its opening in the board.", 14: "The gate at the rear right, on the ramp's return.",
	15: "The position is a projection onto the bat's pivot, where the coil acts. The coil drawing shows the coil assembly under the playfield beside it, at about 0.15, 0.84.",
	16: "The position is a projection onto the bat's pivot, where the coil acts. The coil drawing shows the coil assembly under the playfield beside it, at about 0.71, 0.81.",
	17: "The coil under the playfield, at the rivet in the middle of its bracket on the drawing of the playfield bottom (PDF page 121). A photograph of the underside shows the rivet 0.03 from it, as a raised part appears.",
	18: "The coil under the playfield, at the rivet in the middle of its bracket on the drawing of the playfield bottom (PDF page 121). A photograph of the underside shows the rivet 0.03 from it, as a raised part appears.",
	19: "A flasher under the round insert at the crane's home position.",
	21: "The flasher behind the round bat window of the back panel, placed from photographs of two machines; it stays observed, because other lenses and reads move it too far along the panel. The panel stands just behind the rear edge, so it is placed at y 0.",
	22: "Three flashers share the output: two stand in drilled holes behind and beside the Joker, and the third lies under the round insert in front of him.",
	23: "A flasher under the bottom pop bumper.",
	25: "Three flashers around the round lens between the pop bumpers share the output, as the coil drawing prints. The positions are the bulbs on a photograph of the underside of the Home Edition's prototype, whose board has the same holes; wires hide them on the photographs of the Pro, so they stay observed. .left is the bulb at the front, .rear the one at the left rear and .right the one at the right rear.",
	26: "The motor in the notch of the driver-disc board, on a photograph of the underside. The shaft that it turns stands 0.03 in front of it.",
	27: "The flasher dome above the left slingshot, placed from four photographs.", 29: "The flasher dome above the right slingshot, placed from five photographs.",
	28: "The coil drawing prints one box for the crane's motor and its relay. The position is a projection onto the motor, on a photograph of the underside.",
	30: "The coil drawing prints one box for the Joker's motor and its relay. The position is a projection onto the motor, on a photograph of the underside.",
	31: "The gear motor under the playfield that turns the crane through a chain, on a photograph of the underside.",
	32: "Two flashers in drilled holes of the board under the Batmobile ramp share the output.",
}
_PANEL_LAMP = "The bulb stands on the back panel above the mini-playfield, not on the mini-playfield itself. The panel stands just behind the rear edge, so it is placed at y 0. Photographs of two machines place it, but other lenses and reads move it too far along the panel, so it stays observed."
LAMP_NOTES = {
	60: _BUMPER, 61: _BUMPER, **{address: _PANEL_LAMP for address in (59, 62, 68, 75)},
	76: "Two bulbs light the large insert, as a photograph of the underside shows. The table models one light in the middle of the insert, 0.04 and 0.05 from them.",
	77: "The round lens between the three pop bumpers, which the lamp shares with flasher 25.",
	78: "The bulb of a chrome reflector that lights the Batmobile. Photographs of three machines place it. The reflector stands on a bracket that is bent by hand, so its place differs by up to about 0.03 from machine to machine. Other lenses and reads move it beyond the limit, so it stays observed.",
	79: "The bulb of a chrome reflector that lights the Joker. Photographs of three machines place it. The reflector stands on a bracket that is bent by hand, so its place differs by up to about 0.03 from machine to machine. Other lenses and reads move it beyond the limit, so it stays observed.",
	80: "The bulb of the upper of two chrome reflectors on the post at the front right corner of the mini-playfield, which the drawing of the mini-playfield (PDF page 98) names Lamp #80; the lower one belongs to the general illumination. Two photographs of one machine place it. The reflector stands on a bracket that is bent by hand. Other lenses and reads move it beyond the limit, so it stays observed.",
	**{address: "The light-emitting diode sits on the crane's board 520-5290-00 under this insert." for address in (86, 87, 88)},
}
GI_SOCKETS = tuple(f"{circuit}{number}" for circuit, count in (("b", 13), ("y", 8), ("v", 11)) for number in range(1, count + 1))
COIN_DOOR_BULBS = 2
PANEL_UPPER, PANEL_LOWER = 8, 6
PANEL_ROW_LIMIT = 0.01
# How far a part on the back panel may move along it.
PANEL_ALONG_LIMIT = 0.02
GI_NOTE = (
	"One relay switches four fused 5.7 V AC circuits, so all of them follow public 0 together. The manual's lighting page (PDF page 121) prints circuit B (F1) with 13 bulbs at the rear of the playfield and three on the upper playfield, "
	"circuit Y (F2) with eight at the left and two on the left slingshot, circuit V (F4) with 11 at the right and one on the right slingshot, and circuit G (F3) with 14 on the back panel and the #555 bulbs of the coin door: two on "
	"machines for the United States and three on machines for Europe. The quantity counts the two. The page notes that quantities may change during production. "
	"The placements are numbered per circuit. .b1 to .b13, .y1 to .y8 and .v1 to .v11 are sockets in the board, as printed. "
	".b14, .b15, .y9, .y10 and .v12 are the bulbs of chrome reflectors above the playfield, placed from photographs: one beside the bottom pop bumper, the lower one on the post at the front right corner of the mini-playfield, two above the "
	"left slingshot and one above the right slingshot. They stand on brackets that are bent by hand, so their places differ by up to about 0.03 from machine to machine. The page prints a third bulb for the upper playfield. The drawing of "
	"the mini-playfield (PDF page 98) and the photographs show two reflectors on the post, one of which is lamp 80, so two are placed. "
	".v12, .b14 and .b15 stay observed, since a second reading of the photographs does not hold them. "
	".g1 to .g8 are the upper row of the back panel, placed from photographs of two machines. .g9 to .g14 are the lower row, which the raised ramps hide on the photographs; they follow from the lighting page's drawing of the panel, whose upper row agrees "
	"with the photographs. All 14 stay observed: other lenses and reads move the upper row too far along the panel, and only the drawing shows the lower one. The panel stands just behind the rear edge, so its bulbs are placed at y 0. The coin-door bulbs have no playfield position."
)
CABINET_OUTPUTS = {("solenoid", 8): "cabinet.shaker", ("solenoid", 24): "cabinet.coin-meter", ("lamp", 1): "cabinet.start", ("lamp", 2): "cabinet.tournament"}


def table_objects() -> dict[str, tuple[float, float]]:
	seed = _load(SPATIAL_SEED_PATH)
	if seed["table_sha256"] != TABLE_SHA256 or tuple(seed["bounds"]) != BOUNDS:
		raise ValueError("the geometry seed belongs to another table")
	return {name: (item["x"], item["y"]) for name, item in seed["objects"].items()}


def check_bindings() -> None:
	"""Every table object that places or checks a device must be the one that the table ties to its address, or say why not."""
	bound, used = _load(SPATIAL_SEED_PATH)["bindings"], set()
	pairs = [("switch", address, name) for address, name in SWITCH_OBJECTS.items()] + [("lamp", address, name) for address, name in INSERT_OBJECTS.items()]
	pairs += [(kind, address, name) for (kind, address), entries in PLACES.items() if kind == "solenoid" for _, method, name in entries if method == "table"]
	parts = {part["placement"]: part["object"] for part in _load(CAMERA_SEED_PATH)["parts"].values() if "placement" in part and "object" in part}
	for identifier, name in [*parts.items(), *((identifier, spec[1]) for identifier, (kind, spec) in OTHER_CHECKS.items() if kind == "place" and spec[0] == "table")]:
		kind, rest = identifier.split(".")[:2]
		if kind != "gi" and not rest.startswith("d16-"):
			pairs.append(({"device": "solenoid"}.get(kind, kind), int(rest.split("-")[0]), name))
	for kind, address, name in pairs:
		if name not in bound[kind].get(str(address), []):
			if BINDING_OVERRIDES.get((kind, address), ("",))[0] != name:
				raise ValueError(f"{kind} {address} stands on {name}, but the table ties it to {bound[kind].get(str(address)) or 'nothing'}")
			used.add((kind, address))
	if used != set(BINDING_OVERRIDES):
		raise ValueError(f"binding overrides without a use: {sorted(set(BINDING_OVERRIDES) - used)}")


_STABILITY: dict[str, dict[str, dict[str, Any]]] = {}


class Evidence:
	"""The four seeds and what they evaluate to."""

	def __init__(self) -> None:
		check_bindings()
		self.callouts, self.camera_seed, self.socket_seed = _load(CALLOUT_SEED_PATH), _load(CAMERA_SEED_PATH), _load(SOCKET_SEED_PATH)
		self.table = table_objects()
		board = self.socket_seed["pages"]["board"]
		self.board_fit = homography([(tuple(control["pixel"]), self.table[control["object"]]) for control in board["controls"]])
		self.objects = {**self.table, **{name: self.on_board(name) for name in board["reads"] if name.startswith("hole-")}}
		self.sockets = lamp_sockets.evaluate(self.socket_seed, self.objects)
		self.camera_objects = {**self.table, **{f"art.{name}": project(self.board_fit, tuple(pixel)) for name, pixel in self.camera_seed["scan_points"].items()}}
		self.cameras = photo_cameras.evaluate(self.camera_seed, self.camera_objects)
		self.second_unseen = {
			name for name, part in self.camera_seed["parts"].items() for key, read in part["reads"].items() if read not in self.camera_seed["photos"][key].get("second_reads", {})
		}
		self.stability = self._stability()
		self.fits = {}
		for key, page in self.callouts["pages"].items():
			self.fits[key] = drawing_callouts.fit([(tuple(control["pixel"]), tuple(control["xy"])) for control in page["controls"]])
			for control in page["controls"]:
				if max(abs(a - b) for a, b in zip(control["xy"], self.table[control["table_object"]])) > 0.0001:
					raise ValueError(f"{key}: a control does not lie at {control['feature']}")
		self.inserts = self._inserts()
		self.crane = self._crane()
		self.panel = self._back_panel()

	def _stability(self) -> dict[str, dict[str, Any]]:
		"""How far other lenses and reads move each part that both readers saw on all its photographs."""
		seed = {**self.camera_seed, "parts": {name: part for name, part in self.camera_seed["parts"].items() if name not in self.second_unseen}}
		key = hashlib.sha256(canonical_bytes([seed, sorted(self.camera_objects.items())])).hexdigest()
		if key not in _STABILITY:
			_STABILITY[key] = photo_camera_stability.evaluate(seed, self.camera_objects)
		return _STABILITY[key]

	def _inserts(self) -> dict[str, float]:
		"""Distance of every insert on the scan from the table's light of its lamp."""
		offsets = {address: round(distance(self.on_board(f"insert-{address}"), self.table[name]), 4) for address, name in INSERT_OBJECTS.items()}
		if max(offsets.values()) > INSERT_LIMIT:
			raise ValueError(f"an insert of the scan lies away from the table's light: {max(offsets, key=offsets.get)}")
		return {"count": len(offsets), "largest_offset": max(offsets.values())}

	def _crane(self) -> dict[str, Any]:
		"""The optos of the crane's board, which hangs face down: its three diodes stand under the inserts of lamps 86 to 88."""
		seed = self.callouts["crane_board"]
		units = lambda point: (point[0] * BOUNDS[0], point[1] * BOUNDS[1])  # noqa: E731
		pairs = [(complex(*pixel).conjugate(), complex(*units(self.on_board(f"insert-{name[1:]}")))) for name, pixel in seed["leds"].items()]
		if sorted(seed["leds"]) != ["L86", "L87", "L88"] or sorted(seed["optos"]) != [str(address) for address in range(56, 62)]:
			raise ValueError("the crane's board has three diodes and six optos")
		mean_u, mean_v = sum(u for u, _ in pairs) / 3, sum(v for _, v in pairs) / 3
		scale = sum((v - mean_v) * (u - mean_u).conjugate() for u, v in pairs) / sum(abs(u - mean_u) ** 2 for u, _ in pairs)
		place = lambda pixel: (lambda value: (value.real, value.imag))(scale * (complex(*pixel).conjugate() - mean_u) + mean_v)  # noqa: E731
		residual = max(abs(scale * (u - mean_u) + mean_v - v) for u, v in pairs) / BOUNDS[0]
		optos = {name: place(pixel) for name, pixel in seed["optos"].items()}
		hub = units(self.table["crane"])
		reach = [distance(point, hub) / BOUNDS[0] for point in optos.values()]
		if residual > seed["limit"] or max(reach) - min(reach) > seed["reach_limit"]:
			raise ValueError(f"the crane's board does not fit its inserts and pivot: {residual:.4f} {max(reach) - min(reach):.4f}")
		return {
			"optos": {name: (x / BOUNDS[0], y / BOUNDS[1]) for name, (x, y) in optos.items()},
			"led_residual": round(residual, 4), "distance_from_pivot": [round(min(reach), 4), round(max(reach), 4)],
		}

	def _back_panel(self) -> dict[str, Any]:
		"""The x of the 14 bulbs: photographs place the upper row, and the lighting drawing carries the lower row over from it."""
		upper, lower = self.callouts["back_panel"]["upper"], self.callouts["back_panel"]["lower"]
		if (len(upper), len(lower)) != (PANEL_UPPER, PANEL_LOWER):
			raise ValueError("the back panel has rows of eight and six bulbs")
		seen = [self.cameras["parts"][f"back-panel-bulb-{number}"]["x"] for number in range(1, PANEL_UPPER + 1)]

		def line(numbers: list[int]) -> tuple[float, float]:
			u, v = [upper[number][0] for number in numbers], [seen[number] for number in numbers]
			mean_u, mean_v = sum(u) / len(u), sum(v) / len(v)
			slope = sum((a - mean_u) * (b - mean_v) for a, b in zip(u, v)) / sum((a - mean_u) ** 2 for a in u)
			return slope, mean_v - slope * mean_u

		errors = []
		for number in range(PANEL_UPPER):
			slope, base = line([other for other in range(PANEL_UPPER) if other != number])
			errors.append(abs(slope * upper[number][0] + base - seen[number]))
		slope, base = line(list(range(PANEL_UPPER)))
		places = [round(slope * pixel[0] + base, 3) for pixel in lower]
		if max(errors) > PANEL_ROW_LIMIT or places != sorted(places) or not seen[0] <= places[0] <= places[-1] <= seen[-1]:
			raise ValueError(f"the rows of the back panel do not fit the photographs: {max(errors):.4f} {places}")
		return {"x": {number: x for number, x in enumerate([*seen, *places], 1)}, "left_out_max": round(max(errors), 4)}

	def on_board(self, name: str) -> tuple[float, float]:
		return project(self.board_fit, tuple(self.socket_seed["pages"]["board"]["reads"][name]))

	def drawn(self, name: str) -> tuple[float, float]:
		"""A part on the coil drawing's view of the top. The view's own controls lie further to the front than the rear gates, so a placement never rests on it."""
		return drawing_callouts.apply(self.fits["p11-top"], tuple(self.callouts["pages"]["p11-top"]["parts"][name]))

	def at(self, method: str, name: str) -> tuple[float, float]:
		if method == "table":
			place = self.table[name]
		elif method == "board":
			place = self.on_board(name)
		elif method == "drawn":
			place = self.drawn(name)
		elif method == "crane":
			place = self.crane["optos"][name]
		else:
			entry = self.cameras["parts"][name] if method == "photo" else self.sockets["points"][name]
			place = entry["x"], entry["y"]
		return round(place[0], 3), round(place[1], 3)


# --- Placements ----------------------------------------------------------------------------------------
def _place(device: dict[str, Any], kind: str, address: int, evidence: Evidence) -> None:
	if (kind, address) not in PLACES:
		raise ValueError(f"{kind} {address} has no reviewed position")
	entries = PLACES[kind, address]
	role = "sensor" if kind == "switch" else "emitter" if kind == "lamp" or device["kind"] == "flasher" else "effect"
	sources = lambda method, name: POINT_SOURCES[evidence.sockets["points"][name]["page"]] if method == "point" else METHOD_SOURCES[method]  # noqa: E731
	refs = tuple(dict.fromkeys(source for _, method, name in sorted(entries, key=lambda entry: entry[1]) for source in sources(method, name)))
	_locate(device, role, [(suffix, *evidence.at(method, name)) for suffix, method, name in entries], refs)
	if len(entries) > 1:
		device.setdefault("physical", {})["quantity"] = len(entries)
	note = {"switch": SWITCH_NOTES, "solenoid": OUTPUT_NOTES, "lamp": LAMP_NOTES}[kind].get(address)
	if note:
		_note(device, note)


def _place_gi(device: dict[str, Any], evidence: Evidence) -> None:
	sockets = evidence.sockets["sockets"]
	if set(sockets) != set(GI_SOCKETS):
		raise ValueError(f"the sockets are not those reviewed: {sorted(set(sockets) ^ set(GI_SOCKETS))}")
	placements = [(name, sockets[name]["x"], sockets[name]["y"]) for name in GI_SOCKETS]
	placements += [(name, *evidence.at("photo", part)) for name, part in GI_REFLECTORS.items()]
	placements += [(f"g{number}", x, 0.0) for number, x in evidence.panel["x"].items()]
	_locate(device, "emitter", placements, (SCAN_SOURCE, TABLE_SOURCE, SOCKET_SOURCE, MANUAL_SOURCE))
	for placement in device["spatial"]["placements"]:
		name = placement["id"].rsplit(".", 1)[1]
		if name in GI_REFLECTORS:
			placement["provenance"]["source_refs"] = [PHOTO_SOURCE, CAMERA_SOURCE, MANUAL_SOURCE]
		elif name.startswith("g"):
			placement["provenance"]["source_refs"] = [MANUAL_SOURCE, PHOTO_SOURCE, CAMERA_SOURCE, CALLOUT_SOURCE]
		elif sockets[name]["placed_by"] != "board hole":
			placement["provenance"]["source_refs"] = [TABLE_SOURCE, SOCKET_SOURCE, MANUAL_SOURCE]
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
		kind, address = device["binding"]["group"].rsplit(".", 1)[1], device["binding"]["device"]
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


def confirm_unsettled(definition: dict[str, Any], evidence: Evidence) -> dict[str, dict[str, Any]]:
	"""Settle every placement that no callout beside its part confirms by the check that OTHER_CHECKS names; returns the results."""
	placements = drawing_callouts.placements_of(definition)
	notes = {placement["id"]: device.get("physical", {}).get("notes", "") for device in [*definition["inputs"], *definition["outputs"]] for placement in device["spatial"].get("placements", [])}
	if set(evidence.callouts["excluded_checks"]) != set(OTHER_CHECKS):
		raise ValueError(f"placements without another check, or with one too many: {sorted(set(evidence.callouts['excluded_checks']) ^ set(OTHER_CHECKS))}")
	parts = {part["placement"]: name for name, part in evidence.camera_seed["parts"].items() if "placement" in part}
	labels = _label_offsets([(identifier, spec) for identifier, (kind, spec) in OTHER_CHECKS.items() if kind in ("label", "callout", "insert")], evidence, placements)
	limit, results = evidence.callouts["limit"], {}
	for identifier, (kind, spec) in OTHER_CHECKS.items():
		result: dict[str, Any] = {"check": kind}
		offset = None
		if kind == "photographs" and identifier in parts:
			entry = evidence.cameras["parts"][parts[identifier]]
			result["photographs"], result["largest_pixels"] = entry["photos"], entry["largest_pixels"]
			offset = distance((entry["x"], entry["y"]), placements[identifier])
			worst = evidence.stability.get(parts[identifier], {}).get("worst")
			if worst is None or worst > evidence.cameras["limit"]:
				raise ValueError(f"{identifier}: other lenses and reads move it too far ({worst})")
			result["worst_offset"] = worst
			if "object" in entry:
				offset, result["against"] = max(offset, entry["offset"]), entry["object"]
		elif kind in ("label", "callout"):
			offset, result["against"] = labels[identifier], "{} label {}".format(*spec)
		elif kind == "insert":
			light = INSERT_OBJECTS[int(spec[1])]
			offset, result["against"] = max(labels[identifier], distance(evidence.table[light], placements[identifier])), "{} label {}, light {}".format(*spec, light)
		elif kind == "place":
			offset, result["against"] = distance(evidence.at(*spec), placements[identifier]), "{} {}".format(*spec)
		elif kind == "crane":
			offset, result["against"] = max(evidence.crane["led_residual"], distance(evidence.crane["optos"][spec], placements[identifier])), "board 520-5290-00 under the inserts of lamps 86 to 88"
		elif kind == "projection" and "projection" in notes[identifier] or kind == "open" and identifier in UNRESOLVED or kind == "drawing" and "this one drawing alone" in notes[identifier]:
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
	prototype = _load(SOCKET_SEED_PATH)["pages"]["underside-2"]["image"]
	photos = "; ".join(f"{key}: {photo['image']['path'].rsplit('/', 1)[1]}" for key, photo in _load(CAMERA_SEED_PATH)["photos"].items())
	return [
		{
			"id": TABLE_SOURCE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{TABLE_DIRECTORY}/{TABLE_NAME}", "sha256": TABLE_SHA256, "original_filename": TABLE_NAME,
			"locator": (
				f"Table 1.0.5 of the Pro for bdk_294, {TABLE_BYTES} bytes, playfield {BOUNDS[0]:g} by {BOUNDS[1]:g}. Embedded script SHA-256 {EMBEDDED_SCRIPT_SHA256}. "
				f"Geometry and script extracted with vpxtool; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}."
			),
			"license": "NOASSERTION", "attribution": "TT&Nin, modded by bord, and the contributors named in the table", "known_working": True, "acquired_at": "2026-12-24T13:40:00Z",
		},
		{
			"id": SCAN_SOURCE, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{MACHINE_ID}/scan/playfield-150dpi.jpg", "sha256": _load(SOCKET_SEED_PATH)["pages"]["board"]["image"]["sha256"],
			"locator": f"Scan of the bare playfield, reduced from 600 to 150 dpi (original SHA-256 {SCAN_ORIGINAL_SHA256}): holes, routed openings, slots and inserts.",
			"license": "NOASSERTION", "attribution": "Community playfield scan; retained outside the repository",
		},
		{
			"id": PHOTO_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/batman-the-dark-knight/gallery/archive",
			"locator": (
				f"Photographs of Batman: The Dark Knight Pro machines from the Pinside gallery and from the Internet Pinball Database, https://www.ipdb.org/machine.cgi?id=5307. Fitted with a camera: {photos}. "
				f"ipdb-5307-image-10.jpg shows the underside. Retained with their pages, addresses, times and hashes under review-artifacts/{MACHINE_ID}/photos, manifest SHA-256 {RETAINED_MANIFESTS['photos']}."
			),
			"license": "NOASSERTION", "attribution": "Pinside and Internet Pinball Database contributors", "acquired_at": "2026-12-24T14:19:56Z",
		},
		{
			"id": PROTOTYPE_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/market/classifieds/archive/170887", "sha256": prototype["sha256"],
			"locator": f"Photograph of the underside of the factory prototype of the Standard/Home Edition. Its board has the Pro's holes: {len(_load(SOCKET_SEED_PATH)['pages']['underside-2']['controls'])} of them fit the scan of the Pro's board. Retained as review-artifacts/{prototype['path']}.",
			"license": "NOASSERTION", "attribution": "Pinside contributors", "acquired_at": "2026-12-24T16:49:30Z",
		},
		{
			"id": CALLOUT_SOURCE, "kind": "human_review", **seed(CALLOUT_SEED_PATH),
			"locator": f"Reads of every callout on the location drawings, PDF pages 7, 9 and 11, and the check of the placements against them (tools/drawing_callouts.py); parts read on the coil drawing's view of the top, on the layout of the crane's board, PDF page 159, and on the back panel of the lighting drawing, PDF page 121. Renders and reads are retained under review-artifacts/{MACHINE_ID}/callout-check.",
			**contributors,
		},
		{
			"id": CAMERA_SOURCE, "kind": "human_review", **seed(CAMERA_SEED_PATH),
			"locator": f"Reads of raised parts on nine photographs and the cameras fitted to artwork that each shares with the scan of the board (tools/photo_cameras.py), with the second reads and how far other lenses and reads move each part (tools/photo_camera_stability.py). Reads and the matching method are retained under review-artifacts/{MACHINE_ID}/photo-reads and review-artifacts/{SECOND_READS[0]}, manifest SHA-256 {SECOND_READS[1]}.",
			**contributors,
		},
		{
			"id": SOCKET_SOURCE, "kind": "human_review", **seed(SOCKET_SEED_PATH),
			"locator": "Reads of the board scan, of the lighting drawing, PDF page 121, of a photograph of the underside and of one of the Home Edition's prototype, which place the general-illumination sockets, the inserts, slots and openings, the slingshot coils, the launcher, the trough, the motors, the Joker's optos and the flashers between the pop bumpers (tools/lamp_sockets.py).",
			**contributors,
		},
	]


# --- Build ---------------------------------------------------------------------------------------------
def check_seeds() -> None:
	changed = [path.name for path, digest in REVIEWED_SEEDS.items() if hashlib.sha256(canonical_bytes(_load(path))).hexdigest() != digest]
	if changed:
		raise ValueError(f"seeds other than those reviewed: {changed}")


def open_places(definition: dict[str, Any], evidence: Evidence) -> None:
	"""Take the status of a finished position from every place in ``UNRESOLVED``, which must be those that the evidence leaves open."""
	parts, limit = evidence.camera_seed["parts"], evidence.cameras["limit"]
	loose = evidence.second_unseen | {name for name, moves in evidence.stability.items() if moves["worst"] > limit or parts[name].get("panel") and moves["worst_along"] > PANEL_ALONG_LIMIT}
	if loose != {part for _, part in UNRESOLVED.values() if part}:
		raise ValueError(f"the photographs leave other parts open than those reviewed: {sorted(loose ^ {part for _, part in UNRESOLVED.values() if part})}")
	if any(part and parts[part]["placement"] != identifier for identifier, (_, part) in UNRESOLVED.items()):
		raise ValueError("an open position names the part of another")
	if {identifier for identifier in UNRESOLVED if not identifier.startswith("gi.")} != {identifier for identifier, (kind, _) in OTHER_CHECKS.items() if kind == "open"}:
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
	for device in [*definition["inputs"], *definition["outputs"]]:
		for placement in device["spatial"].get("placements", []):
			if placement["id"] in evidence.callouts["checks"]:
				placement["provenance"]["status"] = device["spatial"]["status"] = "observed"
	decisions = drawing_callouts.apply_to_definition(definition, evidence.callouts, CALLOUT_SOURCE)
	beside = sorted(identifier for identifier, decision in decisions["placements"].items() if decision["point"] not in PART_POINTS)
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
	for device in [*definition["inputs"], *definition["outputs"]]:
		for placement in device["spatial"].get("placements", []):
			if MANUAL_SOURCE not in placement["provenance"]["source_refs"]:
				placement["provenance"]["source_refs"].append(MANUAL_SOURCE)
	checked = set(evidence.callouts["checks"]) | set(OTHER_CHECKS)
	unreviewed = sorted(identifier for identifier in set(placements) ^ checked if not identifier.startswith("gi.master."))
	disagreeing = sorted(identifier for identifier, decision in decisions["placements"].items() if not decision["agrees"])
	open_places(definition, evidence)
	open_devices = {identifier.split(".emitter")[0].split(".sensor")[0] for identifier in UNRESOLVED}
	unvalidated = sorted({device["id"] for device in [*definition["inputs"], *definition["outputs"], *definition["displays"]] if device["spatial"]["status"] not in ("validated", "not_applicable")} ^ open_devices)
	if unreviewed or disagreeing or unvalidated:
		raise RuntimeError(f"unconfirmed placements: {unreviewed} {disagreeing} {unvalidated}")
	check_seeds()
	return definition


SPATIAL_KNOWLEDGE = """## Spatial coordinate model

Positions are normalized: x 0 is left and 1 right, y 0 the rear and 1 the apron. Four kinds of evidence of this edition place the devices and check each other: a table of the Pro, a scan of its bare playfield, its factory drawings and photographs of five machines.

- Inserts, slots, openings, bumpers and drilled sockets: the scan of the board. Every insert lies within 0.008 of the table's light for it, and the callouts of the three location drawings check them.
- Targets, spinners, flasher domes, reflectors, the crane's arm and the back panel: nine photographs, with cameras fitted to artwork that each photograph shares with the scan. The table's objects check every part that it models. Two readers read each part, and a place counts only if it holds with other lenses and with the distance between their reads.
- Gates, saucers and the contacts of the mini-playfield: the table, checked by the openings of the board or by the parts on the coil drawing.
- Motors and the Joker's optos: a photograph of the underside. It also confirms the slingshot coils, which the factory drawing of the playfield bottom shows. The launcher rests on that drawing alone. The crane's six position optos follow from the layout of its board, whose three light-emitting diodes stand under the inserts of lamps 86 to 88.

Several positions are projections, and each device's note says so: the trough contacts, the Joker's third opto, the two motor relays, the flipper coils and the end-of-stroke contacts.

{open_count} positions are open and keep the record partial: the 14 bulbs, the four lamps and the flasher of the back panel; the reflectors of lamps 78, 79 and 80 and three of the general illumination (.v12, .b14 and .b15); the crane's contact; and the three flashers between the pop bumpers. They keep the best place at hand.

`reports/spatial/stern/batman-the-dark-knight-pro-2008.md` lists every offset and every reason.

## Lighting notes

One relay switches the whole general illumination (public GI 0) with its four fused circuits B, Y, V and G. The definition places 32 sockets in the board, five chrome reflectors above it and 14 bulbs on the back panel; two more light the coin door. Lamps 78, 79 and 80 use the same kind of reflector for the Batmobile, the Joker and the Scarecrow. On the post at the front right corner of the mini-playfield the upper reflector is lamp 80 and the lower one belongs to the general illumination.

The four lamps that the matrix chart calls Mini-playfield (59, 62, 68, 75) stand on the back panel behind the mini-playfield. Flasher 21 lights the round bat window beside them.

"""


def knowledge() -> str:
	text = _replace_once(PRO_KNOWLEDGE, "firmware family, and recreation behavior validated**", f"firmware family, and recreation behavior validated; {len(UNRESOLVED)} of the playfield positions are open**")
	text = _replace_once(text, "Coverage: **author-ready", "Coverage: **partial")
	text = _replace_once(text, "## Author construction checklist", SPATIAL_KNOWLEDGE.replace("{open_count}", str(len(UNRESOLVED))) + "## Author construction checklist")
	return _replace_once(
		text, "- `rom.stern-batman-the-dark-knight.bdk-294`",
		f"- `{TABLE_SOURCE}`: table 1.0.5 of the Pro, SHA-256 `{TABLE_SHA256}`, retained outside the repository.\n"
		f"- `{SCAN_SOURCE}`, `{PHOTO_SOURCE}` and `{PROTOTYPE_SOURCE}`: a scan of the bare playfield, photographs of the machine and one of the underside of the Home Edition's prototype, retained outside the repository with their addresses and hashes.\n"
		f"- `{CALLOUT_SOURCE}`, `{CAMERA_SOURCE}` and `{SOCKET_SOURCE}`: the reads and checks behind the positions, under `tools/seeds/stern/`.\n"
		"- `rom.stern-batman-the-dark-knight.bdk-294`",
	)


# --- Report --------------------------------------------------------------------------------------------
def _methods(definition: dict[str, Any]) -> list[tuple[str, str, str]]:
	rows = []
	for device in [*definition["inputs"], *definition["outputs"]]:
		key = (device["binding"]["group"].rsplit(".", 1)[1], device["binding"]["device"])
		if device["spatial"]["status"] != "not_applicable" and key in PLACES:
			rows += [(placement["id"], method, name) for placement, (_, method, name) in zip(device["spatial"]["placements"], PLACES[key])]
	return rows


def build_report(definition: dict[str, Any]) -> dict[str, Any]:
	evidence = Evidence()
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if device["spatial"]["status"] != "not_applicable"]
	decisions = drawing_callouts.evaluate(evidence.callouts, drawing_callouts.placements_of(definition), evidence.callouts["limit"])
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID,
		"coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": BOUNDS[0], "bottom": BOUNDS[1]}, "x": "0=left, 1=right", "y": "0=rear, 1=apron/player"},
		"source_hashes": {
			"table_sha256": TABLE_SHA256, "embedded_script_sha256": EMBEDDED_SCRIPT_SHA256, "extraction_manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			**{f"{path.stem.removeprefix(SLUG + '-')}_seed_sha256": file_sha256(path) for path in REVIEWED_SEEDS},
		},
		"retained_manifests": {f"review-artifacts/{MACHINE_ID}/{name}": digest for name, digest in RETAINED_MANIFESTS.items()} | {f"review-artifacts/{SECOND_READS[0]}": SECOND_READS[1]},
		"placed_device_count": len(placed), "placement_count": sum(len(device["spatial"]["placements"]) for device in placed), "not_applicable_device_count": len(devices) - len(placed),
		"drawing_callout_check": drawing_callouts.summary(evidence.callouts, decisions, CALLOUT_SEED_PATH.relative_to(ROOT).as_posix(), file_sha256(CALLOUT_SEED_PATH)),
		"other_checks": {identifier: {"reason": REASONS[result["check"]], **result} for identifier, result in confirm_unsettled(definition, evidence).items()},
		"binding_overrides": {f"{kind} {address}": {"object": name, "reason": reason} for (kind, address), (name, reason) in BINDING_OVERRIDES.items()},
		"placed_by": {identifier: f"{method} {name}" for identifier, method, name in _methods(definition)},
		"inserts": {**evidence.inserts, "limit": INSERT_LIMIT},
		"crane_board": {**evidence.crane, "optos": {name: [round(value, 3) for value in point] for name, point in evidence.crane["optos"].items()}},
		"back_panel": evidence.panel, "photo_cameras": evidence.cameras, "photograph_stability": evidence.stability, "lamp_sockets": evidence.sockets,
		"projections": {device["id"]: device["physical"]["notes"] for device in placed if "projection" in device.get("physical", {}).get("notes", "")},
		"unresolved_geometry": [{"placement": identifier, "reason": reason, "needed": _needed(identifier)} for identifier, (reason, _) in UNRESOLVED.items()],
		"promotion_decision": f"partial: {len(UNRESOLVED)} positions stay observed (see unresolved_geometry). Every other used or optional playfield device has a position from the Pro's own table, board, drawings or photographs that a second source checks, or a disclosed projection onto its own assembly; the launcher alone rests on one drawing. Every other device has a controlled not-applicable record.",
	}


def render_report(report: dict[str, Any]) -> str:
	check, cameras, sockets, panel, crane = report["drawing_callout_check"], report["photo_cameras"], report["lamp_sockets"], report["back_panel"], report["crane_board"]
	pages = sockets["pages"]
	lines = [
		"# Batman: The Dark Knight Pro (Stern, 2008) spatial audit", "",
		f"Table 1.0.5 of the Pro (SHA-256 `{TABLE_SHA256}`, playfield 952 by 2115 units) sets the frame. {report['placed_device_count']} devices have {report['placement_count']} placements; {report['not_applicable_device_count']} devices have a `not_applicable` record.", "",
		"## The fits", "",
		f"- Board scan: {pages['board']['controls']} slots, inserts and sockets of the table; each is predicted within {pages['board']['leave_one_out_max']} when it is left out. All {report['inserts']['count']} inserts of the scan lie within {report['inserts']['largest_offset']} of the table's light for that lamp (limit {report['inserts']['limit']}).",
		f"- Lighting drawing, PDF page 121: {pages['bottom']['controls']} controls, {pages['bottom']['leave_one_out_max']} at most when one is left out.",
		f"- Photograph of the underside: {pages['underside']['controls']} controls, {pages['underside']['leave_one_out_max']} at most when one is left out.",
		f"- Photograph of the underside of the Home Edition's prototype: {pages['underside-2']['controls']} drilled holes, {pages['underside-2']['leave_one_out_max']} at most when one is left out.", "",
		"## Open positions", "", *[f"- `{entry['placement']}`: {entry['reason']} Needed: {entry['needed']}" for entry in report["unresolved_geometry"]], "",
		"## Drawing callout check", "",
		f"{check['rule']} It validates {check['validated']} of the {check['checked']} placements it checks ([seed](../../../{check['seed']})).", "",
		"A label in a box, or one that stands clear of any part, confirms nothing by itself. Each of those placements needs the check named here:", "",
		"| Placement | Why the callout does not settle it | Check | Against | Offset |", "| --- | --- | --- | --- | --- |",
		*[f"| `{identifier}` | {entry['reason']} | {entry['check']} | {entry.get('against', '')}{', ' if 'against' in entry and 'photographs' in entry else ''}{str(entry['photographs']) + ' photographs' if 'photographs' in entry else ''} | {entry.get('offset', '') if 'against' in entry else ''} |" for identifier, entry in report["other_checks"].items()], "",
		"Three lamps stand on an object that the table's script does not tie to them: " + "; ".join(f"{name}, `{entry['object']}`: {entry['reason']}" for name, entry in report["binding_overrides"].items()) + ".", "",
		"## Parts above the playfield", "",
		f"The controls of each camera are points of the playfield artwork that the photograph shares with the scan of the board. Parts with an object of the table check the fit, with a limit of {cameras['limit']}; the others are measured inside the ground that those cover.", "",
		"| Photograph | Controls | Largest control error in pixels |", "| --- | --- | --- |",
		*[f"| {key} | {photo['controls']} | {photo['largest_pixels']} |" for key, photo in cameras["photos"].items()], "",
		"| Part | x, y | Height above the playfield | Photographs | Largest distance between the reads and the part, pixels | Compared with | Offset |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {part['x']}, {part['y']} | {part['height']} | {part['photos']} | {part['largest_pixels']} | {part.get('object') or ('rear edge' if 'located_y' in part else 'measured')} | {part.get('offset', abs(part['located_y']) if 'located_y' in part else '')} |" for name, part in cameras["parts"].items()], "",
		"Two readers read the parts, each without the other's reads. The next table moves each part with every focal length within five per cent of the best, with and without lens distortion: `worst` with all its reads moved by the largest distance between the two readers at once, `mixed` with every mixture of their reads. "
		f"A part counts only if `worst` stays within {cameras['limit']}, and one on the back panel only if it moves no more than {PANEL_ALONG_LIMIT} along the panel. " + f"The second reader could not make out {' and '.join(sorted(name for name in cameras['parts'] if name not in report['photograph_stability']))}.", "",
		"| Part | Read error in pixels | Worst | Mixed | Worst along the panel | Depth, y | Lowest and highest |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {moves['read_error_pixels']} | {moves['worst']} | {moves['mixed']} | {moves.get('worst_along', '')} | {' to '.join(map(str, moves.get('depth', [])))} | {moves['lowest']} to {moves['highest']} |" for name, moves in report["photograph_stability"].items()], "",
		_load(CAMERA_SEED_PATH)["read_by"]["notes"], "",
		"## The crane's board", "",
		f"The layout of board 520-5290-00 (PDF page 159) is turned over and scaled so that its three diodes stand under the inserts of lamps 86 to 88; they fit within {crane['led_residual']}. The six optos then lie between {crane['distance_from_pivot'][0]} and {crane['distance_from_pivot'][1]} playfield widths from the crane's pivot in the table, which the fit does not use.", "",
		"## Back panel", "",
		f"Photographs place the eight bulbs of the upper row; the lighting drawing predicts each within {panel['left_out_max']} from the other seven. The same line carries the six bulbs of the lower row over: x {', '.join(str(panel['x'][number]) for number in range(PANEL_UPPER + 1, PANEL_UPPER + PANEL_LOWER + 1))}.", "",
		"## General-illumination sockets", "",
		f"The limit is {sockets['limit']}. The drilled holes of the board place the sockets, or the table where a socket stands in a slingshot opening, and the lighting drawing shows a lettered disc at each.", "",
		"| Socket | x, y | Placed by | Lighting drawing offset | Table light offset | Underside offset | Beyond the controls |", "| --- | --- | --- | --- | --- | --- | --- |",
		*[f"| {name} | {sockets['sockets'][name]['x']}, {sockets['sockets'][name]['y']} | {sockets['sockets'][name]['placed_by']} | {sockets['sockets'][name].get('bottom_offset', '')} | {sockets['sockets'][name].get('table_offset', '')} | {sockets['sockets'][name].get('underside_offset', '')} | {', '.join(f'{page} {beyond}' for page, beyond in sockets['sockets'][name]['beyond_controls'].items())} |" for name in GI_SOCKETS], "",
		"## What places each device", "", "| Placement | Read |", "| --- | --- |",
		*[f"| `{identifier}` | {text} |" for identifier, text in report["placed_by"].items()], "",
		"## Projections", "",
		"The published position of each of these devices stands for something else than the part itself:", "",
		*[f"- `{identifier}`: {text}" for identifier, text in report["projections"].items()], "",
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
		raise RuntimeError(f"stale author-ready definition: {STALE_AUTHOR_READY_PATH}")
	for path, content in artifacts():
		if not path.is_file() or path.read_bytes() != content:
			raise RuntimeError(f"Batman: The Dark Knight Pro artifact drift: {path}")


def verify_retained(review_artifacts: Path, vpx_sources: Path | None = None) -> int:
	"""Hash every retained file that the seeds and sources rest on."""
	callouts = _load(CALLOUT_SEED_PATH)
	checked = drawing_callouts.verify_retained(callouts, ROOT, None, review_artifacts)
	images = [photo["image"] for photo in _load(CAMERA_SEED_PATH)["photos"].values()] + [page["image"] for page in _load(SOCKET_SEED_PATH)["pages"].values()]
	for image in [*images, callouts["crane_board"]["image"], callouts["back_panel"]["image"]]:
		if file_sha256(review_artifacts / image["path"]) != image["sha256"]:
			raise ValueError(f"retained image changed: {image['path']}")
		checked += 1
	directories = {review_artifacts / MACHINE_ID / name: digest for name, digest in RETAINED_MANIFESTS.items()} | {review_artifacts / SECOND_READS[0]: SECOND_READS[1]}
	if vpx_sources is not None:
		directories[vpx_sources / TABLE_DIRECTORY / "extracted"] = EXTRACTION_MANIFEST_SHA256
		if file_sha256(vpx_sources / TABLE_DIRECTORY / TABLE_NAME) != TABLE_SHA256:
			raise ValueError("the retained table changed")
	for directory, digest in directories.items():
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
	mode.add_argument("--verify-retained", action="store_true", help="hash the retained evidence under PINMAME_REVIEW_ARTIFACTS_ROOT and PINMAME_VPX_SOURCES_ROOT")
	args = parser.parse_args()
	if args.verify_retained:
		root, tables = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"), os.environ.get("PINMAME_VPX_SOURCES_ROOT")
		if not root:
			raise SystemExit("PINMAME_REVIEW_ARTIFACTS_ROOT is required")
		print(f"{verify_retained(Path(root), Path(tables) if tables else None)} retained files match.")
	elif args.check:
		check()
		print("The Batman: The Dark Knight Pro artifacts match the curator.")
	else:
		generate()


if __name__ == "__main__":
	main()

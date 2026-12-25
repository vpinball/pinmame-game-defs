"""Curate the physical Williams No Good Gofers (1997) definition.

The data in this file are deliberately literal: regeneration never reads an
external manual or VPX tree.  ``--verify-extraction`` is the separate,
fail-closed evidence-identity check; ``--regenerate`` is the only write mode.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path
from typing import Any

import aimed_lamps
import drawing_callouts
import gi_video
import photo_fit
from pinmame_game_defs.jsonio import canonical_bytes, load_json


ROOT = Path(__file__).resolve().parents[1]
DEFINITION_PATH = ROOT / "machines/partial/williams/no-good-gofers-1997.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/williams/no-good-gofers-1997.json"
SEED_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997.json"
KNOWLEDGE_PATH = ROOT / "knowledge/williams/no-good-gofers-1997.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997-knowledge.md"
POSITIONS_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997-positions.json"
CALLOUTS_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997-callouts.json"
PHOTOGRAPH_FITS_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997-photograph-fits.json"
SPOTLIGHTS = "tools/seeds/williams/no-good-gofers-1997-aimed-lamps.json"
GI_VIDEO_PATH = ROOT / "tools/seeds/williams/no-good-gofers-1997-gi-video.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/williams/no-good-gofers-1997.json"
SPATIAL_MARKDOWN_PATH = ROOT / "reports/spatial/williams/no-good-gofers-1997.md"

PINMAME_REVISION = "4ec52ff0ac133ac251681518aed2249e19fe26eb"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-wpc-95"
MANUAL_SOURCE = "manual.williams.no-good-gofers.1997"
VPX_TABLE_SOURCE = "vpx-table.ngg-bodydump"
VPX_SCRIPT_SOURCE = "vpx-script.ngg-bodydump"
VPX_EXTRACTION_SOURCE = "vpx-extraction.ngg-bodydump"
NEW_TABLE_SOURCE = "vpx-table.ngg-vpw-rawds"
NEW_SCRIPT_SOURCE = "vpx-script.ngg-vpw-rawds"
NEW_EXTRACTION_SOURCE = "vpx-extraction.ngg-vpw-rawds"
CALLOUT_SOURCE = "drawing-callouts.ngg.2026-12-24"
UNDERSIDE_SOURCE = "photograph.ngg-underside-7991585"
PHOTOS_SOURCE = "photographs.ngg-owners"
VIDEO_SOURCE = "gameplay-video.ngg"
LIGHT_SHOW_SOURCE = "runtime.ngg-13.light-show"
SIM_SOURCE = f"pinmame.sim.{PINMAME_REVISION[:12]}.ngg"

MANUAL_SHA256 = "736657e3a0d9c41faa5f6941e3d736ebfcbd66d2649af9dd9798d251df9cb58d"
TABLE_SHA256 = "9f5b44285e3a10155fb0bf33a84626df45cc305f193d15963e39228355b91e59"
SCRIPT_SHA256 = "fbb6914941bd542f38e1ae9c15a6147b552cd33a22f586c85c3139da08aee766"
MANIFEST_SHA256 = "caf93fabeb7b697f65f3314425286a1f8fa96a37811b51f1abc357eb176ead66"
EXTRACTION_RELATIVE_PATH = Path("williams/no-good-gofers-1997/extracted-vpxtool")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("williams/no-good-gofers-1997/extracted-vpxtool.manifest.json")
EXTRACTION_FILE_COUNT = 927
EXTRACTION_TOTAL_BYTES = 127738302
NEW_TABLE_SHA256 = "4bee526048a464ae4fab05dc52e6de5963788c9e089f5171dcf3824f76fdbced"
NEW_SCRIPT_SHA256 = "8a3acccd92060ef5c88ade4b9fe5f54e1732dd5687bfde835fd275ac7b0a4e57"
NEW_MANIFEST_SHA256 = "4afd9a019e1cda09934d510af648e791c4a400749f2df17b70f1832d5043239c"
NEW_EXTRACTION_RELATIVE_PATH = Path("williams/no-good-gofers-1997/vpw-rawds-edition/extracted-vpxtool")
UNDERSIDE_SHA256 = "bd183c8c950a773af568dbb0ac32bce62baa046c7cdffc8d09ba554a28812f60"
EVIDENCE_FOLDERS = {
    "callout-check": "c39ab062585f63726cabbdebe3debe01e31bcb905a8e85aa21ec54e846ad5bf7",
    "gameplay-video-2026-12-24": "451d70a3a569994d4e89d2a1c7d77e07f5949c25da20dba6887bdfdfc95252b6",
    "photos": "382c114b8920972f05716818c83de76c0d215d5d2fc7a067eef23ad503d544a2",
    "table-renders": "63376352d4d6aa0ffb7087e20304ad09c169116d8f3cf6a6b5fdf846aec414ac",
    "underside-check": "f4293d4f0c90e69b1ab98978b9aff4fc91fd4651a39efb32f9dd175f32589916",
}
TABLE_WIDTH = 952.941
TABLE_HEIGHT = 2164.706
OLDER_WIDTH = 964.0
OLDER_HEIGHT = 2162.0
HOLE_AGREEMENT = 0.005
SCAN_BLACK = 2
SCAN_HOLE_PIXELS = 1200
OLDER_AGREEMENT = 0.025
# The middle of the two sockets of one insert must lie this close to the older table's light for it.
PAIR_AGREEMENT = 0.02

DRIVER_IDS = ("ngg_13", "ngg_p06", "ngg_10", "ngg_12")
DRIVER_NOTES = {
    "ngg_13": "Williams production game-ROM revision 1.3. The retained known-working VPX script binds cGameName = \"ngg_13\".",
    "ngg_p06": "Williams p0.6 prototype game-ROM revision. It is a firmware variant of the same physical 1997 No Good Gofers playfield; no contrary address or fitment evidence is retained.",
    "ngg_10": "Williams production game-ROM revision 1.0. It is an earlier firmware revision of the same physical 1997 playfield.",
    "ngg_12": "Williams production game-ROM revision 1.2. It is an earlier firmware revision of the same physical 1997 playfield.",
}

MATRIX = tuple(column * 10 + row for column in range(1, 9) for row in range(1, 9))
UNUSED_MATRIX = {11, 43, 87, 88}
OPTO_MATRIX = {31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 44, 45, 46, 63, 64}
MATRIX_LABELS = {
    11: "Not Used Matrix Position 11", 12: "Left Ramp Make", 13: "Start Button", 14: "Plumb Bob Tilt",
    15: "Center Ramp Make", 16: "Left Outlane", 17: "Right In-Lane", 18: "Shooter Groove",
    21: "Slam Tilt", 22: "Coin Door Closed", 23: "Jet Advance Standup", 24: "Always Closed",
    25: "Underground Pass", 26: "Left In-Lane", 27: "Right Outlane", 28: "Kickback",
    31: "Trough Eject", 32: "Trough Ball 1", 33: "Trough Ball 2", 34: "Trough Ball 3",
    35: "Trough Ball 4", 36: "Trough Ball 5", 37: "Trough Ball 6", 38: "Jet Popper",
    41: "Left Gofer Down", 42: "Right Gofer Down", 43: "Not Used Matrix Position 43", 44: "Putt Out Popper",
    45: "Right Popper Jam", 46: "Right Popper", 47: "Left Ramp Down", 48: "Right Ramp Down",
    51: "Left Slingshot", 52: "Right Slingshot", 53: "Top Jet Bumper", 54: "Middle Jet Bumper",
    55: "Bottom Jet Bumper", 56: "Top Skill Shot", 57: "Middle Skill Shot", 58: "Lower Skill Shot",
    61: "Left Spinner", 62: "Right Spinner", 63: "Inner Wheel Opto", 64: "Outer Wheel Opto",
    65: "Left Gofer 1", 66: "Left Gofer 2", 67: "Behind Left Gofer", 68: "Hole-In-One Made",
    71: "Left Cart Path", 72: "Right Cart Path", 73: "Right Ramp Made", 74: "Golf Cart",
    75: "Right Gofer 1", 76: "Right Gofer 2", 77: "Advance Trap Value", 78: "Sand Trap Eject",
    81: "K-I-C-K Advance", 82: "(K)ick", 83: "K(I)ck", 84: "Ki(C)k", 85: "Kic(K)",
    86: "Captive Ball", 87: "Not Used Matrix Position 87", 88: "Not Used Matrix Position 88",
}

# (assembly, individual part).  A blank individual switch is intentionally not guessed from an assembly.
SWITCH_PARTS: dict[int, tuple[str | None, str | None]] = {
    12: (None, "20-10293"), 13: ("20-9663-16", None), 14: (None, "04-10346"),
    15: (None, "20-10293"), 16: ("A-17813", "5647-12693-19"), 17: ("A-17813", "5647-12693-19"),
    18: (None, "5647-12693-68"), 21: ("A-17238", None), 22: (None, "5643-09268-00"),
    23: ("A-17795-1", None), 24: (None, "5643-15190-00"), 25: (None, "5647-12693-21"),
    26: ("A-17813-1", "5647-12693-19"), 27: ("A-17813", "5647-12693-19"), 28: ("A-17813", "5647-12693-19"),
    31: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None), 32: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None),
    33: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None), 34: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None),
    35: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None), 36: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None),
    37: ("A-18617-1 LED / A-18618-1 PHOTO TRANS", None), 38: ("A-16908 LED / A-16909 PHOTO TRANS", None),
    41: ("A-16908 LED / A-16909 PHOTO TRANS", None), 42: ("A-16908 LED / A-16909 PHOTO TRANS", None),
    44: ("A-16908 LED / A-16909 PHOTO TRANS", None), 45: ("A-16908 LED / A-16909 PHOTO TRANS", None),
    46: ("A-16908 LED / A-16909 PHOTO TRANS", None), 47: (None, "5647-12693-31"), 48: (None, "5647-12693-31"),
    51: ("A-17801", "A-17800 KICK / A-17794 SCORE"), 52: ("A-17801", "A-17800 KICK / A-17794 SCORE"),
    53: ("B-12030-2", "A-16443"), 54: ("B-12030-2", "A-16443"), 55: ("B-12030-2", "A-16443"),
    56: ("A-17799-6", None), 57: ("A-17795-6", None), 58: ("A-17799-6", None),
    61: ("A-22037-2", "5647-12693-24"), 62: ("A-22037-2", "5647-12693-24"),
    63: ("A-22026 Motor 2-Opto Board", None), 64: ("A-22026 Motor 2-Opto Board", None),
    65: (None, "20-10293"), 66: (None, "20-10293"), 67: (None, "5647-12693-13"), 68: (None, "5647-12693-13"),
    71: ("A-17813", "5647-12693-19"), 72: ("A-17813", "5647-12693-19"), 73: (None, "20-10293"),
    74: ("A-22222 Qty. 2 / A-22224-4 Qty. 2", None), 75: (None, "20-10293"), 76: (None, "20-10293"),
    77: ("A-15330-6", None), 78: ("A-19693", "5647-12693-43"), 81: ("A-17799-4", None),
    82: ("B-12039-15", None), 83: ("B-12039-15", None), 84: ("B-12039-15", None), 85: ("B-12039-15", None),
    86: ("A-17813-1", "5647-12693-19"),
}

SWITCH_COLUMNS = {
    1: ("Green-Brown", "J206-1", "U20-18"), 2: ("Green-Red", "J206-2", "U20-17"),
    3: ("Green-Orange", "J206-3", "U20-16"), 4: ("Green-White", "J206-4", "U20-15"),
    5: ("Green-Black", "J206-5", "U20-14"), 6: ("Green-Blue", "J206-6", "U20-13"),
    7: ("Green-Violet", "J206-7", "U20-12"), 8: ("Green-Gray", "J206-9", "U20-11"),
}
SWITCH_ROWS = {
    1: ("White-Brown", "J208-1", "U18-11"), 2: ("White-Red", "J208-2", "U18-9"),
    3: ("White-Orange", "J208-3", "U18-5"), 4: ("White-Yellow", "J208-4", "U18-7"),
    5: ("White-Green", "J208-5", "U19-11"), 6: ("White-Blue", "J208-7", "U19-9"),
    7: ("White-Violet", "J208-8", "U19-5"), 8: ("White-Gray", "J208-9", "U19-7"),
}
DEDICATED = {
    1: ("Left Coin Chute", "Orange-Brown", "J205-1", "U17-5"),
    2: ("Center Coin Chute", "Orange-Red", "J205-2", "U17-7"),
    3: ("Right Coin Chute", "Orange-Black", "J205-3", "U17-11"),
    4: ("4th Coin Chute", "Orange-Yellow", "J205-4", "U17-9"),
    5: ("Service Credits / Escape", "Orange-Green", "J205-6", "U16-9"),
    6: ("Volume Down / Down", "Orange-Blue", "J205-7", "U16-11"),
    7: ("Volume Up / Up", "Orange-Violet", "J205-8", "U16-7"),
    8: ("Begin Test / Enter", "Orange-Gray", "J205-9", "U16-5"),
}
ROLES = {
    1: "cabinet.coin.1", 2: "cabinet.coin.2", 3: "cabinet.coin.3", 4: "cabinet.coin.4",
    5: "service.escape", 6: "service.down", 7: "service.up", 8: "service.enter",
    13: "cabinet.start", 14: "cabinet.tilt", 21: "cabinet.slam-tilt", 22: "cabinet.coin-door",
    112: "flipper.lower.right.button", 114: "flipper.lower.left.button", 116: "flipper.upper.right.button",
}
FLIPPER_SWITCHES = {
    111: ("Lower Right Flipper EOS", "F1", "SW-1A-194", "BLACK-GREEN", "J208-13", False, "playfield"),
    112: ("Lower Right Flipper Button", "F2", "A-17316", "BLUE-VIOLET", "J212-12", False, "cabinet"),
    113: ("Lower Left Flipper EOS", "F3", "SW-1A-194", "BLACK-BLUE", "J208-12", False, "playfield"),
    114: ("Lower Left Flipper Button", "F4", "A-17316", "BLUE-GRAY", "J212-11", False, "cabinet"),
    115: ("Upper Right Flipper EOS", "F5", "SW-1A-194", "BLACK-VIOLET", "J208-11", False, "playfield"),
    116: ("Upper Right Flipper Button", "F6", "A-17316", "BLACK-YELLOW", "J212-10", False, "cabinet"),
    117: ("Not Used Upper Left Flipper EOS", "F7", None, "BLACK-GRAY", "J208-10", False, "unused"),
    118: ("Not Used Upper Left Flipper Button", "F8", None, "BLACK-BLUE", "J212-9", False, "unused"),
}

LAMP_LABELS = {
    11: "Outlane Extra Ball", 12: "Kickback", 13: "Lower Driving Range", 14: "Shoot Again", 15: "Special", 16: "Wheel Value", 17: "Jet Lightning", 18: "Hole 8",
    21: "Hole 5", 22: "Hole 4", 23: "Hole 3", 24: "Hit Bud", 25: "Hole 1", 26: "2X", 27: "Cart Path 2", 28: "5X Cart Path",
    31: "Hole 6", 32: "Hole 7", 33: "Hole 2", 34: "Hit Buzz", 35: "Hole 9", 36: "4X", 37: "Cart Path 4", 38: "3X",
    41: "Driving Range", 42: "Increase Golf Cart", 43: "Increase Buzz Value", 44: "Increase Bud Value", 45: "Newton Drive", 46: "Collect", 47: "Rip Off", 48: "Left Loop Drive",
    51: "(K)ick", 52: "K(I)ck", 53: "Ki(C)k", 54: "Kic(K)", 55: "Skill Shot", 56: "Relight Jackpot", 57: "Right Ramp Lock", 58: "Right Ramp Drive",
    61: "4 Strokes", 62: "3 Strokes", 63: "2 Strokes", 64: "5 Strokes", 65: "7 Strokes", 66: "6 Strokes", 67: "Left Spinner", 68: "Trap Ready",
    71: "Advance Trap", 72: "Center Drive", 73: "Center Lock", 74: "Get T.N.T.", 75: "Center Raise Gofer", 76: "Right Spinner", 77: "Right Loop Drive", 78: "Bottom Jet Bumper",
    81: "Side Ramp Drive", 82: "Extra Ball", 83: "Multiball", 84: "Jackpot", 85: "Putt Out", 86: "Top Jet Bumper", 87: "Middle Jet Bumper", 88: "Start Button",
}
LAMP_PARTS = {
    11:("A-17835","#44 / 24-6549","Not Sold Separate",1),12:("A-17835","#44 / 24-6549","Not Sold Separate",1),13:("A-17835","#44 / 24-6549","Not Sold Separate",2),14:("A-17807","#44 / 24-6549","Not Sold Separate",1),15:("A-17807","#44 / 24-6549","Not Sold Separate",1),16:("A-17807","#44 / 24-6549","Not Sold Separate",1),17:("A-17835","#44 / 24-6549","Not Sold Separate",1),18:("A-17835","#44 / 24-6549","Not Sold Separate",1),
    21:("A-22038","#555 / 24-8768","24-8767",1),22:("A-22038","#555 / 24-8768","24-8767",1),23:("A-22038","#555 / 24-8768","24-8767",1),24:("A-22038","#555 / 24-8768","24-8767",1),25:("A-22038","#555 / 24-8768","24-8767",1),26:("A-22038","#555 / 24-8768","24-8767",1),27:("A-22038","#555 / 24-8768","24-8767",1),28:("A-22038","#555 / 24-8768","24-8767",2),
    31:("A-22038","#555 / 24-8768","24-8767",1),32:("A-22038","#555 / 24-8768","24-8767",1),33:("A-17835","#44 / 24-6549","Not Sold Separate",1),34:("A-22038","#555 / 24-8768","24-8767",1),35:("A-22038","#555 / 24-8768","24-8767",1),36:("A-22038","#555 / 24-8768","24-8767",1),37:("A-22038","#555 / 24-8768","24-8767",1),38:("A-22038","#555 / 24-8768","24-8767",1),
    41:("A-22039","#555 / 24-8768","24-8767",1),42:("A-22039","#555 / 24-8768","24-8767",1),43:("A-22039","#555 / 24-8768","24-8767",1),44:("A-22039","#555 / 24-8768","24-8767",1),45:("A-22039","#555 / 24-8768","24-8767",1),46:("A-22039","#555 / 24-8768","24-8767",1),47:("A-22039","#555 / 24-8768","24-8767",1),48:("A-17835","#44 / 24-6549","Not Sold Separate",1),
    51:("A-22042","#555 / 24-8768","24-8767",1),52:("A-22042","#555 / 24-8768","24-8767",1),53:("A-22042","#555 / 24-8768","24-8767",1),54:("A-22042","#555 / 24-8768","24-8767",1),55:("A-17835 + A-22043","#44 + #555 / 24-6549 + 24-8768","Not Sold Separate + 24-8767",2),56:("A-22043","#555 / 24-8768","24-8767",1),57:("A-22043","#555 / 24-8768","24-8767",1),58:("A-22043","#555 / 24-8768","24-8767",1),
    61:("A-22040","#555 / 24-8768","24-8767",1),62:("A-22040","#555 / 24-8768","24-8767",1),63:("A-22040","#555 / 24-8768","24-8767",1),64:("A-22040","#555 / 24-8768","24-8767",1),65:("A-22040","#555 / 24-8768","24-8767",1),66:("A-22040","#555 / 24-8768","24-8767",1),67:("A-17807","#44 / 24-6549","Not Sold Separate",1),68:("A-17807","#44 / 24-6549","Not Sold Separate",2),
    71:("A-17807 + A-22041","#44 + #555 / 24-6549 + 24-8768","Not Sold Separate + 24-8767",2),72:("A-22041","#555 / 24-8768","24-8767",1),73:("A-22041","#555 / 24-8768","24-8767",1),74:("A-22041","#555 / 24-8768","24-8767",1),75:("A-22041","#555 / 24-8768","24-8767",1),76:("A-17807","#44 / 24-6549","Not Sold Separate",1),77:("A-17835","#44 / 24-6549","Not Sold Separate",1),78:(None,"#555 / 24-8768","24-8776",1),
    81:("A-22041","#555 / 24-8768","24-8767",1),82:("A-22041","#555 / 24-8768","24-8767",1),83:("A-22041","#555 / 24-8768","24-8767",1),84:("A-22041","#555 / 24-8768","24-8767",1),85:("A-22041","#555 / 24-8768","24-8767",1),86:(None,"#555 / 24-8768","24-8776",1),87:(None,"#555 / 24-8768","24-8776",1),88:("20-9663-16",None,None,1),
}

LAMP_COLUMNS = {1:("Yellow-Brown","J121-1","Q96"),2:("Yellow-Red","J121-2","Q100"),3:("Yellow-Orange","J121-3","Q95"),4:("Yellow-Black","J121-4","Q99"),5:("Yellow-Green","J121-5","Q94"),6:("Yellow-Blue","J121-6","Q98"),7:("Yellow-Violet","J121-7","Q93"),8:("Yellow-Gray","J121-9","Q97")}
LAMP_ROWS = {1:("Red-Brown","J125-1","Q104"),2:("Red-Black","J125-2","Q108"),3:("Red-Orange","J125-4","Q103"),4:("Red-Yellow","J125-5","Q107"),5:("Red-Green","J125-6","Q102"),6:("Red-Blue","J125-7","Q106"),7:("Red-Violet","J125-8","Q101"),8:("Red-Gray","J125-9","Q105")}

# Main manual table: label, schema kind, board class, voltage connection, transistor, control pin, wire, assembly, part.
MAIN_SOLENOIDS = {
    1:("Auto Fire","coil","High Power","J133-2","Q72","J116-1","VIO-BRN","A-22204","AE-23-800"),2:("Kickback","coil","High Power","J134-3","Q68","J116-2","VIO-RED","B-11873","AE-23-800"),3:("Clubhouse Kicker","coil","High Power","J133-2","Q71","J116-4","VIO-ORG","A-21989","AE-23-800"),4:("Left Gofer Up","coil","High Power","J133-2","Q67","J116-5","VIO-YEL","A-21815-2","LE-23-1300"),5:("Right Gofer Up","coil","High Power","J133-2","Q70","J116-6","VIO-GRN","A-21815-1","LE-23-1300"),6:("Jet Popper","coil","High Power","J133-2","Q66","J116-7","VIO-BLU","A-21988","AE-27-1200"),7:("Left Eject","coil","High Power","J133-2","Q69","J116-8","VIO-BLK","A-20496-1","AE-24-900"),8:("Upper Right Eject","coil","High Power","J133-2","Q65","J116-9","VIO-GRY","A-22022","AE-26-1200"),9:("Trough Eject","coil","Low Power","J133-3","Q44","J113-1","BRN-BLK","A-18753","AE-26-1500"),
    10:("Left Slingshot","coil","Low Power","J133-3","Q48","J113-3","BRN-RED","A-22207-2","AE-26-1200"),11:("Right Slingshot","coil","Low Power","J133-3","Q43","J113-4","BRN-ORG","A-22206-2","AE-26-1200"),12:("Top Jet Bumper","coil","Low Power","J133-3","Q47","J113-5","BRN-YEL","A-22205-2","AE-26-1200"),13:("Middle Jet Bumper","coil","Low Power","J133-3","Q42","J113-6","BRN-GRN","A-22205-2","AE-26-1200"),14:("Bottom Jet Bumper","coil","Low Power","J133-3","Q46","J113-7","BRN-BLU","A-22205-2","AE-26-1200"),15:("Left Gofer Down","coil","Low Power","J133-3","Q41","J113-8","BRN-VIO","A-21815-2","AE-30-2000"),16:("Right Gofer Down","coil","Low Power","J133-3","Q45","J113-9","BRN-GRY","A-21815-1","AE-30-2000"),
    17:("Jet Flasher","flasher","Flasher","J133-6","Q28","J111-1","BLK-BRN","A-17802","#906 / 24-8802"),18:("Lower Left Flasher","flasher","Flasher","J133-6","Q32","J111-2","BLK-RED",None,"#906 / 24-8802"),19:("Left Spinner Flasher","flasher","Flasher","J133-6","Q27","J111-3","BLK-ORG","A-17802","#906 / 24-8802"),20:("Right Spinner Flasher","flasher","Flasher","J133-6","Q31","J111-4","BLK-YEL","A-17802 + A-17983","#906 / 24-8802 + #89 / 24-8704"),21:("Lower Right Flasher","flasher","Flasher","J133-6","Q26","J111-5","BLU-GRN","A-17983","#89 / 24-8704"),
    24:("Underground Pass","coil","Flasher driver bank","J133-1","Q29","J111-8","BLU-GRY","A-21989","AE-27-1200"),25:("Sand Trap Flasher","flasher","Gen. Purpose driver bank","J133-6","Q16","J109-1","BLU-BRN","A-17802","#906 / 24-8802"),26:("Wheel Flasher","flasher","Gen. Purpose driver bank","J133-6","Q15","J109-2","BLU-RED","A-17802","#906 / 24-8802"),27:("Left Ramp Down","coil","Gen. Purpose driver bank","J133-1","Q14","J109-3","BLU-ORG","A-22016","SM1-28-900"),28:("Right Ramp Down","coil","Gen. Purpose driver bank","J133-1","Q13","J109-4","BLU-YEL","A-22016","SM1-28-900"),
}

MANUAL_EXCERPTS = [
    ("excerpt.ngg.auxiliary-8-driver-board", "PDF page 138, printed 3-24, Auxiliary 8-driver Board A-21773", "auxiliary-8-driver-board.md", "eca7d49ebf0defcb2d228bd61ba54a91474ad45a4bf86f43516c4795429c1838"),
    ("excerpt.ngg.flipper-circuits", "PDF pages 125 and 127, printed 3-11 and 3-13, flipper circuits", "flipper-circuits.md", "4e4551c4d3c636edc4193b6c2790e4143f5adaf304ada0e15b709f484ef229f7"),
    ("excerpt.ngg.general-illumination", "PDF page 144, printed 3-30, J104/J105/J106 GI destinations", "general-illumination.md", "35de42daa352f4f191abe3fc26d6bccb2e430058e60c4c179810ac189c2aed6e"),
    ("excerpt.ngg.lamp-locations", "PDF page 102, printed 2-42, Lamp Locations", "lamp-locations.md", "b7f6a09bf596334fec2c5a11d6330ba38a8e255d68d3520930cc948a519a3557"),
    ("excerpt.ngg.lamp-matrix", "PDF page 112, printed 2-52, Lamp Matrix", "lamp-matrix.md", "7c4dd0788eb1a385e725490e0135c44161a47e6531846344ce2181c9685f1143"),
    ("excerpt.ngg.solenoid-locations", "PDF pages 104-105, printed 2-44 and 2-45, solenoid locations", "solenoid-flasher-locations.md", "b6ebe81b00bd3fba8e0b7e18cf55b794d69bf02b7d66c7ac6038da079f3bfcf1"),
    ("excerpt.ngg.solenoid-wiring", "PDF page 113, printed 2-53, Solenoid/Flasher Table", "solenoid-flasher-wiring.md", "1c7a3af0b3b7c6657c14f5f0eba8d03602f0310e0e7e52e79b24b4cf8d3419b3"),
    ("excerpt.ngg.step-flasher-locations", "PDF page 105, printed 2-45, step-flasher callouts", "step-flasher-locations.webp", "5e684e13c8263430d94bc3ba56b9845d724896a41416738b10310115c9a1fb33"),
    ("excerpt.ngg.switch-locations", "PDF pages 108-109, printed 2-48 and 2-49, Switch Locations", "switch-locations.md", "27f5e60f9854af2dfc90324560470f1b109f3e6c6feef5aebde989f73f33cc5c"),
    ("excerpt.ngg.switch-matrix", "PDF pages 111 and 116, printed 2-51 and 3-1, Switch Matrix", "switch-matrix.md", "312fad1f7e723fda5744202423ec1f2f123c9850a665f926f0e9126c7ce5c28c"),
    ("excerpt.ngg.switch-matrix-image", "PDF page 116, printed 3-1, visual opto-shading crop", "switch-matrix.webp", "8602a90ed427d7376edb9e410f42f519b1d8f020d06a8095c797f54f0436d548"),
    ("excerpt.ngg.wheel-motor-optos", "PDF page 137, printed 3-23, Motor 2-Opto Board and wheel motor", "wheel-motor-and-optos.md", "b95486be8b4e82dc896eaaa4bdeacc13efd9ee9eeece2432efc6113613277c65"),
]

# Repo-relative crop filename plus the tool's own printed `image_derivation` (copied
# verbatim) for every excerpt that carries a rendered image. For the two excerpts whose
# `path` already points straight at a committed .webp (step-flasher-locations,
# switch-matrix-image) the same file is reused as `image`; those two were not
# regenerated, so their derivation text is a plain, honest description of what the
# committed file shows rather than a tool-printed string. `image_sha256` is read from
# the committed file on disk rather than hand-typed, so a hash typo cannot silently
# diverge from the file it names.
EXCERPT_IMAGES_DIR = ROOT / "evidence/excerpts/williams.no-good-gofers.1997"
EXCERPT_IMAGE_HASHES = {
    path.name: hashlib.sha256(path.read_bytes()).hexdigest()
    for path in sorted(EXCERPT_IMAGES_DIR.glob("*.webp"))
}
EXCERPT_IMAGES: dict[str, tuple[str, str]] = {
    "excerpt.ngg.auxiliary-8-driver-board": ("auxiliary-8-driver-board.webp", "No_Good_Gofers_OPS.pdf page 138, crop box 0.04,0.06,0.96,0.95, scanned page rendered at its native resolution (embedded image xref 581, 2561px across 8.29in), rendered at 309 dpi, 2350x3218 WebP quality 80"),
    "excerpt.ngg.flipper-circuits": ("flipper-circuits.webp", "No_Good_Gofers_OPS.pdf page 125, crop box 0.03,0.06,0.97,0.93, scanned page rendered at its native resolution (embedded image xref 518, 2582px across 8.36in), rendered at 309 dpi, 2402x3146 WebP quality 80"),
    "excerpt.ngg.general-illumination": ("general-illumination.webp", "No_Good_Gofers_OPS.pdf page 144, crop box 0.03,0.06,0.97,0.92, scanned page rendered at its native resolution (embedded image xref 609, 2554px across 8.27in), rendered at 109 dpi, capped to 850px wide, 851x1102 WebP quality 80"),
    "excerpt.ngg.lamp-locations": ("lamp-locations.webp", "No_Good_Gofers_OPS.pdf page 102, crop box 0.1,0.05,0.95,0.95, scanned page rendered at its native resolution (embedded image xref 417, 2582px across 8.36in), rendered at 309 dpi, 2172x3254 WebP quality 80"),
    "excerpt.ngg.lamp-matrix": ("lamp-matrix.webp", "No_Good_Gofers_OPS.pdf page 112, crop box 0.03,0.05,0.97,0.58, scanned page rendered at its native resolution (embedded image xref 460, 2554px across 8.27in), rendered at 129 dpi, capped to 1000px wide, 1001x799 WebP quality 80"),
    "excerpt.ngg.solenoid-locations": ("solenoid-flasher-locations.webp", "No_Good_Gofers_OPS.pdf page 105, crop box 0.12,0.06,0.9,0.9, scanned page rendered at its native resolution (embedded image xref 429, 2589px across 8.38in), rendered at 309 dpi, 1993x3037 WebP quality 80"),
    "excerpt.ngg.solenoid-wiring": ("solenoid-flasher-wiring.webp", "No_Good_Gofers_OPS.pdf page 113, crop box 0.03,0.02,0.97,0.94, scanned page rendered at its native resolution (embedded image xref 465, 2554px across 8.27in), rendered at 309 dpi, 2402x3326 WebP quality 80"),
    "excerpt.ngg.step-flasher-locations": ("step-flasher-locations.webp", "Cropped from No_Good_Gofers_OPS.pdf page 105 (printed 2-45, Solenoid/Flasher Locations playfield drawing): the left-hand margin of the drawing, showing leader-line callouts 24, 15, 04, 47, 48, 49, 06 and the top of 12 running top-to-bottom beside the playfield's left edge -- the left-side step-flasher domes 47/48/49 plus the adjacent Underground Pass, Center Ramp Make, Left Gofer Up, and Jet Popper callouts. Committed file is 620x1227 px WebP; the render tool, exact crop box, and DPI used to produce it were not recorded at the time and are not reconstructed here because the file must not be regenerated."),
    "excerpt.ngg.switch-locations": ("switch-locations.webp", "No_Good_Gofers_OPS.pdf page 108, crop box 0.04,0.05,0.96,0.97, scanned page rendered at its native resolution (embedded image xref 441, 2582px across 8.36in), rendered at 309 dpi, 2350x3326 WebP quality 80"),
    "excerpt.ngg.switch-matrix": ("switch-matrix-table.webp", "No_Good_Gofers_OPS.pdf page 116, crop box 0.03,0.03,0.97,0.64, scanned page rendered at its native resolution (embedded image xref 479, 2568px across 8.31in), rendered at 90 dpi, capped to 700px wide, 701x644 WebP quality 80"),
    "excerpt.ngg.switch-matrix-image": ("switch-matrix.webp", "Cropped from No_Good_Gofers_OPS.pdf page 116 (printed 3-1, Section 3 SWITCH MATRIX table): the 8-column x 8-row matrix grid only (column headers 1-8 with wire/connector/receiver, row headers 1-8 with wire/connector/receiver, and every cell 11-88), including the opto-shading halftone on the fifteen addresses 31-38, 41, 42, 44, 45, 46, 63, 64. It excludes the Dedicated Grounded Switches column at the page's left margin, the Flipper Grounded Switches column at the right margin, the page title, and the legend/Switch Matrix Circuit diagram below the table. Committed file is 700x749 px WebP; the render tool, exact crop box, and DPI used to produce it were not recorded at the time and are not reconstructed here because the file must not be regenerated."),
    "excerpt.ngg.wheel-motor-optos": ("wheel-motor-and-optos.webp", "No_Good_Gofers_OPS.pdf page 137, crop box 0.05,0.05,0.95,0.83, scanned page rendered at its native resolution (embedded image xref 577, 2582px across 8.36in), rendered at 161 dpi, capped to 1200px wide, 1201x1472 WebP quality 80"),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
    if not extraction_root.is_dir():
        raise RuntimeError(f"No Good Gofers retained extraction is missing: {extraction_root}")
    paths = sorted((path for path in extraction_root.rglob("*") if path.is_file()), key=lambda path: path.relative_to(extraction_root).as_posix())
    return {"format": "pinmame-vpx-extraction-manifest", "version": 1, "files": [{"path": path.relative_to(extraction_root).as_posix(), "size": path.stat().st_size, "sha256": sha256(path)} for path in paths]}


def configured_vpx_sources_root(required: bool) -> Path | None:
    value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
    if not value and required:
        raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained No Good Gofers extraction")
    return Path(value).expanduser().resolve() if value else None


def verify_newer_extraction(source_root: Path) -> int:
    """Compare every retained file of the newer extraction with its pinned manifest."""
    folder = source_root / NEW_EXTRACTION_RELATIVE_PATH
    if sha256(folder / "manifest.json") != NEW_MANIFEST_SHA256:
        raise RuntimeError("No Good Gofers newer extraction manifest changed")
    pinned = {item["path"]: (item["size"], item["sha256"]) for item in load_json(folder / "manifest.json")["files"]}
    actual = {
        path.relative_to(folder).as_posix(): (path.stat().st_size, sha256(path))
        for path in folder.rglob("*") if path.is_file() and path.relative_to(folder).as_posix() not in ("manifest.json", "manifest.sha256")
    }
    changed = sorted(path for path in pinned.keys() | actual.keys() if pinned.get(path) != actual.get(path))
    if changed:
        raise RuntimeError(f"No Good Gofers newer extraction differs from its manifest: {changed[:5]}")
    return len(pinned)


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
    manifest = load_json(source_root / EXTRACTION_MANIFEST_RELATIVE_PATH)
    actual = build_extraction_manifest(source_root / EXTRACTION_RELATIVE_PATH)
    if canonical_bytes(manifest) != canonical_bytes(actual):
        raise RuntimeError("No Good Gofers extraction manifest does not match every retained extracted file")
    count, size = len(manifest["files"]), sum(int(item["size"]) for item in manifest["files"])
    digest = hashlib.sha256(canonical_bytes(manifest)).hexdigest()
    if (count, size, digest) != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, MANIFEST_SHA256):
        raise RuntimeError(f"No Good Gofers extraction identity mismatch: files={count}, bytes={size}, sha256={digest}")
    return manifest


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(*refs: str, status: str = "validated") -> dict[str, Any]:
    return {"status": status, "source_refs": list(refs)}


def table_point(entry: dict[str, Any]) -> tuple[float, float]:
    width, height = (OLDER_WIDTH, OLDER_HEIGHT) if entry.get("frame") == "older" else (TABLE_WIDTH, TABLE_HEIGHT)
    return round(entry["raw"][0] / width, 6), round(entry["raw"][1] / height, 6)


class Geometry:
    """Every placement, with the evidence each one rests on. A placement without any evidence is an error."""

    def __init__(self) -> None:
        self.seed = load_json(POSITIONS_PATH)
        self.callouts = load_json(CALLOUTS_PATH)
        self.fits = load_json(PHOTOGRAPH_FITS_PATH)
        self.video = load_json(GI_VIDEO_PATH)
        self.strings = gi_video.decide(self.video)
        self.controls = [(tuple(item["pixel"]), (item["raw"][0] / TABLE_WIDTH, item["raw"][1] / TABLE_HEIGHT)) for item in self.fits["controls"]]
        self.homography = photo_fit.fit(self.controls)
        self.leave_one_out = dict(zip((item["object"] for item in self.fits["controls"]), photo_fit.leave_one_out(self.controls)))
        outline = photo_fit.convex_hull(pixel for pixel, _ in self.controls)
        self.reads = {}
        for name, item in self.fits["reads"].items():
            if not photo_fit.inside(item["pixel"], outline):
                raise RuntimeError(f"No Good Gofers photograph read lies outside its controls: {name}")
            x, y = photo_fit.apply(self.homography, item["pixel"])
            self.reads[name] = (round(x, 3), round(y, 3))
        self.points = {identifier: self._point(identifier, entry) for identifier, entry in self.seed["placements"].items()}
        self.decisions = drawing_callouts.evaluate(self.callouts, self.points, self.callouts["limit"])
        self.basis = {identifier: self._basis(identifier, entry) for identifier, entry in self.seed["placements"].items()}

    def _point(self, identifier: str, entry: dict[str, Any]) -> tuple[float, float]:
        if "photo_measurement" in entry:
            return self.reads[entry["photo_measurement"]]
        if "drawing_measurement" in entry:
            return drawing_callouts.measured(self.callouts, identifier)
        return table_point(entry)

    def _basis(self, identifier: str, entry: dict[str, Any]) -> list[dict[str, Any]]:
        here, basis = self.points[identifier], []
        for key in ("photo_check", "photo_measurement"):
            if key in entry and identifier not in self.fits["reads"][entry[key]]["parts"]:
                raise RuntimeError(f"No Good Gofers photograph read belongs to another part: {identifier} {entry[key]}")
        decision = self.decisions["placements"].get(identifier)
        if decision and decision["agrees"]:
            basis.append({"kind": "drawing_callout", "page": decision["page"], "label": decision["label"], "offset": max(decision["control_offset"], decision["callout_offset"])})
        elif decision and "drawing_disagrees" not in entry:
            raise RuntimeError(f"No Good Gofers drawing callout disagrees without an explanation: {identifier}")
        if "older" in entry and entry.get("frame") != "older":
            offset = photo_fit.distance(table_point({**entry["older"], "frame": "older"}), here)
            if offset <= OLDER_AGREEMENT:
                basis.append({"kind": "second_table", "object": entry["older"]["object"], "offset": round(offset, 4)})
        if entry.get("object") in self.leave_one_out:
            basis.append({"kind": "photographed_socket", "offset": round(self.leave_one_out[entry["object"]], 4)})
        if "photo_check" in entry:
            offset = photo_fit.distance(self.reads[entry["photo_check"]], here)
            if offset > self.fits["check_limit"]:
                raise RuntimeError(f"No Good Gofers photograph check failed: {identifier} {offset}")
            basis.append({"kind": "photograph_check", "read": entry["photo_check"], "offset": round(offset, 4)})
        if "photo_measurement" in entry:
            basis.append({"kind": "photograph_measurement", "read": entry["photo_measurement"]})
        if "drawing_measurement" in entry:
            basis.append({"kind": "drawing_measurement", "page": entry["drawing_measurement"]})
        if "routed_hole" in entry:
            offset = photo_fit.distance(table_point({"raw": entry["routed_hole"]}), here)
            if offset > HOLE_AGREEMENT:
                raise RuntimeError(f"No Good Gofers position lies outside its routed hole: {identifier} {offset}")
            basis.append({"kind": "routed_hole", "offset": round(offset, 4)})
        if "pair" in entry:
            right = self.points[entry["pair"]["right"]]
            middle, centre = ((here[0] + right[0]) / 2, (here[1] + right[1]) / 2), table_point({**entry["older"], "frame": "older"})
            offset = photo_fit.distance(middle, centre)
            if not here[0] < centre[0] < right[0] or offset > PAIR_AGREEMENT:
                raise RuntimeError(f"No Good Gofers sockets do not surround their insert: {identifier} {offset}")
            basis.append({"kind": "socket_pair", "object": entry["older"]["object"], "offset": round(offset, 4)})
        if "projected_onto" in entry and here != self.points[entry["projected_onto"]]:
            raise RuntimeError(f"No Good Gofers projection left its anchor: {identifier}")
        if identifier in self.strings:
            basis.append(self._filmed_string(identifier))
        if identifier == self.video["shared_circuit"]["under_plastic"]["placement"]:
            basis.append(self._filmed_flash(identifier))
        if "evidence" in entry:
            basis.append(entry["evidence"])
        if not basis:
            raise RuntimeError(f"No Good Gofers placement rests on no evidence: {identifier}")
        return basis

    def _filmed_string(self, identifier: str) -> dict[str, Any]:
        """The recordings, and the wire where one is readable, that give this socket the string it is listed under."""
        socket, decision = self.video["sockets"][identifier], self.strings[identifier]
        if photo_fit.distance(socket["xy"], self.points[identifier]) > 0.0001:
            raise RuntimeError(f"No Good Gofers filmed socket is not where the record places it: {identifier}")
        if decision["string"] is None or not identifier.startswith(f"output.gi-{decision['string'] - 1}-"):
            raise RuntimeError(f"No Good Gofers recordings do not give this socket its string: {identifier}")
        return {"kind": "filmed_light_show", "string": decision["string"], "clips": sorted(decision["clips"]), "wire": bool(decision["traced"])}

    def _filmed_flash(self, identifier: str) -> dict[str, Any]:
        """The bulb under the plastic fires with the dome on the ramp and is not the same bulb."""
        shared = self.video["shared_circuit"]
        if not gi_video.two_bulbs_on_one_circuit(shared["measured"]["under_plastic"], shared["measured"]["ramp_dome"], shared["within_seconds"]):
            raise RuntimeError("No Good Gofers recording does not show two bulbs on flasher circuit 21")
        return {"kind": "filmed_flash", "clip": shared["clip"], "with": shared["ramp_dome"]["placement"]}

    def refs(self, identifier: str) -> list[str]:
        entry, refs = self.seed["placements"][identifier], []
        if "raw" in entry:
            refs += [VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE] if entry.get("frame") == "older" else [NEW_TABLE_SOURCE, NEW_SCRIPT_SOURCE]
        for item in self.basis[identifier]:
            refs += {
                "drawing_callout": [MANUAL_SOURCE, CALLOUT_SOURCE], "drawing_measurement": [MANUAL_SOURCE, CALLOUT_SOURCE],
                "second_table": [VPX_TABLE_SOURCE], "socket_pair": [VPX_TABLE_SOURCE], "photographed_socket": [UNDERSIDE_SOURCE], "photograph_check": [UNDERSIDE_SOURCE],
                "photograph_measurement": [UNDERSIDE_SOURCE], "drawing": [MANUAL_SOURCE], "projection": [MANUAL_SOURCE], "routed_hole": [NEW_TABLE_SOURCE],
                "filmed_light_show": [VIDEO_SOURCE, LIGHT_SHOW_SOURCE] + [UNDERSIDE_SOURCE] * bool(item.get("wire")), "filmed_flash": [VIDEO_SOURCE],
                "photograph": [UNDERSIDE_SOURCE if "underside photograph" in item.get("text", "") else PHOTOS_SOURCE],
            }[item["kind"]]
        return list(dict.fromkeys(refs))

    def located(self, identifier: str, name_part: str, role: str) -> dict[str, Any]:
        """Placements named ``<device>.<name_part>``. Coils keep their published ``emitter`` IDs with the role ``effect``."""
        base = f"{identifier}.{name_part}"
        placements = []
        for name in sorted((name for name in self.points if name == base or name.startswith(f"{base}.")), key=lambda name: int(name[len(base) + 1:] or 0)):
            x, y = self.points[name]
            placements.append({"id": name, "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*self.refs(name))})
        if not placements:
            raise RuntimeError(f"No Good Gofers device has no position: {base}")
        return {"status": "validated", "placements": placements}

    def notes(self, identifier: str) -> str:
        """What a reader of the device should know about its positions."""
        texts = []
        for name, entry in self.seed["placements"].items():
            if name.rsplit(".", 1)[0] == identifier or name.rsplit(".", 2)[0] == identifier:
                texts += [entry[key] if isinstance(entry[key], str) else entry[key]["text"] for key in ("evidence", "drawing_disagrees") if key in entry]
        return " ".join(dict.fromkeys(texts))


GEOMETRY = Geometry()


def place(extra: dict[str, Any], identifier: str, name_part: str, role: str | None = None) -> None:
    extra["spatial"] = GEOMETRY.located(identifier, name_part, role or name_part)
    notes = GEOMETRY.notes(identifier)
    if notes:
        physical = extra.setdefault("physical", {})
        physical["notes"] = f"{physical.get('notes', '')} {notes}".strip()


def not_applicable(reason: str, *refs: str) -> dict[str, Any]:
    return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def device(identifier: str, label: str, kind: str, group: str, address: int, refs: tuple[str, ...], **extra: Any) -> dict[str, Any]:
    result: dict[str, Any] = {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": [], "provenance": provenance(*refs)}
    result.update(extra)
    return result


def matrix_wiring(address: int) -> dict[str, Any]:
    column, row = divmod(address, 10)
    drive_wire, drive_connection, drive_receiver = SWITCH_COLUMNS[column]
    return_wire, return_connection, return_receiver = SWITCH_ROWS[row]
    return {"board": "WPC-95 CPU board", "drive_wire": drive_wire, "drive_connection": drive_connection, "return_wire": return_wire, "return_connection": return_connection, "return_component": f"drive receiver {drive_receiver}; return receiver {return_receiver}"}


def sources() -> list[dict[str, Any]]:
    excerpts = []
    for item in MANUAL_EXCERPTS:
        excerpt = {"id": item[0], "locator": item[1], "path": f"evidence/excerpts/williams.no-good-gofers.1997/{item[2]}", "sha256": item[3], "method": "manual", "transcribed_by": "curator, visually checked against retained 300 dpi renders", "reviewed": True}
        image = EXCERPT_IMAGES.get(item[0])
        if image:
            filename, derivation = image
            excerpt["image"] = f"evidence/excerpts/williams.no-good-gofers.1997/{filename}"
            excerpt["image_sha256"] = EXCERPT_IMAGE_HASHES[filename]
            excerpt["image_derivation"] = derivation
        excerpts.append(excerpt)
    return [
        {"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/driver.c No Good Gofers catalog entries and src/wpc/sims/wpc/full/ngg.c CORE_GAMEDEF/CORE_CLONEDEF", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
        {"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/sims/wpc/full/ngg.c nggGameData GEN_WPC95 with hw.custSol=8, ngg_getSol indexing WPC_EXTBOARD2 from CORE_CUSTSOLNO(1), FLIP_SW(FLIP_L|FLIP_U)|FLIP_SOL(FLIP_L|FLIP_UR), inverted-switch mask, wpc_set_modsol_aux_board(2), wheel and gofer/ramp/slam mechanisms; src/wpc/core.h CORE_FIRSTCUSTSOL=51/CORE_CUSTSOLNO; src/wpc/core.c custom-output dispatch; src/wpc/wpc.c No Good Gofers core_set_pwm_output_type table. The latter types 42+14 through 49+14 (56-63) but does not map or drive public state and extends past this driver's declared 51-58 custom range, so it is retained as a PinMAME output-type metadata defect rather than treated as a second address map.", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
        {"id": CONTROLLER_SOURCE, "kind": "human_review", "uri": "internal:controllers/pinmame/wpc-95.json", "revision": "repository", "locator": "WPC-95 switch, Fliptronic, LPDC mirror, standard/custom output, lamp, and five-GI controller contract", "license": "NOASSERTION", "attribution": "pinmame-game-defs"},
        {"id": MANUAL_SOURCE, "kind": "manual", "uri": "external:pinmame-manuals/by-machine/williams.no-good-gofers.1997/archive-arcademanual_No_Good_Gofers_OPS/No_Good_Gofers_OPS.pdf", "original_filename": "No_Good_Gofers_OPS.pdf", "sha256": MANUAL_SHA256, "locator": "148-page Williams No Good Gofers Operations Manual; retained visual source for physical construction, part numbers, wiring, quantities, labels and the numbered top-view callout drawing.", "license": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.", "rights": "NOASSERTION", "excerpts": excerpts},
        {"id": VPX_TABLE_SOURCE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/williams/no-good-gofers-1997/source/No%20Good%20Gofers%20%28Williams%201997%29.vpx", "original_filename": "No Good Gofers (Williams 1997).vpx", "sha256": TABLE_SHA256, "locator": f"Retained known-working No Good Gofers recreation. Bounds 964 x 2162. It is the second, independent table: its positions confirm those of the newer table, and it supplies the kickback coil.", "license": "NOASSERTION", "attribution": "Bodydump; models by Dark", "rights": "NOASSERTION", "known_working": True},
        {"id": VPX_SCRIPT_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/williams/no-good-gofers-1997/extracted-vpxtool/script.vbs", "original_filename": "script.vbs", "sha256": SCRIPT_SHA256, "locator": "Retained embedded script (46,531 bytes): Const cGameName = \"ngg_13\"; SolCallback and UpdateLamps tables; cvpmBallStack trough/poppers; gofer/ramp and Slam Ramp logic; switch event handlers.", "license": "NOASSERTION", "attribution": "Bodydump; models by Dark", "rights": "NOASSERTION", "known_working": True},
        {"id": VPX_EXTRACTION_SOURCE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/williams/no-good-gofers-1997/extracted-vpxtool.manifest.json", "sha256": MANIFEST_SHA256, "locator": f"Canonical manifest of all {EXTRACTION_FILE_COUNT} extracted files / {EXTRACTION_TOTAL_BYTES} bytes, sorted relative POSIX path with size and SHA-256; canonical manifest SHA-256 {MANIFEST_SHA256}.", "license": "NOASSERTION", "attribution": "vpxtool extraction"},
        {"id": NEW_TABLE_SOURCE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/williams/no-good-gofers-1997/vpw-rawds-edition/source/No%20Good%20Gofers%20-%20Rawds%20Edition%20%28Williams%201997%29%20VPW%20v1.0.vpx", "original_filename": "No Good Gofers - Rawds Edition (Williams 1997) VPW v1.0.vpx", "sha256": NEW_TABLE_SHA256, "locator": f"VPUniverse file 32097. Bounds {TABLE_WIDTH} x {TABLE_HEIGHT}, built over a scan of a real playfield. Its object centres are the positions of this definition unless a placement cites another measurement.", "license": "NOASSERTION", "attribution": "VPW: Sixtoe, Tomate, Apophis, iaakki, Embee and others", "rights": "NOASSERTION", "known_working": True},
        {"id": NEW_SCRIPT_SOURCE, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/williams/no-good-gofers-1997/vpw-rawds-edition/extracted-vpxtool/script.vbs", "original_filename": "script.vbs", "sha256": NEW_SCRIPT_SHA256, "locator": "cGameName = \"ngg_13\"; SolCallback table (1-9, 15-21, 24-28, 35, 51-58), switch event handlers, slingshot and trough subs, and the light names that carry the lamp numbers.", "license": "NOASSERTION", "attribution": "VPW: Sixtoe, Apophis", "rights": "NOASSERTION", "known_working": True},
        {"id": NEW_EXTRACTION_SOURCE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/williams/no-good-gofers-1997/vpw-rawds-edition/extracted-vpxtool/manifest.json", "sha256": NEW_MANIFEST_SHA256, "locator": "Manifest of the retained part of the extraction: the script, every object record and the BM_parts mesh. Images, sounds and the other meshes were not kept.", "license": "NOASSERTION", "attribution": "vpxtool extraction"},
        {"id": CALLOUT_SOURCE, "kind": "human_review", "uri": "internal:tools/seeds/williams/no-good-gofers-1997-callouts.json", "sha256": sha256(CALLOUTS_PATH), "locator": f"Every callout of the lamp, solenoid and switch location drawings (printed pages 2-43, 2-45 and 2-50), read by an independent reader, with the control points of each page. Page renders and reads are retained in external:pinmame-review-artifacts/no-good-gofers-1997/callout-check, manifest SHA-256 {EVIDENCE_FOLDERS['callout-check']}.", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors"},
        {"id": UNDERSIDE_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/playfield-undersides-pics-pics-pics#post-7991585", "original_filename": "pinside-7991585-underside.jpg", "sha256": UNDERSIDE_SHA256, "acquired_at": "2026-12-24T11:48:28Z", "locator": f"Photograph of the wired underside of a No Good Gofers playfield, Pinside post 7991585. Retained in external:pinmame-review-artifacts/no-good-gofers-1997/photos. Independent readers listed its sockets, switches and coils and the wires that end on them (folder underside-check, manifest SHA-256 {EVIDENCE_FOLDERS['underside-check']}); the reads and the control sockets are in tools/seeds/williams/no-good-gofers-1997-photograph-fits.json.", "license": "NOASSERTION", "attribution": "jackd104 (Pinside)", "rights": "NOASSERTION"},
        {"id": PHOTOS_SOURCE, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/attaaaack-no-good-gofers-club-all-welcome", "sha256": EVIDENCE_FOLDERS["photos"], "acquired_at": "2026-12-24T11:56:32Z", "locator": "Owner photographs from the Pinside No Good Gofers club topic and machine gallery, with the text of posts 6588397, 7162216, 9139286 and 9139294, retained in external:pinmame-review-artifacts/no-good-gofers-1997/photos. The digest is that folder's manifest; sources.json there names the page of each file.", "license": "NOASSERTION", "attribution": "Pinside members", "rights": "NOASSERTION", "excerpts": [{"id": "excerpt.ngg.owner-photographs", "locator": "What the cited photographs and posts show", "path": "evidence/excerpts/williams.no-good-gofers.1997/owner-photographs.md", "sha256": sha256(EXCERPT_IMAGES_DIR / "owner-photographs.md"), "method": "manual", "transcribed_by": "curator, checked against the retained photographs", "reviewed": True}]},
        aimed_lamps.source(SPOTLIGHTS),
        {"id": VIDEO_SOURCE, "kind": "human_review", "uri": "https://www.youtube.com/watch?v=hczyQXjJo20", "sha256": EVIDENCE_FOLDERS["gameplay-video-2026-12-24"], "acquired_at": "2026-12-24T18:55:00Z", "locator": "Frames of four gameplay videos: 5K3xxqLil-c at 241-246, 288-294 and 416-422 s; hczyQXjJo20 at 691-694, 734-736 and 741-744 s; Y6QkeMoLobw at 250-254 s; _hohHUVe3iE at 833-838 s. The two G.I. strings blink against each other", "license": "NOASSERTION", "attribution": "YouTube uploaders of the four videos", "rights": "NOASSERTION; retained locally for curation and not redistributed", "excerpts": [{"id": "excerpt.ngg.gameplay-video", "locator": "What the recordings show", "path": "evidence/excerpts/williams.no-good-gofers.1997/gameplay-video.md", "sha256": sha256(EXCERPT_IMAGES_DIR / "gameplay-video.md"), "method": "manual", "transcribed_by": "curator, checked against the retained frames", "reviewed": True}]},
        {"id": LIGHT_SHOW_SOURCE, "kind": "runtime_scenario", "uri": "external:pinmame-review-artifacts/no-good-gofers-1997/gameplay-video-2026-12-24/rom/run.json", "sha256": load_json(GI_VIDEO_PATH)["rom"]["run"]["sha256"], "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450", "locator": "LibPinMAME harness run of ngg_13 through many awards; the jackpot show at 747-751 s, where the display writes JACKPOT and public G.I. 0 and 1 go dark in turn, 0 first", "license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external"},
        {"id": SIM_SOURCE, "kind": "pinmame_sim", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/sims/wpc/full/ngg.c simulator state model consulted only as lower-priority support; it is not used to infer physical fitment or to override the retained VPX/manual.", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
    ]


def inputs() -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for address, (label, wire, connection, receiver) in DEDICATED.items():
        result.append(device(f"switch.dedicated-{address}", label, "switch", "pinmame.input.switch", address, (MANUAL_SOURCE,), availability="used", roles=[ROLES[address]], normally_closed=False, physical={"location": "coin door", "quantity": 1, "switch_type": "button"}, aliases=[{"namespace": "manual.position", "value": f"D{address}"}], wiring={"board": "WPC-95 CPU board", "drive_wire": wire, "drive_connection": connection, "return_component": receiver}, spatial=not_applicable("cabinet_or_service", MANUAL_SOURCE)))
    for address in MATRIX:
        label = MATRIX_LABELS[address]
        identifier = f"switch.matrix-{address}"
        if address in UNUSED_MATRIX:
            result.append(device(identifier, label, "switch", "pinmame.input.switch", address, (MANUAL_SOURCE,), availability="unused", aliases=[{"namespace": "manual.address", "value": str(address)}], spatial=not_applicable("unused", MANUAL_SOURCE)))
            continue
        physical: dict[str, Any] = {"location": label, "quantity": 1}
        assembly, part = SWITCH_PARTS.get(address, (None, None))
        if assembly: physical["assembly_part_number"] = assembly
        if part: physical["part_number"] = part
        if address in OPTO_MATRIX:
            physical["switch_type"] = "opto"
        elif address == 13:
            physical["switch_type"] = "button"
        elif address in {14, 21}:
            physical["switch_type"] = "tilt"
        elif address == 24:
            physical["switch_type"] = "other"
        if address in {51, 52, 74}:
            physical["quantity"] = 2
        extra: dict[str, Any] = {"availability": "used", "aliases": [{"namespace": "manual.address", "value": str(address)}], "physical": physical, "wiring": matrix_wiring(address), "normally_closed": address in OPTO_MATRIX}
        if address == 24:
            extra.update({"kind": "constant", "constant_active": True, "initial_active": True, "spatial": not_applicable("constant", MANUAL_SOURCE, VPX_SCRIPT_SOURCE)})
        elif address in {13, 14, 21, 22}:
            extra.update({"roles": [ROLES[address]], "spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE)})
        else:
            place(extra, identifier, "sensor")
        result.append(device(identifier, label, extra.pop("kind", "switch"), "pinmame.input.switch", address, (MANUAL_SOURCE,), **extra))
    for address, (label, manual_position, part, wire, connection, normally_closed, location) in FLIPPER_SWITCHES.items():
        identifier = f"switch.flipper-{manual_position.casefold()}"
        used = location != "unused"
        extra: dict[str, Any] = {"availability": "used" if used else "unused", "aliases": [{"namespace": "manual.position", "value": manual_position}], "normally_closed": normally_closed}
        if part:
            extra["physical"] = {"part_number": part, "location": "flipper circuit" if location == "playfield" else "cabinet opto board", "quantity": 1, "switch_type": "opto" if location == "cabinet" else "leaf"}
        if location == "playfield":
            place(extra, identifier, "sensor")
        elif location == "cabinet":
            extra["roles"] = [ROLES[address]]
            extra["physical"]["notes"] = "The cabinet circuit is active low; pinned PinMAME complements the flipper column on the read (WPC_FLIPPERSW95 in wpc.c) and the game's inversion mask leaves that column (byte 11) at zero, so the public input is active while the button is pressed and the contact counts as open at rest."
            extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
        else:
            extra["spatial"] = not_applicable("unused", MANUAL_SOURCE)
        extra["wiring"] = {"board": "WPC-95 CPU board", "control_wire": wire, "control_connection": connection}
        result.append(device(identifier, label, "switch", "pinmame.input.switch", address, (MANUAL_SOURCE, CORE_SOURCE), **extra))
    for address in range(1, 9):
        result.append(device(f"switch.dip-{address}", f"CPU DIP {address} (country code bit)", "dip_switch", "pinmame.input.dip", address, (CONTROLLER_SOURCE,), availability="used", aliases=[{"namespace": "controller.position", "value": str(address)}], physical={"location": "CPU board", "quantity": 1, "switch_type": "dip"}, spatial=not_applicable("dip_switch", CONTROLLER_SOURCE)))
    return result


def solenoids() -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for address in range(1, 29):
        if address in {22, 23}:
            transistor, wire = {22: ("Q30", "BLU-BLK"), 23: ("Q25", "BLU-VIO")}[address]
            result.append(device(f"output.solenoid-{address:02d}-unused", f"Not Used Driver {address}", "coil", "pinmame.output.solenoid", address, (MANUAL_SOURCE,), availability="unused", aliases=[{"namespace": "manual.address", "value": str(address)}], physical={"location": "unfitted main driver position", "notes": "The power-driver transistor and supply rail are populated, but the manual prints no drive connection, load, or flashlamp type; no physical playfield device is fitted."}, wiring={"board": "WPC-95 power driver board", "driver_transistor": transistor, "drive_wire": wire, "power_connection": "J133-6", "voltage_type": "dc"}, spatial=not_applicable("unused", MANUAL_SOURCE)))
            continue
        label, kind, bank, voltage, transistor, connection, wire, assembly, part = MAIN_SOLENOIDS[address]
        identifier = f"output.solenoid-{address:02d}-{slug(label)}"
        physical = {"location": label, "quantity": 2 if address in {19, 20, 21, 25} else 1, "notes": f"Printed controller-bank class: {bank}."}
        if address == 21:
            physical["notes"] += " The manual counts one #89 bulb, but the circuit lights two: the clear dome on the right ramp and a bulb in the playfield under the plastic behind the K-I-C-K targets. In a recording of an owner's machine both light at the same moment on every pulse, and the dome's filament glows on after the light under the plastic is gone, so each has a bulb of its own."
        if assembly: physical["assembly_part_number"] = assembly
        if part: physical["part_number"] = part
        extra: dict[str, Any] = {"availability": "used", "aliases": [{"namespace": "manual.address", "value": str(address)}], "physical": physical, "wiring": {"board": "WPC-95 power driver board", "driver_transistor": transistor, "drive_wire": wire, "control_connection": connection, "power_connection": voltage, "voltage_type": "dc"}}
        place(extra, identifier, "emitter", "emitter" if kind == "flasher" else "effect")
        result.append(device(identifier, label, kind, "pinmame.output.solenoid", address, (MANUAL_SOURCE, VPX_SCRIPT_SOURCE), **extra))
    virtual = {
        29:("J111 General-purpose Mirror 1","used"),30:("J111 General-purpose Mirror 2","used"),31:("PinMAME Synthetic Game-On State","used"),32:("PinMAME Constant-zero State","unused"),36:("Not Used Upper Left Flipper Hold","unused"),39:("Unused WPC-95 LPDC Output 39","unused"),40:("Unused WPC-95 LPDC Output 40","unused"),41:("WPC-95 Mirror of Output 37","used"),42:("WPC-95 Mirror of Output 38","used"),43:("WPC-95 Mirror of Output 39","unused"),44:("WPC-95 Mirror of Output 40","unused"),49:("PinMAME Simulator-only Ball Shooter","unused"),50:("Reserved Before Custom-output Boundary","unused"),
    }
    for address, (label, availability) in virtual.items():
        extra: dict[str, Any] = {"availability": availability, "aliases": [], "spatial": not_applicable("virtual", CORE_SOURCE)}
        if address in {29, 30, 31}:
            extra.update({"roles": ["internal.wpc-state"], "physical": {"notes": "Synthetic PinMAME WPC state channel; it publishes controller state but is never a physical playfield device."}})
        elif address == 32:
            extra.update({"roles": ["internal.unused.wpc-output"], "physical": {"notes": "Synthetic PinMAME WPC state channel that is constant zero and has no physical device."}})
        elif address == 36:
            extra.update({"aliases": [{"namespace": "manual.address", "value": "36"}], "wiring": {"board": "WPC-95 power driver board", "driver_transistor": "Q83", "drive_wire": "ORG-GRY", "control_connection": "J120-1", "power_connection": "J119-8", "voltage_type": "dc"}, "spatial": not_applicable("unused", MANUAL_SOURCE)})
        elif address in {41, 42, 43, 44}:
            extra["aliases"] = [{"namespace": "pinmame.mirror_of", "value": str(address - 4)}]
        refs = (MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE) if address == 36 else (CORE_SOURCE, CONTROLLER_SOURCE)
        result.append(device(f"output.solenoid-{address:02d}-{slug(label)}", label, "coil" if address == 36 else "virtual", "pinmame.output.solenoid", address, refs, **extra))
    flippers = {
        33:("Upper Right Flipper Power", "33", "A-15849-R", "FL-11630", "J120-6", "YEL-VIO", 1),34:("Upper Right Flipper Hold", "34", "A-15849-R", "FL-11630", "J120-4", "ORG-VIO", 1),35:("Ball Launch Ramp Power", "35", "A-22010", "LE-23-1300-T", "J120-3", "YEL-GRY", 1),45:("Lower Right Flipper Power", "29", "A-14876-R-3", "FL-11629", "J120-13", "YEL-GRN", 1),46:("Lower Right Flipper Hold", "30", "A-14876-R-3", "FL-11629", "J120-11", "ORG-GRN", 1),47:("Lower Left Flipper Power", "31", "A-15849-L-2", "FL-11629", "J120-9", "YEL-BLU", 1),48:("Lower Left Flipper Hold", "32", "A-15849-L-2", "FL-11629", "J120-7", "ORG-BLU", 1),
    }
    for address, (label, manual_number, assembly, part, connection, wire, quantity) in flippers.items():
        identifier = f"output.solenoid-{address:02d}-{slug(label)}"
        result.append(device(identifier, label, "coil", "pinmame.output.solenoid", address, (MANUAL_SOURCE, CORE_SOURCE), availability="used", aliases=[{"namespace": "manual.address", "value": manual_number}], physical={"assembly_part_number": assembly, "part_number": part, "location": "flipper circuit" if address != 35 else "ball launch ramp", "quantity": quantity}, wiring={"board": "WPC-95 power driver board", "drive_wire": wire, "control_connection": connection, "power_connection": "J119", "voltage_type": "dc"}, spatial=GEOMETRY.located(identifier, "emitter", "effect")))
    for address, label, direction, wire, connection in ((37,"Wheel Spin Counter Clock-Wise","counter-clockwise","BRN-WHT","J110-1"),(38,"Wheel Spin Clock-Wise","clockwise","ORG-WHT","J110-3")):
        identifier = f"output.solenoid-{address:02d}-{slug(label)}"
        result.append(device(identifier, label, "motor", "pinmame.output.solenoid", address, (MANUAL_SOURCE, CORE_SOURCE), availability="used", aliases=[{"namespace": "manual.address", "value": str(address)}], physical={"part_number": "14-7955-1", "assembly_part_number": "A-16120 DC Motor Control Board / A-22026 Motor 2-Opto Board", "location": "wheel mechanism", "quantity": 1, "notes": f"Low-power {direction} command through the motor control board. The board on the photographed machine is printed A-18120; the manual says A-16120. {GEOMETRY.notes(identifier)}"}, wiring={"board": "WPC-95 power driver board", "drive_wire": wire, "control_connection": connection, "power_connection": "J139-2", "voltage_type": "dc"}, spatial=GEOMETRY.located(identifier, "emitter", "effect")))
    aux = ((51,42,"Upper Right 1 Flasher","Q2","J4-2","BLU-BRN","A-22199-1",1),(52,43,"Upper Right 2 Flasher","Q4","J4-3","BLU-RED","A-22199-1",1),(53,44,"Upper Right 3 Flasher","Q6","J4-4","BLU-ORG","A-22199-1",1),(54,45,"Upper Playfield Right Flasher","Q8","J4-5","BLU-YEL","A-22030",2),(55,46,"Upper Playfield Left Flasher","Q10","J4-7","BLU-GRN","A-22030",2),(56,47,"Upper Left 3 Flasher","Q12","J4-8","BLU-BLK","A-22199-2",1),(57,48,"Upper Left 2 Flasher","Q14","J4-9","BLU-VIO","A-22199-2",1),(58,49,"Upper Left 1 Flasher","Q16","J4-10","BLU-GRY","A-22199-2",1))
    for address, manual_number, label, transistor, connection, wire, assembly, quantity in aux:
        identifier = f"output.solenoid-{address:02d}-{slug(label)}"
        extra: dict[str, Any] = {"availability": "used", "aliases": [{"namespace": "manual.address", "value": str(manual_number)}, {"namespace": "manual.board", "value": f"A-21773 J4 / physical solenoid {manual_number}"}], "physical": {"assembly_part_number": assembly, "part_number": "#906 / 24-8802", "location": label, "quantity": quantity}, "wiring": {"board": "Auxiliary 8-driver Board A-21773", "driver_transistor": transistor, "drive_wire": wire, "control_connection": connection, "power_connection": "J4-1", "voltage_type": "dc"}}
        place(extra, identifier, "emitter")
        result.append(device(identifier, label, "flasher", "pinmame.output.solenoid", address, (MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE), **extra))
    return sorted(result, key=lambda item: int(item["binding"]["device"]))


def lamps() -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for address in MATRIX:
        label = LAMP_LABELS[address]
        identifier = f"output.lamp-{address}-{slug(label)}"
        assembly, part, socket, quantity = LAMP_PARTS[address]
        physical: dict[str, Any] = {"location": label, "quantity": quantity}
        if assembly: physical["assembly_part_number"] = assembly
        if part: physical["part_number"] = part
        if socket: physical["notes"] = f"Socket: {socket}."
        column, row = divmod(address, 10)
        col_wire, col_connection, col_driver = LAMP_COLUMNS[column]
        row_wire, row_connection, row_driver = LAMP_ROWS[row]
        extra: dict[str, Any] = {"availability": "used", "aliases": [{"namespace": "manual.address", "value": str(address)}], "physical": physical, "wiring": {"board": "WPC-95 power driver board", "drive_wire": col_wire, "drive_connection": col_connection, "return_wire": row_wire, "return_connection": row_connection, "driver_transistor": f"column {col_driver}; row {row_driver}"}}
        if address == 88:
            extra["roles"] = ["cabinet.start"]
            extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
        else:
            place(extra, identifier, "emitter")
        result.append(device(identifier, label, "lamp", "pinmame.output.lamp", address, (MANUAL_SOURCE, VPX_SCRIPT_SOURCE), **extra))
    return result


def gi() -> list[dict[str, Any]]:
    side = "This string lights the {count} sockets on the {side} side of the playfield, although the manual prints the name \"{label}\" for it. In recordings of four owners' machines each socket follows this string through a light show in which the ROM blinks the two strings against each other, and the photographs show its wires there: {wires}. In the older table's script UpdateGIOn switches the same side for this address, while UpdateGI dims the opposite side; the newer table's script follows the printed names."
    rows = (
        (0,"Left Side String","WHT-BRN","J106-7","J106-1","#555, #545","right side of the playfield",10,side.format(side="right", count="ten", label="Left Side String", wires="brown and white-brown pairs at the sockets beside the right rail in the underside photograph and behind the K-I-C-K targets in photograph 6886342-01")),
        (1,"Right Side String","WHT-ORG","J106-8","J106-2","#555, #545","left side of the playfield",15,side.format(side="left", count="fifteen", label="Right Side String", wires="orange and white-orange leads at the sockets on the left in the underside photograph")),
        (2,"Gofer Spotlight","WHT-YEL","J106-9 / J105-9","J106-3 / J105-3","#44 playfield; #555, #545 insert","playfield spotlights and insert panel",5,"The quantity counts the five spotlights on the playfield. The manual gives no bulb count for the insert panel branch."),
        (3,"Illumination String 4","WHT-GRN","J105-10","J105-5","#44","insert panel; printed always on",None,"The manual gives no bulb count for this string."),
        (4,"Illumination String 5","WHT-VIO","J105-11 / J104-1","J105-6 / J104-3","#44","insert panel and coin door; printed always on",None,"The manual gives no bulb count for this string."),
    )
    result = []
    for address, label, wire, control, return_connection, part, location, quantity, note in rows:
        identifier = f"output.gi-{address}-{slug(label)}"
        physical: dict[str, Any] = {"part_number": part, "location": location, "notes": note}
        if quantity:
            physical["quantity"] = quantity
        extra: dict[str, Any] = {"availability": "used", "aliases": [{"namespace": "manual.address", "value": f"{address + 1:02d}"}], "physical": physical, "wiring": {"board": "WPC-95 power driver board", "drive_wire": wire, "control_connection": control, "return_connection": return_connection, "voltage_type": "ac", "nominal_voltage_v": 6.8}, "range": {"minimum": 0, "maximum": 8, "steps": 8}}
        refs = [MANUAL_SOURCE, VPX_SCRIPT_SOURCE, CORE_SOURCE]
        if quantity:
            place(extra, identifier, "emitter")
            if address == 2:
                aimed_lamps.apply(extra, SPOTLIGHTS)
                refs.append(aimed_lamps.source(SPOTLIGHTS)["id"])
            refs += [UNDERSIDE_SOURCE, PHOTOS_SOURCE] + ([VIDEO_SOURCE, LIGHT_SHOW_SOURCE] if address < 2 else [])
        else:
            extra["roles"] = ["cabinet.insert-panel"]
            extra["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
        result.append(device(identifier, label, "gi", "pinmame.output.gi", address, tuple(refs), **extra))
    return result


def mechanisms() -> list[dict[str, Any]]:
    return [
        {"id":"mechanism.trough","label":"Six-ball trough and eject","kind":"kicker","actuators":["output.solenoid-09-trough-eject"],"sensors":[f"switch.matrix-{n}" for n in (31,32,33,34,35,36,37)],"behavior":"The retained VPX bsTrough models switches 32-37 as six ball positions and pulses normally-closed opto 31 while solenoid 9 fires the BallRelease kicker. The manual names all seven physical opto positions.","assembly_part_number":"A-18753","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.shooter-and-auto-fire","label":"Shooter lane and auto fire","kind":"kicker","actuators":["output.solenoid-01-auto-fire"],"sensors":["switch.matrix-18"],"behavior":"Auto Fire releases from the shooter assembly; the VPX callback binds solenoid 1 to Plunger1 and the manual identifies the Shooter Groove switch.","assembly_part_number":"A-22204","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.kickback","label":"Left outlane kickback","kind":"kicker","actuators":["output.solenoid-02-kickback"],"sensors":["switch.matrix-28","switch.matrix-16"],"behavior":"Solenoid 2 drives the Kickback plunger. It returns a ball from the left outlane when the kickback switch is hit.","assembly_part_number":"B-11873","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.putt-out-and-underground-pass","label":"Putt Out popper, Clubhouse kicker, and underground pass","kind":"kicker","actuators":["output.solenoid-03-clubhouse-kicker","output.solenoid-24-underground-pass"],"sensors":["switch.matrix-44","switch.matrix-25","switch.matrix-67","switch.matrix-68"],"behavior":"The Putt Out ball stack uses normally-closed switch 44. Solenoid 3 kicks it back to the playfield; solenoid 24 routes it into the underground pass/Jet Popper path. The script chains hole-in-one 68 through behind-left-gofer 67 back to Putt Out.","assembly_part_number":"A-21989","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.left-gofer-and-ramp","label":"Left Bud gofer and drop ramp","kind":"toy","actuators":["output.solenoid-04-left-gofer-up","output.solenoid-15-left-gofer-down","output.solenoid-27-left-ramp-down"],"sensors":["switch.matrix-41","switch.matrix-47","switch.matrix-65","switch.matrix-66"],"behavior":"The coupled left assembly raises the gofer and ramp with solenoid 4, drops the gofer with 15, and allows the ramp to lower with 27 only after the gofer is down. PinMAME and the retained VPX script both implement that state order.","assembly_part_number":"A-21815-2","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE,CORE_SOURCE)},
        {"id":"mechanism.right-gofer-and-ramp","label":"Right Buzz gofer and drop ramp","kind":"toy","actuators":["output.solenoid-05-right-gofer-up","output.solenoid-16-right-gofer-down","output.solenoid-28-right-ramp-down"],"sensors":["switch.matrix-42","switch.matrix-48","switch.matrix-73","switch.matrix-75","switch.matrix-76"],"behavior":"The coupled right assembly raises the gofer and ramp with solenoid 5, drops the gofer with 16, and lowers the ramp with 28 only after the gofer is down. Switch 73 is the Right Ramp Made switch.","assembly_part_number":"A-21815-1","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE,CORE_SOURCE)},
        {"id":"mechanism.jet-popper","label":"Jet Popper","kind":"kicker","actuators":["output.solenoid-06-jet-popper"],"sensors":["switch.matrix-38"],"behavior":"The normally-closed Jet Popper opto feeds the retained bsJetPopper kicker, which solenoid 6 ejects at 180 degrees.","assembly_part_number":"A-21988","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.sand-trap-eject","label":"Sand Trap left eject","kind":"kicker","actuators":["output.solenoid-07-left-eject"],"sensors":["switch.matrix-78"],"behavior":"The retained bsLeftEject saucer is the manual's Left Eject coil and Sand Trap Eject switch assembly.","assembly_part_number":"A-20496-1","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.upper-right-eject","label":"Upper right popper","kind":"kicker","actuators":["output.solenoid-08-upper-right-eject"],"sensors":["switch.matrix-45","switch.matrix-46"],"behavior":"Right Popper Jam and Right Popper are both normally-closed optos in the upper-right eject path. The retained bsUpperRightEject kicks from the upperrightkicker object when solenoid 8 fires.","assembly_part_number":"A-22022","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.slingshots","label":"Left and right slingshots","kind":"other","actuators":["output.solenoid-10-left-slingshot","output.solenoid-11-right-slingshot"],"sensors":["switch.matrix-51","switch.matrix-52"],"behavior":"The two slingshot callbacks pulse their matching score switches; the manual records separate left/right coil assemblies and score-switch diode construction.","assembly_part_number":"A-22207-2 / A-22206-2","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.jet-bumpers","label":"Three jet bumpers","kind":"other","actuators":["output.solenoid-12-top-jet-bumper","output.solenoid-13-middle-jet-bumper","output.solenoid-14-bottom-jet-bumper"],"sensors":["switch.matrix-53","switch.matrix-54","switch.matrix-55"],"behavior":"Top, middle, and bottom jet bumper callbacks pulse their corresponding score switches and use the three printed AE-26-1200 coil assemblies.","assembly_part_number":"A-22205-2","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.slam-ramp","label":"Ball Launch / slam ramp","kind":"diverter","actuators":["output.solenoid-35-ball-launch-ramp-power"],"sensors":["switch.matrix-68"],"behavior":"The printed Upper Left Flipper power circuit is repurposed as the Ball Launch Ramp. The VPX SolSlamRamp callback lowers its collision ramp, then timers restore it; the paired hold circuit 36 is unfitted.","assembly_part_number":"A-22010","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE,CORE_SOURCE)},
        {"id":"mechanism.wheel-and-golf-cart","label":"Wheel motor, two optos, and golf cart","kind":"motorized","actuators":["output.solenoid-37-wheel-spin-counter-clock-wise","output.solenoid-38-wheel-spin-clock-wise"],"sensors":["switch.matrix-63","switch.matrix-64","switch.matrix-71","switch.matrix-72","switch.matrix-74"],"behavior":"A 14-7955-1 wheel motor is driven both directions through A-16120. A-22026 carries the shared inner/outer optos at switches 63/64. PinMAME models 16 wheel positions; the retained VPX separately presents the Golf Cart and its two cart-path switches, so it is not falsely treated as a motor mirror.","assembly_part_number":"A-16120 / A-22026","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE,CORE_SOURCE)},
        {"id":"mechanism.captive-ball-and-kick-bank","label":"Captive ball, Advance Trap, and K-I-C-K bank","kind":"other","actuators":[],"sensors":["switch.matrix-77","switch.matrix-81","switch.matrix-82","switch.matrix-83","switch.matrix-84","switch.matrix-85","switch.matrix-86"],"behavior":"The retained script supplies a cvpmCaptiveBall for switch 86 and discrete HitTarget callbacks for Advance Trap, K-I-C-K Advance, and the four K-I-C-K letter switches. No physical actuator is claimed where the manual supplies none.","provenance":provenance(MANUAL_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.lower-flippers","label":"Lower left and right flippers","kind":"other","actuators":["output.solenoid-45-lower-right-flipper-power","output.solenoid-46-lower-right-flipper-hold","output.solenoid-47-lower-left-flipper-power","output.solenoid-48-lower-left-flipper-hold"],"sensors":["switch.flipper-f1","switch.flipper-f2","switch.flipper-f3","switch.flipper-f4"],"behavior":"The lower flippers use paired power/hold FL-11629 coils and dedicated EOS/cabinet opto inputs. PinMAME publishes the manual 29-32 circuits at public 45-48.","assembly_part_number":"A-14876-R-3 / A-15849-L-2","provenance":provenance(MANUAL_SOURCE,CORE_SOURCE,VPX_SCRIPT_SOURCE)},
        {"id":"mechanism.upper-right-flipper","label":"Upper right flipper","kind":"other","actuators":["output.solenoid-33-upper-right-flipper-power","output.solenoid-34-upper-right-flipper-hold"],"sensors":["switch.flipper-f5","switch.flipper-f6"],"behavior":"No Good Gofers fits the upper-right FL-11630 power/hold flipper and F5/F6 inputs. F7/F8 are expressly unfitted: there is no upper-left flipper.","assembly_part_number":"A-15849-R","provenance":provenance(MANUAL_SOURCE,CORE_SOURCE,VPX_SCRIPT_SOURCE)},
    ]


def relationships() -> list[dict[str, Any]]:
    return [
        {"id":"relationship.left-gofer-down-sensor","kind":"direct","source":"output.solenoid-15-left-gofer-down","destination":"switch.matrix-41","provenance":provenance(VPX_SCRIPT_SOURCE,CORE_SOURCE)},
        {"id":"relationship.right-gofer-down-sensor","kind":"direct","source":"output.solenoid-16-right-gofer-down","destination":"switch.matrix-42","provenance":provenance(VPX_SCRIPT_SOURCE,CORE_SOURCE)},
    ]


def drivers() -> list[dict[str, Any]]:
    catalog = load_json(ROOT / "catalog/pinmame.json")
    by_id = {record["id"]: record for record in catalog["drivers"]}
    result = []
    for identifier in DRIVER_IDS:
        record = by_id[identifier]
        item = {key: record[key] for key in ("id", "description", "year", "manufacturer", "flags")}
        if record.get("clone_of"):
            item["clone_of"] = record["clone_of"]
        item["physical_compatibility"] = "identical"
        item["variant_notes"] = DRIVER_NOTES[identifier]
        result.append(item)
    return result


def conflicts() -> list[dict[str, Any]]:
    return []


def build() -> dict[str, Any]:
    definition = {"format":"pinmame-machine-definition","schema_version":2,"machine":{"id":"williams.no-good-gofers.1997","name":"No Good Gofers","manufacturer":"Williams","year":1997,"kind":"physical_pinball","ipdb_id":4338,"playfield":{"width":TABLE_WIDTH,"height":TABLE_HEIGHT,"units":"vpx","provenance":provenance(NEW_TABLE_SOURCE)}, "opdb_id": "G57X4-MLb1y"},"coverage":{"status":"partial","missing":["spatial_placement"],"dimensions":{"catalog_identity":"validated","address_enumeration":"validated","semantic_naming":"validated","physical_wiring":"validated","mechanisms":"validated","variant_coverage":"validated","recreation_knowledge":"validated","spatial_placement":"observed"}},"controller":{"platform":"pinmame.wpc-95","hardware_generation":"0x80","inversion_applied_by_emulator":True},"drivers":drivers(),"inputs":inputs(),"outputs":solenoids()+lamps()+gi(),"displays":[{"id":"display.dmd","label":"128x32 dot-matrix display","kind":"dmd","controller_index":0,"width":128,"height":32,"spatial":not_applicable("cabinet_or_service",MANUAL_SOURCE,CORE_SOURCE),"provenance":provenance(MANUAL_SOURCE,CORE_SOURCE)}],"mechanisms":mechanisms(),"relationships":relationships(),"sources":sources(),"knowledge":{"path":"knowledge/williams/no-good-gofers-1997.md","status":"complete"},"conflicts":conflicts()}
    ids = [item["id"] for item in definition["inputs"] + definition["outputs"]]
    duplicates = sorted({identifier for identifier in ids if ids.count(identifier) > 1})
    if duplicates:
        raise RuntimeError(f"No Good Gofers has duplicate device IDs: {duplicates}")
    return definition


PROJECTION_CLASSES = {
    "trough": "Switches 31 to 37 sit on the opto boards on both sides of the trough. They are projected onto the ball rest positions of the table's trough.",
    "second bulbs": "Lamps 13 and 68 and flasher 25 have two bulbs under one insert, and the table lights the insert once. Both bulbs are projected onto the insert centre.",
    "coils of ball kickers and slingshots": "Solenoids 3 and 6 to 8 are placed where the ball rests on the kicker, the centre of the table's switch 44, 38, 78 or 46 there, because that is where they act. The coil bodies stand below and beside it: in the underside photograph the yellow coil of solenoid 3 lies 0.039 from its point and the green coil of solenoid 8 lies {coil_8} from its own. Solenoids 10 and 11 are placed at the centre of the slingshot arm they drive.",
    "shared mechanisms": "The up and down coils, the down opto and the two hit switches of each gofer are placed at that gofer. The ramp coils and the ramp-down switches are placed at the centre of their drop ramp.",
    "flippers": "Coils and end-of-stroke switches of a flipper are placed at its pivot.",
    "wheel": "Both motor directions share the motor, and switches 63 and 64 share the two-opto board.",
}


def build_spatial_report(definition: dict[str, Any]) -> dict[str, Any]:
    placed: dict[str, list[int]] = {}
    controlled: dict[str, dict[str, list[int]]] = {}
    unplaced = []
    for item in definition["inputs"] + definition["outputs"]:
        group, address, spatial = item["binding"]["group"], int(item["binding"]["device"]), item.get("spatial")
        if spatial is None:
            unplaced.append(item["id"])
        elif spatial["status"] == "not_applicable":
            controlled.setdefault(group, {}).setdefault(spatial["reason"], []).append(address)
        else:
            placed.setdefault(group, []).append(address)
            quantity = item.get("physical", {}).get("quantity")
            if quantity and quantity != len(spatial["placements"]):
                raise RuntimeError(f"No Good Gofers places {len(spatial['placements'])} of {quantity} parts: {item['id']}")
    if unplaced:
        raise RuntimeError(f"No Good Gofers devices lack a spatial record: {unplaced}")
    placements = GEOMETRY.seed["placements"]
    counts: dict[str, int] = {}
    for basis in GEOMETRY.basis.values():
        for kind in {item["kind"] for item in basis}:
            counts[kind] = counts.get(kind, 0) + 1
    return {
        "format": "pinmame-spatial-blockers", "version": 1, "machine_id": definition["machine"]["id"], "status": "partial",
        "coordinate_convention": {"space": "playfield", "source_bounds": {"left": 0.0, "top": 0.0, "right": TABLE_WIDTH, "bottom": TABLE_HEIGHT}, "x": f"x/{TABLE_WIDTH}; 0=left, 1=right", "y": f"y/{TABLE_HEIGHT}; 0=rear/backglass, 1=apron/player"},
        "source_hashes": {"manual_sha256": MANUAL_SHA256, "table_sha256": NEW_TABLE_SHA256, "script_sha256": NEW_SCRIPT_SHA256, "extraction_manifest_sha256": NEW_MANIFEST_SHA256, "older_table_sha256": TABLE_SHA256, "older_script_sha256": SCRIPT_SHA256, "older_extraction_manifest_sha256": MANIFEST_SHA256, "underside_photograph_sha256": UNDERSIDE_SHA256},
        "review_artifacts": {"root": "external:pinmame-review-artifacts/no-good-gofers-1997", "manifests": EVIDENCE_FOLDERS},
        "seeds": {path.relative_to(ROOT).as_posix(): sha256(path) for path in (POSITIONS_PATH, CALLOUTS_PATH, PHOTOGRAPH_FITS_PATH, GI_VIDEO_PATH, ROOT / SPOTLIGHTS)},
        "placement_count": len(placements),
        "placed": {group: sorted(addresses) for group, addresses in sorted(placed.items())},
        "not_applicable": {group: {reason: sorted(addresses) for reason, addresses in sorted(reasons.items())} for group, reasons in sorted(controlled.items())},
        "evidence_counts": dict(sorted(counts.items())),
        "evidence": {identifier: GEOMETRY.basis[identifier] for identifier in sorted(placements)},
        "drawing_callout_check": drawing_callouts.summary(GEOMETRY.callouts, GEOMETRY.decisions, CALLOUTS_PATH.relative_to(ROOT).as_posix(), sha256(CALLOUTS_PATH)),
        "drawing_disagreements": {identifier: entry["drawing_disagrees"] for identifier, entry in sorted(placements.items()) if "drawing_disagrees" in entry},
        "photograph_fit": {"controls": len(GEOMETRY.controls), "leave_one_out_max": round(max(GEOMETRY.leave_one_out.values()), 4), "check_limit": GEOMETRY.fits["check_limit"], "reads": {name: list(value) for name, value in sorted(GEOMETRY.reads.items())}},
        "second_table_limit": OLDER_AGREEMENT,
        "projection_classes": {name: text.format(coil_8=round(photo_fit.distance(GEOMETRY.reads["right_popper_coil"], GEOMETRY.points["output.solenoid-08-upper-right-eject.emitter"]), 3)) for name, text in PROJECTION_CLASSES.items()},
        "excluded_objects": ["Older table Light25 and Light30, two extra G.I. lights on the upper playfield: photographs archive-936-ce43d1bd899f and 6739579-18 show only screw holes there."],
        "gi_strings": {
            "rule": GEOMETRY.video["rule"],
            "sockets": {
                name: {"string": item["string"], "wire": item["traced"], "readings": {clip_id: clip["measured"]["readings"][name] for clip_id, clip in sorted(GEOMETRY.video["clips"].items()) if name in clip["measured"]["readings"]}}
                for name, item in sorted(GEOMETRY.strings.items())
            },
        },
        "flasher_21": GEOMETRY.video["shared_circuit"],
        "unresolved_geometry": aimed_lamps.unresolved(SPOTLIGHTS),
        "promotion_decision": "Every playfield device has a position for each of its parts, and each position rests on at least one check named under evidence. The recordings settle the two questions that kept the record partial: which string lights each G.I. socket, and that flasher circuit 21 has two bulbs. Not promoted: the five spotlights can be turned and stand differently from machine to machine, so their places are observed only.",
    }


def render_spatial_report(report: dict[str, Any]) -> str:
    check, fit = report["drawing_callout_check"], report["photograph_fit"]
    names = {"drawing": "manual drawing, described in the seed", "drawing_callout": "own callout on a location drawing", "drawing_measurement": "measured on a location drawing", "filmed_flash": "flash seen in a recording", "filmed_light_show": "string seen in recordings of a light show", "photograph": "owner photograph, described in the seed", "photograph_check": "part found in the underside photograph", "photograph_measurement": "measured in the underside photograph", "photographed_socket": "socket found in the underside photograph", "projection": "projection", "routed_hole": "routed hole in the playfield scan", "second_table": "older table within 0.025", "socket_pair": "two sockets on either side of the older table's light"}
    lines = ["# No Good Gofers (Williams, 1997) spatial review", "", f"Status: {report['status']}. {report['promotion_decision']}", "",
             f"Positions are object centres of the table with SHA-256 `{NEW_TABLE_SHA256}`, normalized as x/{TABLE_WIDTH} and y/{TABLE_HEIGHT} from the rear left corner, unless the evidence below names a measurement.", "",
             "## Evidence", "", f"{report['placement_count']} placements. One placement can rest on several checks:", ""]
    lines += [f"- {names[kind]}: {count}" for kind, count in report["evidence_counts"].items()]
    lines += ["", "## G.I. strings", "", "Share of the light around each socket that string 1 (public 0) gives, per machine. A socket takes a string where the share is at most {0} or at least {1} on two machines, or on one machine and its wire agrees.".format(report["gi_strings"]["rule"]["margin"], 1 - report["gi_strings"]["rule"]["margin"]), ""]
    clips = sorted(GEOMETRY.video["clips"])
    lines += ["| Socket | String | Wire | " + " | ".join(clips) + " |", "| --- | ---: | --- |" + " ---: |" * len(clips)]
    for name, item in report["gi_strings"]["sockets"].items():
        shares = [f"{item['readings'][clip]['string_1_share']:.2f}" + ("" if clip in GEOMETRY.strings[name]["clips"] else " (too little)") if clip in item["readings"] else "" for clip in clips]
        lines.append(f"| `{name}` | {item['string']} | {'string ' + str(item['wire']) if item['wire'] else ''} | " + " | ".join(shares) + " |")
    lines += ["", "## Location drawings", "", f"{check['validated']} of {check['checked']} checked placements lie within {check['limit']} of their own callout. The others:", ""]
    lines += [f"- `{identifier}`: {max(item['control_offset'], item['callout_offset']):.3f} away. {report['drawing_disagreements'][identifier]}" for identifier, item in check["not_validated"].items()]
    lines += ["", "## Underside photograph", "", f"The fit uses {fit['controls']} controls: lamp and G.I. sockets and the two rear corners of the board. Each one, predicted from the others, lands within {fit['leave_one_out_max']} of its known position.", "", "## Projections", ""]
    lines += [f"- {name}: {text}" for name, text in report["projection_classes"].items()]
    lines += ["", "## Open", ""] + [f"- `{item['id']}`: {item['reason']}" for item in report["unresolved_geometry"]]
    lines += ["", "## Objects left out", ""] + [f"- {text}" for text in report["excluded_objects"]] + [""]
    return "\n".join(lines)


def outputs() -> dict[Path, bytes]:
    definition = build()
    report = build_spatial_report(definition)
    return {DEFINITION_PATH: canonical_bytes(definition), SEED_PATH: canonical_bytes(definition), SPATIAL_REPORT_PATH: canonical_bytes(report), SPATIAL_MARKDOWN_PATH: render_spatial_report(report).encode("utf-8"), KNOWLEDGE_PATH: KNOWLEDGE_SEED_PATH.read_bytes()}


def generate(root: Path = ROOT) -> Path:
    for path, payload in outputs().items():
        target = root / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
    (root / AUTHOR_READY_PATH.relative_to(ROOT)).unlink(missing_ok=True)
    return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
    if (root / AUTHOR_READY_PATH.relative_to(ROOT)).exists():
        raise RuntimeError("Stale author-ready No Good Gofers definition is present")
    for path, payload in outputs().items():
        target = root / path.relative_to(ROOT)
        if not target.is_file() or target.read_bytes() != payload:
            raise RuntimeError(f"No Good Gofers output drifted from its curator: {target}")
    print("No Good Gofers definition, seed, and spatial report match the deterministic curator.")


def _item(folder: Path, name: str) -> dict[str, Any]:
    return next(value for value in load_json(folder / "gameitems" / f"{name}.json").values() if isinstance(value, dict))


def _centres(item: dict[str, Any]) -> list[tuple[float, float]]:
    centres = [(item[key]["x"], item[key]["y"]) for key in ("center", "position") if isinstance(item.get(key), dict) and "x" in item[key]]
    if item.get("drag_points"):
        points = item["drag_points"]
        centres.append((sum(point["x"] for point in points) / len(points), sum(point["y"] for point in points) / len(points)))
    return centres


def mesh_shells(path: Path) -> list[tuple[int, float, float]]:
    """Vertex count and middle of every connected shell of a retained mesh."""
    vertices: list[tuple[float, float, float]] = []
    parents: dict[tuple[float, float, float], tuple[float, float, float]] = {}

    def find(key: tuple[float, float, float]) -> tuple[float, float, float]:
        while parents[key] != key:
            parents[key] = parents[parents[key]]
            key = parents[key]
        return key

    with path.open(encoding="utf-8") as handle:
        for line in handle:
            fields = line.split()
            if fields[:1] == ["v"]:
                vertices.append(tuple(round(float(value), 3) for value in fields[1:4]))
                parents.setdefault(vertices[-1], vertices[-1])
            elif fields[:1] == ["f"]:
                first, *others = (find(vertices[int(value.split("/")[0]) - 1]) for value in fields[1:])
                for other in others:
                    parents[find(other)] = find(first)
    shells: dict[tuple[float, float, float], list[tuple[float, float, float]]] = {}
    for vertex in vertices:
        shells.setdefault(find(vertex), []).append(vertex)
    return [(len(points), *((min(point[axis] for point in points) + max(point[axis] for point in points)) / 2 for axis in (0, 1))) for points in shells.values()]


def scan_hole(pixels: Any, size: tuple[int, int], point: list[float]) -> tuple[float, float] | None:
    """Centre of the black hole in the playfield scan around a point, or None where the scan shows no closed hole."""
    start = (int(point[0]), int(point[1]))
    if max(pixels[start]) > SCAN_BLACK:
        return None
    seen, queue = {start}, [start]
    while queue:
        x, y = queue.pop()
        for near in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if near not in seen and 0 <= near[0] < size[0] and 0 <= near[1] < size[1] and max(pixels[near]) <= SCAN_BLACK:
                seen.add(near)
                queue.append(near)
        if len(seen) > SCAN_HOLE_PIXELS:
            return None
    return sum(x for x, _ in seen) / len(seen) + 0.5, sum(y for _, y in seen) / len(seen) + 0.5


def verify_readings(source_root: Path, review_artifacts: Path, seed: dict[str, Any] | None = None) -> int:
    """Take the mesh and scan readings again from the retained mesh and playfield scan."""
    from PIL import Image

    placements = (seed or GEOMETRY.seed)["placements"]
    shells = mesh_shells(source_root / NEW_EXTRACTION_RELATIVE_PATH / "gameitems" / "Primitive.BM_parts.obj")
    renders = review_artifacts / "no-good-gofers-1997" / "table-renders"
    if sha256(renders / "manifest.json") != EVIDENCE_FOLDERS["table-renders"]:
        raise RuntimeError("No Good Gofers table render manifest changed")
    scan = renders / "playfield-scan.png"
    if sha256(scan) != next(item["sha256"] for item in load_json(renders / "manifest.json")["files"] if item["path"] == scan.name):
        raise RuntimeError("No Good Gofers playfield scan changed")
    with Image.open(scan) as image:
        picture = image.convert("RGB")
    pixels, checked = picture.load(), 0
    used: dict[str, list[tuple[float, float]]] = {}
    for identifier, entry in placements.items():
        if "mesh_shell_vertices" in entry:
            matches = [shell for shell in shells if shell[0] == entry["mesh_shell_vertices"] and photo_fit.distance(shell[1:], entry["raw"]) < 0.15]
            if not matches:
                raise RuntimeError(f"No Good Gofers position differs from its mesh shell: {identifier}")
            for other, taken in used.items():
                if any(photo_fit.distance(shell[1:], point) < 1 for shell in matches for point in taken):
                    raise RuntimeError(f"No Good Gofers mesh shell stands for two parts: {identifier} {other}")
            used[identifier] = [shell[1:] for shell in matches]
            checked += 1
        elif entry.get("object", "").startswith("Primitive.BM_parts,"):
            raise RuntimeError(f"No Good Gofers mesh reading names no shell: {identifier}")
        if "routed_hole" in entry:
            centre = scan_hole(pixels, picture.size, entry["routed_hole"])
            if centre is None or photo_fit.distance(centre, entry["routed_hole"]) > 0.15:
                raise RuntimeError(f"No Good Gofers routed hole differs from the playfield scan: {identifier} {centre}")
            checked += 1
        if entry.get("object", "").startswith("playfield scan") and entry["raw"] != entry.get("routed_hole"):
            raise RuntimeError(f"No Good Gofers scan position differs from its hole: {identifier}")
    return checked


def verify_photograph_reads(review_artifacts: Path, fits: dict[str, Any] | None = None) -> int:
    """Compare every pixel read in the underside photograph with the retained list of the reader who found it."""
    fits = fits or GEOMETRY.fits
    folder = review_artifacts / "no-good-gofers-1997" / "underside-check"
    if sha256(folder / "manifest.json") != EVIDENCE_FOLDERS["underside-check"]:
        raise RuntimeError("No Good Gofers underside read manifest changed")
    digests = {item["path"]: item["sha256"] for item in load_json(folder / "manifest.json")["files"]}
    lists: dict[str, Any] = {}
    for name in {item["read"]["file"] for item in fits["reads"].values()}:
        if sha256(folder / name) != digests[name]:
            raise RuntimeError(f"No Good Gofers underside reads changed: {name}")
        lists[name] = load_json(folder / name)
    taken: dict[tuple[str, str, int], str] = {}
    for name, item in fits["reads"].items():
        key = (item["read"]["file"], item["read"]["list"], item["read"]["index"])
        found = lists[key[0]][key[1]][key[2]]
        pixel = [(a + b) / 2 for a, b in zip(found["pixel"], found["second_pixel"])] if item["read"].get("midpoint") else found["pixel"]
        if pixel != item["pixel"]:
            raise RuntimeError(f"No Good Gofers photograph read differs from its retained entry: {name} {item['pixel']} {pixel}")
        if item["marks"] != {field: found[field] for field in ("kind", "what", "wrapper", "text", "size", "mounted_on", "wires") if found.get(field)}:
            raise RuntimeError(f"No Good Gofers photograph read belongs to a part with other marks: {name}")
        if key in taken:
            raise RuntimeError(f"No Good Gofers photograph reads share a retained entry: {name} {taken[key]}")
        taken[key] = name
        if "second_read" in item:
            again = item["second_read"]
            if sha256(folder / again["file"]) != digests[again["file"]]:
                raise RuntimeError(f"No Good Gofers underside reads changed: {again['file']}")
            closeup = next(value for value in load_json(folder / again["file"]) if value["closeup"] == again["closeup"])
            if not any(socket["pixel"] == again["pixel"] and socket["width_px"] == again["width"] and sum(wire["end"] == "ends" for wire in socket["wires"]) == again["wires_ending"] for socket in closeup["sockets"]) or photo_fit.distance(again["pixel"], pixel) > 5:
                raise RuntimeError(f"No Good Gofers second photograph read differs from its retained entry: {name}")
    return len(fits["reads"])


def verify_gi_strings(source_root: Path, seed: dict[str, Any] | None = None) -> int:
    """The sockets of G.I. 0 and 1 must be the members of the light collections the two tables switch for them."""
    placements = (seed or GEOMETRY.seed)["placements"]
    collections = {folder: {item["name"]: set(item["items"]) for item in load_json(source_root / folder / "collections.json")} for folder in (NEW_EXTRACTION_RELATIVE_PATH, EXTRACTION_RELATIVE_PATH)}
    checked = 0
    for prefix, newer, older in (("output.gi-0-", "GI_Right", "GIright"), ("output.gi-1-", "GI_Left", "GIleft")):
        members = {name: entry for name, entry in placements.items() if name.startswith(prefix)}
        lights = [entry["object"].removeprefix("Light.") for entry in members.values()]
        if len(set(lights)) != len(lights) or set(lights) != collections[NEW_EXTRACTION_RELATIVE_PATH][newer]:
            raise RuntimeError(f"No Good Gofers sockets differ from the collection {newer}")
        for name, entry in members.items():
            if "older" in entry and entry["older"]["object"].removeprefix("Light.").split(" ")[0] not in collections[EXTRACTION_RELATIVE_PATH][older]:
                raise RuntimeError(f"No Good Gofers socket is not in the older table's collection {older}: {name}")
        checked += len(members)
    return checked


def verify_recordings(review_artifacts: Path) -> int:
    """Measure the retained frames and the ROM run again and compare them with the seed."""
    seed = GEOMETRY.video
    folder = review_artifacts / "no-good-gofers-1997/gameplay-video-2026-12-24"
    if sha256(folder / "manifest.json") != EVIDENCE_FOLDERS["gameplay-video-2026-12-24"]:
        raise RuntimeError("No Good Gofers recordings differ from their pinned manifest")
    for item in load_json(folder / "manifest.json")["files"]:
        if sha256(folder / item["path"]) != item["sha256"]:
            raise RuntimeError(f"No Good Gofers retained recording differs from its manifest: {item['path']}")
    rom, shared = seed["rom"], seed["shared_circuit"]
    if sha256(folder / "rom/run.json") != rom["run"]["sha256"] or sha256(folder / "rom/scenario.json") != rom["scenario_sha256"]:
        raise RuntimeError("No Good Gofers ROM run differs from the seed")
    if light_show(load_json(folder / "rom/run.json")["events"], *rom["window"]) != rom["show"]:
        raise RuntimeError("No Good Gofers light show of the ROM run differs from the seed")
    for clip_id, clip in seed["clips"].items():
        if gi_video.measure(seed, clip, review_artifacts / clip["frames"]["path"]) != clip["measured"]:
            raise RuntimeError(f"No Good Gofers recording reads differently: {clip_id}")
    boxes = {name: shared[name]["box"] for name in ("ramp_dome", "under_plastic")}
    if gi_video.crossings(boxes, review_artifacts / seed["clips"][shared["clip"]]["frames"]["path"]) != shared["measured"]:
        raise RuntimeError("No Good Gofers flashes of circuit 21 read differently")
    return len(seed["clips"])


def light_show(events: list[dict[str, Any]], start: float, end: float) -> list[list[Any]]:
    """The stretches in which one of the two playfield strings is down or flickers: public address, first and last moment."""
    level, since, stretches = {0: 8, 1: 8}, {}, []
    for event in events:
        if event["event"] != "gi" or event["number"] not in level:
            continue
        time, string = event["time_s"], event["number"]
        if event["state"] < 8 and level[string] == 8:
            since[string] = time
        elif event["state"] == 8 and level[string] < 8 and start <= since[string] and time <= end:
            stretches.append((since[string], time, string))
        level[string] = event["state"]
    joined: list[list[Any]] = []
    for begin, stop, string in sorted(stretches):
        if joined and joined[-1][0] == string and begin - joined[-1][2] < 0.1:
            joined[-1][2] = round(stop, 3)
        else:
            joined.append([string, round(begin, 3), round(stop, 3)])
    return joined


def verify_positions(source_root: Path) -> int:
    """Compare every table position in the seed with the object it names in the retained extraction."""
    checked = 0
    for identifier, entry in GEOMETRY.seed["placements"].items():
        older = entry if entry.get("frame") == "older" else entry.get("older")
        for item, folder in ((entry if entry.get("frame") != "older" else None, NEW_EXTRACTION_RELATIVE_PATH), (older, EXTRACTION_RELATIVE_PATH)):
            if not item or "raw" not in item or item["object"].startswith(("playfield scan", "Primitive.BM_parts,")):
                continue
            name = item["object"].split(" (")[0]
            if not any(abs(x - item["raw"][0]) < 0.001 and abs(y - item["raw"][1]) < 0.001 for x, y in _centres(_item(source_root / folder, name))):
                raise RuntimeError(f"No Good Gofers position differs from its table object: {identifier} {name}")
            checked += 1
    for item in GEOMETRY.fits["controls"]:
        if item["object"].endswith("corner of the board"):
            continue
        if not any(abs(x - item["raw"][0]) < 0.001 and abs(y - item["raw"][1]) < 0.001 for x, y in _centres(_item(source_root / NEW_EXTRACTION_RELATIVE_PATH, item["object"]))):
            raise RuntimeError(f"No Good Gofers photograph control differs from its table light: {item['object']}")
        checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--regenerate", action="store_true")
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--verify-extraction", action="store_true")
    args = parser.parse_args()
    if args.regenerate:
        print(f"Wrote {generate(ROOT)}")
    elif args.check:
        check(ROOT)
    else:
        source_root = configured_vpx_sources_root(required=True)
        assert source_root is not None
        verify_extraction_manifest(source_root)
        artifacts = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
        if not artifacts:
            raise RuntimeError("PINMAME_REVIEW_ARTIFACTS_ROOT is required to verify the No Good Gofers mesh and scan readings")
        print(f"{verify_newer_extraction(source_root)} files of the newer extraction match their manifest.")
        print(f"{verify_readings(source_root, Path(artifacts))} mesh and scan readings match the retained files.")
        print(f"{verify_photograph_reads(Path(artifacts))} photograph reads match the retained reads.")
        print(f"{verify_positions(source_root)} table positions match their objects.")
        print(f"{verify_recordings(Path(artifacts))} recordings and the ROM's light show read as the seed says.")
        print(f"{verify_gi_strings(source_root)} G.I. sockets match the collections of both tables.")
        print("No Good Gofers retained extraction matches its pinned manifest identity.")


if __name__ == "__main__":
    main()

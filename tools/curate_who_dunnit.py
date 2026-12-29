"""Build the evidence-limited Bally WHO dunnit (1995) definition.

The reviewed factory table transcriptions and the pinned coordinate register are
repository inputs. Generation never reads an external manual or VPX. In evidence
mode, --check independently re-hashes both originals and every extracted file,
and compares every registered object centre with its retained VPX JSON.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import subprocess
from pathlib import Path
from typing import Any

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text
from pinmame_game_defs.workspace import pinmame_source_at, resolve_working_root
import drawing_callouts
import photo_camera_stability
import who_dunnit_runtime
import who_dunnit_spatial

ROOT = Path(__file__).resolve().parents[1]
MID = "bally.who-dunnit.1995"
PARTIAL = ROOT / "machines/partial/bally/who-dunnit-1995.json"
READY = ROOT / "machines/author-ready/bally/who-dunnit-1995.json"
SEED = ROOT / "tools/seeds/bally/who-dunnit-1995.json"
SPATIAL_SEED = ROOT / "tools/seeds/bally/who-dunnit-1995-spatial.json"
GI_SEED = ROOT / "tools/seeds/bally/who-dunnit-1995-gi-candidates.json"
GEOMETRY_SEED = ROOT / "tools/seeds/bally/who-dunnit-1995-geometry.json"
KNOWLEDGE_SEED = ROOT / "tools/seeds/bally/who-dunnit-1995-knowledge.md"
CALLOUT_SEED = ROOT / "tools/seeds/bally/who-dunnit-1995-callouts.json"
KNOWLEDGE = ROOT / "knowledge/bally/who-dunnit-1995.md"
REPORT = ROOT / "reports/spatial/bally/who-dunnit-1995.json"
REPORT_MD = ROOT / "reports/spatial/bally/who-dunnit-1995.md"
EXCERPTS = ROOT / f"evidence/excerpts/{MID}"
PIN = "8371478a7640f1896dcdf565aed340dc5df989ba"
MANUAL_SHA = "5fa08344d905c9730c86c6baee79b43e6a4a1c4e2230f67a08c2973b57bc714e"
TABLE_SHA = "a0f18c07f98ec7dce96cc030eb11af11a0c28d0d1cffb5390744067b9221e2a9"
SCRIPT_SHA = "034fe6483660fbc9516aa15a4727d8dc6da0cfb3db0321b0c1357523967ccd44"
MANIFEST_SHA = "0fd20d012d8219583a8222b51a0997ca4876247cc9ec19352e5a06d270d3643c"
FILE_COUNT = 631
TOTAL_BYTES = 65628606
RUNTIME_SHA = "cffa9ec8485779cc947bdcd4631d3f760654134f8749b7417aaec1d918d7b4cd"
SCENARIO_SHA = "c45e182eb928b95ea1ec85bcf784b43efc8cff09eee936e2eb6ce530df7d01d4"
MANUAL_NAME = "Bally_1995_WHO_dunnit_English_Manual_WPC_Schematic_Manual_January_1995_Rev_Level_3_OCR_searchable.pdf"
TABLE_NAME = "Who Dunnit (Bally 1995).vpx"
MANUAL_SRC = "manual.bally.who-dunnit.1995.ipdb-3685"
ASSEMBLY_SRC = "manual.bally.who-dunnit.1995.jet-assembly"
LAMP_CONNECTOR_SRC = "manual.bally.who-dunnit.1995.lamp-connectors"
FLIPTRONIC_CONNECTOR_SRC = "manual.bally.who-dunnit.1995.fliptronic-connectors"
REEL_TABLE_SRC = "manual.bally.who-dunnit.1995.reel-drive-table"
REEL_BOARD_SRC = "manual.bally.who-dunnit.1995.reel-driver-connectors"
FLIPPER_PART_SRC = "manual.bally.who-dunnit.1995.flipper-parts"
DUPLICATE_TABLE_SRC = "manual.bally.who-dunnit.1995.duplicate-circuit-tables"
SCRIPT_SRC = "vpx-script.who-dunnit-ninuzzu-2018"
TABLE_SRC = "vpx-table.who-dunnit-ninuzzu-2018"
EXTRACTION_SRC = "vpx-extraction.who-dunnit-ninuzzu-2018"
GEOMETRY_SRC = "vpx-measurement.who-dunnit-2018"
CALLOUT_SRC = "drawing-callouts.who-dunnit-2026-10-01"
CORE_SRC = f"pinmame.core.{PIN[:12]}"
CORE_ARTIFACTS = {
    "src/wpc/sims/wpc/prelim/wd.c": (CORE_SRC, "ef33ac1bdae145166c00d4dadcb95e5b10f883cc88da01c7577b5ee09775f6e1",
                                   "lines 96–128 and 327–383: wdGameData GEN_WPC95DCS, inverted-switch mask and preliminary mechanical simulator"),
    "src/wpc/core.c": (f"{CORE_SRC}.core-c", "84aa5ccddc077b60c1331e32ee13d3d577fd5109d4e7a90001692f737a1c7963",
                       "lines 1699–1777, 2119–2146 and 2173–2228: keyboard-conditional upper-button synthesis, independent direct button bits, timed EOS, public switch normalization and core_getSol remaps"),
    "src/wpc/wpc.c": (f"{CORE_SRC}.wpc-c", "4875d899d9d0ab2e2238963df82bbf7535b538518061eb2822ec8a3f17a96f53",
                      "lines 626–642, 851–853, 948–949 and 1545: ROM switch row/flipper reads, G.I. triacs, LPDC and always-closed switch 24"),
    "src/wpc/core.h": (f"{CORE_SRC}.core-h", "9d2fa69f7fa6963adc793b272bb5cbfbf94e929c0d7f6b928b1b02a8ee15b2b3",
                       "FLIP_SOL and FLIP_EOS macros; lines 300–320: lower-flipper public output constants 45–48"),
}
CATALOG_SRC = f"pinmame.catalog.{PIN[:12]}"
PROFILE_SRC = "controller-profile.pinmame-wpc-95"
RUNTIME_SRC = "runtime.who-dunnit.switch-edges.wd-12"
SOL_RUNTIME = {
    "bank": ("02-three-bank-cycle", "8fb4eae8b0e4f1e1a48024997615001fd7b06e808e135c586a0abf62f0b96067", "c4fd871c2a7227618081fc3360cb1ea18c0ddcc448820a06f2a3fe1c7b291547", "013-start-selected-3-bank-cycle-display-0.pgm", "cb544d5a0b29fc9fc6000f67ff265f59c553fdae5edcd0c8713af0b7cd07ffec", "ROM T.16 3-Bank Test: direct Enter starts output 22, next Enter stops it; DMD says TEST-BANK UP/RUNNING."),
    "ramp-up": ("03-ramp", "b9eaccc180b1ccf1a02f4993dbf4f0610158ec32a890197cd7ffeeb345d6ee6d", "3a83c3d4f8ef3751b37fc0472b189fb74369ee7d5a0fa7025552a37395ff5446", "012-start-selected-ramp-action-display-0.pgm", "7febe28c13c5544a0ca79b7ce6ee39e71c0daf2a1c13942dc88ec03f3f8f786e", "ROM T.17 Ramp Test: RAMP UP selection produces output 16 pulses without built-in mechanics."),
    "ramp-down": ("06-ramp-down", "a0af5d90f2704d264804a065df3ecdae14f03a7fa5a398639d57b938daa1dbae", "124f5817e9b076348e47e2afde9c68128b52fe5736c56d787514dad95ef354b3", "013-start-selected-ramp-down-action-display-0.pgm", "e3909f173a44142880c54c367c9129453a0f72232cf00092aea5dd9502bcfafa", "ROM T.17 Ramp Test: RAMP DOWN selection produces output 5 pulses without built-in mechanics."),
    "reels": ("05-reel-selections", "39e8be5070c2baed3a381d9527495585c57c4550b2eec91a0332e82b75705224", "f6095f9dd9621d88b4f22d9e8f3ac3458ec75a836416c46b7a7ce1baa90b297b", "013-reel-select-up-3-display-0.pgm", "3b8f5a2ea4ad0dfc9992652d1e1296ca4a21ba9c8e88e58b6792cb2c41d1a8de", "ROM T.18 Reel Test: direct service Up selects left, center, right in order and activates public output pairs 23/24, 25/26, 27/28. Without host mechanics, prior hold phases can remain high."),
    "optos": ("07-opto-edges", "d5a0a0957426d09f08897d66f41cb6ab371119115c222fafa5692ace20092962", "5574f6c6635b0521843f337fb003f2f13c3ba9f1974bb857be30faf9cf84cbba", "019-opto-47-raw-1-display-0.pgm", "8c09f26108b48e4e520c5acf6f521947b07e98ed6b1f239a343e919033d02590", "ROM T.1 Switch Edges: direct raw 1 displays manual optos 12, 25, 48, 31, 41, 47; raw 0 clears each. Physical beam state remains unproven."),
}
OPTO_FRAMES = {
    12:{1:(9,"009-opto-12-raw-1-display-0.pgm","d76b83f0dcc60eb93b255cedc6be501d1d3f5b4de277e4b07268a0a0c9cc463a"),
        0:(10,"010-opto-12-raw-0-display-0.pgm","06c24bf16e78a3212b20a58fa2ff46e48ad8ce08e01b5dfb54c26afb9c0b1691")},
    25:{1:(11,"011-opto-25-raw-1-display-0.pgm","4151c5cd8449eecc5cb91f835aa23aaf7a5238cfd4c12ad3f6b62118dde9c916"),
        0:(12,"012-opto-25-raw-0-display-0.pgm","37b9fb24255a0d757602acaa1ed837db4163e170e2619caf02b12e4a01b40a78")},
    48:{1:(13,"013-opto-48-raw-1-display-0.pgm","c5d37fc9044230c3c15029de508a53e29901ef3909f3ba5c707a93c19834a8fc"),
        0:(14,"014-opto-48-raw-0-display-0.pgm","d092007c9b81d25a061faddb6487753d0ef83d0603ed7d38c3a19829d4966b43")},
    31:{1:(15,"015-opto-31-raw-1-display-0.pgm","c4b7a59d08a67b70f257b515a32b5874c33dd16cdf9f2b3b656be99e2a7b53f1"),
        0:(16,"016-opto-31-raw-0-display-0.pgm","df7b570b3786d3f1b46a0065d9c1e14f161be3f2ab51b8fe4ee64fc36295d4c5")},
    41:{1:(17,"017-opto-41-raw-1-display-0.pgm","b668e465f73fcdb64a2b6dad6f436a4fae41f6f3c7804c71e3b67dd4b566b8b5"),
        0:(18,"018-opto-41-raw-0-display-0.pgm","c1d3397aceca8f2890f6d4aba25326e848874bb2e4f37a71556f58684d32ae4d")},
    47:{1:(19,"019-opto-47-raw-1-display-0.pgm","8c09f26108b48e4e520c5acf6f521947b07e98ed6b1f239a343e919033d02590"),
        0:(20,"020-opto-47-raw-0-display-0.pgm","ff5da6a74e0ca1ab6545f09f43e97f3a34eb64abf489347845a71057fdfe5901")},
}
OPTO = {12, 25, *range(31, 38), *range(41, 45), 47, 48}
# Switch parts of the PDF 126-127 locations list. Address 18 has no row there.
SWITCH_PARTS = {
    11: ("microswitch", "5647-12693-06"), 12: ("opto", "A-20511"), 13: ("button", "20-9663-1"), 14: ("tilt", "04-10346"),
    15: ("microswitch", "5647-12693-62"), 16: ("microswitch", "5647-12693-19"), 17: ("microswitch", "5647-12693-19"),
    21: ("tilt", "A-17238"), 22: ("microswitch", "5643-09288-00"), 23: ("button", "20-9663-18"), 24: ("other", "5643-09112-00"),
    25: ("opto", "A-20511"), 26: ("microswitch", "5647-12693-19"), 27: ("microswitch", "5647-12693-19"), 28: ("microswitch", "5647-12693-19"),
    **{address: ("opto", "A-18617-1 LED and A-18618-1 transistor") for address in range(31, 36)},
    **{address: ("opto", "A-16908 LED and A-16909 transistor") for address in (36, 37, 41, 42, 43, 44, 47)},
    48: ("opto", "A-20511"), 51: ("microswitch", "5647-12133-11"),
    **{address: ("leaf", "A-20575-5") for address in range(52, 56)},
    56: ("leaf", "A-17799-15"), 57: ("microswitch", "5647-12693-26"), 58: ("leaf", "A-18530-4"),
    61: ("leaf", "SW-1A-114 (kicker) and SW-1A-120 (score)"), 62: ("leaf", "SW-1A-114 (kicker) and SW-1A-120 (score)"),
    63: ("leaf", "SW-11A-37"), 64: ("leaf", "SW-11A-37"), 65: ("leaf", "SW-11A-37"),
    66: ("leaf", "SW-1A-197-1"), 67: ("leaf", "SW-1A-198-1"), 68: ("leaf", "SW-1A-198-1"),
    71: ("leaf", "A-20505-6"), 72: ("leaf", "A-20505-6"), 73: ("microswitch", "5647-12693-06"), 74: ("microswitch", "5647-12693-36"),
    75: ("microswitch", "5647-12693-21"), 76: ("microswitch", "5647-12693-21"), 77: ("microswitch", "5647-12693-21"), 78: ("leaf", "A-16816-7"),
}
# The ROM fires these coils when the switch closes, even inside its switch test.
SWITCH_FIRES = {61: 9, 62: 10, 63: 11, 64: 12, 65: 13}
UNUSED_SWITCH = {38, 45, 46, *range(81, 89)}
CABINET_MATRIX = {13, 14, 21, 22, 23, 24}
SWITCH_COLUMN = (("Green-Brown", "J207-1", "U20-18"), ("Green-Red", "J207-2", "U20-17"),
                 ("Green-Orange", "J207-3", "U20-16"), ("Green-Yellow", "J207-4", "U20-15"),
                 ("Green-Black", "J207-5", "U20-14"), ("Green-Blue", "J207-6", "U20-13"),
                 ("Green-Violet", "J207-7", "U20-12"), ("Green-Gray", "J207-9", "U20-11"))
SWITCH_ROW = (("White-Brown", "J209-1", "U18-11"), ("White-Red", "J209-2", "U18-9"),
              ("White-Orange", "J209-3", "U18-5"), ("White-Yellow", "J209-4", "U18-7"),
              ("White-Green", "J209-5", "U19-11"), ("White-Blue", "J209-7", "U19-9"),
              ("White-Violet", "J209-8", "U19-5"), ("White-Gray", "J209-9", "U19-7"))
LAMP_COLUMN = (("Yellow-Brown","J137-1","Q98"),("Yellow-Red","J137-2","Q97"),
               ("Yellow-Orange","J137-3","Q96"),("Yellow-Black","J137-4","Q95"),
               ("Yellow-Green","J137-5","Q94"),("Yellow-Blue","J137-6","Q93"),
               ("Yellow-Violet","J138-7","Q92"),("Yellow-Gray","J138-9","Q91"))
LAMP_ROW = (("Red-Brown","J133-1","Q90"),("Red-Black","J133-2","Q89"),
            ("Red-Orange","J133-4","Q88"),("Red-Yellow","J133-5","Q87"),
            ("Red-Green","J133-6","Q86"),("Red-Blue","J133-7","Q85"),
            ("Red-Violet","J133-8","Q84"),("Red-Gray","J133-9","Q83"))
DEDICATED = ("Left Coin Chute", "Center Coin Chute", "Right Coin Chute", "4th Coin Chute",
             "Service Credits / Escape", "Volume Down / Down", "Volume Up / Up", "Begin Test / Enter")
FLIPTRONIC = ("Lower Right Flipper EOS", "Lower Right Flipper Cabinet Opto",
              "Lower Left Flipper EOS", "Lower Left Flipper Cabinet Opto", "Spinner",
              "Upper Right Flipper Opto", "Upper Left Flipper EOS — Not Used", "Upper Left Flipper Opto")
RUNTIME_SUMMARIES = {
    "switch-edges-sweep": ("wd_12", "T.1 Switch Edges: every matrix, coin and Fliptronic address closed and opened once; the ROM names each switch with its wires"),
    "solenoid-test": ("wd_12", "T.4 Solenoid Test: 1-5, 7-13, 15, 16, 22 and 36 in the ROM's order, with the names and wires it shows"),
    "flasher-test": ("wd_12", "T.5 Flasher Test: 14 and 17-21"), "gi-test": ("wd_12", "T.6 G.I. Test: the five strings with their wires"),
    "single-lamps": ("wd_12", "T.8 Single Lamps: all 64 matrix positions with their names and wires"),
    "flipper-coil-test": ("wd_12", "T.12 Flipper Coil Test: four lower-flipper windings at public 45-48"),
    "wd_03r": ("wd_03r", "the same six tests on the 0.3 R prototype ROM, compared with wd_12 output by output and frame by frame"),
    "wd_048r": ("wd_048r", "the same six tests on the 0.48 R prototype ROM, compared with wd_12 output by output and frame by frame"),
}
RUN = {name: f"runtime.who-dunnit.{name}" for name in RUNTIME_SUMMARIES}
SOLENOIDS = {
    1:("Trough", "coil"), 2:("Plunger", "coil"), 3:("Left Lock Up", "coil"),
    4:("Right Back Popper", "coil"), 5:("Ramp Down", "coil"), 6:("Not Used", "virtual"),
    7:("Knocker", "coil"), 8:("Right Front Popper", "coil"),
    9:("Left Sling", "coil"), 10:("Right Sling", "coil"),
    11:("Left Jet", "coil"), 12:("Bottom Jet", "coil"), 13:("Right Jet", "coil"),
    14:("Phone Flasher", "flasher"), 15:("Not Used", "virtual"), 16:("Ramp Up", "coil"),
    17:("Back Flasher", "flasher"), 18:("Autofire Flasher", "flasher"),
    19:("Lower Left Flasher", "flasher"), 20:("Spinner Flasher", "flasher"),
    21:("Lower Right Flasher", "flasher"), 22:("Motor 3-Bank", "motor"),
    23:("Left Slot B", "motor"), 24:("Left Slot A", "motor"),
    25:("Center Slot B", "motor"), 26:("Center Slot A", "motor"),
    27:("Right Slot B", "motor"), 28:("Right Slot A", "motor"),
    29:("WPC J111 State 1", "virtual"), 30:("WPC J111 State 2", "virtual"),
    31:("WPC Game-On State", "virtual"), 32:("WPC Constant-Zero State", "virtual"),
    33:("Upper Right Flipper Power — Not Fitted", "virtual"),
    34:("Upper Right Flipper Hold — Not Fitted", "virtual"),
    35:("Upper Left Flipper Power — Not Fitted", "virtual"),
    36:("Up Down Post", "coil"),
    45:("Lower Right Flipper Power", "coil"), 46:("Lower Right Flipper Hold", "coil"),
    47:("Lower Left Flipper Power", "coil"), 48:("Lower Left Flipper Hold", "coil"),
    49:("PinMAME Simulator Ball Shooter", "virtual"), 50:("Reserved", "virtual"),
}
FLASHER_QTY = {14:(1,0), 17:(2,1), 18:(1,0), 19:(1,1), 20:(1,2), 21:(1,1)}
DRIVERS = ("wd_03r", "wd_048r", "wd_10f", "wd_10g", "wd_10r", "wd_11", "wd_12", "wd_12g", "wd_12gp", "wd_12p")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table_labels(path: Path) -> dict[int, str]:
    result: dict[int, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().split("|")[1:-1]]
        if len(cells) != 8 or not re.fullmatch(r"\d{2}(?: O)?", cells[0]):
            continue
        for index in range(0, 8, 2):
            address = int(cells[index].split()[0])
            if address in result:
                raise ValueError(f"duplicate printed address {address} in {path}")
            result[address] = cells[index + 1]
    if len(result) != 64:
        raise ValueError(f"expected 64 full matrix cells in {path}; found {len(result)}")
    return result


SOLENOID_TABLE_HEADER = ("No.", "Function", "Printed type", "Voltage connector",
                         "Drive transistor", "Drive connector", "Wire", "Fitted device")
SOLENOID_TABLE_ADDRESSES = set(range(1, 29)) | {36}


def solenoid_table(path: Path | None = None) -> dict[int,list[str]]:
    table_path = path or EXCERPTS / "solenoid-flasher.md"
    lines = table_path.read_text(encoding="utf-8").splitlines()
    header_index = next((index for index, line in enumerate(lines)
                         if tuple(cell.strip() for cell in line.strip().split("|")[1:-1]) == SOLENOID_TABLE_HEADER),
                        None)
    if header_index is None:
        raise ValueError(f"missing required WHO dunnit Solenoid/Flasher table header in {table_path}")
    result: dict[int,list[str]] = {}
    for line in lines[header_index + 1:]:
        if not line.strip():
            break
        cells = [cell.strip() for cell in line.strip().split("|")[1:-1]]
        if cells == ["---"] * 8:
            continue
        if len(cells) != 8 or not re.fullmatch(r"\d{2}", cells[0]):
            raise ValueError(f"unrecognized row in WHO dunnit Solenoid/Flasher table: {line}")
        address = int(cells[0])
        if address in result:
            raise ValueError(f"duplicate printed solenoid address {address} in {table_path}")
        result[address] = cells
    else:
        raise ValueError("WHO dunnit Solenoid/Flasher table has no boundary")
    if set(result) != SOLENOID_TABLE_ADDRESSES:
        raise ValueError("incomplete printed WHO dunnit solenoid table")
    return result


def lamp_parts() -> dict[int,tuple[str,str]]:
    result={}
    for line in (EXCERPTS/"lamp-matrix.md").read_text(encoding="utf-8").splitlines():
        cells=[cell.strip() for cell in line.strip().split("|")[1:-1]]
        if len(cells)!=3 or not re.fullmatch(r"24-\d+",cells[1]):
            continue
        for token in cells[0].split(","):
            match=re.fullmatch(r"\s*(\d{2})(?:–(\d{2}))?\s*",token)
            if not match:raise ValueError(f"invalid lamp address range {token}")
            for address in range(int(match[1]),int(match[2] or match[1])+1):
                if address in result:raise ValueError(f"duplicate lamp assembly for {address}")
                result[address]=(cells[1],cells[2])
    if set(result)!={c*10+r for c in range(1,9) for r in range(1,9)}-{85,86,87,88}:
        raise ValueError("incomplete printed lamp part table")
    return result


def spatial_candidates() -> dict[tuple[str, int], list[dict[str, Any]]]:
    seed = load_json(SPATIAL_SEED)
    if seed["table_sha256"] != TABLE_SHA or seed["script_sha256"] != SCRIPT_SHA or seed["bounds"] != {"left":0,"top":0,"right":953,"bottom":2128}:
        raise ValueError("WHO dunnit spatial seed identity or bounds changed")
    result: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for item in seed["candidates"]:
        if not (0 <= item["x"] <= 1 and 0 <= item["y"] <= 1):
            raise ValueError(f"candidate outside playfield: {item}")
        result.setdefault((item["role"], item["address"]), []).append(item)
    return result


def gi_candidates() -> dict[int,list[dict[str,Any]]]:
    seed=load_json(GI_SEED)
    if seed["machine_id"]!=MID or seed["table_sha256"]!=TABLE_SHA:
        raise ValueError("WHO dunnit G.I. candidate register identity changed")
    result:dict[int,list[dict[str,Any]]]={}
    for item in seed["candidates"]:
        result.setdefault(item["address"],[]).append(item)
    if {key:len(value) for key,value in result.items()}!={0:11,1:10,2:28}:
        raise ValueError("WHO dunnit G.I. candidate collection changed")
    return result


def geometry_candidates() -> dict[str,list[dict[str,Any]]]:
    seed=load_json(GEOMETRY_SEED)
    if (seed["machine_id"]!=MID or seed["table_sha256"]!=TABLE_SHA or
        seed["script_sha256"]!=SCRIPT_SHA or seed["manual_sha256"]!=MANUAL_SHA or
        seed["manifest_sha256"]!=MANIFEST_SHA or
        seed["world_obj_sha256"]!="6944ef38afdaed9242ec10f4276d1129f96f48f936fa2beb4f9236aba2025450" or
        len(seed["candidates"])!=47):
        raise ValueError("WHO dunnit geometry seed identity or census changed")
    result:dict[str,list[dict[str,Any]]]={}
    for item in seed["candidates"]:
        point=item["raw_vpu"]; normalized=item["normalized_playfield"]
        if (not 0<=point["x"]<=953 or not 0<=point["y"]<=2128 or
            normalized!={"x":round(point["x"]/953,6),"y":round(point["y"]/2128,6)} or
            item["source_file"].split("/")[:2]!=["extracted","gameitems"] or
            ".." in item["source_file"].split("/") or not item["projection_class"]):
            raise ValueError(f"invalid WHO dunnit geometry candidate: {item['id']}")
        result.setdefault(item["device_id"],[]).append(item)
    if len(result)!=46 or any(len(v)!=1 for k,v in result.items() if k!="solenoid.17") or len(result["solenoid.17"])!=2:
        raise ValueError("WHO dunnit geometry projection census changed")
    return result


def geometry_spatial(device_id:str, candidates:dict[str,list[dict[str,Any]]]) -> dict[str,Any] | None:
    entries=candidates.get(device_id,[])
    if not entries:return None
    # Only direct collision polygons can stand for a switch face. Hidden contacts,
    # base domes and named Light proxies retain the more cautious effect role.
    return {"status":"candidate","placements":[{"id":item["id"],
             "role":"sensor" if device_id.startswith("switch.") and item["projection_class"].startswith("direct_") else "effect",
             "space":"playfield",
             "x":item["normalized_playfield"]["x"],"y":item["normalized_playfield"]["y"],
             "provenance":prov(TABLE_SRC,SCRIPT_SRC,MANUAL_SRC,GEOMETRY_SRC,status="candidate")}
             for item in entries]}


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
    source_refs=list(refs)
    if CORE_SRC in refs:
        source_refs.extend(source_id for source_id,_,_ in CORE_ARTIFACTS.values() if source_id not in source_refs)
    return {"status":status,"source_refs":source_refs}


def na(reason: str, *refs: str) -> dict[str, Any]:
    return {"status":"not_applicable","reason":reason,"provenance":prov(*refs)}


def candidate_spatial(role: str, address: int, candidates: dict[tuple[str,int],list[dict[str,Any]]], *refs: str) -> dict[str, Any] | None:
    entries = candidates.get((role,address), [])
    if role=="lamp":
        # The retained script's L16/L17/L18 arrays also contain glow helpers.
        # A single printed bumper bulb must never acquire four socket placements.
        entries=[item for item in entries if item["object"].lower()==f"l{address}"]
    if not entries:
        return None
    placements = []
    for index,item in enumerate(entries,1):
        placements.append({"id":f"{role}.{address}.candidate-{index}","role":"sensor" if role == "switch" else "emitter",
                           "space":"playfield","x":item["x"],"y":item["y"],
                           "provenance":prov(*refs,status="candidate")})
    return {"status":"candidate","placements":placements}


def source_records() -> list[dict[str, Any]]:
    excerpt_info = (("switch-matrix", "PDF pages 126–127 and 157; printed 2-44–2-45 and 3-25"),
                    ("lamp-matrix", "PDF pages 124–125 and 136; printed 2-42–2-43 and duplicate 3-4"),
                    ("lamp-connectors", "PDF pages 158–159; printed 3-26–3-27 Power Driver Board layout/list, omitted J112–J127 pin destinations"),
                    ("solenoid-flasher", "PDF pages 103, 128–129, 137, 155 and 158–159; jet assembly, circuit tables/legend, reel connectors and the G.I. pins missing from the board list"),
                    ("flipper-circuits", "PDF pages 98–99, 126, 128–129, 137 and 157; assembly parts, input matrix, coil tables and Fliptronic schematic"),
                    ("service-mechanisms", "PDF pages 2, 4, 45–46, 109, 128, 155–156; DIP chart, Security-board notice, T.16–T.18, reel assembly, drive table and three driver PCBs"))
    excerpts = [{"id":f"excerpt.who-dunnit.{name}","locator":locator,
                 "path":f"evidence/excerpts/{MID}/{name}.md","sha256":sha(EXCERPTS/f"{name}.md"),
                 "method":"mixed","transcribed_by":"primary curator; OCR checked against rendered source pages",
                 "reviewed":True} for name,locator in excerpt_info]
    return [
        {"id":CATALOG_SRC,"kind":"pinmame_catalog","uri":"https://github.com/vpinball/pinmame","revision":PIN,
         "locator":"PinmameGetGames wd_12 clone tree: ten wd_* driver records", "license":"BSD-3-Clause","attribution":"PinMAME contributors"},
        *[{"id":source_id,"kind":"pinmame_core","uri":f"https://github.com/vpinball/pinmame/blob/{PIN}/{path}",
           "revision":PIN,"sha256":digest,"locator":f"{path} {locator}",
           "license":"BSD-3-Clause","attribution":"PinMAME contributors"}
          for path,(source_id,digest,locator) in CORE_ARTIFACTS.items()],
        {"id":PROFILE_SRC,"kind":"human_review","uri":"internal:controllers/pinmame/wpc-95.json","revision":"repository",
         "locator":"Public switch, solenoid, lamp and G.I. transport rules for GEN_WPC95DCS", "license":"BSD-3-Clause","attribution":"PinMAME game definitions contributors"},
        {"id":MANUAL_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,"acquired_at":"2026-09-30T07:48:09.694866Z",
         "locator":"188-page Bally WHO dunnit manual, model 50044, January 1995 Rev. Level 3; IPDB machine 3685 https://www.ipdb.org/machine.cgi?id=3685; direct resource https://www.ipdb.org/files/3685/"+MANUAL_NAME+"; PDF page 4 Security CPU notice; printed 2-42 to 2-47 machine tables",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database","excerpts":excerpts},
        {"id":ASSEMBLY_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,"locator":"PDF page 103, printed 2-21 A-9415-2 Jet Bumper Coil Assembly item 7; PDF page 128, printed 2-46 solenoid locations item 13. Both print AE-26-1200; the drive table on 2-46 prints AE-26-1500.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":LAMP_CONNECTOR_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,
         "locator":"PDF pages 158–159, printed 3-26–3-27 Power Driver Board A-12697-4 layout/connector list; excerpt.who-dunnit.lamp-connectors. Layout shows J120/J121; pin list ends J111 and resumes J128, omitting J112–J127 destinations. J133/J137 Not Used, J135 playfield rows, J134 cabinet rows, J138 playfield columns and J136 insert column differ from the PDF 124/136 matrix headers.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":FLIPTRONIC_CONNECTOR_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,
         "locator":"PDF page 157, printed 3-25 Fliptronic II Board A-15472-1; excerpt.who-dunnit.flipper-circuits. Separate J905-1/-2/-3/-5 pins correspond to public 112/114/116/118 through PDF 126 F2/F4/F6/F8. J905-3/-5 opto routing claims differ from PDF 126 F6/F8 Not Used. J905-2 Blue-Gray differs from PDF 126 Black-Gray; J902-1 Orange-Gray Sol 36 to playfield coil.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":REEL_TABLE_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,
         "locator":"PDF page 128, printed 2-46 solenoid table rows 23–28; excerpt.who-dunnit.solenoid-flasher. Left Slot 23/24 J126-7/-8 Blu-Vio/Blu-Gry; Center 25/26 J122-1/-2 Blu-Brn/Blu-Red; Right Slot 27/28 J122-3/-4 Blu-Org/Blu-Yel.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":REEL_BOARD_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,
         "locator":"PDF page 155, printed 3-23 A-19043-1 reel driver connector diagrams; PDF 156, printed 3-24 bridge schematic; excerpt.who-dunnit.service-mechanisms. Left Reel 23/24 J122-3/-4 Blue-Orange/Blue-Yellow; Center 25/26 J122-1/-2 Blue-Brown/Blue-Red; Right Reel 27/28 J126-7/-8 Blue-Violet/Blue-Gray. Left/right physical connector claims differ from PDF 128; A-19745-1 PCB w/Spacers on PDF 109 is not proven identical to the schematic board identifier.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":FLIPPER_PART_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,
         "locator":"PDF 98 (printed 2-16) A-14876-R-5 and PDF 99 (printed 2-17) A-15849-L-4 assembly tables both identify item 2 as SW-1A-194 Switch Assembly and item 12 as FL-15411. The generic PDF 98 Flipper Notes block (Notes 2/4) specifies a non-activated E.O.S. contact gap of 0.062 (+/- 0.015) inch that closes when activated, and the longer/shorter blade adjustment; PDF 99 item 2 identifies the same SW-1A-194 part for the left assembly but does not repeat the note block. PDF 128–129 printed 2-46–2-47 lower-flipper tables also print FL-15411. Excerpt.who-dunnit.flipper-circuits retains the complete assembly parts tables and note condensation. PDF 137 prints FL-11541.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":DUPLICATE_TABLE_SRC,"kind":"manual","uri":f"external:pinmame-manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
         "original_filename":MANUAL_NAME,"sha256":MANUAL_SHA,
         "locator":"PDF pages 136–137, printed 3-4–3-5, repeat the lamp and solenoid/G.I./flipper tables within the same manual, not an independent document family. Lamp headers and solenoid/reel circuits corroborate PDF 124/128; PDF 137 lower flipper coil cells instead print FL-11541. See excerpt.who-dunnit.lamp-matrix, excerpt.who-dunnit.solenoid-flasher and excerpt.who-dunnit.flipper-circuits.",
         "license":"NOASSERTION","rights":"NOASSERTION","attribution":"Bally/Midway; scan hosted by the Internet Pinball Machine Database"},
        {"id":TABLE_SRC,"kind":"vpx_table","uri":f"external:pinmame-vpx-sources/bally/who-dunnit-1995/{TABLE_NAME}",
         "sha256":TABLE_SHA,"acquired_at":"2026-09-30T07:46:35Z", "locator":"ninuzzu/DJRobX VPX 1.0, January 2018, metadata manufacturer Bally year 1995; 953 by 2128 VPX bounds",
         "license":"NOASSERTION","attribution":"ninuzzu and DJRobX"},
        {"id":SCRIPT_SRC,"kind":"vpx_script","uri":"external:pinmame-vpx-sources/bally/who-dunnit-1995/extracted/script.vbs",
         "sha256":SCRIPT_SHA,"acquired_at":"2026-09-30T07:46:35Z", "locator":"Retained table script lines 25 (wd_12), 175–273 (G.I./lamp/solenoid bindings), 327–480 (bank/ramp/reels); vpxtool git:v0.33.3",
         "license":"NOASSERTION","attribution":"ninuzzu and DJRobX","known_working":True},
        {"id":EXTRACTION_SRC,"kind":"vpx_table","uri":"external:pinmame-vpx-sources/bally/who-dunnit-1995/extracted.manifest.json",
         "sha256":MANIFEST_SHA,"acquired_at":"2026-09-30T07:52:35Z","locator":"Complete 631-file, 65,628,606-byte sorted POSIX-path/size/SHA-256 manifest; vpxtool git:v0.33.3",
         "license":"NOASSERTION","attribution":"ninuzzu and DJRobX"},
        {"id":GEOMETRY_SRC,"kind":"human_review","uri":"internal:tools/seeds/bally/who-dunnit-1995-geometry.json",
         "sha256":sha(GEOMETRY_SEED),"locator":"47 reviewed VPX candidate projections for 46 devices; source-object hashes and world-VPU OBJ bounds pinned. who_dunnit_spatial.py says which of them the photographs replaced.",
         "license":"NOASSERTION","attribution":"PinMAME game definitions contributors"},
        {"id":CALLOUT_SRC,"kind":"human_review","uri":"internal:tools/seeds/bally/who-dunnit-1995-callouts.json",
         "sha256":sha(CALLOUT_SEED),"locator":"2026-10-01 factory location-drawing callout check of PDF 125, 127 and 129 (printed 2-43, 2-45, 2-47): every callout transcribed independently on the retained 300 dpi renders, verifier corrections recorded with their reasons, per-page control and callout fits; a table placement whose own callout lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). Reads, overlays and generator are retained under review-artifacts with a pinned manifest.",
         "license":"NOASSERTION","attribution":"PinMAME game definitions contributors"},
        {"id":RUNTIME_SRC,"kind":"runtime_scenario","uri":"external:review-artifacts/bally.who-dunnit.1995/session-20260930/terra-runtime/traces/06-switch-edges-115-112-114.json",
         "sha256":RUNTIME_SHA,
         "locator":"Fresh wd_12 ROM service T.1 Switch Edges, direct public 115/112/114 raw states 1 then 0, keyboard and built-in mechanics disabled; DMD 010–015 and public output transitions 45–48. Scenario SHA-256 c45e182eb928b95ea1ec85bcf784b43efc8cff09eee936e2eb6ce530df7d01d4; library SHA-256 ca33d8fd92ff8f797db2628604db50ae02c8d6b95cd0d6718ce74833980d145d; wd_12.zip SHA-256 b17b927170f59b6daf9664260a15aaa55d8cf88dff05413a625510c11b972197",
         "license":"NOASSERTION","attribution":"PinMAME game definitions contributors"},
    ] + [
        {"id":f"runtime.who-dunnit.{key}.wd-12","kind":"runtime_scenario",
         "uri":f"external:review-artifacts/{MID}/session-20260930/sol-runtime/traces/{name}.json",
         "sha256":trace_sha,"locator":f"{description} Scenario SHA-256 {scenario_sha}; DMD {frame} SHA-256 {frame_sha}; pinned wd_12 ROM and library as in {RUNTIME_SRC}."+
         (" Both native states independently viewed: raw 1 names SLOT INDEX LEFT/CNTR/RIGHT, TROUGH JAM, TOP LEFT HOLE and ENTER RIGHT HOLE; raw 0 shows SWITCH EDGES while LAST SW remains. "+
          "; ".join(f"public {address} raw {state}, action/trace step {step}, DMD {filename} SHA-256 {digest}"
                    for address,states in OPTO_FRAMES.items() for state,(step,filename,digest) in states.items())
          if key=="optos" else ""),
         "license":"NOASSERTION","attribution":"PinMAME game definitions contributors"}
        for key,(name,trace_sha,scenario_sha,frame,frame_sha,description) in SOL_RUNTIME.items()
    ] + [
        {"id":RUN[name],"kind":"runtime_scenario",
         "uri":f"internal:evidence/runtime/wpc-security/who-dunnit-{f'{driver}-service-tests' if name==driver else f'{driver}-{name}'}.json",
         "revision":who_dunnit_runtime.REVISION,"locator":description,"license":"NOASSERTION",
         "attribution":"Generated locally from pinned PinMAME and the user-authorized ROM library; ROM bytes remain external"}
        for name,(driver,description) in RUNTIME_SUMMARIES.items()
    ] + who_dunnit_spatial.sources()


def inputs(candidates: dict[tuple[str,int],list[dict[str,Any]]], geometry:dict[str,list[dict[str,Any]]]) -> list[dict[str, Any]]:
    labels = table_labels(EXCERPTS/"switch-matrix.md")
    if {a for a,n in labels.items() if n == "NOT USED"} != UNUSED_SWITCH:
        raise ValueError("printed unused-switch set changed")
    result = []
    for address,label in enumerate(DEDICATED,1):
        result.append({"id":f"switch.dedicated-{address}","label":label,"kind":"switch",
                       "binding":{"group":"pinmame.input.switch","device":address},
                       "aliases":[{"namespace":"pinmame.switch","value":str(address)},{"namespace":"manual.address","value":f"D{address}"}],
                       "availability":"optional" if address == 4 else "used", "normally_closed":False,
                       "physical":{"location":"coin door","switch_type":"leaf" if address<=4 else "button"},
                       "spatial":na("cabinet_or_service",MANUAL_SRC),"provenance":prov(MANUAL_SRC,CORE_SRC)})
    for address,label in sorted(labels.items()):
        col,row=divmod(address,10)
        drive,drive_conn,drive_chip=SWITCH_COLUMN[col-1]
        ret,ret_conn,ret_chip=SWITCH_ROW[row-1]
        unused=address in UNUSED_SWITCH
        cabinet=address in CABINET_MATRIX
        kind,part=SWITCH_PARTS.get(address,("unknown",None))
        physical: dict[str,Any]={} if unused else {"switch_type":kind}
        if part: physical["part_number"]=part
        if cabinet: physical["location"]="cabinet or coin door"
        if address == 24: physical["notes"]="Manual prints Always Closed; physical matrix continuity link. The retained script writes Controller.Switch(24)=0 beside an 'always closed' comment; that table write is not a physical construction claim."
        if address in OPTO:
            physical["notes"]=("Printed shaded opto cell. " if address!=12 else
                               "Unshaded matrix cell but the locations list prints an opto assembly. ")+(
                               "wdGameData's inverted-switch mask covers this address, so public 1 is an open matrix contact. The ROM names the switch as active at public 1, so its contact rests closed.")
        elif not unused and address!=24:
            physical["notes"]="The ROM names this switch while public "+str(address)+" is 1 and clears the name at 0. PinMAME does not invert it, so the contact rests open."
        if address==18:
            physical["notes"]+=" The manual's locations list leaves this address out, so no part number is printed for it."
        if address in SWITCH_FIRES:
            physical["notes"]+=f" Closing it makes the ROM fire coil {SWITCH_FIRES[address]}, even inside the switch test."
        if address in {61,62}:
            physical["notes"]+=" The manual prints two leaf switches for this slingshot."
        item={"id":f"switch.matrix-{address}","label":label.title() if not unused else "Not Used",
              "kind":"constant" if address==24 else "switch","binding":{"group":"pinmame.input.switch","device":address},
              "aliases":[{"namespace":"pinmame.switch","value":str(address)}],
              "availability":"unused" if unused else "used","normally_closed":address in OPTO or address==24,
              "physical":physical,
              "wiring":{"board":"WPC Security CPU board (manual)","drive_wire":drive,"drive_connection":drive_conn,
                        "return_wire":ret,"return_connection":ret_conn,
                        "return_component":f"column {drive_chip}; row {ret_chip}"},
              "provenance":prov(MANUAL_SRC,CORE_SRC,PROFILE_SRC,RUN["switch-edges-sweep"])}
        if address in {12,25,31,41,47,48}:
            item["provenance"]=prov(MANUAL_SRC,CORE_SRC,PROFILE_SRC,"runtime.who-dunnit.optos.wd-12",RUN["switch-edges-sweep"])
        if address==24:item["constant_active"]=True
        if unused:item["spatial"]=na("unused",MANUAL_SRC)
        elif cabinet:item["spatial"]=na("cabinet_or_service",MANUAL_SRC)
        elif address==24:item["spatial"]=na("constant",MANUAL_SRC)
        elif (sp:=candidate_spatial("switch",address,candidates,TABLE_SRC,SCRIPT_SRC,MANUAL_SRC) or geometry_spatial(item["id"],geometry)):
            item["spatial"]=sp
        result.append(item)
    for offset,label in enumerate(FLIPTRONIC):
        address=111+offset
        unused=offset==6
        auxiliary=offset in (5,7)
        runtime_observed = address in {112, 114, 115}
        item={"id":f"switch.fliptronic-{address}","label":label,"kind":"switch",
              "binding":{"group":"pinmame.input.switch","device":address},
              "aliases":[{"namespace":"pinmame.switch","value":str(address)},
                         {"namespace":"manual.address","value":f"F{offset+1}"}],
              "availability":"unused" if unused else "optional" if auxiliary else "used", "physical":{} if unused else {"switch_type":"leaf" if offset==4 else "opto"},
              "provenance":prov(MANUAL_SRC,CORE_SRC,PROFILE_SRC,*((RUNTIME_SRC,) if runtime_observed else ()),RUN["switch-edges-sweep"])}
        if not unused:item["normally_closed"]=False
        if offset in (0,2):
            side="right" if offset==0 else "left"
            assembly="A-14876-R-5" if offset==0 else "A-15849-L-4"
            item["normally_closed"]=False
            item["physical"]={"switch_type":"leaf","part_number":"SW-1A-194",
                              "notes":f"Factory {assembly} assembly item 2 identifies SW-1A-194 Switch Assembly. The generic PDF 98 Flipper Notes block (Notes 2/4) specifies a 0.062 (+/- 0.015) inch non-activated E.O.S. contact gap that closes when activated, with the longer blade straight and the shorter blade adjusted. This documents a normally-open physical rest leaf contact. PDF 99 item 2 identifies the same SW-1A-194 part for the left assembly but does not repeat the PDF 98 note block. Factory Fliptronic II schematic identifies lower {side} F{offset+1} E.O.S. separately from the cabinet opto. PinMAME's timed E.O.S. synthesis remains separate from the documented construction and does not measure live physical travel, current or timing."}
            item["wiring"]={"board":"Fliptronic II board A-15472-1","control_connection":"J906-1" if offset==0 else "J906-3","return_connection":"J906-6 switch ground"}
            item["provenance"]=prov(MANUAL_SRC,FLIPPER_PART_SRC,CORE_SRC,PROFILE_SRC,status="validated")
        elif offset in (1,3):
            side="right" if offset==1 else "left"
            item["physical"]["part_number"]="A-17316"
            item["physical"]["notes"]=(f"Lower {side} cabinet opto button; this is F{offset+1}, not the F{offset} E.O.S. switch. "
                "The ROM reads the Fliptronic column complemented, so public 1 is the pressed button and the contact that the matrix sees is open at rest.")
            # Wire colours follow the PDF 126 switch matrix, the game's own wiring table.
            item["wiring"]={"board":"Fliptronic II board A-15472-1","control_connection":"J905-1" if offset==1 else "J905-2",
                            "control_wire":"Black-Violet" if offset==1 else "Black-Gray","return_connection":"J905-6 switch ground"}
            if offset==3:
                item["physical"]["notes"]+=(" Wire colour at J905-2: PDF 126 (2-44) prints Black-Gray; PDF 157 (3-25) prints Blue-Gray to left flipper opto. "
                    "The pin, the device and public input 114 agree, so this is a wiring detail, not a conflict (conflict.left-flipper-opto-wire is ignored). "
                    "Structured wiring follows the PDF 126 switch matrix, the game's own wiring table.")
                item["provenance"]=prov(MANUAL_SRC,FLIPTRONIC_CONNECTOR_SRC,CORE_SRC,PROFILE_SRC,RUNTIME_SRC,RUN["switch-edges-sweep"])
        elif auxiliary:
            side="right" if offset==5 else "left"
            pin="J905-3" if offset==5 else "J905-5"
            wire="Black-Yellow" if offset==5 else "Black-Blue"
            item["wiring"]={"board":"Fliptronic II board A-15472-1","control_connection":pin,
                            "control_wire":wire,"return_connection":"J905-6 switch ground"}
            item["roles"]=[f"player.flipper.{side}"]
            item["physical"]["notes"]=(f"Second input of the {side} flipper button. PDF 126 (2-44) prints F{offset+1} as Upper {side.title()} Flipper Opto (NOT USED) with no part, "
                f"while PDF 157 (3-25) wires {pin} {wire} to the {side} flipper opto board. No source shows whether production boards carried the second opto. "
                f"The ROM treats a closure here as it does the one at public {address-4}: it fires the lower {side} flipper, and its switch test shows {'R. FLIPPER EOS.' if offset==5 else 'L. FLIPPER EOS.'} "
                f"The game has no upper flipper, so a consumer may drive this input together with public {address-4} or leave it open. "
                "The ROM reads the column complemented: public 1 is the pressed button and the contact is open at rest.")
            item["provenance"]=prov(MANUAL_SRC,FLIPTRONIC_CONNECTOR_SRC,CORE_SRC,PROFILE_SRC,RUN["switch-edges-sweep"])
        if unused:item["spatial"]=na("unused",MANUAL_SRC)
        elif auxiliary:item["spatial"]=na("cabinet_or_service",MANUAL_SRC,FLIPTRONIC_CONNECTOR_SRC)
        elif offset in (1,3):item["spatial"]=na("cabinet_or_service",MANUAL_SRC)
        elif offset in (0,2):item["spatial"]=na("internal_nonvisual",MANUAL_SRC)
        # F5 is a playfield spinner, distinct from this profile's generic F5 EOS label.
        elif offset==4:
            item["physical"]["part_number"]="SW-1A-194"
            item["physical"]["notes"]="Leaf switch of the spinning target, wired to the upper right E.O.S. input F5. Public 1 is the closed contact; it rests open."
            item["spatial"]=candidate_spatial("switch",address,candidates,TABLE_SRC,SCRIPT_SRC,MANUAL_SRC,RUNTIME_SRC)
        result.append(item)
    chart="America Off/Off/On/On/On/On/On/On; European Off/Off/On/On/On/Off/On/On; French Off/Off/On/On/On/On/Off/Off; German Off/Off/On/On/On/On/On/Off; Spain Off/Off/On/On/Off/On/On/On"
    for address in range(1,9):
        result.append({"id":f"switch.dip-{address}","label":f"CPU DIP SW{address} (country configuration bit)",
                       "kind":"dip_switch","binding":{"group":"pinmame.input.dip","device":address},
                       "aliases":[{"namespace":"pinmame.dip","value":str(address)},
                                  {"namespace":"manual.address","value":f"SW{address}"}],
                       "availability":"used","physical":{"location":"Security CPU board","switch_type":"dip",
                       "notes":f"Front manual DIP Switch Chart: {chart}."},
                       "spatial":na("dip_switch",MANUAL_SRC),"provenance":prov(MANUAL_SRC,CORE_SRC,PROFILE_SRC)})
    return result


def outputs(candidates: dict[tuple[str,int],list[dict[str,Any]]], geometry:dict[str,list[dict[str,Any]]]) -> list[dict[str,Any]]:
    labels=table_labels(EXCERPTS/"lamp-matrix.md")
    parts=lamp_parts()
    sol_rows=solenoid_table()
    if {a for a,n in labels.items() if n=="NOT USED"}!={85,86}:
        raise ValueError("printed unused-lamp set changed")
    result=[]
    for address,(label,kind) in SOLENOIDS.items():
        unused=address in {6,15,32,33,34,35,50}
        availability="unused" if unused else "used"
        physical:dict[str,Any]={}
        if address in FLASHER_QTY:
            pf,bb=FLASHER_QTY[address]
            physical["quantity"]=pf+bb
            physical["part_number"]="24-8704" if address==18 else "24-8802"
            physical["notes"]=f"Manual prints {pf} playfield and {bb} backbox bulb(s). One public output drives both branches."
        elif address in {23,24,25,26,27,28}:physical["notes"]="Slot-reel motor phase paired A/B through one driver per reel. PDF 109 item 6 lists A-19745-1 Stepper Motor PCB w/Spacers (3); PDF 155–156 labels the driver A-19043-1. Their kit/bare-board relationship and identical assembly identity are unverified. The schematic shows +12 V DC, ground and four motor leads. The manual lists these circuits under Flasher or General Purpose. No source gives the order in which the ROM steps the two phases for each direction."
        if address in {29,30}:
            physical["notes"]="PinMAME mirrors this WPC J111 general-purpose bit as a virtual public state channel; the factory manual assigns no separate load at this public address."
        if address==31:
            physical["notes"]="PinMAME synthetic game-on state, derived from the fast-flip RAM flag when configured; this is not a separately fitted coil."
        if address==32:
            physical["notes"]="PinMAME WPC constant-zero virtual output. The physical Security-board manual lists no load at this address."
        if address in {7}: physical["location"]="backbox"
        item={"id":f"solenoid.{address:02d}","label":label,"kind":kind,
              "binding":{"group":"pinmame.output.solenoid","device":address},
              "aliases":[{"namespace":"pinmame.solenoid","value":str(address)}],
              "availability":availability,"physical":physical,
              "provenance":prov(MANUAL_SRC,CORE_SRC,SCRIPT_SRC)}
        runtime_key="bank" if address==22 else "ramp-down" if address==5 else "ramp-up" if address==16 else "reels" if address in {23,24,25,26,27,28} else None
        if runtime_key:item["provenance"]=prov(MANUAL_SRC,CORE_SRC,SCRIPT_SRC,f"runtime.who-dunnit.{runtime_key}.wd-12")
        if address in {29,30,31}:item["roles"]=["internal.wpc-state"]
        if address==32:item["roles"]=["internal.unused.wpc-output"]
        if address in sol_rows:
            row=sol_rows[address]
            if row[4]!="blank":
                item["wiring"]={"board":"Fliptronic II board A-15472-1" if address==36 else "WPC Security Power Driver Board",
                                "driver_transistor":row[4],"drive_wire":row[6]}
                if row[3]!="blank":item["wiring"]["power_connection"]=row[3]
                if row[5]!="blank":item["wiring"]["drive_connection"]=row[5]
            if kind in {"coil","motor"} and row[7] not in {"---","blank"}:
                item["physical"]["part_number"]=row[7]
        if address==13:
            item["physical"]["part_number"]="AE-26-1200"
            item["physical"]["notes"]=("The circuit tables on PDF 2, 128 and 137 print AE-26-1500 for this coil alone among the jets. The locations list on PDF 128 and the drawing of the A-9415-2 assembly (PDF 103), which all three jets share, "
                "print AE-26-1200, and this record follows them. On the undersides of five machines this coil and the left jet's have the same green wrapper, but no label with a part number is in view.")
            item["provenance"]=prov(MANUAL_SRC,ASSEMBLY_SRC,CORE_SRC,SCRIPT_SRC,who_dunnit_spatial.PHOTOGRAPH_SOURCE)
        if address in {23,24,27,28}:
            connector,wire={23:("J122-3","Blue-Orange"),24:("J122-4","Blue-Yellow"),
                            27:("J126-7","Blue-Violet"),28:("J126-8","Blue-Gray")}[address]
            side='left' if address<25 else 'right'
            item["physical"]["notes"]+=(f" Structured drive wiring follows the PDF 128 (2-46) circuit table, the game's own wiring table: {row[5]} {row[6]}. "
                f"PDF 155 (3-23) instead routes this {side} reel phase to {connector} {wire}. "
                f"Both pages, the ROM's T.18 reel test and the retained script's {'MechReelL' if address<25 else 'MechReelR'} agree that this output drives the {side} reel, "
                "so the pin disagreement is a wiring detail, not a conflict (conflict.reel-drive-connectors is ignored). "
                "ROM T.18 proves the logical output pair, not a physical connector choice.")
            item["provenance"]=prov(REEL_TABLE_SRC,REEL_BOARD_SRC,CORE_SRC,SCRIPT_SRC,"runtime.who-dunnit.reels.wd-12")
        if address in {45,46,47,48}:
            manual_address={45:29,46:30,47:31,48:32}[address]
            item["aliases"].append({"namespace":"manual.solenoid","value":str(manual_address)})
            item["physical"]["notes"]=("The manual prints this lower-flipper circuit as %d; PinMAME publishes it at public %d. "%(manual_address,address)+
                "PDF 98–99 assembly item 12 and PDF 128–129 print FL-15411, and so do the labels of the coils on photographed machines and the chart in the cabinet; the FL-11541 of the duplicate table on PDF 137 (3-5) is a misprint.")
            item["physical"]["part_number"]="FL-15411"
            part={45:("J907-1","Q4","J902-13","Yel-Grn"),46:("J907-1","Q11","J902-11","Org-Grn"),
                  47:("J907-4","Q3","J902-9","Yel-Blu"),48:("J907-4","Q9","J902-7","Org-Blu")}[address]
            item["wiring"]={"board":"Fliptronic II board A-15472-1","power_connection":part[0],
                            "power_wire":"Red-Grn" if address<47 else "Red-Blu",
                            "driver_transistor":part[1],"drive_connection":part[2],"drive_wire":part[3],
                            "nominal_voltage_v":50,"voltage_type":"dc"}
            item["physical"]["assembly_part_number"]="A-14876-R-5" if address<47 else "A-15849-L-4"
            item["provenance"]=prov(MANUAL_SRC,FLIPPER_PART_SRC,DUPLICATE_TABLE_SRC,CORE_SRC,RUNTIME_SRC,RUN["flipper-coil-test"],who_dunnit_spatial.PHOTOGRAPH_SOURCE)
        if address in {7}:item["spatial"]=na("cabinet_or_service",MANUAL_SRC)
        elif address==32:item["spatial"]=na("virtual",CORE_SRC)
        elif unused:item["spatial"]=na("unused",MANUAL_SRC,CORE_SRC)
        elif kind=="virtual":item["spatial"]=na("virtual",CORE_SRC)
        elif availability=="used" and (sp:=geometry_spatial(item["id"],geometry)):
            item["spatial"]=sp
        test=RUN["flasher-test"] if address in FLASHER_QTY else RUN["solenoid-test"] if address in sol_rows and address not in range(23,29) else None
        if test:item["provenance"]["source_refs"].append(test)
        result.append(item)
    for address in range(37,45):
        mirror=address>40
        result.append({"id":f"solenoid.{address:02d}","label":f"LPDC Mirror Position {address}" if mirror else f"WPC-95 LPDC Position {address} — Not Fitted","kind":"virtual",
                       "binding":{"group":"pinmame.output.solenoid","device":address},
                       "aliases":[{"namespace":"pinmame.solenoid","value":str(address)}],
                       "availability":"unused","roles":["internal.duplicate.lpdc-mirror" if mirror else "internal.unused.wpc-output"],
                       "physical":{"notes":(f"PinMAME's WPC-95 backward-compatibility mirror of LPDC output {address-4} (core_getSol serves 41-44 from the 37-40 bits for GEN_WPC95DCS as for GEN_WPC95); it can only repeat {address-4}, which nothing drives on this machine. "
                                            if mirror else "PinMAME publishes the WPC-95 LPDC bit here for this hybrid generation. The machine has a WPC Security board set with Fliptronic II board and no WPC-95 power driver board, and the manual's solenoid table has no such circuit. ")+
                                   "No service test of the three examined ROMs changed it."},
                       "spatial":na("virtual",CORE_SRC),
                       "provenance":prov(CORE_SRC,MANUAL_SRC,RUN["solenoid-test"],RUN["wd_03r"],RUN["wd_048r"])})
    for address,label in sorted(labels.items()):
        unused=address in {85,86}
        cabinet=address in {87,88}
        item={"id":f"lamp.matrix-{address}","label":label.title() if not unused else "Not Used",
              "kind":"lamp","binding":{"group":"pinmame.output.lamp","device":address},
              "aliases":[{"namespace":"pinmame.lamp","value":str(address)}],
              "availability":"unused" if unused else "used",
              "physical":{"location":"cabinet" if cabinet else "playfield"},
              "provenance":prov(MANUAL_SRC,LAMP_CONNECTOR_SRC,SCRIPT_SRC,RUN["single-lamps"])}
        if address in parts:
            bulb,assembly=parts[address]
            item["physical"].update({"quantity":1,"part_number":bulb,"assembly_part_number":assembly,
                                     "notes":"#555 insert bulb." if bulb=="24-8768" else "#44 incandescent bulb."})
        col,row=divmod(address,10)
        drive,drive_conn,drive_q=LAMP_COLUMN[col-1]
        ret,ret_conn,ret_q=LAMP_ROW[row-1]
        item["wiring"]={"board":"WPC Security Power Driver Board","drive_wire":drive,
                         "drive_connection":drive_conn,"return_wire":ret,"return_connection":ret_conn,
                         "return_component":f"column {drive_q}; row {ret_q}"}
        board_column=f"J138-{col if col<8 else 9}"
        board_row=f"J{'134' if cabinet else '135'}-{row if row<3 else row+1}"
        item["physical"]["notes"]=(item["physical"].get("notes","")+" ").lstrip()+(
            f"Structured wiring follows the PDF 124 (2-42) lamp matrix, the game's own wiring table: {drive_conn}/{ret_conn}. "
            f"PDF 159 (3-27) lists {board_column} for playfield column {col} and {board_row} for {'cabinet' if cabinet else 'playfield'} row {row}; "
            "J133 and J137 are Not Used. J136-3 separately carries column 8 to insert lamps. "
            "The narrow agreements are J138-7/column 7 and J138-9/column 8; J138-8 is a key. "
            "Both pages put this lamp on the same matrix column and row and differ only in connector headers, so this is a wiring detail, not a conflict (conflict.lamp-matrix-connectors is ignored).")
        if unused:item["spatial"]=na("unused",MANUAL_SRC)
        elif cabinet:item["spatial"]=na("cabinet_or_service",MANUAL_SRC)
        elif (sp:=candidate_spatial("lamp",address,candidates,TABLE_SRC,SCRIPT_SRC,MANUAL_SRC)):
            item["spatial"]=sp
        result.append(item)
    gi=("Left Playfield","Right Playfield","Back Playfield","Insert 1","Insert 2")
    gi_objects=gi_candidates()
    gi_wiring=(("J121-1","Q18","J121-7","Wht-Brn"),("J121-2","Q10","J121-8","Wht-Org"),
               ("J121-3","Q14","J121-9","Wht-Yel"),("J120-5","Q16","J120-10","Wht-Grn"),
               ("J120-6","Q12","J120-11","Wht-Vio"))
    for address,label in enumerate(gi):
        item={"id":f"gi.string-{address+1:02d}","label":label,"kind":"gi",
              "binding":{"group":"pinmame.output.gi","device":address},
              "aliases":[{"namespace":"manual.gi","value":f"{address+1:02d}"}],
              "availability":"used","physical":{"location":"backbox" if address>=3 else "playfield",
                                                "part_number":"24-8768" if address>=3 else "24-6549",
                                                "notes":"Manual prints #555 insert bulbs." if address>=3 else "Manual prints #44 G.I. string."},
              "provenance":prov(MANUAL_SRC,LAMP_CONNECTOR_SRC,CORE_SRC,RUN["gi-test"],who_dunnit_spatial.PHOTOGRAPH_SOURCE)}
        power,triac,ret,wire=gi_wiring[address]
        item["physical"]["notes"]+=(
            " The ROM's T.6 test names the string and prints its two wires as the manual's table does. The manual's board list leaves out the pins of J112–J127; "
            +("a photograph of a machine's power driver board shows the playfield harness on J121 with the wires of the table." if address<3 else
              "the ROM's name, the table's backbox columns and its #555 insert bulbs put the string in the backbox. The retained script drives nothing with it."))
        item["wiring"]={"board":"WPC Security Power Driver Board","power_connection":power,
                         "driver_transistor":triac,"return_connection":ret,"return_wire":wire}
        if address>=3:item["spatial"]=na("cabinet_or_service",MANUAL_SRC,RUN["gi-test"])
        else:
            item["spatial"]={"status":"candidate","placements":[
                {"id":f"gi.string-{address+1:02d}.candidate-{n}","role":"emitter","space":"playfield",
                 "x":candidate["x"],"y":candidate["y"],
                 "provenance":prov(TABLE_SRC,SCRIPT_SRC,MANUAL_SRC,status="candidate")}
                for n,candidate in enumerate(gi_objects[address],1)]}
        result.append(item)
    return result


def mechanisms() -> list[dict[str,Any]]:
    def mech(suffix: str,label: str,kind: str,acts: list[int],sensors: list[int],behavior: str,*refs: str) -> dict[str,Any]:
        return {"id":f"mechanism.{suffix}","label":label,"kind":kind,
                "actuators":[f"solenoid.{a:02d}" for a in acts],
                "sensors":[f"switch.matrix-{a}" for a in sensors],
                "behavior":behavior,"provenance":prov(*refs)}
    reel=("The factory A-20425 assembly has a 1.8-degree 14-8024 stepper, hence 200 full steps per revolution. The script gives phase B as the first and phase A as the second coil of a two-phase stepper to PinMAME's mechanism handler, "
          "and closes the index switch (public 1) during 8 of 360 positions from its zero, where the reel is drawn turned by 275 degrees. The ROM's T.18 test turns the reel for as long as it is selected. "
          "The width of the index window comes from the script; the manual does not give it.")
    flipper=("The E.O.S. is an SW-1A-194 leaf switch, open at rest with a gap of 0.062 (+/- 0.015) inch, that closes when the flipper is up. "
             "The ROM's T.12 test pulses power and hold separately. Pressing the cabinet button fires both windings, and the hold winding stays on until it is released. PinMAME closes the E.O.S. by itself after the coil fires.")
    return [
        mech("trough","Four-ball trough","kicker",[1],[31,32,33,34,35],
             "Drained balls roll to the right under the apron and rest on trough optos 32 (nearest the feed) to 35. Coil 1 throws the ball at 32 up through the feed opening into the shooter lane, to switch 15, and the others roll on by one place. "
             "Jam opto 31 sits at the exit: the ball passes it on its way out, and it stays active when a ball hangs there. The script pulses 31 with every ejected ball and starts with four balls in the trough.",MANUAL_SRC,SCRIPT_SRC,RUN["solenoid-test"]),
        mech("auto-plunger","Auto plunger","kicker",[2],[15],
             "Coil 2 launches the ball that rests on switch 15 in the shooter lane. The same lane has a hand plunger (Ball Shooter Assembly, printed 2-33) for the skill shot. Two operator adjustments let the coil fire by itself after 30 to 90 seconds or when a flipper button is pressed.",MANUAL_SRC,SCRIPT_SRC,RUN["solenoid-test"]),
        mech("three-bank","Motorized three-bank","motorized",[22],[11,73,66,67,68],
             "Motor 22 turns in one direction and moves the bank of targets 66-68 down below the playfield and up again, over and over while it is on. Switch 73 closes with the bank fully up and 11 with it fully down; both are open in between. "
             "The single output has no direction, so the drive itself reverses the travel. The ROM stops the motor at the end it wants; the script therefore pauses for one second at each end, so that the ROM's switch-off meets a bank at rest. Up, the bank stands in front of the elevator scoop; down, it lets the ball in. Switches 77, 75 and 76 report the ball at the left, center and right scoop. The script starts with the bank up. "
             "The ROM's T.16 test offers CYCLE, BANK UP and BANK DOWN. The mechanism model of the pinned PinMAME driver names other outputs and switches; the manual and the script agree with each other and not with it.",MANUAL_SRC,SCRIPT_SRC,CORE_SRC,"runtime.who-dunnit.bank.wd-12"),
        mech("lift-ramp","Up/down ramp","diverter",[5,16],[74,36,37],
             "Coil 5 lowers the front flap of the ramp and coil 16 raises it; each is a short pulse and the flap keeps its position. Switch 74 is closed with the flap up and open with it down. With the flap down a shot from the front climbs the ramp, past opto 36 at its entrance and opto 37 at its left end; "
             "with the flap up the shot passes below it. The ROM's T.17 test pulses 16 for RAMP UP and 5 for RAMP DOWN. The script starts with the flap up.",MANUAL_SRC,SCRIPT_SRC,"runtime.who-dunnit.ramp-up.wd-12","runtime.who-dunnit.ramp-down.wd-12"),
        mech("up-down-post","Up/down post","toy",[36],[],
             "A post in the rear loop above the jet bumpers. It is up while output 36 is on and drops when it goes off; up, it blocks the loop, so that a ball stops above the jets instead of running around. "
             "The coil uses the hold circuit of the upper left flipper on the Fliptronic II board.",MANUAL_SRC,SCRIPT_SRC,CORE_SRC,RUN["solenoid-test"]),
        mech("left-reel","Left slot reel","reel",[23,24],[12],"Two motor phases, B on 23 and A on 24, turn the reel; opto 12 reports its index mark. "+reel,MANUAL_SRC,SCRIPT_SRC,"runtime.who-dunnit.reels.wd-12"),
        mech("center-reel","Center slot reel","reel",[25,26],[25],"Two motor phases, B on 25 and A on 26, turn the reel; opto 25 reports its index mark. "+reel,MANUAL_SRC,SCRIPT_SRC,"runtime.who-dunnit.reels.wd-12"),
        mech("right-reel","Right slot reel","reel",[27,28],[48],"Two motor phases, B on 27 and A on 28, turn the reel; opto 48 reports its index mark. "+reel+
             " The mechanism model of the pinned PinMAME driver connects the first reel to output 22 and the third to switch 12; that is a defect of the model.",MANUAL_SRC,SCRIPT_SRC,CORE_SRC,"runtime.who-dunnit.reels.wd-12"),
        mech("subway-and-lower-right-lock","Subway and lower right lock","kicker",[8],[41,42,47,57,44],
             "Three holes lead into one subway that runs below the playfield from the upper left to the right side: the top left hole (opto 41 behind it), the hole between the jet bumpers (opto 42) and the right hole (opto 47). "
             "The subway ends at the right front popper. The first ball rests at opto 44 above coil 8 and a second one behind it at switch 57, Lower Right Lock 2. Coil 8 throws the ball at 44 up to the ball guide above it, and the second ball rolls into its place.",MANUAL_SRC,SCRIPT_SRC),
        mech("left-lock-up","Left lock-up","kicker",[3],[51],
             "A ball that enters the left lock-up rests on switch 51. Coil 3 kicks it out toward the front.",MANUAL_SRC,SCRIPT_SRC,RUN["solenoid-test"]),
        mech("right-back-popper","Right back popper","kicker",[4],[43],
             "A ball in the hole at the upper right rests at opto 43. Coil 4 throws it straight up.",MANUAL_SRC,SCRIPT_SRC,RUN["solenoid-test"]),
        {"id":"mechanism.lower-right-flipper","label":"Lower right flipper","kind":"other",
         "actuators":["solenoid.45","solenoid.46"],"sensors":["switch.fliptronic-111","switch.fliptronic-112"],
         "assembly_part_number":"A-14876-R-5",
         "behavior":"The FL-15411 coil has a power winding, circuit 29 at public 45, and a hold winding, circuit 30 at public 46. F1 (public 111) is the E.O.S. switch and F2 (112) the cabinet button. "+flipper,
         "provenance":prov(MANUAL_SRC,FLIPPER_PART_SRC,CORE_SRC,RUNTIME_SRC,RUN["flipper-coil-test"])},
        {"id":"mechanism.lower-left-flipper","label":"Lower left flipper","kind":"other",
         "actuators":["solenoid.47","solenoid.48"],"sensors":["switch.fliptronic-113","switch.fliptronic-114"],
         "assembly_part_number":"A-15849-L-4",
         "behavior":"The FL-15411 coil has a power winding, circuit 31 at public 47, and a hold winding, circuit 32 at public 48. F3 (public 113) is the E.O.S. switch and F4 (114) the cabinet button. "+flipper,
         "provenance":prov(MANUAL_SRC,FLIPPER_PART_SRC,CORE_SRC,RUNTIME_SRC,RUN["flipper-coil-test"])},
    ]


def drivers() -> list[dict[str,Any]]:
    by_id={item["id"]:item for item in load_json(ROOT/"catalog/pinmame.json")["drivers"]}
    result=[]
    for did in DRIVERS:
        item={k:v for k,v in by_id[did].items() if k in {"id","clone_of","description","year","manufacturer","flags"}}
        item["physical_compatibility"]="identical"
        item["variant_notes"]=("Prototype ROM. In the switch, solenoid, flasher, G.I., lamp and flipper-coil tests it names the same devices, takes the same inputs and drives the same outputs as wd_12."
                               if did in {"wd_03r","wd_048r"} else
                               "2020 elevator floor-text correction on the same physical game and public I/O." if did in {"wd_12p","wd_12gp"} else
                               "Language/sound or firmware revision on the same wdGameData; no distinct physical edition is documented.")
        result.append(item)
    return result


def build() -> dict[str,Any]:
    candidates=spatial_candidates()
    geometry=geometry_candidates()
    definition={"format":"pinmame-machine-definition","schema_version":2,
            "machine":{"id":MID,"name":"WHO dunnit","manufacturer":"Bally","year":1995,
                       "kind":"physical_pinball","ipdb_id":3685,"opdb_id":"G50kj-MDqpv",
                       "playfield":{"width":953,"height":2128,"units":"vpx","provenance":prov(TABLE_SRC,EXTRACTION_SRC)}},
            "coverage":{"status":"partial",
                        "missing":["spatial_placement"],
                        "dimensions":{"catalog_identity":"validated","address_enumeration":"validated",
                                      "semantic_naming":"validated","physical_wiring":"validated",
                                      "mechanisms":"validated","variant_coverage":"validated",
                                      "recreation_knowledge":"validated","spatial_placement":"observed"}},
            "controller":{"platform":"pinmame.wpc-95","hardware_generation":"0x40","inversion_applied_by_emulator":True},
            "drivers":drivers(),"inputs":inputs(candidates,geometry),"outputs":outputs(candidates,geometry),
            "displays":[{"id":"display.dmd","label":"Dot Matrix Display","kind":"dmd","controller_index":0,
                         "width":128,"height":32,"spatial":na("cabinet_or_service",MANUAL_SRC,CORE_SRC),
                         "provenance":prov(MANUAL_SRC,CORE_SRC)}],
            "mechanisms":mechanisms(),"relationships":[],"sources":source_records(),
            "knowledge":{"path":"knowledge/bally/who-dunnit-1995.md","status":"partial"},
            "conflicts":[{"id":"conflict.lamp-matrix-connectors","path":"outputs[group=pinmame.output.lamp].wiring",
                          "description":"PDF 124 (printed 2-42) lamp matrix lists columns 1–6 as J137-1..6, columns 7/8 as J138-7/9, and rows 1–8 as J133-1,2,4..9. PDF 159 (printed 3-27) Power Driver Board connector list explicitly says J133 Not Used and J137 Not Used, lists playfield columns 1–8 as J138-1..7/9 (J138-8 Key), playfield rows as J135-1,2,4..9, cabinet rows 6–8 as J134-7..9, and column 8 to insert lamps as J136-3. All 64 matrix cells carry the unresolved row-header discrepancy; columns 1–6 also carry the column-header discrepancy, and cabinet lamps 87/88 have the J134/J136 routing claim. Structured wiring follows the matrix transcription. Only J138-7/column 7 and J138-9/column 8 agree narrowly between pages. Resolution path: inspect a documented original production lamp harness and board connector routing or obtain an applicable factory correction before selecting physical connectors.",
                          "status":"ignored","rationale":"A wiring-detail disagreement, not a conflict (runbook, What is not a conflict): the two pages differ only in connector headers and put every lamp on the same matrix column and row, and the matrix also gives each lamp its name, bulb and location, so nothing a recreation consumes is in doubt. Structured wiring follows the PDF 124 lamp matrix, the game's own wiring table, and each lamp note states the PDF 159 reading.",
                          "source_refs":[MANUAL_SRC,LAMP_CONNECTOR_SRC]},
                         {"id":"conflict.left-flipper-opto-wire","path":"inputs[id=switch.fliptronic-114].wiring.control_wire",
                          "description":"PDF 126 (printed 2-44) switch matrix F4 prints Black-Gray at J905-2. PDF 157 (printed 3-25) Fliptronic II A-15472-1 connector list prints J905-2 Blue-Gray to left flipper opto. The pin, device and public binding 114 agree; structured wiring follows the PDF 126 colour. Resolution path: inspect a documented original production left cabinet opto harness or obtain an applicable factory wiring correction.",
                          "status":"ignored","rationale":"A wiring-detail disagreement, not a conflict (runbook, What is not a conflict): the pages differ only in the wire colour at J905-2 and agree on the pin, the left cabinet opto and public input 114, so nothing a recreation consumes is in doubt. Structured wiring follows the PDF 126 switch matrix, the game's own wiring table, and the device note states the PDF 157 reading.",
                          "source_refs":[MANUAL_SRC,FLIPTRONIC_CONNECTOR_SRC]},
                         {"id":"conflict.reel-drive-connectors","path":"outputs[id=solenoid.23|solenoid.24|solenoid.27|solenoid.28].wiring",
                          "description":"PDF 128 (printed 2-46) assigns Left Slot 23/24 to J126-7/-8 Blu-Vio/Blu-Gry and Right Slot 27/28 to J122-3/-4 Blu-Org/Blu-Yel. PDF 155 (printed 3-23) instead labels Left Reel Sol 23 & 24 at J122-3/-4 Blue-Orange/Blue-Yellow and Right Reel Sol 27 & 28 at J126-7/-8 Blue-Violet/Blue-Gray. Center 25/26 agrees on J122-1/-2. The wire colours follow the connector pins; both pages agree that 23/24 drive the left reel and 27/28 the right reel. Structured wiring follows the circuit table. ROM T.18 logical reel selections do not settle the physical connectors. Resolution path: inspect a documented original production reel harness/driver-board routing or obtain an applicable factory correction before selecting either physical connector mapping.",
                          "status":"ignored","rationale":"A wiring-detail disagreement, not a conflict (runbook, What is not a conflict): the pages differ only in which driver-board pins and wires carry the left and right reel phases. Both pages, the ROM's T.18 reel test and the retained script agree that public 23/24 drive the left reel and 27/28 the right reel, so nothing a recreation consumes is in doubt. Structured wiring follows the PDF 128 circuit table, the game's own wiring table, and each output note states the PDF 155 reading.",
                          "source_refs":[REEL_TABLE_SRC,REEL_BOARD_SRC]},
                         {"id":"conflict.auxiliary-flipper-opto-fitment","path":"inputs[id=switch.fliptronic-116|switch.fliptronic-118].availability",
                          "description":"PDF 126 (printed 2-44) F6/public 116 J905-3 and F8/public 118 J905-5 are labelled Upper Right/Left Flipper Opto (NOT USED), with no fitted switch parts. PDF 157 (printed 3-25) assigns J905-3 Black-Yellow to right flipper opto and J905-5 Black-Blue to left flipper opto. Each is a separate public channel; these pins cannot be folded into primary 112/114. Neither the board list nor the keyboard-conditional upper-button synthesis in core.c establishes that the contacts were fitted. Upper flipper coils 33–35 and upper-left EOS 117 remain absent/unused as separately sourced. Resolution path: a photograph of an original cabinet flipper opto board, or a factory parts list for it, shows whether the second opto is fitted.",
                          "status":"ignored","rationale":"The answer cannot reach a recreation. The ROM takes a closure at 116 or 118 exactly as one at 112 or 114 and fires the same lower flipper, and the game has no upper flippers. A consumer that drives only the first input, or both together, plays the same game whether or not the second opto was fitted.",
                          "source_refs":[MANUAL_SRC,FLIPTRONIC_CONNECTOR_SRC,RUN["switch-edges-sweep"]]}]}
    who_dunnit_spatial.place(definition)
    # Factory location-drawing callouts promote the table placements they confirm.
    drawing_callouts.apply_to_definition(definition,load_json(CALLOUT_SEED),CALLOUT_SRC)
    return definition


BLOCKERS = [
    "The string of 26 general-illumination bulbs is not traced to a feed wire: 1.7, 1.8, 1.11, 3.5 and 3.6 (string 1), 2.1, 2.5, 2.6, 2.9, 2.10, 3.2 and 3.26 (string 2), 3.9 to 3.15 and 3.17 to 3.23 (string 3), where N.M is `gi.string-0N.candidate-M`. "
    "The bare board confirms every socket, but no photograph shows a feed wire at these bulbs or at one that their jumpers reach. Resolution path: a film or three pictures of the playfield during the ROM's T.6 test, which lights one string after the other, or an underside with the harness lifted off these sockets.",
    "Trough optos 31 to 35 stand where the undersides of four machines and the drawing of the opto board put them, but those pictures look in nearly the same direction, so two screws of the board can lie 0.036 and 0.032 off over the possible lenses alone, and 0.038 and 0.036 with a read error of one pixel. The limit is 0.03, and each picture was read once. Resolution path: one sharp picture of the trough's underside from clearly the left or the right, or the trough's own dimensions.",
    "The opto pair of switch 37 stands high at the left end of the made ramp. The cameras put it at the table's trigger, but it can lie 0.08 off with the readers' own points and 0.21 in the worst case, and the manual's leader ends 0.07 away. Resolution path: a flat picture from straight above a machine with the left ramp in view, or two sharp pictures from clearly different sides.",
]


def spatial_report(definition:dict[str,Any]) -> dict[str,Any]:
    devices=definition["inputs"]+definition["outputs"]
    placements=drawing_callouts.placements_of(definition)
    statuses={p["id"]:p["provenance"]["status"] for item in devices for p in item.get("spatial",{}).get("placements",[])}
    checked=who_dunnit_spatial.checked(placements,statuses)
    geometry=load_json(GEOMETRY_SEED)
    return {"format":"pinmame-spatial-blockers","version":1,"machine_id":MID,"status":"partial",
            "table_sha256":TABLE_SHA,"script_sha256":SCRIPT_SHA,"manual_sha256":MANUAL_SHA,
            "extraction_manifest_sha256":MANIFEST_SHA,"extraction_file_count":FILE_COUNT,
            "seeds":{path.relative_to(ROOT).as_posix():sha(path) for path in (SPATIAL_SEED,GI_SEED,GEOMETRY_SEED,CALLOUT_SEED,ROOT/who_dunnit_spatial.REGISTER_SEED,
                                                                             *(ROOT/seed for seed in who_dunnit_spatial.CAMERA_SEEDS.values()))},
            "geometry_register_sha256":geometry["terra_register_sha256"],"world_obj_sha256":geometry["world_obj_sha256"],
            "evidence_paths":{"table":f"vpx-sources/bally/who-dunnit-1995/{TABLE_NAME}",
                              "extracted":"vpx-sources/bally/who-dunnit-1995/extracted",
                              "extraction_manifest":"vpx-sources/bally/who-dunnit-1995/extracted.manifest.json",
                              "manual":f"manuals/by-machine/{MID}/ipdb-3685/{MANUAL_NAME}",
                              "geometry_review":"review-artifacts/bally.who-dunnit.1995/session-20260930/terra-geometry",
                              "photographs":f"review-artifacts/{load_json(ROOT/who_dunnit_spatial.REGISTER_SEED)['retained_artifacts']['directory']}"},
            "bounds":{"left":0,"top":0,"right":953,"bottom":2128},
            "transform":"x=object_x/953; y=object_y/2128; player view, rear y=0, apron y=1; table objects have at most six decimals and measured places three",
            "placement_count":len(placements),
            "observed_placements":sorted(name for name,status in statuses.items() if status!="validated"),
            "retired_placements":sorted(who_dunnit_spatial.RETIRED),
            "without_placements":[item["id"] for item in devices if item["availability"]=="used" and "spatial" not in item],
            "photo_register":checked["register"],"confirmed":checked["confirmed"],"openings":checked["openings"],
            "photo_cameras":checked["cameras"],"drawing_callouts":checked["drawings"]|{"not_checked":load_json(CALLOUT_SEED)["excluded_checks"]},"blockers":BLOCKERS}


def report_markdown(report:dict[str,Any]) -> str:
    register,drawings=report["photo_register"],report["drawing_callouts"]
    offsets=sorted(max(check["offset"] for check in item["checks"]) for item in report["confirmed"].values())
    lines=["# WHO dunnit (Bally, 1995) spatial review","",
           f"Status: partial. {len(report['observed_placements'])} of {report['placement_count']} placements stay `observed`; the others are validated.","",
           f"The geometry source is the retained table at SHA-256 `{TABLE_SHA}`, with the embedded script at `{SCRIPT_SHA}` and a {FILE_COUNT}-file extraction manifest `{MANIFEST_SHA}`. The manual is `{MANUAL_SHA}`. "
           f"Bounds: `left=0 top=0 right=953 bottom=2128`; {report['transform']}.","",
           "## How the places were checked","",
           "- **Frame.** The table's playfield picture is a rectified photograph of an original playfield that shows its holes. The table's edges are its bounds.",
           "- **Bare board and populated boards.** Photographs of a bare original board, of two populated playfields from above and of four wired undersides are fitted to the frame over artwork, inserts, holes and screws. "
           f"They confirm {len(offsets)} table places; the largest offset is {offsets[-1]}, within the limit of {register['limit']}. The page table below gives each fit.",
           f"- **Openings.** {len(report['openings'])} parts hang in or below an opening of the wood: the reels with their lamps, motors and optos, the three jets, the target banks and the trough feed. Each place lies in its opening or within {register['limit']} of its slot. "
           "It is a disclosed projection of the part.",
           "- **Cameras.** Seventeen photographs of assembled machines locate what stands above the wood, and five undersides what hangs below it. Four of the undersides, with controls along the front edge, locate the trough's opto boards.",
           f"- **Location drawings.** The callouts of PDF 125, 127 and 129 agree with {drawings['validated']} of the {drawings['checked']} placements they were compared with, within {drawings['limit']}. "
           f"The places that rest on the table and their own callout alone are {', '.join(f'`{name}`' for name in sorted(who_dunnit_spatial.CALLOUT_ONLY,key=lambda n:int(n.split('.')[1])))}. The three pages are one manual.","",
           "| Photograph | Controls | Largest residual | Largest leave-one-out |","| --- | ---: | ---: | ---: |"]
    for name,page in register["pages"].items():
        if page["controls"]:
            lines.append(f"| {name} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |")
    for where,title in (("above","above the wood"),("below","below the wood"),("trough","on the trough")):
        cameras=report["photo_cameras"][where]; moves=cameras["spreads"]["parts"]
        lines+=["",f"### Parts located {title}","",
                "| Part | x | y | Height | Photographs | Offset from the placement | "+photo_camera_stability.SPREAD_COLUMNS+" |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for name,part in cameras["parts"].items():
            lines.append(f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['photos']} | {cameras['placement_offsets'].get(name,'-')} | {moves[name]['worst']} | {moves[name]['mixed']} |")
        lines+=["",f"The limit is {cameras['limit']}. "+photo_camera_stability.describe_ranges(cameras["spreads"]["lenses"])]
    lines+=["",photo_camera_stability.describe_spreads(),"",
            "Heights are in table units above the wood. Letters after a part's name mark different sets of photographs. A part without an offset gave its own placement or is a control: a part of known place that shows how good the cameras are. "
            "Parts that can be farther off than the limit do not settle a placement.","",
            "## Decisions","",
            "- **Slingshots.** Each has two leaf switches, one behind each end of the rubber; the table's single wall between them was dropped.",
            "- **Subway opto 41, lift switch 74 and the two ramp coils.** The undersides show them; the table's objects stood up to 0.08 away and were dropped.",
            "- **Spot lamps 83 and 84.** An owner can aim them. Five and four pairs of photographs of different machines agree within 0.015 and 0.018; the right lamp's strict figure is 0.06 in one set of photographs.",
            "- **Flasher 14.** The bulb is inside the telephone, and the placement is the telephone. The drawing's leader ends on the bracket next to it.",
            "- **Trough coil 1 and plunger coil 2.** Both hang under the apron. Their placements show the effect: the feed opening and the ball in the shooter lane.",
            "- **Trough optos 31 to 35.** Four undersides show the two opto boards on the trough's side walls. The photographs give the boards' end and screws, and the manual's drawing of the board (printed 3-16) gives each opto between them. "
            "They stay `observed`: two screws can be farther off than the limit by either measure, and each picture was read once.",
            "- **Left lock-up.** Two production versions of the board exist. The table and seven machines have a round hole at y 0.568; a bare board and two undersides have a long keyhole whose round end lies near y 0.60. The placement follows the first.",
            "- **General illumination.** The table splits the bulbs between the strings at other places than the wiring; "
            "[the transcription](../../../evidence/excerpts/bally.who-dunnit.1995/gi-sockets-and-wires.md) gives the wires at every socket. The places of all bulbs are confirmed; a bulb without a traced string stays `observed`.",
            "- **Backbox branches** of the flashers and G.I. strings 4 and 5 have no playfield place.","",
            "## Placements that stay observed",""]
    lines+=[f"- `{name}`" for name in report["observed_placements"]]
    lines+=["","## Placements that the location drawings do not confirm",""]
    lines+=[f"- `{name}`: callout {item['label']} on {item['page']}"+(f", {max(item['control_offset'],item['callout_offset']):.3f} away" if "control_offset" in item else f", {item['reason']}")
            for name,item in drawings["not_validated"].items()]
    lines+=["","## Placements not compared with the location drawings",""]
    lines+=[f"- `{name}`: {reason}" for name,reason in drawings["not_checked"].items()]
    lines+=["","## Open items",""]+[f"- {item}" for item in report["blockers"]]
    return "\n".join(lines)+"\n"


def verify_opto_evidence(base: Path) -> None:
    """Bind both independently viewed native ROM frames to exact input actions.

    Host readback checks the injection only. The immutable DMD bytes, associated
    with each scenario/trace step, support ROM consumption and release; the raw-0
    LAST SW field remains and is not itself evidence of an active contact.
    """
    name,trace_sha,scenario_sha,*_=SOL_RUNTIME["optos"]
    trace_path=base/"traces"/f"{name}.json"
    scenario_path=base/"scenarios"/f"{name}.json"
    if sha(trace_path)!=trace_sha or sha(scenario_path)!=scenario_sha:
        raise RuntimeError("WHO dunnit opto scenario/trace hash mismatch")
    trace=load_json(trace_path); scenario=load_json(scenario_path)
    if (trace["failure"] is not None or trace["handle_mechanics"]!=0 or trace["game"]!="wd_12" or
        scenario["game"]!="wd_12" or trace["scenario"]["sha256"]!=scenario_sha or
        trace["scenario"]["action_count"]!=20 or len(scenario["actions"])!=20 or
        len(trace["steps"])!=20 or len(trace["snapshots"])!=21 or
        any(action["type"] in {"pulse_key","set_key"} for action in scenario["actions"])):
        raise RuntimeError("WHO dunnit opto diagnostic context mismatch")
    for address,states in OPTO_FRAMES.items():
        for state,(step,filename,digest) in states.items():
            label=f"Opto {address} raw {state}"
            expected={"type":"set_switch","switch":address,"state":state,"label":label,"settle_s":1.5}
            action=scenario["actions"][step-1]
            recorded=trace["steps"][step-1]
            snapshot=trace["snapshots"][step]
            if (action!=expected or any(recorded.get(key)!=value for key,value in expected.items()) or
                recorded.get("step")!=step or recorded.get("observed_state")!=state or snapshot["label"]!=label):
                raise RuntimeError(f"WHO dunnit opto causal action/trace mismatch: {address} raw {state}")
            events=[event for event in trace["events"] if event.get("event")=="switch" and event.get("step")==step]
            if (len(events)!=1 or events[0].get("number")!=address or events[0].get("state")!=state or
                events[0].get("observed_state")!=state or
                not trace["snapshots"][step-1]["time_s"]<=events[0]["time_s"]<=snapshot["time_s"]):
                raise RuntimeError(f"WHO dunnit opto causal switch event mismatch: {address} raw {state}")
            displays=[display for display in snapshot["displays"] if display["index"]==0]
            if len(displays)!=1:
                raise RuntimeError(f"WHO dunnit opto native display missing: {address} raw {state}")
            display=displays[0]
            # Recorded Windows paths are metadata; the configured portable root is authoritative.
            if (display["artifact"].replace("\\","/").rsplit("/",1)[-1]!=filename or
                any(display["layout"].get(key)!=value for key,value in {"width":128,"height":32,"depth":2,"type":14}.items())):
                raise RuntimeError(f"WHO dunnit opto causal native frame mismatch: {address} raw {state}")
            path=base/"dmd"/name/filename
            if sha(path)!=digest:
                raise RuntimeError(f"WHO dunnit ROM opto DMD frame mismatch: {address} raw {state}")
            data=path.read_bytes()
            header=b"P5\n128 32\n255\n"
            pixels=data[len(header):]
            if not data.startswith(header) or len(pixels)!=4096:
                raise RuntimeError(f"WHO dunnit opto native frame format mismatch: {filename}")
            # These retained native callbacks already contain eight-bit pixels
            # (0/254), despite depth-2 layout metadata. The harness stores them
            # unchanged; its 0..3 scaling branch is not used for these frames.
            if hashlib.sha256(pixels).hexdigest()!=display["pixel_sha256"]:
                raise RuntimeError(f"WHO dunnit opto ROM pixel/trace mismatch: {filename}")


def verify_core_checkout() -> None:
    checkout=resolve_working_root(ROOT,required=True)/"source-checkouts/pinmame"
    if not (checkout/"src/wpc").is_dir():
        raise RuntimeError(f"authoritative pinned WHO dunnit core checkout missing: {checkout}")
    # The checkout at PIN, or PIN exported from its history once the project pin moves on.
    core_root=pinmame_source_at(PIN,ROOT)
    for artifact,(_,digest,_) in CORE_ARTIFACTS.items():
        path=core_root/artifact
        if not path.is_file() or sha(path)!=digest:
            raise RuntimeError(f"authoritative pinned WHO dunnit core artifact missing or mismatch: {artifact}")


def verify_external() -> None:
    vpx_root=os.environ.get("PINMAME_VPX_SOURCES_ROOT")
    manual_root=os.environ.get("PINMAME_MANUALS_ROOT")
    review_root=os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
    if any((vpx_root,manual_root,review_root)):
        verify_core_checkout()
    if vpx_root:
        root=Path(vpx_root)/"bally/who-dunnit-1995"
        if sha(root/TABLE_NAME)!=TABLE_SHA or sha(root/"extracted/script.vbs")!=SCRIPT_SHA:
            raise RuntimeError("retained WHO dunnit table or script hash mismatch")
        manifest=load_json(root/"extracted.manifest.json")
        files=[]
        for path in sorted((root/"extracted").rglob("*"),key=lambda p:p.relative_to(root/"extracted").as_posix()):
            if path.is_file(): files.append({"path":path.relative_to(root/"extracted").as_posix(),"size":path.stat().st_size,"sha256":sha(path)})
        expected={"format":"pinmame-vpx-extraction-manifest","version":1,"files":files}
        if canonical_bytes(manifest)!=canonical_bytes(expected) or len(files)!=FILE_COUNT or sum(f["size"] for f in files)!=TOTAL_BYTES or hashlib.sha256(canonical_bytes(expected)).hexdigest()!=MANIFEST_SHA:
            raise RuntimeError("retained WHO dunnit extraction manifest mismatch")
        for item in load_json(SPATIAL_SEED)["candidates"]:
            source=load_json(root/"extracted/gameitems"/item["file"])
            obj=next(iter(source.values()))
            center=obj.get("center") or obj.get("position") or obj.get("center_position")
            if obj.get("name")!=item["object"] or round(center["x"]/953,6)!=item["x"] or round(center["y"]/2128,6)!=item["y"]:
                raise RuntimeError(f"VPX object centre drift: {item['file']}")
        for item in load_json(GI_SEED)["candidates"]:
            source=load_json(root/"extracted/gameitems"/item["file"])
            obj=source["Light"]
            center=obj["center"]
            if obj.get("name")!=item["object"] or not obj.get("show_bulb_mesh") or round(center["x"]/953,6)!=item["x"] or round(center["y"]/2128,6)!=item["y"]:
                raise RuntimeError(f"VPX G.I. candidate drift: {item['file']}")
        for item in load_json(GEOMETRY_SEED)["candidates"]:
            path=root/item["source_file"]
            if sha(path)!=item["source_sha256"]:
                raise RuntimeError(f"VPX geometry source drift: {item['source_file']}")
    if manual_root:
        path=Path(manual_root)/"by-machine"/MID/"ipdb-3685"/MANUAL_NAME
        if sha(path)!=MANUAL_SHA: raise RuntimeError("retained WHO dunnit manual hash mismatch")
    if review_root:
        geometry_dir=Path(review_root)/MID/"session-20260930/terra-geometry"
        geometry_seed=load_json(GEOMETRY_SEED)
        if (sha(geometry_dir/"geometry-candidates.json")!=geometry_seed["terra_register_sha256"] or
            sha(geometry_dir/"fit.json")!="532d5d824bd60c54695a71b04733b0ed2f3d0fde7dd7729ca34a05ec85e9f38e" or
            sha(geometry_dir/"exports/vpu-world"/f"{TABLE_NAME[:-4]}.obj")!=geometry_seed["world_obj_sha256"]):
            raise RuntimeError("retained WHO dunnit geometry register, fit or world OBJ mismatch")
        original=load_json(geometry_dir/"geometry-candidates.json")
        measured=[{"id":c["id"],"device_id":c["subject"]["device_id"],"raw_vpu":c["raw_vpu"],
                   "normalized_playfield":c["normalized_playfield"],"source_file":c["vpx_source"]["file"],
                   "source_sha256":c["vpx_source"]["sha256"],"center_definition":c["center_definition"],
                   "projection_class":c["projection"]["class"],
                   "uncertainty_radius_vpu":c["uncertainty"]["radial_vpu"]}
                  for c in original["candidates"]]
        if measured!=geometry_seed["candidates"]:
            raise RuntimeError("reviewed WHO dunnit geometry candidates differ from pinned measurements")
        runtime=Path(review_root)/MID/"session-20260930/terra-runtime"
        if sha(runtime/"traces/06-switch-edges-115-112-114.json")!=RUNTIME_SHA or sha(runtime/"scenarios/06-switch-edges-115-112-114.json")!=SCENARIO_SHA:
            raise RuntimeError("retained WHO dunnit causal runtime evidence mismatch")
        frames={"010-f5-spinner-asserted-at-source-predicted-rom-level-1-display-0.pgm":"6400cb84f576c088cbfca5f31850156a98f87e65d8c25983aa1fa989b3eeae53",
                "012-f2-lower-right-flipper-cabinet-asserted-at-source-predicted-rom-level-1-display-0.pgm":"f1f97456c9b58797fb19e340207b02b977af29df48e0e5d551bc422ac0fb30dd",
                "014-f4-lower-left-flipper-cabinet-asserted-at-source-predicted-rom-level-1-display-0.pgm":"d41fd568e649d1271263ebd5cc85f7ad448edadb70981d35aa694c7649eb1f21"}
        for name,digest in frames.items():
            if sha(runtime/"dmd/06-switch-edges-115-112-114"/name)!=digest:
                raise RuntimeError(f"retained WHO dunnit DMD evidence mismatch: {name}")
        sol_runtime=Path(review_root)/MID/"session-20260930/sol-runtime"
        for key,(name,trace_sha,scenario_sha,frame,frame_sha,_) in SOL_RUNTIME.items():
            trace=sol_runtime/"traces"/f"{name}.json"
            scenario=sol_runtime/"scenarios"/f"{name}.json"
            if sha(trace)!=trace_sha or sha(scenario)!=scenario_sha or sha(sol_runtime/"dmd"/name/frame)!=frame_sha:
                raise RuntimeError(f"retained WHO dunnit ROM diagnostic evidence mismatch: {key}")
            result=load_json(trace)
            if result["failure"] is not None or result["handle_mechanics"]!=0:
                raise RuntimeError(f"WHO dunnit ROM diagnostic failed or enabled simulation: {key}")
        verify_opto_evidence(sol_runtime)
        summaries=who_dunnit_runtime.build_all(Path(review_root))
        for name,summary in summaries.items():
            if (who_dunnit_runtime.RUNTIME_ROOT/name).read_bytes()!=who_dunnit_runtime.document_bytes(summary):
                raise RuntimeError(f"WHO dunnit runtime summary drift: {name}")
        who_dunnit_spatial.verify_retained()
    drawing_callouts.verify_retained(load_json(CALLOUT_SEED),ROOT,Path(manual_root) if manual_root else None,
                                     Path(review_root) if review_root else None)


def check() -> None:
    if READY.exists():raise RuntimeError("stale WHO dunnit author-ready record")
    definition=build(); report=spatial_report(definition)
    for path,content in ((PARTIAL,canonical_bytes(definition)),(SEED,canonical_bytes(definition)),
                         (REPORT,canonical_bytes(report)),(REPORT_MD,report_markdown(report).encode("utf-8")),
                         (KNOWLEDGE,KNOWLEDGE_SEED.read_bytes())):
        if not path.is_file() or path.read_bytes()!=content:raise RuntimeError(f"WHO dunnit deterministic artifact drift: {path}")
    verify_external()


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--regenerate",action="store_true")
    args=parser.parse_args()
    if args.check:
        check()
        configured=[name for name in ("PINMAME_VPX_SOURCES_ROOT","PINMAME_MANUALS_ROOT","PINMAME_REVIEW_ARTIFACTS_ROOT") if os.environ.get(name)]
        print("WHO dunnit portable artifacts match; "+
              ("configured external evidence checked: "+", ".join(configured) if configured else "no external evidence roots configured"))
    else:
        if READY.exists():raise RuntimeError("refusing to overwrite an author-ready WHO dunnit artifact")
        definition=build();report=spatial_report(definition)
        verify_external()
        write_json(PARTIAL,definition);write_json(SEED,definition);write_json(REPORT,report);write_text(REPORT_MD,report_markdown(report))
        KNOWLEDGE.write_bytes(KNOWLEDGE_SEED.read_bytes())


if __name__=="__main__":main()

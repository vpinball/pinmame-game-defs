"""Reproduce the evidence-bounded SlugFest first-model definition and spatial report.

No external source is needed for ordinary regeneration. Optional evidence roots verify
the retained bytes and every spatial seed against the extraction, the photographs and the
raw runs, rather than silently substituting another source. Positions that only one
source supports stay observed and keep the record partial.
"""
from __future__ import annotations

import argparse
import hashlib
from functools import lru_cache
import os
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text
from build_external_evidence_manifest import check_manifest
import build_slugfest_runtime_evidence as mechanism_runs
from playfield_register import extrapolation_figures
import slugfest_spatial as spatial

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.slugfest-l-1.1991"
SLUG = "slugfest-l-1-1991"
MACHINE_PATH = ROOT / "machines/partial/williams" / f"{SLUG}.json"
AUTHOR_READY_PATH = ROOT / "machines/author-ready/williams" / f"{SLUG}.json"
KNOWLEDGE_PATH = ROOT / "knowledge/williams" / f"{SLUG}.md"
KNOWLEDGE_SEED_PATH = ROOT / "tools/seeds/williams" / f"{SLUG}-knowledge.md"
SPATIAL_SEED_PATH = ROOT / "tools/seeds/williams" / f"{SLUG}-spatial.json"
SEED_ROOT = ROOT
REPORT_PATH = ROOT / "reports/spatial/williams" / f"{SLUG}.json"
REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/williams" / f"{SLUG}.md"
EXCERPT_ROOT = ROOT / "evidence/excerpts" / MACHINE_ID
PINMAME_REVISION = "97aa922bf8e4b6970126192ec1ac1fb0305a4f62"
TABLE_SHA256 = "c75825c0c39fcd89cc9d6c7c60d18fe3257e2c0a07a6321f43306c6d8e244424"
SCRIPT_SHA256 = "162f1067a1c0c1f72509b69cde2dc9381f26ccb425f56830e1c8792041fa1f25"
MANUAL_SHA256 = "94d1bce9eaca3dd1b8df72d66050edba3310afdffd86a2a8927ceffb86b9820a"
SUPPLEMENT_SHA256 = "64dbb47a7ce3eb7c0eb1443b4f0b9961aa40bb702c7cbb89889c514990877317"
AMENDMENTS_SHA256 = "7e5b90120972347269668f4f0aa70c1888e626ce00a329e76c25724565fd82b5"
COMPONENT_PAGE_SHA256 = "e11140e99bfface48af380fadfbbbf1de48c08661a4f8c375962493b2d533cdb"
EXTRACTION_MANIFEST_SHA256 = "3e31614714de9b6d84f5817b5188c73ae1536f4165015f98329f12eda0c91730"
EXTRACTION_FILE_COUNT = 3636
EXTRACTION_TOTAL_BYTES = 741886310
TABLE_NAME = "SlugFest (Williams 1991) v1.2.vpx"
MANUAL_NAME = "Williams_1991_SlugFest_First_Model_Operations_Manual_April_1991_with_paginated_schematics.pdf"
SUPPLEMENT_NAME = "Williams_1991_SlugFest_First_Model_Parts_Catalog_Supplement_16_9190_B_selected_pages.pdf"
AMENDMENTS_NAME = "Williams_1991_SlugFest_Manual_Amendments_1_through_4_undated.pdf"
SWITCH = "pinmame.input.switch"
DIP = "pinmame.input.dip"
SOLENOID = "pinmame.output.solenoid"
LAMP = "pinmame.output.lamp"
GI = "pinmame.output.gi"
CATALOG = "pinmame.catalog.97aa922bf8e4"
CORE = "pinmame.core.97aa922bf8e4"
MANUAL = "manual.williams.slugfest.1991"
SUPPLEMENT = "manual.williams.slugfest.parts-supplement"
AMENDMENTS = "bulletin.williams.slugfest.amendments"
COMPONENTS = "manual.williams.red-parts.microswitches"
IDENTITY = "identity.williams.slugfest.first-model"
VPX_SCRIPT = "vpx-script.slugfest-v1-2"
VPX_TABLE = "vpx-table.slugfest-v1-2"
EXTRACTION = "vpx-extraction.slugfest-v1-2"
RUNTIME = "runtime.slugfest.sf-l1.switch-edges"
RUNTIME_PATH = ROOT / "evidence/runtime/wpc-alpha/slugfest-switch-edges.json"
MECHANISMS = "runtime.slugfest.sf-l1.mechanisms"
MECHANISM_PATH = mechanism_runs.OUTPUT_PATH
PHOTOS = "photos.slugfest.pinside"
UNDERSIDE_C = "photo.slugfest.ipdb-27255"
REGISTER = "photo-register.slugfest"
CAMERAS = "photo-cameras.slugfest"
CURRENT_REVISION = mechanism_runs.REVISION
# The parts below the board, by their names in the camera seed.
BELOW_BOARD = {
    (SWITCH, 51): "rear-switch", (SWITCH, 52): "front-switch", (SWITCH, 54): "pitch-opto", (SWITCH, 55): "ramp-opto",
    (SWITCH, 56): "tilt-front", (SWITCH, 57): "tilt-side", (SOLENOID, 1): "bat-coil", (SOLENOID, 2): "magnet",
    (SOLENOID, 21): "ramp-motor", (SOLENOID, 22): "pitch-motor", (SOLENOID, 23): "pitch-motor", (SOLENOID, 24): "pitch-motor",
}
ACQUIRED_AT = "2026-10-21T20:56:49Z"
DRAWING_CROPS = {
    "playfield-inserts": (101, "0.5,0.11,0.92,0.64", "embedded image xref 714, 1832px across 6.11in", 150, "grayscale, 536x875 WebP quality 60, PyMuPDF 1.26.3"),
    "target-board": (86, "0.1,0.1,0.96,0.48", "embedded image xref 602, 1968px across 6.56in", 170, "grayscale, 1244x711 WebP quality 55, PyMuPDF 1.26.3"),
    "inside-light-panel": (90, "0.09,0.13,0.91,0.52", "embedded image xref 632, 1832px across 6.11in", 150, "grayscale, 1047x644 WebP quality 60, PyMuPDF 1.26.3"),
    "pitcher-topology": (79, "0.31,0.08,0.94,0.9", "embedded image xref 549, 1275px across 8.50in", 150, "grayscale, rotated 270 degrees counter-clockwise, 1353x804 WebP quality 75"),
    "ramp-cam": (80, "0.09,0.11,0.91,0.45", "embedded image xref 556, 1275px across 8.50in", 150, "grayscale, 1047x562 WebP quality 80"),
    "bat-linkage": (81, "0.19,0.13,0.91,0.54", "embedded image xref 566, 1960px across 6.53in", 300, "grayscale, 1837x1353 WebP quality 80"),
    "pitch-speed-routing": (106, "0.38,0.06,0.91,0.92", "embedded image xref 753, 1275px across 8.50in", 150, "grayscale, rotated 270 degrees counter-clockwise, 1419x677 WebP quality 80"),
    "game-enable-relay": (118, "0.55,0.53,0.95,0.69", "embedded image xref 802, 8800px across 22.00in", 400, "grayscale, 3520x1091 WebP quality 80"),
}
MATRIX = tuple(column * 10 + row for column in range(1, 9) for row in range(1, 9))
MASKED_SWITCHES = frozenset((54, 55, 61, 62, 63))

# The center/right-of-center transposition in the locations list is settled by
# its own drawing, the matrix and the actual seven script handlers.
SWITCHES = {
    21: ("Slam Tilt", "27-1066", "tilt"),
    22: ("Coin Door Closed", "A-8630", "leaf"),
    23: ("Dispenser Prize", "A-14316", "opto"),
    24: ("Always Closed", "A-8630", "other"),
    25: ("Steal Base / Run", "20-9663-C-2", "button"),
    26: ("Bat Button", "20-9663-B-1", "button"),
    27: ("Dispenser Low", "5647-12693-01", "microswitch"),
    28: ("Dispenser Unjammed Button", "5641-09312-00", "button"),
    31: ("Pinch Hit", "20-9663-C-1", "button"),
    32: ("Fast Ball Pitch", "20-9663-A-6", "button"),
    33: ("Changeup Pitch", "20-9663-A-4", "button"),
    34: ("Curve Pitch", "20-9663-A-5", "button"),
    35: ("Screw Ball Pitch", "20-9663-A-3", "button"),
    36: ("Throw Out Runner / Boo", "20-9663-C-3", "button"),
    37: ("Start Player 1", "20-9663-A-1", "button"),
    38: ("Start Player 2", "20-9663-A-2", "button"),
    41: ("Left Target Panel", "A-14697", "leaf"),
    42: ("Target Panel 2 Left", "A-14697", "leaf"),
    43: ("Target Panel 3 Left", "A-14697", "leaf"),
    44: ("Center Target Panel", "A-14697", "leaf"),
    45: ("Target Panel 3 Right", "A-14697", "leaf"),
    46: ("Target Panel 2 Right", "A-14697", "leaf"),
    47: ("Right Target Panel", "A-14697", "leaf"),
    51: ("Back Row Trough", "5647-12133-08", "microswitch"),
    52: ("Strike Trough", "5647-12133-08", "microswitch"),
    54: ("Pitch Home", "14-7959", "opto"),
    55: ("Ramp Timing Opto", "A-14693", "opto"),
    56: ("Playfield Tilt 1", "SW-1A-117", "tilt"),
    57: ("Playfield Tilt 2", "SW-1A-117", "tilt"),
    61: ("Left Grandstand Return", "A-14447", "opto"),
    62: ("Middle Grandstand Return", "A-14447", "opto"),
    63: ("Right Grandstand Return", "A-14447", "opto"),
}
CABINET_SWITCHES = frozenset((21, 22, 23, 25, 26, 27, 28, *range(31, 39)))
LAMP_NAMES = {
    11: "Left Bleacher Home Run", 21: "Middle Bleacher Home Run", 31: "Right Bleacher Home Run",
    12: "Out Top Left", 13: "Out Top 2 Left", 14: "Out Top 3 Left", 15: "Out Top Center",
    16: "Out Top 3 Right", 17: "Out Top 2 Right", 18: "Out Top Right",
    22: "Single Middle Left", 23: "Double Middle 2 Left", 24: "Single Middle 3 Left", 25: "Sacrifice Middle Center",
    26: "Single Middle 2 Right", 27: "Double Middle 1 Right", 28: "Single Middle Right",
    32: "Double Bottom Left", 33: "Single Bottom 2 Left", 34: "Triple Bottom 3 Left", 35: "Home Run Bottom Center",
    36: "Triple Bottom 2 Right", 37: "Single Bottom 1 Right", 38: "Double Bottom Right",
    81: "Pinch Hit", 82: "Bat Ready", 83: "Steal Base", 84: "Throw Out Runner", 85: "Player 1 Start", 86: "Player 2 Start",
}
for _column, _first in ((4, 32), (5, 24), (6, 16), (7, 8)):
    for _row in range(1, 9):
        # The four bases are runner #25 (48), #17 (58), #1 (68), #9 (78).
        LAMP_NAMES[_column * 10 + _row] = f"Runner #{_first - _row + 1}"
LAMP_NAMES[68] = "Runner #1 (Home)"
LAMP_NAMES[78] = "Runner #9 (First Base)"
LAMP_NAMES[48] = "Runner #25 (Third Base)"
LAMP_NAMES[58] = "Runner #17 (Second Base)"

# function, physical kind, drive wire, power wire, connector, transistor, part.
SOLENOIDS = {
    1: ("Baseball Bat", "coil", "VIO-BRN", "VIO-YEL", "J130-1", "Q82", "A-14499"),
    2: ("Pitch Magnet", "magnet", "VIO-RED", "VIO-YEL", "J130-2", "Q80", "B-20-9608"),
    7: ("Knocker", "coil", "VIO-BLK", "VIO-YEL", "J130-8", "Q68", "AE-23-800"),
    17: ("Left Bleacher Home Run Flasher", "flasher", "BLK-BRN", "RED-WHT", "J125-1", "Q42", "806"),
    18: ("Center Bleacher Home Run Flasher", "flasher", "BLK-RED", "RED-WHT", "J126-2", "Q40", "806"),
    19: ("Right Bleacher Home Run Flasher", "flasher", "BLK-ORN", "RED-WHT", "J126-3", "Q38", "806"),
    20: ("Left Ramp Flasher", "flasher", "BLK-YEL", "RED-WHT", "J126-4", "Q36", "912"),
    21: ("Center Ramp Motor", "motor", "BLU-GRN", "VIO-ORN", "J126-6", "Q28", "14-7960"),
    22: ("Pitch Motor Fast Drive", "motor", "BLU-BLK", "VIO-ORN", "J126-7", "Q30", "14-7959"),
    23: ("Pitch Motor Medium Drive", "motor", "BLU-VIO", "VIO-ORN", "J126-8", "Q34", "14-7959"),
    24: ("Pitch Motor Slow Drive", "motor", "BLU-GRY", "VIO-ORN", "J126-9", "Q32", "14-7959"),
    25: ("Center Ramp Flasher", "flasher", "BLU-BRN", "RED-WHT", "J122-1", "Q26", "912"),
    26: ("Right Ramp Flasher", "flasher", "BLU-RED", "RED-WHT", "J122-2", "Q24", "912"),
    27: ("Card Dispenser Motor", "motor", "BLU-ORN", "VIO-ORN", "J122-3", "Q22", "14-7962"),
    28: ("Dispenser Low Lamp", "lamp", "BLU-YEL", "VIO-ORN", "J122-4", "Q20", "20-9679"),
}
UNUSED_SOLENOID_WIRING = {
    3: ("VIO-ORN", "J130-4", "Q78"), 4: ("VIO-YEL", "J130-5", "Q76"),
    5: ("VIO-GRN", "J130-6", "Q64"), 6: ("VIO-BLU", "J130-7", "Q66"),
    8: ("VIO-GRY", "J130-9", "Q70"), 9: ("BRN-BLK", "J127-1", "Q58"),
    10: ("BRN-RED", "J127-3", "Q56"), 11: ("BRN-ORN", "J127-4", "Q54"),
    12: ("BRN-YEL", "J127-5", "Q52"), 13: ("BRN-GRN", "J127-6", "Q50"),
    14: ("BRN-BLU", "J127-7", "Q48"), 15: ("BRN-VIO", "J127-8", "Q46"),
    16: ("BRN-GRY", "J127-9", "Q44"),
}
GI_DATA = (
    ("Infield Top", "WHT-BRN", "BRN", "J121-7", "Q18"),
    ("Backbox", "WHT-ORN", "ORN", "J120-8", "Q10"),
    ("Pitch Lamps", "WHT-YEL", "YEL", "J120-9", "Q14"),
    ("Outfield", "WHT-GRN", "GRN", "J121-10", "Q16"),
    ("Infield Bottom", "WHT-VIO", "VIO", "J120-11", "Q12"),
)

_CONFIRMED = " Its position comes from cameras fitted to the wired undersides of {} machines, which agree within the limit."
_BRACKET = " The position is the opening of the home run bracket on the factory drawing of the target board, laid on the table's seven target contacts. One picture of the opto board does not confirm it, so it stays observed."
POSITION_NOTES = {
    51: " It lies just behind the rear row of inserts, where no control surrounds it, so the position that the undersides of three machines give stays observed.",
    52: _CONFIRMED.format("three"), 54: _CONFIRMED.format("three"),
    55: " Two undersides show it, and its position moves by more than the limit of 0.03 with the lens, so it stays observed.",
    56: _CONFIRMED.format("three") + " Of the two tilt switches it is the one near the front edge; the location drawing prints 56 there and 57 at the left side.",
    57: _CONFIRMED.format("two") + " Of the two tilt switches it is the one at the left side, where the location drawing prints 57.",
    61: _BRACKET, 62: _BRACKET, 63: _BRACKET,
}
PITCH_CIRCUITS = {
    22: "The ROM runs 22 alone for a fast ball.",
    23: "The ROM runs 23 alone for a screw ball and together with 24 for a curve.",
    24: "The ROM runs 24 alone for a changeup and together with 23 for a curve.",
}
_FLASH = "A #912 bulb in a bracket screwed to the underside of the playfield, lying over the HIT THE HECKLER window. "
_ONE_PICTURE = " One picture of one machine gives the position. The undersides of three others hide the socket behind brackets and the ramp's rail, so it stays observed."
FLASH_LAMP_NOTES = {
    20: _FLASH + "Placed at the socket, because that bracket carries no bulb in the picture." + _ONE_PICTURE,
    25: _FLASH + "Placed at the bulb." + _ONE_PICTURE,
    26: _FLASH + "Placed at the bulb; the rail covers its socket." + _ONE_PICTURE,
}
_PANEL = ("Lamp board A-14589 of the inside light panel A-14611 carries sixteen lamps in two rows of eight. The manual lists that panel with the cabinet and draws it in front of the playfield's front edge. "
          "The ROM names the two strings Infield Top and Infield Bottom, and an owner saw the lower row dark while the upper one worked. ")
# location, quantity, note
GI_FITMENT = {
    0: ("Cabinet, upper row of the inside light panel", 8, _PANEL + "The ROM prints J120-7 and J121-7 for this string; the manual's table gives J121-7."),
    1: ("Backbox", None, "The manual gives neither a number nor a drawing of the backbox lamps. The ROM prints J120-8 and J121-8; the manual's table gives J120-8."),
    2: ("Control panel", 4, "PDF 97/2-37 lists four #555 pitch-control GI lamps A-D at the pitch buttons. The ROM prints J120-9 and J121-9; the manual's table gives J120-9."),
    3: ("Raised target board behind the playfield's rear edge", 12, "Two lamps, one behind the other, in each of the six gaps between the seven targets of A-14150: a socket and bulb assembly A-12887 and a single lamp and diode assembly A-12224-1. "
        "The sockets are placed by laying that drawing on the table's seven target contacts; no second source confirms them, so they stay observed. "
        "The manual's table prints J121-11, which both headers give to Infield Bottom. The ROM prints J120-10 and J121-10 for this string, so the record uses pin 10 of the header that the manual names."),
    4: ("Cabinet, lower row of the inside light panel", 8, _PANEL + "The ROM prints J120-11 and J121-11; the manual's table gives J120-11."),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def provenance(*sources: str, status: str = "validated") -> dict:
    return {"status": status, "source_refs": list(sources)}


def na(reason: str, *sources: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": provenance(*sources)}


def device_id(group: str, address: int) -> str:
    return f"{group.rsplit('.', 1)[-1]}.{address}"


def aliases(address: int) -> list[dict]:
    return [{"namespace": "pinmame.numeric", "value": str(address)},
            {"namespace": "manual.address", "value": str(address)}]


def seed() -> dict:
    value = load_json(SPATIAL_SEED_PATH)
    if (value["table_sha256"], value["script_sha256"], value["manifest_sha256"]) != (
        TABLE_SHA256, SCRIPT_SHA256, EXTRACTION_MANIFEST_SHA256
    ):
        raise ValueError("spatial seed does not identify the pinned table extraction")
    if value["bounds"] != {"left": 0, "top": 0, "right": 1100, "bottom": 2000}:
        raise ValueError("spatial bounds drift")
    expected = {(LAMP, n) for n in LAMP_NAMES if n < 80 and n not in (11, 21, 31)}
    expected |= {(SWITCH, n) for n in range(41, 48)} | {(SOLENOID, n) for n in (20, 25, 26)}
    actual = {(row["group"], row["address"]) for row in value["placements"]}
    if actual != expected or len(actual) != len(value["placements"]):
        raise ValueError("spatial seed has missing, duplicate or unexpected device bindings")
    for row in value["placements"]:
        if (row["x"], row["y"]) != (round(row["raw_x"] / 1100, 6), round(row["raw_y"] / 2000, 6)):
            raise ValueError("spatial normalization drift")
        if not 0 <= row["x"] <= 1 or not 0 <= row["y"] <= 1:
            raise ValueError("spatial seed contains an out-of-range placement")
    return value


def extrapolated(data: dict) -> str:
    return f"{extrapolation_figures(data)}; the two pictures differ by {data['disagreement']}"


@lru_cache(maxsize=1)
def beyond_controls() -> dict[int, str]:
    """The lamps measured beyond the controls, with the figures that allow it."""
    positions = spatial.evaluate(load_json(SEED_ROOT / spatial.REGISTER))["positions"]
    return {int(name[5:]): extrapolated(item["extrapolation"]) for name, item in positions.items() if "extrapolation" in item}


@lru_cache(maxsize=1)
def measured() -> dict[tuple[str, int], list[dict]]:
    """Every measured position, with what supports it: a list of placements per public address."""
    register, cameras = load_json(SEED_ROOT / spatial.REGISTER), load_json(SEED_ROOT / spatial.CAMERAS)
    result = spatial.evaluate(register)
    found: dict[tuple[str, int], list[dict]] = {}

    def place(key: tuple[str, int], ident: str, role: str, point: tuple[float, float], status: str, *refs: str) -> None:
        found.setdefault(key, []).append({"id": f"placement.{ident}", "role": role, "space": "playfield", "x": point[0], "y": point[1],
                                          "provenance": provenance(*refs, status=status)})

    for name, item in result["positions"].items():
        address = int(name[5:])
        place((LAMP, address), f"lamp-{address}", "emitter", (item["x"], item["y"]), "validated", REGISTER, PHOTOS, MANUAL)
    parts = spatial.below_board(cameras, spatial.camera_objects(register, result))
    for (group, address), name in BELOW_BOARD.items():
        part = parts[name]
        place((group, address), f"{'switch' if group == SWITCH else 'solenoid'}-{address}", "sensor" if group == SWITCH else "effect",
              (part["x"], part["y"]), "validated" if part["confirmed"] else "observed", CAMERAS, PHOTOS, UNDERSIDE_C)
    for name, point in spatial.flash_lamps(register, result).items():
        address = int(name.split(".")[1])
        place((SOLENOID, address), f"solenoid-{address}", "emitter", point, "observed", REGISTER, PHOTOS)
    contacts = {row["address"]: (row["x"], row["y"]) for row in seed()["placements"] if row["group"] == SWITCH}
    board = spatial.target_board(register, contacts)
    for address, point in zip((61, 62, 63), board["optos"]):
        place((SWITCH, address), f"switch-{address}", "sensor", point, "observed", REGISTER, MANUAL, VPX_TABLE)
    for index, point in enumerate(board["sockets"]):
        place((GI, 3), f"gi-3-{index // 2 + 1}-{('rear', 'front')[index % 2]}", "emitter", point, "observed", REGISTER, MANUAL, VPX_TABLE)
    return found


def located(placements: list[dict]) -> dict:
    statuses = {placement["provenance"]["status"] for placement in placements}
    return {"status": "validated" if statuses == {"validated"} else "observed", "placements": placements}


def target_contact(row: dict) -> dict:
    return located([{"id": f"placement.{row['object'].lower()}", "role": "sensor", "space": "playfield", "x": row["x"], "y": row["y"],
                     "provenance": provenance(VPX_TABLE, VPX_SCRIPT, MANUAL, status="observed")}])


def excerpt(name: str, locator: str, *, image: str | None = None, derivation: str | None = None) -> dict:
    path = EXCERPT_ROOT / name
    value = {"id": f"excerpt.slugfest.{path.stem}", "locator": locator,
             "path": path.relative_to(ROOT).as_posix(), "sha256": sha256(path),
             "method": "mixed", "transcribed_by": "Curator; rendered source visually checked", "reviewed": True}
    if image:
        image_path = EXCERPT_ROOT / image
        value.update(image=image_path.relative_to(ROOT).as_posix(), image_sha256=sha256(image_path), image_derivation=derivation)
    return value


def sources() -> list[dict]:
    copyright_notice = "Copyright Williams Electronics Games, Inc.; NOASSERTION (research copy; original PDF not redistributed)"
    manual_common = {"kind": "manual", "license": copyright_notice, "attribution": "Williams Electronics Games, Inc.; original scan hosted by IPDB"}
    common_excerpt = excerpt("runtime-and-source.md", "bowlgames.c:477-502; wpc.c; core.c; retained script exact line ranges in transcription")
    result = [
        {"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION,
         "locator": "PinmameGetGames: sf_l1 and sf_d1; src/wpc/driver.c", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
        {"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{PINMAME_REVISION}/src/wpc/bowlgames.c",
         "revision": PINMAME_REVISION, "sha256": "ca2339f2806c95061b22a5be44314ded4874f78f54e9e129064c0f851d17ef9f",
         "locator": "bowlgames.c:477-502 sfGameData, ROMs and driver declarations; wpc.c:97-99,506-530,642-660; core.c:1778-1855,2249-2350",
         "license": "BSD-3-Clause", "attribution": "PinMAME contributors", "excerpts": [common_excerpt]},
        {**manual_common, "id": MANUAL, "uri": f"https://www.ipdb.org/files/3281/{MANUAL_NAME}", "sha256": MANUAL_SHA256,
         "original_filename": MANUAL_NAME, "source_id": "ipdb:3281", "acquired_at": "2026-10-21T20:56:16.025333Z", "revision": "April 1991 / manual 16-60001-101", "locator": "Verified machine page https://www.ipdb.org/machine.cgi?id=3281; exact PDF and printed page locators in excerpts",
         "excerpts": [excerpt("manual-io.md", "PDF 96-101 / printed 2-36-2-41, complete matrix/location/driver regions"),
                      excerpt("power-driver-assembly.md", "PDF 12 / printed 1-2 board fitment; PDF 72 / printed 2-12 complete A-12697-1 parts table"),
                      excerpt("manual-mechanisms.md", "PDF 7,14-16,19-20,47-48,56-58,79-90; printed A,1-4-1-10,1-37-1-38,1-46-1-48,2-19-2-30"),
                      excerpt("parts-by-location.md", "PDF 62 / printed 2-2, complete page")]},
        {**manual_common, "id": SUPPLEMENT, "uri": f"https://www.ipdb.org/files/3281/{SUPPLEMENT_NAME}", "sha256": SUPPLEMENT_SHA256,
         "original_filename": SUPPLEMENT_NAME, "source_id": "ipdb:3281", "acquired_at": "2026-10-21T20:56:15.779878Z", "revision": "16-9190-B selected pages", "locator": "https://www.ipdb.org/machine.cgi?id=3281; PDF 7,11-15 / printed 11-1,11-17,11-22-11-23b",
         "excerpts": [excerpt("identity-and-amendments.md", "Supplement PDF 7,11-15; physical models and dispenser changes")]},
        {**manual_common, "id": AMENDMENTS, "kind": "service_bulletin", "uri": f"https://www.ipdb.org/files/3281/{AMENDMENTS_NAME}", "sha256": AMENDMENTS_SHA256,
         "original_filename": AMENDMENTS_NAME, "source_id": "ipdb:3281", "acquired_at": "2026-10-21T20:56:15.438897Z", "revision": "16-60001-AMD through AMD-4, undated", "locator": "https://www.ipdb.org/machine.cgi?id=3281; PDF 1,3-5,7",
         "excerpts": [excerpt("identity-and-amendments.md", "Amendments 1-4, all nonblank pages")]},
        {"id": COMPONENTS, "kind": "manual", "uri": "https://www.planetarypinball.com/reference/partsmanuals/WMS_Parts_Red_16-9190-B/files/assets/mobile/page0564_i2.jpg",
         "sha256": COMPONENT_PAGE_SHA256, "original_filename": "page0564_i2.jpg", "revision": "Williams Red Parts Catalog 16-9190-B",
         "acquired_at": "2026-10-21T21:36:46.275851Z", "locator": "Printed 6-12 / digital page 564; publisher's original page image. Component construction only; SlugFest fitment from its own operations manual PDF 99.",
         "license": "Copyright Williams Electronics Games, Inc.; NOASSERTION (research copy; original page image not redistributed)",
         "attribution": "Williams Electronics Games, Inc.; digital catalog hosted by Planetary Pinball",
         "excerpts": [excerpt("component-microswitches.md", "Printed 6-12, complete two Micro Switches and Associated Assemblies tables")]},
        {"id": IDENTITY, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=3281", "revision": "2026-10-21",
         "sha256": "8a1ea904996d3a93a6a9752d7d2780316bfb6cbb2dbc9732d73d7dc68efc3004", "source_id": "ipdb:3281",
         "locator": "Verified first-model page; SHA256 identifies retained DOM snapshot ipdb-3281-page.json; related snapshots 5949=59d6444e631fa66aa6c2efe62fca8229a835b108eed348f4a4a76fdb5605a3b5 and 6023=771c28d47d1a80a122d44ff9d00a1a9d722da707885c4472be345d04eba9c1cc; browser-page-manifest.json records exact URLs/times under review-artifacts/williams.slugfest-l-1.1991",
         "license": "NOASSERTION; IPDB content and photographers retain rights", "attribution": "Internet Pinball Database; Christopher Wolf upper-playfield photo; factory manual cross-check",
         "acquired_at": "2026-10-21T20:56:31.984771Z", "excerpts": [excerpt("identity-and-amendments.md", "IPDB 3281 physical identity; cross-check against original manual and supplement")]},
        {"id": VPX_SCRIPT, "kind": "vpx_script", "uri": f"external://vpx-sources/williams/{SLUG}/extracted-vpxtool/script.vbs", "sha256": SCRIPT_SHA256,
         "revision": "SlugFest 1.2 / October 18 2026", "locator": "Embedded script extracted from exact retained VPX; line ranges in excerpt; cGameName sf_l1", "known_working": True,
         "license": "NOASSERTION; community table retained locally, not redistributed", "attribution": "DancingCan; Roccodimarco, Tab, Destruk; VPW, nFozzy, Rothbauerw, iaakki, wrd1972, apophis, Fleep (embedded credits)",
         "acquired_at": ACQUIRED_AT, "excerpts": [common_excerpt]},
        {"id": VPX_TABLE, "kind": "vpx_table", "uri": f"external://vpx-sources/williams/{SLUG}/{TABLE_NAME}", "sha256": TABLE_SHA256,
         "revision": "SlugFest 1.2", "locator": "vpxtool git:v0.33.3; bounds 0,0,1100,2000; exact per-object center values pinned in spatial seed",
         "license": "NOASSERTION; community table retained locally, not redistributed", "attribution": "DancingCan and embedded table credits", "acquired_at": ACQUIRED_AT,
         "excerpts": [common_excerpt]},
        {"id": EXTRACTION, "kind": "vpx_table", "uri": f"external://vpx-sources/williams/{SLUG}/extracted-vpxtool/manifest.json", "sha256": EXTRACTION_MANIFEST_SHA256,
         "revision": "vpxtool git:v0.33.3", "locator": "3636 files /741886310 bytes; tools/build_external_evidence_manifest.py: sorted case-sensitive POSIX path,size,SHA256; compact ensure_ascii=False sort_keys JSON plus LF; excludes manifest.json and manifest.sha256 only",
         "license": "NOASSERTION; extracted source artifacts retained locally", "attribution": "Original table contributors; vpxtool extractor; canonical manifest helper", "acquired_at": ACQUIRED_AT},
    ]
    result.append({"id": RUNTIME, "kind": "service_diagnostic", "uri": RUNTIME_PATH.relative_to(ROOT).as_posix(),
                   "sha256": sha256(RUNTIME_PATH), "revision": PINMAME_REVISION,
                   "locator": "Fresh sf_l1 T.1 Switch Edges; exact original ROM/DLL, raw JSON, scenario and interpreted frame hashes in compact evidence; retained review-artifacts/williams.slugfest-l-1.1991/harness/switch-edges-2.json",
                   "license": "BSD-3-Clause (harness/emulator); ROM bytes and full trace not redistributed", "attribution": "Williams diagnostic firmware; PinMAME contributors; curator visual frame review",
                   "excerpts": [excerpt("native-switch-edges.md", "Actual T.1 top-line active names; public 0/1/release; generic 112/114 synthetic outputs")]})
    photo_excerpts = [excerpt("photographs.md", "Content of each picture and the owner's post"), excerpt("spatial-method.md", "How the pictures, drawings and table were fitted")]
    register, cameras = load_json(SEED_ROOT / spatial.REGISTER), load_json(SEED_ROOT / spatial.CAMERAS)
    retained = register["retained_artifacts"]
    photo_notice = "NOASSERTION; photographers retain rights, pictures retained locally and not redistributed"
    result += [
        {"id": MECHANISMS, "kind": "runtime_scenario", "uri": MECHANISM_PATH.relative_to(ROOT).as_posix(), "sha256": sha256(MECHANISM_PATH), "revision": CURRENT_REVISION,
         "locator": f"Ten fresh sf_l1 runs with a host model of the cams and the card: T.6 wiring pages, T.12 Ramp Test, T.13 Pitch Test, one- and two-player pitches, home runs, an empty dispenser and a stuck pitch opto; raw runs retained at review-artifacts/{mechanism_runs.RUN_DIRECTORY}",
         "license": "BSD-3-Clause (harness/emulator); ROM bytes and full traces not redistributed", "attribution": "Williams firmware; PinMAME contributors; visual frame transcription",
         "excerpts": [excerpt("gi-wiring.md", "T.6 information pages of all five strings")]},
        {"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/forum/topic/slugfest-restoration", "sha256": retained["manifest_sha256"], "acquired_at": "2027-01-02T00:11:00Z",
         "locator": f"Fourteen owners' pictures from four topics and one owner's post, retained at review-artifacts/{retained['directory']}; the digest is that folder's manifest, and its sources.json gives each picture's address, topic, post and time",
         "license": photo_notice, "attribution": "Pinside forum members", "excerpts": photo_excerpts},
        {"id": UNDERSIDE_C, "kind": "human_review", "uri": "https://www.ipdb.org/showpic.pl?id=3281&picno=27255", "sha256": cameras["photos"]["underside-c"]["image"]["sha256"],
         "locator": "IPDB picture 27255 of a wired playfield underside, retained as photos/ipdb-27255.jpg", "license": photo_notice, "attribution": "Internet Pinball Database; John Gray", "excerpts": photo_excerpts},
        {"id": REGISTER, "kind": "human_review", "uri": "internal:" + spatial.REGISTER.as_posix(), "sha256": sha256(SEED_ROOT / spatial.REGISTER),
         "locator": f"{len(register['positions'])} insert positions on {len(register['pages'])} pictures of five machines and the factory drawing (tools/slugfest_spatial.py, tools/playfield_register.py, limit {register['limit']}), the flash lamps of one picture and the target board drawing",
         "license": "NOASSERTION", "attribution": "pinmame-game-defs curation", "excerpts": photo_excerpts},
        {"id": CAMERAS, "kind": "human_review", "uri": "internal:" + spatial.CAMERAS.as_posix(), "sha256": sha256(SEED_ROOT / spatial.CAMERAS),
         "locator": f"{len(cameras['parts'])} parts below the board seen by cameras fitted to the wired undersides of three machines (tools/photo_cameras.py, tools/photo_camera_stability.py, limit {cameras['limit']})",
         "license": "NOASSERTION", "attribution": "pinmame-game-defs curation", "excerpts": photo_excerpts},
    ]
    manual_record = next(source for source in result if source["id"] == MANUAL)
    for name, (page, crop, basis, dpi, details) in DRAWING_CROPS.items():
        derivation = f"{MANUAL_NAME} page {page}, crop box {crop}, scanned page rendered at its native resolution ({basis}), rendered at {dpi} dpi, {details}"
        manual_record["excerpts"].append(excerpt(f"{name}.md", f"PDF{page}, drawing crop; exact region in image_derivation", image=f"{name}.webp", derivation=derivation))
    return result


def build_machine() -> dict:
    placements = {(row["group"], row["address"]): row for row in seed()["placements"]}
    inputs, outputs = [], []
    coin_names = ("Left Coin Chute", "Center Coin Chute", "Right Coin Chute", "Fourth Coin Chute", "Service Credit / Escape", "Volume Down / Down", "Volume Up / Up", "Begin Test / Enter")
    for address, label in enumerate(coin_names, 1):
        inputs.append({"id": device_id(SWITCH, address), "label": label, "kind": "switch", "binding": {"group": SWITCH, "device": address},
                       "aliases": aliases(address) + [{"namespace": "manual.dedicated", "value": f"D{address}"}], "availability": "used", "normally_closed": False,
                       "physical": {"location": "Coin door", "switch_type": "button" if address > 4 else "leaf", "quantity": 1},
                       "spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": provenance(MANUAL, CORE, VPX_SCRIPT)})
    for address in MATRIX:
        found = SWITCHES.get(address)
        value = {"id": device_id(SWITCH, address), "label": found[0] if found else f"Unused Matrix {address}", "kind": "constant" if address == 24 else "switch",
                 "binding": {"group": SWITCH, "device": address}, "aliases": aliases(address), "availability": "used" if found else "unused",
                 "provenance": provenance(MANUAL, CORE, *( [VPX_SCRIPT] if found else [] ))}
        column, row = divmod(address, 10)
        value["wiring"] = {"board": "WPC CPU", "drive_wire": ("GRN-BRN", "GRN-RED", "GRN-ORN", "GRN-YEL", "GRN-BLK", "GRN-BLU", "GRN-VIO", "GRN-GRY")[column-1],
                           "return_wire": ("WHT-BRN", "WHT-RED", "WHT-ORN", "WHT-YEL", "WHT-GRN", "WHT-BLU", "WHT-VIO", "WHT-GRY")[row-1],
                           "return_connection": f"J208-{row}"}
        if not found:
            value["physical"] = {"notes": "Explicit Not Used cell in this game's full switch matrix. No fitted contact or invented placement."}
            value["spatial"] = na("unused", MANUAL)
        else:
            notes = "Public state is consumed as published. The WPC CPU reads the matrix directly; masked active-high optos are inverted by PinMAME."
            value["physical"] = {"part_number": found[1], "switch_type": found[2], "quantity": 1,
                                 "location": "Cabinet/control panel/dispenser" if address in CABINET_SWITCHES else "Playfield", "notes": notes}
            if address == 24:
                value.update(constant_active=True, initial_active=True)
                value["physical"]["notes"] = "Factory always-closed reference, not a ball sensor; wpc.c also initializes its raw matrix bit. Retained script explicitly holds 24 active."
                value["spatial"] = na("constant", MANUAL, CORE, VPX_SCRIPT)
            else:
                value["normally_closed"] = address in MASKED_SWITCHES
                if address in CABINET_SWITCHES:
                    value["spatial"] = na("cabinet_or_service", MANUAL, VPX_SCRIPT)
                elif (SWITCH, address) in measured():
                    value["spatial"] = located(measured()[(SWITCH, address)])
                    value["physical"]["notes"] += POSITION_NOTES[address]
                elif (SWITCH, address) in placements:
                    value["spatial"] = target_contact(placements[(SWITCH, address)])
                    value["physical"]["notes"] += " Observed projection onto the script-bound card-face contact, not a measured rear switch-wire position."
                if address == 22:
                    value["initial_active"] = True
                if address == 28:
                    value["physical"]["notes"] += " Factory 1-9/1-10 identifies an operator pushbutton: press after clearing jam/empty to resume accumulated awards. The retained script incorrectly holds it at 1 as healthy feed feedback; that table simplification is not the hardware rest state and is not a canonical startup requirement."
                if address in (44, 45):
                    value["physical"]["notes"] += " PDF 99 locations list reverses center/3R labels on 44/45; its drawing, matrix and seven left-to-right script bindings agree on this identity."
                if address == 54:
                    value["physical"].pop("part_number")
                    value["physical"]["notes"] += " Location table part 14-7959 is the motor; PDF 79 shows its separate cam/opto bracket. Normally-closed matrix construction follows mask 54 and the script's blocked/cycle feedback, not the beam's visual rest state."
                if address in (51, 52):
                    value["physical"]["notes"] += " Game-specific fitment is from PDF 99. Williams parts catalog 16-9190-B printed 6-12 identifies exact part 5647-12133-08 under Micro Switches and Associated Assemblies; the shared catalog establishes construction only."
                    value["provenance"]["source_refs"].append(COMPONENTS)
                if address in (23, 27, 28):
                    value["physical"]["notes"] += " Original A-14471 dispenser only; ticket or revised dispenser feedback is not silently substituted."
        inputs.append(value)
    for address in range(111, 119):
        button = address in (112, 114)
        inputs.append({"id": device_id(SWITCH, address), "label": f"Generic Emulator Flipper Column {address}" if button else f"Unused Generic Flipper Input {address}", "kind": "virtual",
                       "binding": {"group": SWITCH, "device": address}, "aliases": [{"namespace": "pinmame.numeric", "value": str(address)}],
                       "availability": "used" if button else "unused", "spatial": na("virtual" if button else "unused", CORE),
                       "physical": {"notes": "Generic host button of PinMAME's flipper column. No flipper, button or EOS contact is fitted or declared by sfGameData, yet core.c makes the virtual outputs 45-48 of this input while 31 is on, and the retained script writes 112 beside the real Bat Button 26. Leave it at 0."
                                    if button else "Public position of PinMAME's generic flipper column. SlugFest has no flippers and declares no input here, so it is explicitly unused."},
                       "provenance": provenance(CORE, *((VPX_SCRIPT, RUNTIME) if button else ()))})
    for address in range(1, 9):
        inputs.append({"id": f"dip.{address}", "label": f"CPU Option / Country Bit {address}", "kind": "dip_switch", "binding": {"group": DIP, "device": address}, "aliases": [],
                       "availability": "used", "spatial": na("dip_switch", CORE), "provenance": provenance(CORE)})
    for address in range(1, 51):
        data = SOLENOIDS.get(address)
        value = {"id": device_id(SOLENOID, address), "label": data[0] if data else f"Unused Solenoid {address}", "kind": data[1] if data else "virtual",
                 "binding": {"group": SOLENOID, "device": address}, "aliases": aliases(address) if address <= 28 else [],
                 "availability": "used" if data else "unused", "provenance": provenance(CORE, *( [MANUAL, VPX_SCRIPT] if address <= 28 else [] ))}
        if data:
            value["physical"] = {"part_number": data[6], "location": "Cabinet/rear upright Bleachers Assembly" if address in (7,17,18,19,27,28) else "Playfield", "quantity": 1}
            value["wiring"] = {"board": "WPC Power Driver", "drive_wire": data[2], "power_wire": data[3], "drive_connection": data[4], "driver_transistor": data[5]}
            if address in (7,17,18,19,27,28):
                value["spatial"] = na("cabinet_or_service", MANUAL, VPX_SCRIPT)
            else:
                value["spatial"] = located(measured()[(SOLENOID, address)])
            if address in (20, 25, 26):
                value["physical"]["notes"] = FLASH_LAMP_NOTES[address]
                value["physical"]["location"] = "Below the playfield, behind the HIT THE HECKLER window in front of the center ramp"
            if address in (22,23,24):
                value["physical"].pop("quantity")
                value["physical"]["notes"] = "One shared 14-7959 pitch motor, three speed-select drive branches. PDF 106/3-4 A-14381 regulator joins Fast 22/Medium 23/Slow 24 through its separate resistor paths to that motor. Do not create three physical motors or add their quantities. " + PITCH_CIRCUITS[address]
            if address == 1:
                value["physical"]["notes"] = "Factory bat coil A-14499, A-14464 linkage; assembly list says bat coil assembly A-14789. In the run with the home runs the ROM drives it 0.02-0.04 s after button 26 for 0.13-0.14 s. The retained table swings its bat from the button and only watches output 1."
            if address == 2:
                value["physical"]["notes"] = "The ROM switches it on up to 0.06 s after pitch opto 54 has cleared, for 0.20-0.48 s, on changeups, curves and screw balls and never on a fast ball."
            if address == 21:
                value["physical"]["notes"] = "One motor that always turns the same way; each run moves the ramp by half a cam turn, up or down in alternation. See mechanism.center-ramp for the cam's openings."
            if address == 7:
                value["physical"]["notes"] = "Cabinet knocker; the ROM strikes it once for each card that passes prize opto 23."
            if address == 17:
                value["physical"]["notes"] = "Table prints J125-1 while adjacent bleacher flasher rows print J126; preserved as a wiring-detail reading. Rear upright assembly is cabinet/rear-panel, not a playfield proxy coordinate."
            if address == 28:
                value["physical"]["notes"] = "Physical low-card lamp 20-9679 is carried by solenoid callback 28; it is a lamp, not a motor or flasher."
        elif address <= 28:
            wire, connector, transistor = UNUSED_SOLENOID_WIRING[address]
            value["kind"] = "coil"
            value["wiring"] = {"board": "WPC Power Driver", "drive_wire": wire, "drive_connection": connector, "driver_transistor": transistor}
            value["physical"] = {"notes": "Factory solenoid table explicitly Not Used / NU; power cell blank, no fitted load. Any service sweep state does not establish a physical coil."}
            value["spatial"] = na("unused", MANUAL, CORE)
        else:
            value["spatial"] = na("virtual" if address in (29,30,31,45,46,47,48) else "unused", CORE)
            if address in (29,30):
                value.update(label=f"J111 GPIO State {address-29+5}", availability="used", roles=["internal.wpc-state"])
                value["physical"] = {"notes": f"Virtual public mirror of WPC_GILAMPS bit {address-29+5}, unconditionally exported by wpc.c. This defines register-state meaning independently of whether this ROM toggles it. It is a live controller state of the CPU board's general-purpose header J111, not a separate device: the manual's input and output tables list none for it."}
            elif address == 31:
                value.update(label="Power Driver Game Enable Relay", kind="relay", availability="used", roles=["internal.wpc-state"])
                value["physical"] = {"part_number": "5580-08994-01", "quantity": 1, "location": "Rear cabinet WPC Power Driver Assembly A-12697-1",
                                     "notes": "Factory PDF 12 fits A-12697-1; PDF 72 item 51 lists RLY1, part 5580-08994-01, as Relay 4PDT 6VDC5A VS. PDF 118 draws T7 through R208/Q99 to a RELAY DPDT symbol and R/L FLIP RETURN contacts. Preserve the BOM 4PDT versus drawn DPDT readings without inferring additional contacts or fitted flipper loads. wpc.c maps WPC_GILAMPS bit 7 to public 31; native service navigation observes that state. No physical flippers or game-on output 19 are claimed."}
                value["spatial"] = na("cabinet_or_service", MANUAL, CORE)
                value["wiring"] = {"board": "WPC Power Driver A-12697-1", "driver_transistor": "Q99"}
                value["provenance"] = provenance(MANUAL, CORE)
            elif address == 32:
                value.update(label="Constant Zero WPC State", roles=["internal.unused.wpc-output"])
                value["physical"] = {"notes": "Constant zero public WPC state channel: core_getSol remaps only the three WPC_GILAMPS state bits to 29-31. No fourth state bit or fitted physical load exists at public 32."}
                value["spatial"] = na("virtual", CORE)
            elif address in (45,46,47,48):
                value.update(label=f"Synthetic {'Right' if address < 47 else 'Left'} Flipper {'Power' if address % 2 else 'Hold'} State", availability="used")
                value["physical"] = {"notes": "core_updateSw fabricates this pair from generic 112/114 while game enable is high. sfGameData declares no physical flippers. Both pair members describe virtual runtime state, never actual bat windings."}
        outputs.append(value)
    for address in MATRIX:
        used = address in LAMP_NAMES
        value = {"id": device_id(LAMP, address), "label": LAMP_NAMES.get(address, f"Unfitted Lamp Matrix {address}"), "kind": "lamp",
                 "binding": {"group": LAMP, "device": address}, "aliases": aliases(address), "availability": "used" if used else "unused", "provenance": provenance(MANUAL, CORE, *( [VPX_SCRIPT] if used else [] ))}
        col, row = divmod(address,10)
        value["wiring"] = {"board": "WPC Power Driver", "drive_wire": ("YEL-BRN","YEL-RED","YEL-ORN","YEL-BLK","YEL-GRN","YEL-BLU","YEL-VIO","YEL-GRY")[col-1],
                           "drive_connection": f"J137-{col}", "return_wire": ("RED-BRN","RED-BLK","RED-ORN","RED-YEL","RED-GRN","RED-BLU","RED-VIO","RED-GRY")[row-1],
                           "return_connection": f"J133-{(1,2,4,5,6,7,8,9)[row-1]}"}
        if not used:
            value["spatial"] = na("unused", MANUAL)
            value["physical"] = {"notes": "Blank factory matrix cell and no row in the complete lamp locations inventory; no emitter fitted. Blank is preserved separately from an explicit Not Used label in the excerpt."}
        else:
            value["physical"] = {"part_number": "555", "quantity": 1, "location": "Rear upright Bleachers Assembly" if address in (11,21,31) else ("Control panel" if address >= 80 else "Playfield insert")}
            if address in (11,21,31) or address >= 80:
                value["spatial"] = na("cabinet_or_service", MANUAL)
                if address in (11,21,31):
                    value["physical"]["notes"] = "Independent #555 controlled lamp in rear upright Bleachers Assembly, distinct from the #806 flasher on 17/18/19. Omitted from the retained AllLamps collection; do not delete it or place a helper at a fabricated playfield socket."
            else:
                value["spatial"] = located(measured()[(LAMP, address)])
                value["physical"]["notes"] = "One #555 bulb on a lamp board below the insert. The position is the middle of the insert hole, measured on photographs of the board and checked against the factory drawing and other machines."
                if address == 68:
                    value["physical"]["notes"] += " Home plate lies in front of every control of the restored lit board, so that picture agrees without confirming; the position rests on the bare board, whose controls enclose it, and on the factory drawing, which draws the insert and lies 0.011 away."
                if 12 <= address <= 18:
                    value["physical"]["notes"] += f" The rear row lies just outside the other controls. Two pictures of different machines were therefore tested by leaving out controls at least as far away, and both agree with each other and with the drawing ({beyond_controls()[address]})."
        outputs.append(value)
    for address, data in enumerate(GI_DATA):
        label, drive, power, connector, transistor = data
        location, quantity, notes = GI_FITMENT[address]
        value = {"id": device_id(GI,address), "label": f"GI {label}", "kind": "gi", "binding": {"group": GI,"device": address},
                 "aliases": [{"namespace": "manual.address", "value": str(address+1)}], "availability": "used", "provenance": provenance(MANUAL, CORE, VPX_SCRIPT, MECHANISMS),
                 "physical": {"part_number": "555", "location": location, "notes": notes},
                 "wiring": {"board": "WPC Power Driver", "drive_wire": drive,"power_wire":power,"drive_connection":connector,"driver_transistor":transistor}}
        if quantity:
            value["physical"]["quantity"] = quantity
        value["spatial"] = located(measured()[(GI, address)]) if address == 3 else na("cabinet_or_service", MANUAL)
        outputs.append(value)
    mechanism_specs = [
        ("bat", "Baseball Bat", "other", [1], [26], "A-14464", "Coil 1 pulls a plunger, drive arm and roller linkage that swing the bat around its shaft; an extension spring returns it against an adjustable rubber stop. Button 26 on the control panel asks for a swing and there is no end-of-stroke switch. In the run with the home runs the ROM drove the coil 0.02-0.04 s after the button for 0.13-0.14 s, with the button held for 0.15 s. The retained table instead moves its bat straight from the button."),
        ("pitcher", "Three-speed Pitcher", "motorized", [22,23,24], [54], "A-14356", "One 14-7959 motor gets its speed from three circuits that join through the A-14381 regulator. It turns clockwise seen from the left and carries a pitch plate that takes one ball from the trough behind it and rolls it toward the bat, one pitch per turn. Opto 54 is clear while the arm points to the front (home) and blocked while it swings round. Fast ball: 22. Changeup: 24. Curve: 23 and 24 together. Screw ball: 23. In a two-player game the buttons 32-35 choose the pitch; in a one-player game any of them only asks for a pitch and the ROM chooses, in the retained run between 23 and 24, with and without the magnet. The ROM keeps the motor on until 54 has been blocked and is clear again, and switches it off 0.04-0.18 s later. If 54 never changes, it gives up after 0.81 s on circuit 23 and does not try again by itself."),
        ("pitch-magnet", "Pitch-path Magnet", "other", [2], [], "A-14696", "One B-20-9608 magnet below the board bends the path of a slow pitch and hardly affects a fast one. The ROM switches it on up to 0.06 s after opto 54 has cleared, when the ball has just left the pitcher, for 0.20-0.48 s. It goes with every changeup, curve and screw ball of a two-player game, with some pitches of a one-player game and with no fast ball. It has no sensor."),
        ("center-ramp", "Center Up/Down Ramp", "motorized", [21], [55], "A-14290", "One motor, counter-clockwise seen from the left, turns a cam that lifts the center ramp during one half of its turn and lowers it during the other. The cam has two unequal openings that pass opto 55. The motor stops with the beam clear, in the short opening when the ramp is down and in the long one when it is up, so each move is half a turn: clear, blocked, clear. The ROM tells the two ends apart only by these lengths. In T.12 a cam whose longer blocked part leads from the short to the long opening passed without an error, and motor 21 stopped 0.01-0.09 s after the beam had cleared; with the two blocked parts exchanged the motor ran on for 2.28-2.70 s and every move ended in Error, Not Down or Error, Not Up; with the beam held clear it gave up after 0.93-1.02 s with the same errors. The speed and the angles of that cam are inputs of the test and not measurements. When the start-up notice is left the ROM runs the motor once, to the short opening. Pinch Hit 31 raises the ramp 0.12 s after the press, and the home run that followed lowered it."),
        ("target-panels", "Seven Rotating Target Panels", "other", [], list(range(41,48)), "A-14150", "Seven independent card panels A-14452-1..-7 hang in an arc on a board behind the playfield. A ball that hits one turns it against its own switch wire, 41..47 from left to right, and falls into the rear trough. The lit insert in front of the panel decides the result. Nothing latches and there is no reset coil."),
        ("grandstand-returns", "Three Grandstand / Home Run Returns", "other", [], [61,62,63], "A-14446", "Bracket A-14446 stands behind the target panels with a left, a middle and a right opening. A ball that leaves the raised ramp high enough flies over the panels into one of them, breaks that opening's beam (A-14315 emitter, A-14316 detector; switch 61, 62 or 63) and falls into the return. Each beam counts as a home run, whatever the position of the ramp: in the retained runs 62 scored with the ramp down and 61 with it up. Pulse only the opening that the ball used."),
        ("six-ball-return", "Six-ball Gravity Return", "other", [], [51,52], "A-14621", "Six balls circulate by gravity alone. A ball that comes to rest behind the targets or the home run openings passes switch 51 in the rear trough, a ball that the batter misses or that rolls back passes switch 52 in the front trough, and both troughs lead through adjustable ramps to the lowest trough, which feeds the pitcher. In the retained one-player run every pitch ended on 52 without a swing, and the next batter was up when the sixth one arrived there. No switch counts the balls in the trough, so a recreation has to keep the six balls itself."),
        ("card-dispenser", "Original Card Dispenser", "motorized", [27], [23,27,28], "A-14471", "Gear motor 27 pulls a piston by cable and pulley and pushes the lowest card out of the magazine; an extension spring returns it. Opto 23 sees the card leave. The ROM runs the motor until 23 closes, stops it 0.16-0.24 s later, strikes knocker 7 and starts the next card; a home run paid two cards with factory settings. Without a card it tries eight times, 1.87-2.02 s on and 0.95-1.07 s apart, and then flashes lamp 28 while the game goes on. Button 28, on the dispenser's board, restarts it with eight more tries after the jam is cleared. Switch 27 reports low stock, which lights lamp 28 steadily. A.6.06 chooses whether to ignore dispenser errors. The magazine holds about 1,030 cards. The revised dispenser A-14471-1 and the ticket dispenser are alternatives and not fitted together with this one."),
        ("knocker", "Cabinet Knocker", "kicker", [7], [], "B-10686-1", "Cabinet coil AE-23-800 strikes its mechanical stop and returns. The ROM strikes it once for each card that passes opto 23; no ball or sensor belongs to it."),
    ]
    mechanisms=[]
    for ident,label,kind,actuators,sensors,assembly,behavior in mechanism_specs:
        mechanisms.append({"id":f"mechanism.{ident}","label":label,"kind":kind,"actuators":[device_id(SOLENOID,n) for n in actuators],
                           "sensors":[device_id(SWITCH,n) for n in sensors],"assembly_part_number":assembly,"behavior":behavior,
                           "provenance":provenance(MANUAL,VPX_SCRIPT,*(() if ident == "target-panels" else (MECHANISMS,)))})
    for device in inputs + outputs:
        group,address = device["binding"]["group"],device["binding"]["device"]
        if (group == SWITCH and address in (*MASKED_SWITCHES,23,41)) or (group == SOLENOID and address in (31,45,46,47,48)):
            device["provenance"]["source_refs"].append(RUNTIME)
        if (group == SWITCH and address in (23,26,28,31,32,33,34,35,51,52,54,55,61,62)) or (group == SOLENOID and address in (1,2,7,21,22,23,24,27,28)):
            device["provenance"]["source_refs"].append(MECHANISMS)
    return {"format":"pinmame-machine-definition","schema_version":2,
            "machine":{"id":MACHINE_ID,"name":"SlugFest (First Model)","manufacturer":"Williams","year":1991,"kind":"redemption_game","model_number":"60001","ipdb_id":3281,
                       "playfield":{"width":1100,"height":2000,"units":"vpx","provenance":provenance(VPX_TABLE,status="observed")}},
            "controller":{"platform":"pinmame.wpc-alpha","hardware_generation":"0x4","inversion_applied_by_emulator":True},
            "drivers":[{"id":"sf_d1","clone_of":"sf_l1","description":"Slugfest (D-1 LED Ghost Fix)","year":"1991","manufacturer":"Williams","flags":0,"physical_compatibility":"identical","variant_notes":"LED Ghost Fix of L-1 on the same sfGameData, wpc_mDMDS and sound-ROM set. No new physical game, lamp or device address is declared."},
                       {"id":"sf_l1","description":"Slugfest (L-1)","year":"1991","manufacturer":"Williams","flags":0,"physical_compatibility":"identical","variant_notes":"Original L-1 firmware for model 60001; retained known-working table binds it and native service run identifies 60001 REV L-1. Later physical models are not silently asserted identical."}],
            "inputs":inputs,"outputs":outputs,"displays":[{"id":"display.dmd","label":"Upright 128x32 Dot Matrix Display","kind":"dmd","width":128,"height":32,"controller_index":0,"physical_location":"cabinet_or_service","spatial":na("cabinet_or_service",MANUAL,CORE),"provenance":provenance(MANUAL,CORE)}],
            "mechanisms":mechanisms,"relationships":[],"sources":sources(),"conflicts":[],
            "knowledge":{"path":KNOWLEDGE_PATH.relative_to(ROOT).as_posix(),"status":"complete"},
            "coverage":{"status":"partial","missing":["spatial_placement"],
                        "dimensions":{"catalog_identity":"validated","address_enumeration":"validated","semantic_naming":"validated","physical_wiring":"validated","mechanisms":"validated","variant_coverage":"validated","recreation_knowledge":"validated","spatial_placement":"observed"}}}


@lru_cache(maxsize=1)
def measurements() -> dict:
    """What the photographs say about every measured position, for the report."""
    register, cameras = load_json(SEED_ROOT / spatial.REGISTER), load_json(SEED_ROOT / spatial.CAMERAS)
    result = spatial.evaluate(register)
    inserts = []
    for name, item in sorted(result["positions"].items(), key=lambda entry: int(entry[0][5:])):
        inserts.append({"lamp": int(name[5:]), "x": item["x"], "y": item["y"], "picture": item["page"],
                        "checks": [{"against": check.get("page", "factory drawing"), "offset": check["offset"]} for check in item["checks"]],
                        "rests_on": f"two pictures, extrapolated ({extrapolated(item['extrapolation'])})" if "extrapolation" in item else ("one picture and the factory drawing" if not item["enclosed"] else "enclosed by controls")})
    return {"limit": register["limit"], "pictures": result["pages"], "inserts": inserts,
            "below_board": {"limit": cameras["limit"], "parts": spatial.below_board(cameras, spatial.camera_objects(register, result))}}


def build_report(machine: dict | None = None) -> dict:
    machine = machine or build_machine()
    devices = machine["inputs"] + machine["outputs"]
    located_devices = [value for value in devices if value.get("spatial",{}).get("placements")]
    contacts = {row["address"]: (row["x"], row["y"]) for row in seed()["placements"] if row["group"] == SWITCH}
    board = spatial.target_board(load_json(SEED_ROOT / spatial.REGISTER), contacts)
    return {"format":"pinmame-spatial-blockers","version":1,"machine_id":MACHINE_ID,
            "decision":"partial: the flash lamps, the parts of the raised target board and two switches are measured but not confirmed by a second source",
            "table_sha256":TABLE_SHA256,"script_sha256":SCRIPT_SHA256,"manual_sha256":MANUAL_SHA256,
            "extraction":{"manifest_sha256":EXTRACTION_MANIFEST_SHA256,"file_count":EXTRACTION_FILE_COUNT,"total_bytes":EXTRACTION_TOTAL_BYTES,
                          "algorithm":"tools/build_external_evidence_manifest.py: case-sensitive POSIX paths sorted; each path,size,SHA256; compact sorted-key UTF-8 JSON plus LF; manifest pair excluded"},
            "photographs":load_json(SEED_ROOT / spatial.REGISTER)["retained_artifacts"],
            "transform":{"x":"raw_x /1100","y":"raw_y /2000","rounding_decimal_places":6,"convention":"x left 0/right 1; y rear 0/front 1"},
            "measurements":measurements(),
            "target_board_fit":[{"switch":address,"drawing":list(point),"table":list(contacts[address])} for address, point in zip(range(41,48), board["fit"])],
            "reference_candidates":seed()["placements"],"located_device_count":len(located_devices),
            "placements":[{"device":value["id"],"label":value["label"],"status":value["spatial"]["status"],
                           "points":[[place["x"],place["y"]] for place in value["spatial"]["placements"]]} for value in located_devices],
            "research_artifacts":[{"url":"https://www.ipdb.org/images/3281/image-13.jpg","page":"https://www.ipdb.org/showpic.pl?id=3281&picno=27257","sha256":"d2e4b6ac43537a3b15ac759035f22b74138d33f0cf2045a292b388018a5b5b6f","attribution":"John Gray","role":"Inspected cabinet/return-path overview; no measured coordinate derived."},
                                  {"url":"https://www.ipdb.org/images/3281/image-4.jpg","page":"https://www.ipdb.org/showpic.pl?id=3281&picno=9832","sha256":"d200b0a6648ce113a2c2fe5552981ed6a807ff38cfa750b2bbec916b7c98d805","attribution":"Christopher Wolf","role":"Independent primary-session cross-check of upright Bleachers Assembly; no coordinate derived."},
                                  {"path":"review-artifacts/williams.slugfest-l-1.1991/photos/pinside-manifest.json","role":"Primary-session gallery/contact inspection only; uploader unknown, no canonical coordinate or quantity asserted."}],
            "projection_classes":["Seven target contacts projected onto the table's CardFaceContact trigger centers, which stand for the card faces and not for the switch wires behind them.",
                                  "Twelve target board lamps and three home run openings projected from the assembly drawing, laid as a whole on the seven target contacts."],
            "unresolved":[{"id":value["id"],"label":value["label"],"reason":OPEN_POSITIONS[(value["binding"]["group"], value["binding"]["device"])]}
                          for value in located_devices if value["spatial"]["status"] != "validated"],
            "limitations":["The table's insert lights and flasher lights are reference candidates only. The photographs replace them: up to 0.049 apart, most at the outer ends of the third insert row.",
                           "Home plate, lamp 68, rests on one picture that encloses it and on the factory drawing. Lamps 12-18 rest on two pictures of different machines fitted a little beyond their controls.",
                           "GI strings 0, 1, 2 and 4, the bleachers, the control panel and the display are cabinet or backbox parts and have no playfield position; no cabinet object is clamped onto the playfield.",
                           "No registration anchor, baked-mesh primitive origin, Flasher sprite or lightmap receiver is used as a physical placement."]}


_TARGET_REASON = "The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible."
_BOARD_REASON = "Laid on the table's target contacts from the assembly drawing; no picture shows the part together with enough known points to confirm it."
_FLASH_REASON = "One picture of one machine shows the lamp; the undersides of three others hide the socket."
OPEN_POSITIONS = {
    **{(SWITCH, address): _TARGET_REASON for address in range(41, 48)}, **{(SWITCH, address): _BOARD_REASON for address in (61, 62, 63)},
    **{(SOLENOID, address): _FLASH_REASON for address in (20, 25, 26)}, (GI, 3): _BOARD_REASON,
    (SWITCH, 51): "Seen on three undersides that agree, but it lies just outside the controls, so nothing bounds the error there.",
    (SWITCH, 55): "Seen on two undersides, but the result moves by more than the limit of 0.03 with the lens.",
}


def _distances(item: dict) -> str:
    return "; ".join(f"{check['against']} {check['offset']}" for check in item["checks"])


def report_markdown(report: dict) -> str:
    measured_parts = report["measurements"]
    lines=["# SlugFest first-model spatial evidence", "", "Status: **partial**. Coordinates use x left 0/right 1 and y rear 0/front 1.", "",
           f"Exact retained VPX SHA-256: `{TABLE_SHA256}`. Embedded script: `{SCRIPT_SHA256}`.",
           f"Factory operations manual: `{MANUAL_SHA256}`. Extraction manifest: `{EXTRACTION_MANIFEST_SHA256}` ({EXTRACTION_FILE_COUNT} files, {EXTRACTION_TOTAL_BYTES} bytes).",
           f"Photographs and reads: `review-artifacts/{report['photographs']['directory']}`, manifest `{report['photographs']['manifest_sha256']}`.", "",
           "The manifests are reproducible with tools/build_external_evidence_manifest.py. It sorts every POSIX relative filename case-sensitively, records byte size and SHA-256, and hashes compact sorted-key UTF-8 JSON with a final LF. Only its own manifest pair is excluded.", "",
           "Table objects are normalized as x=raw_x/1100, y=raw_y/2000, rounded to six places. Measured positions use the board of the factory drawing: its sides are x=0 and 1, its front edge y=1 and the corners of its curved rear edge y=0.175. `evidence/excerpts/williams.slugfest-l-1.1991/spatial-method.md` describes the method.", ""]
    lines += [f"- {line}" for line in report["limitations"]]
    lines += ["", "## Inserts", "", f"Each insert is measured on one picture; the other columns give its distance there from the drawing and from the other pictures. The limit is {measured_parts['limit']}.", "",
              "| Lamp | x,y | Measured on | Distances | Rests on |", "| --- | --- | --- | --- | --- |"]
    lines += [f"| {item['lamp']} | {item['x']},{item['y']} | {item['picture']} | {_distances(item)} | {item['rests_on']} |" for item in measured_parts["inserts"]]
    lines += ["", "| Picture | Controls | Largest residual | Largest leave-one-out error |", "| --- | --- | --- | --- |"]
    lines += [f"| {name} | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for name, page in measured_parts["pictures"].items()]
    lines += ["", "## Parts below the board", "", f"Mixed is the distance over the lenses and both readers, which decides; the limit is {measured_parts['below_board']['limit']}. Worst is the largest single difference. Height is in table units, negative below the board.", "",
              "| Part | x,y | Height | Pictures | Mixed | Worst | Inside the controls | Confirmed |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    lines += [f"| {name} | {part['x']},{part['y']} | {part['height']} | {part['photos']} | {part['mixed']} | {part['worst']} | {'yes' if part['inside'] else 'no'} | {'yes' if part['confirmed'] else 'no'} |" for name, part in measured_parts["below_board"]["parts"].items()]
    lines += ["", "## Target board drawing on the table's contacts", "", "| Switch | Drawing | Table |", "| --- | --- | --- |"]
    lines += [f"| {row['switch']} | {row['drawing'][0]},{row['drawing'][1]} | {row['table'][0]},{row['table'][1]} |" for row in report["target_board_fit"]]
    lines += ["", "## Positions that stay observed", ""]
    lines += [f"- {row['id']}: {row['label']}. {row['reason']}" for row in report["unresolved"]]
    lines += ["", "## Table objects", "", "The insert lights follow script bindings (AllLamps plus TimerInterval), not names alone.", "",
              "| Device | Object | Raw x,y | Normalized x,y | Evidence role |", "| --- | --- | --- | --- | --- |"]
    lines += [f"| {row['group']} {row['address']} | {row['object']} | {row['raw_x']},{row['raw_y']} | {row['x']},{row['y']} | {row['classification']} |" for row in report["reference_candidates"]]
    return "\n".join(lines)+"\n"


def verify_external_sources() -> None:
    vpx_root=os.environ.get("PINMAME_VPX_SOURCES_ROOT")
    if vpx_root:
        base=Path(vpx_root)/"williams"/SLUG
        extraction=base/"extracted-vpxtool"
        if sha256(base/TABLE_NAME)!=TABLE_SHA256 or sha256(extraction/"script.vbs")!=SCRIPT_SHA256:
            raise ValueError("retained SlugFest VPX/script hash drift")
        if check_manifest(extraction,"sf_l1")!=EXTRACTION_MANIFEST_SHA256:
            raise ValueError("retained extraction manifest identity drift")
        manifest=load_json(extraction/"manifest.json")
        if len(manifest["files"])!=EXTRACTION_FILE_COUNT or sum(f["size"] for f in manifest["files"])!=EXTRACTION_TOTAL_BYTES:
            raise ValueError("retained extraction count/size drift")
        game=load_json(extraction/"gamedata.json")
        if any(game[key]!=value for key,value in seed()["bounds"].items()):
            raise ValueError("retained table bounds drift")
        collection=next(c["items"] for c in load_json(extraction/"collections.json") if c["name"]=="AllLamps")
        for row in seed()["placements"]:
            kind,obj=next(iter(load_json(extraction/row["file"]).items()))
            if kind!=row["type"] or obj["center"]!={"x":row["raw_x"],"y":row["raw_y"]}:
                raise ValueError(f"retained object center drift: {row['object']}")
            if row["group"]==LAMP and (row["object"] not in collection or obj["timer_interval"]!=row["address"]):
                raise ValueError(f"retained lamp binding drift: {row['object']}")
    manuals_root=os.environ.get("PINMAME_MANUALS_ROOT")
    if manuals_root:
        base=Path(manuals_root)/"by-machine"/MACHINE_ID
        for name,digest in ((MANUAL_NAME,MANUAL_SHA256),(SUPPLEMENT_NAME,SUPPLEMENT_SHA256),(AMENDMENTS_NAME,AMENDMENTS_SHA256)):
            if sha256(base/name)!=digest:
                raise ValueError(f"retained factory PDF hash drift: {name}")
    review_root=os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
    if review_root:
        base=Path(review_root)/MACHINE_ID
        if sha256(base/"parts-catalog-page0564_i2.jpg")!=COMPONENT_PAGE_SHA256:
            raise ValueError("retained component construction page hash drift")
        if sha256(base/"ipdb-3281-page.json")!="8a1ea904996d3a93a6a9752d7d2780316bfb6cbb2dbc9732d73d7dc68efc3004":
            raise ValueError("retained identity snapshot hash drift")
        evidence=load_json(RUNTIME_PATH)
        run=evidence["runtime"]["raw_runs"][0]
        if sha256(base/"harness"/f"{run['name']}.json")!=run["sha256"]:
            raise ValueError("retained native run hash drift")
        if sha256(ROOT/run["scenario_path"])!=run["scenario_sha256"]:
            raise ValueError("native scenario hash drift")
        mechanism_runs.verify(Path(review_root))
        spatial.verify(load_json(SEED_ROOT / spatial.REGISTER), load_json(SEED_ROOT / spatial.CAMERAS), Path(review_root))


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--regenerate",action="store_true")
    args=parser.parse_args()
    if AUTHOR_READY_PATH.exists():
        raise ValueError("refusing to overwrite an existing author-ready definition")
    verify_external_sources()
    machine=build_machine(); report=build_report(machine)
    knowledge=KNOWLEDGE_SEED_PATH.read_text(encoding="utf-8")
    expected={MACHINE_PATH:canonical_bytes(machine),REPORT_PATH:canonical_bytes(report),KNOWLEDGE_PATH:knowledge.encode("utf-8"),REPORT_MARKDOWN_PATH:report_markdown(report).encode("utf-8")}
    if args.check:
        for path,payload in expected.items():
            if not path.is_file() or path.read_bytes()!=payload:
                raise ValueError(f"curator drift: {path.relative_to(ROOT)}")
    else:
        write_json(MACHINE_PATH,machine);write_json(REPORT_PATH,report)
        write_text(KNOWLEDGE_PATH,knowledge);write_text(REPORT_MARKDOWN_PATH,report_markdown(report))
    print(f"{MACHINE_ID}: partial; {len(machine['inputs'])} inputs / {len(machine['outputs'])} outputs; {report['located_device_count']} located devices")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

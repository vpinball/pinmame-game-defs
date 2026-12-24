"""Reproduce the Bally Medusa (1981) definition, its knowledge note and its spatial report.

The electrical tables are Medusa's own, not a sibling's. A table object is used for a position only
after it has been compared with the same insert, slot or hole of the playfield; every other position
is measured on photographs of two boards of one machine. --check never writes, even on bad inputs.
"""
from __future__ import annotations

import argparse
import hashlib
import math
import os
import re
from pathlib import Path

import photo_cameras
import playfield_register
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "bally.medusa.1981"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION_PATH = ROOT / "machines/author-ready/bally/medusa-1981.json"
PARTIAL_PATH = ROOT / "machines/partial/bally/medusa-1981.json"
NOTE_PATH = ROOT / "knowledge/bally/medusa-1981.md"
NOTE_SEED = ROOT / "tools/seeds/bally/medusa-1981-knowledge.md"
GEOMETRY_PATH = ROOT / "evidence/spatial/bally.medusa.1981.json"
MANUAL_GEOMETRY_PATH = ROOT / "tools/seeds/bally/medusa-1981-manual-geometry.json"
BULBS_PATH = ROOT / "tools/seeds/bally/medusa-1981-bulbs.json"
PHOTO_SEED_PATH = ROOT / "tools/seeds/bally/medusa-1981-photo-register.json"
FRONT_SEED_PATH = ROOT / "tools/seeds/bally/medusa-1981-photo-register-front.json"
CAMERA_SEED_PATH = ROOT / "tools/seeds/bally/medusa-1981-cameras.json"
AUX_SCAN_PATH = ROOT / "tools/seeds/bally/medusa-1981-auxiliary-lamp-scan.json"
RUNTIME_SUMMARY_PATH = ROOT / "evidence/runtime/by35/medusa-1981-colossus-bonus.json"
REPORT_PATH = ROOT / "reports/spatial/bally/medusa-1981.json"
REPORT_MD_PATH = ROOT / "reports/spatial/bally/medusa-1981.md"
EXCERPTS = ROOT / "evidence/excerpts" / MACHINE_ID
TABLE_HASH = "35598302510b003baf68b5f9a274010b7325e639206c33203ff802f758eb7c3f"
SCRIPT_HASH = "53cb05307a911b62104a18d0b8bbda667775071712de4a51bffec78ef60b148d"
MANIFEST_HASH = "9754b28148f1c2661fbcd795e97b5e45bb514eadfd6715febd0ecc7c8c26021c"
MANUAL_HASH = "6137807222d614505ac923df7acd24c091449cf45f1d4d383ab82939d0df6a7b"
SCHEMATIC_HASH = "a4a8d3c6717cde7afc8015e556400ddec19c420bc1f3990977c8514a872b93b6"
PARTS_HASH = "87272502a90b90b6ee77732e230c61f4281af950f4dc1d2a8da07f0bb9cad295"
CORE = "pinmame.medusa"
MANUAL = "manual.medusa"
SCHEMATIC = "schematics.medusa"
PARTS = "parts.medusa"
SCRIPT = "vpx-script.medusa"
TABLE = "vpx-table.medusa"
RUNTIME = "runtime.medusa"
LIBRARY = "vbs.medusa"
PHOTOS = "photos.medusa"
MESH = "vpx-mesh.medusa"
PROFILE = "controller-profile.pinmame-by35"
PROFILE_REVISION = "f17369b57ca2683db4d6ad2e0ee228ef8e156325"
AUX_SCAN = "rom-static.medusa.auxiliary-lamp-loop"
COLOSSUS = "runtime.medusa.colossus-bonus"
PINSIDE_MANIFEST_HASH = "030b074fdc351c2bb6fbfe35e7c83ac186636dbfb51895b769ef5e6f2a6c568b"
PINSIDE = "https://pinside.com/pinball/forum/topic/medusa-playfield-swap#post-"
# Page of the photo register or camera seed: post, acquisition time, file, SHA-256, what it shows.
PHOTO_RECORDS = {
    "old-top": ("6257921", "2026-12-24T16:26:38Z", "old-top-6257921-0.jpg", "0b1e44783ce68da8e0b8192f26efd64ca80918b9aae82932398882020bcca940", "The machine's original board from above before the swap, fully fitted."),
    "old-underside-wired": ("6257921", "2026-12-24T16:26:38Z", "old-underside-wired-6257921-1.jpg", "9560d57f21095891b886fc9ccc351f291c33075041b74013ff6bb567fa0e78ea", "The original board's underside, wired and with its mechanisms."),
    "old-underside-sockets": ("6258716", "2026-12-24T16:26:38Z", "old-underside-sockets-6258716-1.jpg", "aea47e886357dd072cd958d8ffbbea0bfe493e8fa92637a157f7aadabb7015f9", "The original board's underside, stripped to its lamp sockets."),
    "old-front-top": ("6297383", "2026-12-24T16:27:18Z", "old-front-top-6297383-0.jpg", "2824b723a5f64950bcf09b912db1abe5b1bea9f93277964e1a4c5d71db1010f9", "The front half of the stripped original board from above."),
    "cpr-top": ("6257921", "2026-12-24T16:26:38Z", "cpr-top-6257921-3.jpg", "e33f8c46d657c29656838783b9e4f1616c2599ce40b990735924aae7891039b4", "The bare reproduction board from above."),
    "cpr-underside-bare": ("6260896", "2026-12-24T16:26:38Z", "cpr-underside-bare-6260896-0.jpg", "c5c9ccadd2284e53b0df9653d8fbb8ba52ac22e812124c4a0be8295817746d28", "The reproduction board's underside with only its inserts."),
    "cpr-underside-sockets": ("6262104", "2026-12-24T16:26:38Z", "cpr-underside-sockets-6262104-2.jpg", "a86d0ff01e53ef70f4e9b51013512453c7b4590a9571756483815636a2c22b25", "The reproduction board's underside with the lamp sockets being fitted."),
    "cpr-underside-front": ("6270072", "2026-12-24T16:26:38Z", "cpr-underside-front-6270072-0.jpg", "8b8455741953ded4ce5274310ca28329ec47c0f2f4779332c417d25c39c3600b", "The front half of the reproduction board's underside with its sockets and general illumination wiring."),
    "cpr-underside-rear": ("6270072", "2026-12-24T16:26:38Z", "cpr-underside-rear-6270072-1.jpg", "9ad5c834ced8061f2f75a8af5753e5aa269bb54e3663554eaf18dbac42de875d", "The rear half of the same underside."),
    "cpr-underside-wired": ("6286441", "2026-12-24T16:26:38Z", "cpr-underside-wired-6286441-0.jpg", "a8ceb37cc55c6cecb49c5ce67f8c6a828893b66a8e021155cd88e74df2f5c852", "The reproduction board's underside, wired and with its mechanisms."),
    "cpr-lit": ("6286441", "2026-12-24T16:26:38Z", "cpr-lit-6286441-1.jpg", "d118472f979056cd4d10914e2da5d0fd928bf8e0c8382f79271f8882598fec98", "The reproduction board from above, under power, most parts fitted."),
    "cpr-assembled": ("6303977", "2026-12-24T16:27:18Z", "cpr-assembled-6303977-0.jpg", "0bda537f3675203fe02ff50079d7d571038766f4dd054218be318d0a3fa51bb9", "The reproduction board from above, finished."),
    "light-bar-back": ("6303664", "2026-12-24T16:27:18Z", "light-bar-back-6303664-2.jpg", "206a48f4233180ca25afaf566d1badefb44c3e3dd5d4a4fa286841412933f273", "The light bar from behind, its 21 sockets in one row."),
    "light-bar-wiring": ("6303664", "2026-12-24T16:27:18Z", "light-bar-wiring-6303664-0.jpg", "423d1315b94177b0414bf577df3a8820bfef2165fe770f03992ebf0997d63377", "The wiring of the light bar with its wire colours."),
    "light-bar-ruler": ("6303664", "2026-12-24T16:27:18Z", "light-bar-ruler-6303664-4.jpg", "e9153ce229d6d01611a9cbb1e6a3eff1eeab73763268122a9bd3dc23be2f1f04", "The front of the light bar with the bracket of three sockets behind the back targets."),
}

SWITCH_LABELS = {
    1: "4 Drop Target D (Bottom)", 2: "4 Drop Target C", 3: "4 Drop Target B", 4: "4 Drop Target A (Top)",
    6: "Credit Button", 8: "Outhole", 9: "Coin III (Right)", 10: "Coin I (Left)", 11: "Coin II (Middle)",
    12: "Left Side Top Target", 13: "Left Side Middle Target", 14: "Left Side Bottom Target",
    15: "Tilt", 16: "Slam Tilt", 17: "Cabinet Post Button", 18: "Two 10 Point Rubbers and 4 Drop Target Rebound",
    19: "Saucer", 20: "#1 Shooter Lane Rollover Button", 21: "#2 Shooter Lane Rollover Button",
    22: "#3 Shooter Lane Rollover Button", 23: "#4 Shooter Lane Rollover Button", 24: "#5 Shooter Lane Rollover Button",
    25: "Right and Left Lower Gate", 26: "Right Top Gate", 27: "Top Right Back Target", 28: "Left Top Gate",
    29: "Top Left Back Target", 30: "Top Middle Back Target", 31: "Left and Right Outlane Rollover Button",
    32: "Left and Right Outlane", 33: "Spinner", 34: "Top Right Slingshot", 35: "Bottom Right Slingshot",
    36: "Left Slingshot", 37: "Right Top Thumper Bumper", 38: "Left Top Thumper Bumper",
    39: "Right Bottom Thumper Bumper", 40: "Left Bottom Thumper Bumper", 41: "Movable Flipper Open Limit",
    42: "#7 Top Drop Target (Right)", 43: "#6 Top Drop Target", 44: "#5 Top Drop Target",
    45: "#4 Top Drop Target", 46: "#3 Top Drop Target", 47: "#2 Top Drop Target", 48: "#1 Top Drop Target (Left)",
}
CABINET_SWITCHES = {6, 9, 10, 11, 16, 17}
SWITCH_OBJECTS = {i: [f"sw{i}"] for i in SWITCH_LABELS if i not in CABINET_SWITCHES}
SWITCH_OBJECTS.update({31: ["sw31", "sw31a"], 32: ["sw32", "sw32a"], 37: ["Bumper4"],
                       38: ["Bumper1"], 39: ["Bumper3"], 40: ["Bumper2"]})
ROW_WIRES = [("54", 8), ("63", 9), ("57", 10), ("78", 11), ("60", 12), ("56", 13), ("65", 14), ("52", 15)]
COLUMN_WIRES = [("51", "A4J2-1"), ("70", "A4J2-2"), ("93", "A4J2-3"), ("53", "A4J2-4"), ("31", "A4J2-5"), ("72", "A4J4-8")]

# Public address: label, transistor, physical connector, effect anchors. A paired
# label means two relay-selected loads; it does not create another public address.
SOLENOIDS = {
    1: ("Knocker / Open Movable Flipper", "Q2", "A3J1-3", ["sw33"]),
    2: ("4 Drop Target Reset / Close Movable Flipper", "Q1", "A3J1-2", ["sw2", "sw33"]),
    3: ("7 Drop Target Reset / #1 Top Drop Target", "Q5", "A3J2-10", ["sw45", "sw48"]),
    4: ("#2 / #3 Top Drop Target Knockdown", "Q6", "A3J2-11", ["sw47", "sw46"]),
    5: ("#4 / #5 Top Drop Target Knockdown", "Q7", "A3J2-12", ["sw45", "sw44"]),
    6: ("#6 / #7 Top Drop Target Knockdown", "Q3", "A3J2-5", ["sw43", "sw42"]),
    7: ("Shield of the Gods Post", "Q4", "A3J1-5", ["Post"]),
    8: ("Outhole / Saucer Kicker", "Q8", "A3J5-10", ["outhole", "sw19"]),
    9: ("Bottom Left Thumper Bumper", "Q13", "A3J5-12", ["Bumper2"]),
    10: ("Bottom Right Thumper Bumper", "Q14", "A3J5-11", ["Bumper3"]),
    11: ("Top Left Thumper Bumper", "Q9", "A3J5-9", ["Bumper1"]),
    12: ("Top Right Thumper Bumper", "Q10", "A3J5-15", ["Bumper4"]),
    13: ("Left Slingshot", "Q12", "A3J5-13", ["LeftSlingShot"]),
    14: ("Bottom Right Slingshot", "Q11", "A3J5-14", ["RightSlingShot"]),
    15: ("Top Right Slingshot", "Q16", "A3J5-8", ["sw34"]),
}
PAIRED = {1, 2, 3, 4, 5, 6, 8}
# Wire codes of the playfield sheet W-1192-31c. The sheet does not draw the Shield post coil.
SOLENOID_WIRES = {1: "74", 2: "78", 3: "71", 4: "95", 5: "81", 6: "85", 8: "85", 9: "80", 10: "78", 11: "71", 12: "74", 13: "67", 14: "83", 15: "18"}
SOLENOID_IDS = {i: "coil." + re.sub(r"[^a-z0-9]+", "-", s[0].lower()).strip("-") for i, s in SOLENOIDS.items()}

# Complete A5 channel table: address | SCR | connector | wire | function.
MAIN_LAMPS = """1|Q14|J1-18|58|10K Right Gate Lane
2|Q12|J1-19|60|50K Right Gate Lane
3|Q13|J1-17|57|50K Saucer
4|Q8|J1-23|12|Left and Right Gate Lane Arrow
5|Q9|J1-14|67|2X Left Gate Lane
6|Q10|J1-15|13|1K Medusa Bonus
7|Q11|J1-16|15|5K Medusa Bonus
8|Q4|J1-28|78|9K Medusa Bonus
9|Q1|J1-24|50|Special Saucer
10|Q2|J1-25|75|Top B Arrow
11|Q3|J2-21|47|Shoot Again (Backbox)
12|Q7|J1-27|53|#1 Target Arrow
13|Q16|J2-22|62|Ball in Play
14|Q5|J2-16|34|30K Colossus Bonus
15|Q6|J2-14|12|150K Colossus Bonus
17|Q29|J1-1|41|20K Right Gate Lane
18|Q27|J1-9|43|Special Right Gate Lane
19|Q28|J1-8|51|100K Saucer
20|Q35|J1-3|45|3 Advance Olympus
21|Q34|J1-2|52|3X Left Gate Lane / 2X Bonus
22|Q22|J1-10|23|2K Medusa Bonus
23|Q26|J1-7|34|6K Medusa Bonus
24|Q25|J1-6|25|10K Medusa Bonus
25|Q24|J1-5|48|Saucer Bonus Arrow
26|Q17|J1-11|65|Top A Arrow
27|Q23|J2-8|70|Match
28|Q21|J1-12|61|#2 Target Arrow
29|Q15|J2-23|97|High Score to Date
30|Q18|J2-20|98|60K Colossus Bonus
31|Q19|J2-15|23|Colossus Special
33|Q36|J3-26|43|30K Right Gate Lane
34|Q38|J3-25|36|Solenoid Expander Relay
35|Q44|J3-19|67|150K Saucer
36|Q49|J3-17|13|2 Advance Olympus
37|Q48|J3-16|25|5X Left Gate Lane / 3X Bonus
38|Q37|J3-23|98|3K Medusa Bonus
39|Q32|J3-27|40|7K Medusa Bonus
40|Q20|J1-13|30|20K Medusa Bonus
41|Q42|J3-21|64|Last Ball Extended Play
42|Q41|J3-20|78|60K Medusa Bonus
43|Q40|J3-22|23|Same Player Shoot Again (Playfield)
44|Q39|J3-24|72|#3 Target Arrow
45|Q33|J2-11|95|Game Over
46|Q30|J2-6|10|90K Colossus Bonus
47|Q31|J2-2|20|Top Middle Back Target
49|Q57|J3-1|10|40K Right Gate Lane
50|Q50|J3-12|21|Not Used Main Lamp Channel
51|Q51|J3-15|53|200K Saucer
52|Q54|J3-11|20|1 Advance Olympus
53|Q55|J3-9|15|50K Left Gate Lane / 5X Bonus
54|Q60|J3-3|81|4K Medusa Bonus
55|Q59|J3-4|14|8K Medusa Bonus
56|Q58|J3-2|95|40K Medusa Bonus
57|Q56|J3-10|91|Saucer Extended Play Arrow
58|Q46|J3-18|56|80K Medusa Bonus
59|Q52|J3-13|35|Credit Indicator
60|Q53|J3-14|84|#21 Top of Panel (Right)
61|Q47|J2-10|35|Tilt
62|Q43|J2-7|91|120K Colossus Bonus
63|Q45|J2-1|60|Special Medusa"""

# A9 wiring is read independently from W-1207-10 and W-1255-1.
AUX_PINS = [("J2-7", "10"), ("J2-4", "15"), ("J2-8", "51"), ("J2-10", "80"), ("J2-9", "54"), ("J2-6", "45"), ("J2-5", "60"),
            ("J2-14", "12"), ("J2-11", "18"), ("J2-15", "52"), ("J2-18", "57"), ("J2-17", "43"), ("J2-13", "40"), ("J2-12", "62"),
            ("J3-8", "13"), ("J3-3", "20"), ("J3-9", "53"), ("J3-11", "70"), ("J3-10", "25"), ("J3-7", "82"), ("J3-4", "95"),
            ("J3-15", "14"), ("J3-12", "21"), ("J3-16", "56"), ("J3-18", "72"), ("J3-17", "23"), ("J3-14", "27"), ("J3-13", "96")]
DIP_LABELS = {6: "Top Center Back Target Subtract Bonus", 7: "Colossus Bonus Memory", 8: "Movable Flipper Timer",
              14: "High Score Feature", 15: "Left Side Target Arrow Memory", 16: "Medusa Special Threshold",
              21: "Olympus Threshold Selector S21", 22: "Olympus Threshold Selector S22", 23: "Extra Ball Number Memory",
              24: "Medusa Bonus Memory", 25: "Maximum Credits Selector S25", 26: "Maximum Credits Selector S26",
              27: "Credit Display", 28: "Match Feature", 29: "Replays Per Game", 30: "Saucer Olympus Arrow Memory",
              31: "Balls Per Game Selector S31", 32: "Balls Per Game Selector S32"}
for _range, _chute in [(range(1, 6), "I (Left)"), (range(9, 14), "III (Right)"), (range(17, 21), "II (Center)")]:
    DIP_LABELS.update({i: f"Coin {_chute} Pricing S{i}" for i in _range})


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def provenance(*refs: str, status: str = "validated") -> dict:
    return {"status": status, "source_refs": list(refs)}


def na(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def load_objects() -> dict[str, tuple[float, float]]:
    """Normalized table points by object name, and the three display windows as the centres of their segments."""
    points = {item["name"]: (item["x"], item["y"]) for item in load_json(GEOMETRY_PATH)["objects"]}
    for index in range(3):
        # The fourteen segments of two digits are parts of one display window, not emitters to be counted.
        names = [f"a{digit}{segment}" for digit in (2 * index, 2 * index + 1) for segment in range(7)]
        points[f"display.{6 + index}"] = tuple(round(sum(points[name][axis] for name in names) / len(names), 6) for axis in (0, 1))
    return points


def check_table_points(seed: dict, objects: dict[str, tuple[float, float]]) -> dict[str, float]:
    """How far every table object used for a position lies from the same part on the playfield picture.

    Raises when an object is farther than the seed's limit from its part, or when an object that stands in
    a larger opening lies outside that opening.
    """
    checks, page = seed["table_checks"], seed["pages"]["playfield-picture"]
    width, height = page["image"]["width"], page["image"]["height"]
    offsets = {}
    for name, read in checks["objects"].items():
        x, y = page["reads"][read]["pixel"]
        offset = playfield_register.distance(objects[name], (x / width, y / height))
        if offset > checks["limit"]:
            raise ValueError(f"{name}: the table object lies {offset:.4f} from {read} on the playfield picture")
        offsets[name] = round(offset, 4)
    for opening in checks["openings"]:
        left, top, right, bottom = opening["pixel_box"]
        for name in opening["objects"]:
            if not (left / width <= objects[name][0] <= right / width and top / height <= objects[name][1] <= bottom / height):
                raise ValueError(f"{name}: the object lies outside {opening['read']} on the playfield picture")
    return offsets


def check_light_bar(seed: dict, objects: dict[str, tuple[float, float]], bulbs: dict[int, dict]) -> dict:
    """Compare the table's 21 bar bulbs and the three bracket sockets with photographs of the bar.

    Returns the horizontal offsets. The bar stands on the back panel, so a bulb's y is the rear edge.
    """
    bar, bounds = seed["bar"], tuple(seed["bounds"])
    photo = seed["photos"][bar["photo"]]
    size = (photo["image"]["width"], photo["image"]["height"])
    controls = [(tuple(photo["reads"][read]), [objects[name][0] * bounds[0], objects[name][1] * bounds[1], 0.0]) for read, name in photo["controls"].items()]
    camera = photo_cameras.solve_camera(photo["start"], size, controls)

    def level(read: str, height: float) -> tuple[float, float]:
        x, y, _ = photo_cameras.locate_level(camera, size, tuple(photo["reads"][read]), height, bounds)
        if abs(y) > photo_cameras.PANEL_DEPTH:
            raise ValueError(f"{read}: it does not lie on the back panel, but at y {y:.3f}")
        return x, y

    def compare(name: str, measured: float, expected: float, limit: float) -> float:
        offset = round(abs(measured - expected), 4)
        if offset > limit:
            raise ValueError(f"light bar {name}: {offset} from the table's position")
        return offset

    order = [bulb["address"] for bulb in sorted(bulbs.values(), key=lambda bulb: bulb["x"])]
    if order != bar["positions"]:
        raise ValueError("the table's bar does not have the order of the lamp sheet")
    result = {"lit": {}, "back": {}, "bracket": {}}
    for position, read in bar["lit"].items():
        address = order[int(position) - 1]
        result["lit"][address] = compare(str(address), level(read, bar["height"])[0], bulbs[address]["x"], bar["x_limit"])
    # One row of sockets seen at an angle: x = (a * u + b) / (c * u + 1) with three free values.
    rows = [(pixel[0] / 1000, bulbs[address]["x"]) for pixel, address in zip(bar["back"]["reads"], order, strict=True)]
    terms = [([u, 1.0, -u * x], x) for u, x in rows]
    a, b, c = playfield_register._solve([[sum(p[i] * p[j] for p, _ in terms) for j in range(3)] for i in range(3)], [sum(p[i] * x for p, x in terms) for i in range(3)])
    for (u, x), address in zip(rows, order):
        result["back"][address] = compare(str(address), (a * u + b) / (c * u + 1), x, bar["pitch_limit"])
    bracket = bar["bracket"]
    seen = {name: level(read, bracket["height"])[0] for name, read in bracket["level"].items()}
    left, middle, right = (bracket["row"]["reads"][name][0] for name in ("l47b", "l47", "l47d"))
    seen["l47"] = seen["l47b"] + (seen["l47d"] - seen["l47b"]) * (middle - left) / (right - left)
    for name, x in seen.items():
        result["bracket"][name] = compare(name, x, objects[name][0], bar["x_limit"])
    return result


OBJECTS = load_objects()
BULBS = {bulb["address"]: bulb for bulb in load_json(BULBS_PATH)["bulbs"]}
PHOTO_SEED, FRONT_SEED, CAMERA_SEED = load_json(PHOTO_SEED_PATH), load_json(FRONT_SEED_PATH), load_json(CAMERA_SEED_PATH)
TABLE_OFFSETS = check_table_points(PHOTO_SEED, OBJECTS)
OPENING_OBJECTS = {name for opening in PHOTO_SEED["table_checks"]["openings"] for name in opening["objects"]}


def picture_points() -> dict[str, tuple[float, float]]:
    """The slots of the playfield picture that serve the cameras as controls."""
    page = PHOTO_SEED["pages"]["playfield-picture"]
    names = {name.removeprefix("picture:") for photo in CAMERA_SEED["photos"].values() for name in photo["controls"].values() if name.startswith("picture:")}
    return {f"picture:{name}": (page["reads"][name]["pixel"][0] / page["image"]["width"], page["reads"][name]["pixel"][1] / page["image"]["height"]) for name in names}


def measured_points(register: dict) -> dict[str, tuple[float, float]]:
    return {f"measured:{name}": (item["x"], item["y"]) for name, item in register["positions"].items()}


# The front of the board needs parts as controls that the first register has measured.
REGISTER = playfield_register.evaluate(PHOTO_SEED, OBJECTS)
FRONT_REGISTER = playfield_register.evaluate(FRONT_SEED, {**OBJECTS, **measured_points(REGISTER)})
POSITIONS = {**REGISTER["positions"], **FRONT_REGISTER["positions"]}
SEED_POSITIONS = {**PHOTO_SEED["positions"], **FRONT_SEED["positions"]}
CAMERA_OBJECTS = {**OBJECTS, **picture_points(), **measured_points(REGISTER), **measured_points(FRONT_REGISTER)}
CAMERAS = photo_cameras.evaluate(CAMERA_SEED, CAMERA_OBJECTS)
LIGHT_BAR = check_light_bar(CAMERA_SEED, CAMERA_OBJECTS, BULBS)


def check_all_enclosed(positions: dict = POSITIONS) -> None:
    for name, item in positions.items():
        if not item["enclosed"] and "extrapolation" not in item:
            raise ValueError(f"{name}: neither enclosed by controls nor a tested extrapolation")


check_all_enclosed()


def photo_source(page: str) -> str:
    return TABLE if page == "playfield-picture" else f"photo.medusa.{page}"


def point(identifier: str, role: str, xy: tuple[float, float], *refs: str) -> dict:
    return {"id": identifier, "space": "playfield", "role": role, "x": xy[0], "y": xy[1], "provenance": provenance(*dict.fromkeys(refs))}


def from_table(identifier: str, role: str, name: str, *refs: str) -> dict:
    """A table object that has been compared with its insert, slot or hole."""
    parts = {part["object"]: part for part in CAMERA_SEED["parts"].values() if "object" in part}
    shafts = {check["object"] for item in SEED_POSITIONS.values() for check in item["checks"] if "object" in check}
    if name in parts:
        refs = (*(photo_source(page) for reads in photo_cameras._read_sets(parts[name]) for page in reads), *refs)
    elif name not in TABLE_OFFSETS and name not in OPENING_OBJECTS and name not in shafts:
        raise ValueError(f"{name} has no check on the playfield")
    return point(f"{identifier}.{name.lower()}", role, OBJECTS[name], TABLE, *refs)


def measured(identifier: str, role: str, key: str, *refs: str) -> dict:
    """A part measured on photographs with the register."""
    item, seed = POSITIONS[key], SEED_POSITIONS[key]
    pages = [item["page"], *(check["page"] for check in seed["checks"] if "page" in check)]
    return point(identifier, role, (item["x"], item["y"]), *(photo_source(page) for page in pages), *refs)


def extrapolation_note(*keys: str) -> str:
    """The figures that docs/SPATIAL.md asks for wherever the controls do not surround a part."""
    texts = [f"{key.rpartition('.')[2]} ({claim['disagreement']} apart; {playfield_register.extrapolation_figures(claim)})" for key in keys if (claim := POSITIONS[key].get("extrapolation"))]
    return " Extrapolated from photographs of both boards: " + "; ".join(texts) + "." if texts else ""


def raised(identifier: str, role: str, key: str, *refs: str) -> dict:
    """A part above or below the board, located from two photographs."""
    pages = [page for reads in photo_cameras._read_sets(CAMERA_SEED["parts"][key]) for page in reads]
    return point(identifier, role, (CAMERAS["parts"][key]["x"], CAMERAS["parts"][key]["y"]), *(photo_source(page) for page in pages), *refs)


def on_light_bar(identifier: str, x: float, *refs: str) -> dict:
    """A bulb of the bar on the back panel: the table's x, which the photographs confirm, and the rear edge."""
    return point(identifier, "emitter", (x, 0.0), TABLE, photo_source("cpr-assembled"), *refs)


def located(*items: dict) -> dict:
    return {"status": "validated", "placements": list(items)}


def bulb_placement(identifier: str, address: int) -> dict:
    """The table's modelled bulb body, not the glow in front of it."""
    bulb = BULBS[address]
    return located(on_light_bar(f"{identifier}.{bulb['primitive'].lower()}", bulb["x"], MESH, SCHEMATIC, photo_source("light-bar-back"), *((photo_source("light-bar-wiring"),) if address == 100 else ())))


def outhole_projection() -> tuple[float, float]:
    """The rejected reading of the factory location drawing, kept for the spatial report."""
    from drawing_callouts import apply, fit
    seed = load_json(MANUAL_GEOMETRY_PATH)
    x, y = apply(fit([(control["pixel"], OBJECTS[control["object"]]) for control in seed["controls"]]), seed["measurements"]["outhole"]["pixel"])
    return round(x, 6), round(y, 6)


def switch_placements(identifier: str, address: int) -> dict:
    sensor = lambda name: from_table(identifier, "sensor", name, SCHEMATIC, SCRIPT)
    special = {
        8: lambda: [measured(f"{identifier}.outhole", "sensor", "outhole", SCHEMATIC)],
        15: lambda: [raised(f"{identifier}.panel", "sensor", "panel-tilt", SCHEMATIC)],
        18: lambda: [sensor("sw18"), measured(f"{identifier}.sw18a", "sensor", "rebound.right-lane", TABLE, SCHEMATIC), measured(f"{identifier}.sw18b", "sensor", "rebound.right-side", TABLE, SCHEMATIC)],
        25: lambda: [raised(f"{identifier}.sw25", "sensor", "gate-B", SCHEMATIC), raised(f"{identifier}.sw25a", "sensor", "gate-D", SCHEMATIC)],
        26: lambda: [raised(f"{identifier}.sw26", "sensor", "gate-C", SCHEMATIC)],
        28: lambda: [raised(f"{identifier}.sw28", "sensor", "gate-A", SCHEMATIC)],
        34: lambda: [measured(f"{identifier}.sw34", "sensor", "slingshot.upper-right-outer", SCHEMATIC)],
        35: lambda: [measured(f"{identifier}.rightslingshot", "sensor", "slingshot.right-rear", SCHEMATIC), measured(f"{identifier}.rightslingshot-front", "sensor", "slingshot.right-front", SCHEMATIC)],
        36: lambda: [measured(f"{identifier}.leftslingshot", "sensor", "slingshot.left-rear", SCHEMATIC), measured(f"{identifier}.leftslingshot-front", "sensor", "slingshot.left-front", SCHEMATIC)],
        41: lambda: [raised(f"{identifier}.sw33", "sensor", "movable-flipper-contact", SCHEMATIC)],
    }
    return located(*(special[address]() if address in special else [sensor(name) for name in SWITCH_OBJECTS[address]]))


def coil_placements(identifier: str, address: int) -> dict:
    def effect(name: str) -> dict:
        if name == "outhole":
            return measured(f"{identifier}.outhole", "effect", "outhole", SCHEMATIC)
        if name == "sw33":
            return raised(f"{identifier}.sw33", "effect", "movable-flipper-contact", SCHEMATIC)
        slingshot = {"LeftSlingShot": "slingshot.left-middle", "RightSlingShot": "slingshot.right-middle", "sw34": "slingshot.upper-right-inner"}
        if name in slingshot:
            return measured(f"{identifier}.{name.lower()}", "effect", slingshot[name], SCHEMATIC)
        return from_table(identifier, "effect", name, SCHEMATIC, SCRIPT)
    return located(*(effect(name) for name in SOLENOIDS[address][3]))


def device(identifier: str, label: str, kind: str, group: str, address: int, refs: tuple[str, ...], *, availability: str = "used", status: str = "validated", **extra) -> dict:
    ns = {"switch": "switch", "dip": "dip", "solenoid": "solenoid", "lamp": "lamp"}[group]
    aliases = [{"namespace": f"pinmame.{ns}", "value": str(address)}]
    if group in {"switch", "solenoid", "lamp"} and address >= 0:
        aliases.extend({"namespace": f"vpe-legacy.{ns}", "value": a} for a in dict.fromkeys([str(address), f"{address:02}", f"{address:03}"]))
    return {"id": identifier, "label": label, "kind": kind, "binding": {"group": f"pinmame.{'input' if group in {'switch', 'dip'} else 'output'}.{group}", "device": address},
            "aliases": aliases, "availability": availability, "provenance": provenance(*refs, status=status), **extra}


SWITCH_NOTES = {
    8: " The outhole is a hole of its own at the front edge, measured on photographs of both boards. The table has only a serve anchor and a catcher there.",
    12: " The identification table says KICKER; the matrix and the game's own parts row name a standup target, and there is no coil.",
    15: " Three contacts share the address. The playfield sheet draws one on the board: a leaf switch with a weighted blade that hangs below the front right corner, placed here at its stack. The plumb bob and the roll cage are in the cabinet, drawn on the same strobe and return.",
    18: " Three contacts: behind the four drop targets, on the right wall of the shooter lane at the top and on the right wall above the bank. The last two are placed at the holes their actuators pass through.",
    25: " Two wire gates, each placed halfway between the two bearings of its wire.",
    26: " A wire gate, placed halfway between the two bearings of its wire.",
    28: " A wire gate, placed halfway between the two bearings of its wire.",
    31: " Two star rollover buttons. Each is lit by a general illumination bulb of its own.",
    32: " Two contacts, one for each outlane.",
    34: " One leaf switch at the outer end of the rubber.",
    35: " Two leaf switches in parallel, at the two ends of the rubber.",
    36: " Two leaf switches in parallel, at the two ends of the rubber.",
    **dict.fromkeys((37, 38, 40), " The retained table's script gives this number to another bumper. Figure V of the manual and the ROM's own answer to each switch settle the pairing; the table's handler is a defect."),
    41: " The playfield sheet notes CLOSED WHEN MOVABLE FLIPPERS ARE OPEN and calls it MOVABLE FLIPPER END OF STROKE. It is the leaf stack below the zipper, found on both undersides by the wires of its strobe and return and located from the two photographs. It is not a winding's end-of-stroke contact.",
}


CABINET_ROLES = {6: "cabinet.credit-button", 9: "cabinet.coin-door", 10: "cabinet.coin-door", 11: "cabinet.coin-door", 16: "cabinet.slam-tilt", 17: "cabinet.post-button"}


def build_inputs() -> list[dict]:
    result = []
    for address, label in [(-7, "Self Test"), (-6, "CPU Diagnostic"), (-5, "Sound Diagnostic")]:
        result.append(device(f"switch.diagnostic-{abs(address)}", label, "switch", "switch", address, (CORE, SCHEMATIC),
                             roles=["service.self-test" if address == -7 else "service.diagnostic"], normally_closed=False, physical={"location": "coin door" if address == -7 else "backbox", "notes": "Direct diagnostic namespace; not a numbered matrix position."}, spatial=na("cabinet_or_service", CORE, SCHEMATIC)))
    for address in range(1, 49):
        identifier = f"switch.matrix-{address}"
        row, col = (address - 1) % 8, (address - 1) // 8
        wire, pin = ROW_WIRES[row]
        notes = "The own-game matrix draws a normally open contact; public sequential address = 8 * strobe + return + 1."
        if address in {5, 7}:
            result.append(device(identifier, f"Not Used Matrix Position {address}", "switch", "switch", address, (MANUAL, SCHEMATIC), availability="unused", physical={"notes": "Blank identification row and starred NOT USED matrix position; no load inferred from the generic Bally keyboard port."}, spatial=na("unused", MANUAL, SCHEMATIC)))
            continue
        extra = {"normally_closed": False, "wiring": {"board": "MPU A4", "drive_wire": COLUMN_WIRES[col][0], "drive_connection": COLUMN_WIRES[col][1], "return_wire": wire, "return_connection": f"A4J2-{pin}"}}
        if address in CABINET_SWITCHES:
            extra["spatial"] = na("cabinet_or_service", MANUAL, SCHEMATIC)
            extra["roles"] = [CABINET_ROLES[address]]
        else:
            extra["spatial"] = switch_placements(identifier, address)
        notes += SWITCH_NOTES.get(address, "")
        if address == 8:
            notes += extrapolation_note("outhole")
        extra["physical"] = {"notes": notes}
        item = device(identifier, SWITCH_LABELS[address], "switch", "switch", address, (MANUAL, SCHEMATIC, PARTS, CORE, SCRIPT, RUNTIME, *((photo_source("cpr-underside-wired"), photo_source("old-underside-wired")) if address in {15, 41} else ())), **extra)
        item["aliases"].append({"namespace": "manual.self-test", "value": f"{address:02}"})
        result.append(item)
    for address in range(81, 89):
        used = address in {82, 84}
        label = ("Right" if address == 82 else "Left") + " Flipper Button" if used else f"Unused Synthetic Flipper Column Position {address}"
        result.append(device(f"switch.flipper-column-{address}", label, "switch", "switch", address, (CORE, LIBRARY, SCHEMATIC), availability="used" if used else "unused",
                             **({"normally_closed": False, "roles": [f"flipper.{'right' if address == 82 else 'left'}.button"]} if used else {}), spatial=na("cabinet_or_service" if used else "unused", CORE, SCHEMATIC),
                             physical={"notes": "FLIP_SW(FLIP_L) has no FLIP_SWNO matrix copy. The ROM scans six matrix columns, never this column. Bally.vbs writes82/84 and core_updateSw synthesizes the enabled right45/46 and left47/48 pairs. Other bits produce no fitted additional control."}))
    for address in range(1, 33):
        result.append(device(f"dip.s{address}", DIP_LABELS[address], "dip_switch", "dip", address, (MANUAL, CORE), spatial=na("dip_switch", MANUAL), physical={"location": "MPU A4, backbox", "notes": f"Physical option switch S{address}; one of four eight-position banks S1-8, S9-16, S17-24, S25-32. Exact setting tables and adjustments are in the retained manual, PDF8-10."}))
    return result


def build_outputs() -> list[dict]:
    result = []
    for address, (label, q, pin, _) in SOLENOIDS.items():
        identifier = SOLENOID_IDS[address]
        notes = "Own-game A3 decoder output index +1 equals this public address; the ROM's self-test display independently pairs the printed number."
        if address in {1, 2}:
            notes += " The zipper effect is placed at the mechanism's leaf switch below the board."
        elif address in {13, 14, 15}:
            notes += " Placed at the slot through which the coil's arm pushes the rubber."
        else:
            notes += " Placed at the part that the coil moves, not at the winding."
        if address in PAIRED:
            notes += " Lamp34=0 selects the first named load; Lamp34=1 selects the second. Callback numbers25-30/32 are table-local dispatch labels and are not public outputs. Wiring and part numbers for each alternative are retained in the excerpts."
        if address == 1:
            notes += " The knocker is in the cabinet, although the playfield sheet draws its coil too; only the zipper effect is placed."
        spatial = coil_placements(identifier, address)
        if address in {3, 4, 5, 6}:
            notes += " The retained script reverses its seven-target SolHit indices against the factory identification and A3 wiring. The placements follow the game's own drawing and the ROM's self-test; the callback reversal is a table defect."
        if address == 8:
            notes += extrapolation_note("outhole")
        if address == 7:
            notes += " The playfield sheet does not draw this coil, so its wire colour is not recorded."
        wiring = {"board": "Solenoid Driver A3 AS-2518-22", "driver_transistor": q, "drive_connection": pin, "power_connection": "A2J1-7", "power_wire": "60, behind the 1 A playfield fuse 30", "nominal_voltage_v": 43, "voltage_type": "dc"}
        if address in SOLENOID_WIRES:
            wiring["drive_wire"] = SOLENOID_WIRES[address]
        item = device(identifier, label, "coil", "solenoid", address, (MANUAL, SCHEMATIC, PARTS, CORE, SCRIPT, RUNTIME), physical={"notes": notes}, wiring=wiring, spatial=spatial)
        tests = [address]
        if address in PAIRED:
            tests.append(dict(zip([1, 2, 3, 4, 5, 6, 8], range(16, 23)))[address])
        item["aliases"].extend({"namespace": "manual.solenoid-self-test", "value": f"{n:02}"} for n in tests)
        result.append(item)
    for address, label, kind, availability, note in [
        (17, "Playfield Display Data Strobe PB4", "control_signal", "used", "The own-game W-1255-1 panel feature display connector6A1J1-15 reaches A4J4-5 on wire36. INITGAME2's final0x10 argument is hw.display, not gameSpecific1: by35.c pia1b_w latches bcd[5] and calls by35_dispStrobe(0x20) on a PB4 rising edge. The same PB4 bit is published, inverted, at continuous17. A3 Q17's N/U load pin does not make this meaningful display strobe unused. LISY's Medusa case independently declares J4-5 a strobe."),
        (18, "Coin Lockout Door", "coil", "used", "A3 Q19/J2-8, PB5, physical FO-36-7000 coin lockout. Printed Self Test23."),
        (19, "K1 Flipper Enable Relay", "relay", "used", "A3 Q15/K1 PB6. Printed Self Test24. The relay enables four cabinet-wired flipper coils. The retained table also uses it to toggle GI helpers; that is not the physical GI wiring."),
        (20, "Sixth Switch Column Strobe ST5", "control_signal", "used", "A4J4-8 supplies ST5 on the own-game matrix. by35.c reads PB7 for column6; its public continuous mirror20 is a strobe, not an extra coil. A3 Q18's load pins are N/U."),
    ]:
        roles = {18: {"roles": ["cabinet.coin-door"]}, 19: {"roles": ["cabinet.relay"]}}.get(address, {})
        item = device(f"solenoid.continuous-{address}", label, kind, "solenoid", address, (CORE, SCHEMATIC, RUNTIME), availability=availability, status="candidate" if availability == "unknown" else "validated", physical={"notes": note}, spatial=na("cabinet_or_service" if address in {18, 19} else "internal_nonvisual", CORE, SCHEMATIC), **roles)
        if address in {18, 19}:
            item["aliases"].append({"namespace": "manual.solenoid-self-test", "value": str(address + 5)})
        result.append(item)
    for address in [45, 46, 47, 48]:
        side = "Right" if address < 47 else "Left"
        virtual = address in {45, 47}
        identifier = f"flipper.{side.lower()}-{address}"
        extra = {"physical": {"notes": "Synthetic enabled button state; both members of the pair rise together, with no physical winding/EOS timing measurement. One cabinet button operates the upper and lower flipper on that side. Duplicate state does not create another coil."}}
        extra["spatial"] = na("virtual", CORE) if virtual else located(*(from_table(identifier, "effect", f"{side}Flipper{suffix}", SCHEMATIC) for suffix in ("", "2")))
        if not virtual:
            pin, wire, link = ("A3J1-9", "70", "83") if side == "Right" else ("A3J1-8", "40", "18")
            extra["wiring"] = {"board": "Solenoid Driver A3 AS-2518-22", "drive_connection": pin, "drive_wire": wire, "power_connection": "A2J1-7", "power_wire": "60", "nominal_voltage_v": 43, "voltage_type": "dc"}
            extra["physical"]["notes"] += f" The driver wire feeds the lower flipper; a normally open contact on the lower flipper passes it to the upper one on wire {link}."
        result.append(device(identifier, f"{side} Flipper {'State Mirror' if virtual else 'Pair'}", "virtual" if virtual else "coil", "solenoid", address, (CORE, LIBRARY, SCHEMATIC, PARTS), **extra))
    for line in MAIN_LAMPS.splitlines():
        address, q, pin, wire, label = line.split("|")
        address = int(address)
        identifier = f"lamp.main-{address}"
        notes = f"A5 MC14514 decoder U{(address - 1) // 16 + 1}, S{(address - 1) % 16}, {q}. The excerpt keeps every connector branch, the N/U ones included."
        refs = [SCHEMATIC, CORE, SCRIPT]
        backbox = address in {11, 13, 27, 29, 45, 61}
        extra = {"wiring": {"board": "Lamp Driver A5 AS-2518-23", "driver_transistor": q, "drive_connection": f"A5{pin}", "drive_wire": wire, "nominal_voltage_v": 5.4, "voltage_type": "dc"}}
        if not backbox:
            extra["wiring"].update({"power_connection": "A2J1-5", "power_wire": "20"})
        kind, availability = "lamp", "used"
        if address == 34:
            kind = "relay"
            extra["roles"] = ["internal.solenoid-expander-gate"]
            extra["spatial"] = na("internal_nonvisual", SCHEMATIC)
            notes += " It feeds the solenoid expander A15 at J1-2, SCR ANODE LAMP DRIVER, and the expander's own indicator lamp beside it. It is a relay drive, not a playfield lamp."
        elif address == 50:
            availability = "unused"
            extra["spatial"] = na("unused", SCHEMATIC)
            notes += " Its only output pin is printed N/U and no lamp is fitted. The ROM lights the address in its lamp test."
        elif backbox:
            extra["spatial"] = na("cabinet_or_service", SCHEMATIC)
            extra["roles"] = ["cabinet.backglass"]
        elif address == 59:
            extra["spatial"] = located(measured(f"{identifier}.credit", "emitter", "lamp.credit", SCHEMATIC))
            notes += " A socket of its own at the front left, found on every photograph of that corner. The table draws its light 0.022 of the playfield away on the apron, so the measured position is used." + extrapolation_note("lamp.credit")
        elif address == 47:
            extra["spatial"] = located(on_light_bar(f"{identifier}.l47", OBJECTS["l47"][0], SCHEMATIC, photo_source("light-bar-ruler")))
            notes += " One bulb, the middle one of three on the bracket of the rear light bar, behind the middle back target: it has the feature lamp wire 20. The outer two, behind the left and right back targets, are general illumination. The retained table flashes all three from this address; that is a defect of the table. The bulb stands on the back panel, so its y is the rear edge."
        elif address == 60:
            extra["spatial"] = bulb_placement(identifier, address)
            notes += " Position 21, the last bulb at the player's right on the rear light bar. The bar stands on the back panel, so its y is the rear edge."
        else:
            # The table lights 14 and 46 at each other's inserts; the ROM pays the award of the manual's lamp.
            anchors = {14: ["l46"], 46: ["l14"], **{shared: [f"l{shared}", f"l{shared}_1"] for shared in (4, 21, 37, 53)}}.get(address, [f"l{address}"])
            extra["spatial"] = located(*(from_table(identifier, "emitter", name, SCHEMATIC, *((COLOSSUS,) if address in {14, 46} else (SCRIPT,))) for name in anchors))
            if len(anchors) == 2:
                notes += " Two inserts share the circuit."
            if address in {14, 46}:
                refs.append(COLOSSUS)
                notes += f" The retained table lights the insert marked {90 if address == 14 else 30} from this address. The machine does not: both wiring sheets print {30 if address == 14 else 90}K, and in the retained runs the ROM pays {30 if address == 14 else 90},000 for the bank completed while it is the only lit Colossus lamp. It is placed at the insert marked {30 if address == 14 else 90}."
            if address == 46:
                notes += " The playfield sheet prints wire 10 for this pin, the back box sheet 85."
        extra["physical"] = {"notes": notes}
        result.append(device(identifier, label, kind, "lamp", address, tuple(refs), availability=availability, **extra))
    for data_line in range(4):
        for selector in range(15):
            address = 65 + 16 * data_line + selector
            if selector >= 7:
                result.append(unused_auxiliary_lamp(address, selector))
                continue
            identifier = f"lamp.aux-{address}"
            pin, wire = AUX_PINS[data_line * 7 + selector]
            refs = [SCHEMATIC, CORE, SCRIPT]
            if selector < 5:
                n = selector * 4 + data_line + 1
                label = f"Olympus Top Panel #{n}"
                notes = f"Position {n} of the 21 bulbs on the rear light bar, counted from the player's left. The bar stands on the back panel, so its y is the rear edge."
                if address == 84:
                    notes += " The auxiliary driver sheet prints #4 at this pin; the playfield panel sheet prints #14."
                if address == 100:
                    notes += " Both sheets print #3 at this pin, like the one of lamp 97. The photograph of the bar's wiring settles it: the solid orange wire 70 of this pin goes to the 15th socket."
                    refs.append(photo_source("light-bar-wiring"))
                spatial = bulb_placement(identifier, address)
            elif selector == 5 or address == 71:
                n = {70: 1, 86: 2, 102: 3, 118: 4, 71: 5}[address]
                label = f"#{n} Shooter Lane Rollover Button and Gorgon Bonus"
                notes = "The playfield panel sheet draws two lamps on this circuit: one below the star button in the shooter lane and one below a Gorgon insert."
                if address in {70, 86}:
                    notes += " Which of the two front Gorgon inserts is which shows on the wired underside: the one on the player's right has the solid green wire 40 of lamp 86."
                    refs.append(photo_source("cpr-underside-wired"))
                spatial = located(*(from_table(identifier, "emitter", name, SCHEMATIC, SCRIPT) for name in (f"l{address}", f"l{address}_1")))
            else:
                label = {87: "Ready Shooter Lane", 103: "Aim Shooter Lane", 119: "Fire Shooter Lane"}[address]
                notes = "An insert in the shooter lane."
                spatial = located(from_table(identifier, "emitter", f"l{address}", SCHEMATIC, SCRIPT))
            result.append(device(identifier, label, "lamp", "lamp", address, tuple(refs), physical={"notes": notes}, spatial=spatial,
                                 wiring={"board": "Auxiliary Lamp Driver A9 AS-2518-52", "driver_transistor": f"Q{data_line * 7 + selector + 1}", "drive_connection": f"A9{pin}", "drive_wire": wire, "nominal_voltage_v": 5.4, "voltage_type": "dc"}))
    result.append(general_illumination())
    result.extend(illumination_string(*row) for row in GI_STRINGS)
    return result


def unused_auxiliary_lamp(address: int, selector: int) -> dict:
    if selector == 7:
        label = f"Unloaded A9 S7 Channel {address}"
        note = "Output 7 of an auxiliary decoder. It has no SCR and no pin, so no lamp is fitted. The ROM's lamp loop does write selector 7, so PinMAME can report the address in the lamp test."
    else:
        twin = address - 8
        label = f"Unused Mirror of Lamp {twin}"
        note = (
            f"No output of its own. The auxiliary board latches three selector bits, so selector {selector} would drive the output of selector {selector - 8}, public lamp {twin}. "
            "PinMAME keeps the fourth bit and would report the lamp here if a program strobed the selector. No Medusa program does: the only loop that writes lamp data to this board counts the selectors from 0 to 7, in both ROM sets, and the display interrupt latches 15, which selects nothing."
        )
    return device(f"lamp.aux-{address}", label, "lamp", "lamp", address, (SCHEMATIC, CORE, AUX_SCAN), availability="unused", physical={"notes": note}, spatial=na("unused", SCHEMATIC, CORE))


ILLUMINATION = "gi.general-illumination"
ILLUMINATION_NOTE = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def general_illumination() -> dict:
    keys = sorted(key for key in POSITIONS if key.startswith("gi."))
    bumpers = {"bumper-left-top": "Bumper1", "bumper-right-top": "Bumper4", "bumper-left-bottom": "Bumper2", "bumper-right-bottom": "Bumper3"}
    stars = {"outlane-button-left": "sw31", "outlane-button-right": "sw31a"}
    brackets = {"back-target-left": "l47b", "back-target-right": "l47d"}
    items = [
        *(measured(f"{ILLUMINATION}.{key.removeprefix('gi.')}", "emitter", key) for key in keys),
        *({**from_table(ILLUMINATION, "emitter", obj, photo_source("cpr-lit")), "id": f"{ILLUMINATION}.{name}"} for name, obj in {**bumpers, **stars}.items()),
        *(on_light_bar(f"{ILLUMINATION}.{name}", OBJECTS[obj][0], photo_source("light-bar-ruler")) for name, obj in brackets.items()),
    ]
    return {
        "id": ILLUMINATION, "label": "Playfield General Illumination", "kind": "gi", "binding": {"group": "physical.output.gi", "device": 1}, "aliases": [], "availability": "used",
        "physical": {
            "location": "Playfield", "quantity": len(items),
            "notes": (
                f"{ILLUMINATION_NOTE} The playfield sheet prints no count. The {len(items)} sockets were counted on photographs of both boards of one machine: every socket there belongs to a switched lamp or to this list. "
                "Four stand in the outer slots of the two front slingshots and one in that of the top right slingshot, three behind the left side targets, one in each thumper bumper, one below each outlane star button, one beside the Shield post, two beside the right target bank, two in the lane guides, eight along the rear and the upper sides, and two on the rear light bar behind the left and right back targets. "
                "Two below each lower flipper shine through windows in the board. Those four are switched: a normally closed contact on the upper left flipper feeds the left pair on wire 75, one on the upper right flipper the right pair on wire 20, so each pair goes dark while its flipper button is held."
                f"{extrapolation_note(*keys)}"
            ),
        },
        "wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": "A2J1-4, A2J1-1", "power_wire": "10 (A2J1-4), 70 (A2J1-1)", "return_connection": "A2J1-6, A2J1-3", "return_wire": "40 (A2J1-6), 50 (A2J1-3)", "nominal_voltage_v": 5.9, "voltage_type": "ac"},
        "provenance": provenance(SCHEMATIC, PROFILE, *(photo_source(page) for page in ("cpr-underside-sockets", "cpr-underside-front", "old-underside-sockets", "cpr-lit", "light-bar-ruler"))),
        "spatial": located(*items),
    }


GI_STRINGS = (
    ("gi.back-box", "Back Box General Illumination", 2, None, "Back box insert A1", "cabinet.backglass", "A2J4-8, A2J4-9", "10 and 70", "A2J4-1, A2J4-4", "50 and 40", "The back box sheet draws one lamp symbol for \"GEN ILL. LAMPS ( )\" and leaves the count blank."),
    ("gi.coin-door", "Coin Door General Illumination", 4, 3, "Coin door", "cabinet.coin-door", "A2J2-6", "38", "A2J2-3", "41", "The cabinet sheet draws three lamps on the GEN. ILL. BUS."),
)


def illumination_string(identifier: str, label: str, number: int, quantity: int | None, location: str, role: str, feed: str, feed_wire: str, back: str, back_wire: str, drawn: str) -> dict:
    return {
        "id": identifier, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": number}, "aliases": [], "availability": "used", "roles": [role],
        "physical": {"location": location, **({"quantity": quantity} if quantity else {}), "notes": f"{drawn} {ILLUMINATION_NOTE}"},
        "wiring": {"board": "Transformer and rectifier A2, uncontrolled", "power_connection": feed, "power_wire": feed_wire, "return_connection": back, "return_wire": back_wire, "nominal_voltage_v": 5.9, "voltage_type": "ac"},
        "provenance": provenance(SCHEMATIC, PROFILE), "spatial": na("cabinet_or_service", SCHEMATIC),
    }


def build_displays() -> list[dict]:
    result = []
    for i, start in enumerate([1, 9, 17, 25, 35, 38, 42, 44, 46]):
        label = f"Player {i + 1} Score" if i < 4 else ["Credits", "Ball in Play / Match", "Extended Play Time Units", "Like Numbers", "Shield of the Gods Bonus"][i - 4]
        identifier = f"display.{i}"
        item = {"id": identifier, "label": label, "kind": "segment", "controller_index": i, "segment_start": start, "width": 7 if i < 4 else 2, "height": 1,
                "physical_location": "cabinet_or_service" if i < 6 else "playfield", "provenance": provenance(CORE, MANUAL, SCHEMATIC, PARTS)}
        item["spatial"] = na("cabinet_or_service", CORE, MANUAL) if i < 6 else located({**from_table(identifier, "display", f"display.{i}", CORE, MANUAL, SCRIPT), "id": f"{identifier}.segment-region"})
        result.append(item)
    return result


def build_mechanisms() -> list[dict]:
    specs = [
        ("outhole", "Outhole and Manual Shooter", "kicker", [SOLENOID_IDS[8]], ["switch.matrix-8"], "One-ball outhole returns a drained ball to the manual shooter. Public8 with lamp34=0 ejects it; the same public address with lamp34=1 ejects the saucer. The ball stack is table routing, not an extra trough. Drain collection does not directly actuate the outhole contact.", None),
        ("saucer", "Neptune's Cove Saucer", "kicker", [SOLENOID_IDS[8]], ["switch.matrix-19"], "Upper-left saucer retains the ball on switch19 until public8 with lamp34=1 kicks it to play. The script uses InitSaucer sw19,19,155,8; angle155 and speed8 are table tuning, not factory geometry or physical timing.", "ASE-482-53"),
        ("right-targets", "Right Four Drop Target Bank", "drop_target_bank", [SOLENOID_IDS[2]], [f"switch.matrix-{n}" for n in range(1, 5)], "Four mechanically latching targets A(top) through D(bottom), switches4 through1. Public2 with lamp34=0 raises the bank. Targets remain down until reset; their make contacts follow target state. Completing all four collects Colossus, adds extended-play units and stops the right like-number digit.", "ASE-2795-73"),
        ("memory-targets", "Seven Olympus Memory Drop Targets", "drop_target_bank", [SOLENOID_IDS[n] for n in [3, 4, 5, 6]], [f"switch.matrix-{n}" for n in range(42, 49)], "Seven targets ordered left-to-right48..42. Public3 lamp34=0 resets the bank; individual knockdowns are target1=public3 gated,2=public4 ungated,3=public4 gated,4=public5 ungated,5=public5 gated,6=public6 ungated,7=public6 gated. Preserve target memory and ROM-directed knockdown; a plain reset-only bank loses the feature. Held contacts must be released when the physical reset succeeds, otherwise the ROM retries. The generic parts drawing illustrates a four-target memory unit; it does not prove the coil count of this seven-target variant.", "ASE-3038-4"),
        ("zipper", "Time Locked Zipper Flippers", "other", [SOLENOID_IDS[1], SOLENOID_IDS[2], "flipper.left-48", "flipper.right-46"], ["switch.matrix-41"], "The two upper flippers rotate normally and translate inward/outward as one latched linkage. Public1 with lamp34=1 opens the linkage; public2 gated closes it. Switch41 closes at the open position. The retained script substitutes alternate flipper objects and writes41 itself; that is a routing model, not two extra fitted flippers. Top target hits close the zipper. It reopens on timer expiry or when the ball leaves the upper area. DIP8 chooses accumulated10-second extensions versus a reset10-second interval. The parts drawing separately identifies the NB-24-1500 reset coil, GT-30-1300 latch coil, springs/linkage and both flipper assemblies; do not confuse winding EOS switches with matrix41.", "ASE-2397-4"),
        ("shield", "Shield of the Gods Post", "other", [SOLENOID_IDS[7]], ["switch.matrix-17"], "Cabinet action button17 requests the ROM-controlled post pulse7. A rubbered post between the lower flippers returns a ball toward play. It starts with five credits, lane shots add credits, unused credits score10000 each at bonus. The table models its impulse with a plunger and two alternate walls; those are one mechanism, not three physical posts. Post returns when drive releases; do not hold the table impulse from a button directly.", "ASE-2593-7"),
        ("flippers", "Four Cabinet-Wired Flippers", "other", ["flipper.left-48", "flipper.right-46", "solenoid.continuous-19"], ["switch.flipper-column-82", "switch.flipper-column-84"], "K1 enables four physical dual-winding flipper coils, two per cabinet button. Upper flippers are part of the zipper. Public45/46 and47/48 are synthetic pairs, not independent power/hold observations. Physical winding EOS contacts and lower-flipper illumination contacts are documented in the wiring and zipper assembly, separate from matrix41.", None),
        ("reflexes", "Four Bumpers and Three Slingshots", "other", [SOLENOID_IDS[n] for n in range(9, 16)], [f"switch.matrix-{n}" for n in range(34, 41)], "ROM causality confirmed separately:37->12,38->11,39->10,40->9,34->15,35->14,36->13. Each switch is stimulated separately in the retained gameplay trace. Physical locations follow Figure V; the table's first, second and fourth bumper handlers are rotated against those labels.", None),
        ("expander", "AS-2518-66 Solenoid Expander", "other", ["lamp.main-34"], [], "Lamp34 drives the expander optocoupler/relay and its internal indicator. Relay contacts select alternative loads for public1..6 and8. Use the lamp state at the output transition, as the retained script does. There is no public solenoid25..32 bank. The board is not a playfield lamp circuit merely because its gate uses the lamp callback.", "AS-2518-66"),
        ("gi", "General Illumination and Flipper Lamps", "other", [ILLUMINATION], [], "The playfield string runs on 5.9 V ac from the transformer whenever the machine is on; no driver and no PinMAME output switches it. Four of its sockets light the translucent lower flippers through windows in the board, two for each flipper. They hang behind a normally closed contact on the upper flipper of the same side, so holding the left button darkens the lower left flipper and holding the right button the lower right one. The feed behind the contact is wire 75 on the left and 20 on the right. The script switches its light helpers from the flipper-enable relay and the ball count instead; that is not how the machine is wired.", None),
    ]
    result = []
    for name, label, kind, acts, sensors, behavior, part in specs:
        if name in {"outhole", "saucer", "right-targets", "memory-targets", "zipper"}:
            acts = []
            behavior += " Shared public-driver ownership is recorded once under mechanism.expander; the exact selected loads are stated here and in its relay relationships."
        if name == "expander":
            acts = ["lamp.main-34"] + [SOLENOID_IDS[n] for n in sorted(PAIRED)]
        item = {"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": acts, "sensors": sensors, "behavior": behavior, "provenance": provenance(MANUAL, SCHEMATIC, PARTS, SCRIPT, CORE, RUNTIME)}
        if name in {"zipper", "gi"}:
            item["provenance"]["source_refs"].append(PHOTOS)
        if name == "gi":
            item["provenance"]["source_refs"].append(photo_source("cpr-underside-front"))
        if part:
            item["assembly_part_number"] = part
        result.append(item)
    return result


def excerpt(name: str, locator: str, *, reviewed: bool = True) -> dict:
    path = EXCERPTS / name
    if not path.is_file():
        raise ValueError(f"Missing required Medusa excerpt: {path}")
    item = {"id": "excerpt.medusa." + path.stem, "path": path.relative_to(ROOT).as_posix(), "sha256": digest(path), "locator": locator, "method": "mixed", "transcribed_by": "curator", "reviewed": reviewed}
    if name == "manual-geometry.md":
        item.update({"image": (EXCERPTS / "manual-figure-v.webp").relative_to(ROOT).as_posix(), "image_sha256": "ddafa8955456e383b65c3e4ec73161db51d39b6fabf967d9d32620a3fc1e3387", "image_derivation": "Bally_1981_Medusa_Manual.pdf page 18, crop box 0.025,0.06,0.6,0.9, scanned page rendered at its native resolution (embedded image xref 119, 2388px across 33.17in), rendered at 72 dpi, grayscale, 1374x2654 WebP quality 70"})
    return item


def build_sources() -> list[dict]:
    common = {"license": "Copyright Bally Manufacturing Corporation; factual excerpts only, original retained locally", "attribution": "Bally Manufacturing Corporation,1981; scans hosted by IPDB and PinWiki"}
    sources = [
        {"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION, "sha256": "1c00fca170c7549a399a89fb0f76d4318fce08a6620becd4558fe8cb803bf00d", "locator": "src/wpc/by35games.c:23-40,1292-1332 medusaDisp, INITGAME2 and medusaa init alias; by35.c pia0b_r,pia1b_w,by35_lampStrobe; core.c core_updateSw; core.h flipper bits; lisy/lisy35.c case4 Medusa", "license": "BSD-3-Clause", "attribution": "PinMAME contributors", "excerpts": [excerpt("pinmame.md", "Pinned source paths and hashes, exact macro argument roles")]},
        {"id": MANUAL, "kind": "manual", "uri": "https://www.ipdb.org/files/1565/Bally_1981_Medusa_Manual.pdf", "source_id": "1565", "revision": "Bally game1245 FO713,1981", "sha256": MANUAL_HASH, "original_filename": "Bally_1981_Medusa_Manual.pdf", "acquired_at": "2026-10-29T11:31:06.809390Z", "locator": "IPDB machine https://www.ipdb.org/machine.cgi?id=1565; PDF6-10 rules/options,16 service,17 identification,18 FigureV,19 parts; Windows.Media.Ocr plus native visual check", "excerpts": [excerpt("manual-io.md", "PDF17-18"), excerpt("rules-parts.md", "PDF6-10,16,19 and parts-catalog Medusa section")], **common},
        {"id": SCHEMATIC, "kind": "manual", "uri": "https://www.ipdb.org/files/1565/Bally_1981_Medusa_Schematics_paginated.pdf", "source_id": "1565", "revision": "Bally game1245 schematics", "sha256": SCHEMATIC_HASH, "original_filename": "Bally_1981_Medusa_Schematics_paginated.pdf", "acquired_at": "2026-10-29T11:31:08.137354Z", "locator": "IPDB machine1565; PDF1 cabinet,2 playfield W-1192-31c,3 playfield panel W-1255-1,4 back box W-1187-31,5 A5,6 A3,7 A9,11 expander; Windows.Media.Ocr and native images", "excerpts": [excerpt("manual-io.md", "PDF2 matrix"), excerpt("schematic-a5-a3.md", "PDF5-6 full output/connector regions", reviewed=False), excerpt("schematic-a9.md", "PDF3,7 complete auxiliary rows"), excerpt("rules-parts.md", "PDF2,11 GI/expander"), excerpt("schematic-playfield.md", "PDF2 complete lamp, coil, switch and general illumination rows"), excerpt("schematic-back-box-and-cabinet.md", "PDF1 and 4: cabinet circuits, back box insert lamps, general illumination, wire colour code")], **common},
        {"id": PARTS, "kind": "manual", "uri": "https://www.pinwiki.com/wiki/images/d/d6/Bally-Parts-Catalog-1981.pdf", "revision": "Bally1981 parts catalog", "sha256": PARTS_HASH, "original_filename": "Bally-Parts-Catalog-1981.pdf", "locator": "PDF25-26 printed46-49 Medusa; PDF42-43 printed80-82 memory and zipper assemblies; PDF39 shield post; native embedded scans rotated270degrees for Windows.Media.Ocr and visual inspection", "excerpts": [excerpt("rules-parts.md", "Rules and construction roles"), excerpt("catalog-parts.md", "Complete switch, coil, bottom-assembly and zipper parts tables")], **common},
        {"id": SCRIPT, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/medusa-1981/extracted-vpxtool/script.vbs", "revision": "JPSalas Medusa1.0.4", "sha256": SCRIPT_HASH, "known_working": True, "license": "NOASSERTION; retained user-owned community table, not redistributed", "attribution": "JPSalas2017; credits Joe Entropy, RipleYYY and Pacdude for light numbering", "locator": "User-selected known-working Tables Archive source; extracted by vpxtool git:v0.33.3; init79-124,handlers133-277,expander283-312,zipper314-334,lamps487-608,display944-969", "excerpts": [excerpt("runtime-vpx.md", "Complete active switch/lamp binding and callback regions, derived facts")]},
        {"id": TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/bally/medusa-1981/Medusa (Bally 1981).vpx", "revision": "JPSalas1.0.4; vpxtool git:v0.33.3", "sha256": TABLE_HASH, "locator": "bounds0,0,952,1974; full extraction836files10173989bytes; manifest9754b28148f1c2661fbcd795e97b5e45bb514eadfd6715febd0ecc7c8c26021c; evidence/spatial/bally.medusa.1981.json holds the extracted objects; an object is used only after the comparison in the spatial report", "license": "NOASSERTION; community table retained outside Git", "attribution": "JPSalas and credited contributors", "excerpts": [excerpt("runtime-vpx.md", "Named object coordinate roles and exclusions")]},
        {"id": LIBRARY, "kind": "vpx_script", "uri": "external:pinmame-vpx-sources/bally/medusa-1981/Bally.vbs", "revision": "Bally.vbs3.61", "sha256": "d3ff448412b07a97722f7c34ad36e4364955d09595c381133eb24eabfaf7c18c", "known_working": True, "locator": "Local table's LoadVPM Bally.vbs dependency; cabinet key writes82/84, diagnostics-7..-5, synthetic callbacks from core.vbs; other retained library hashes in excerpt", "license": "NOASSERTION; local VPinMAME script library", "attribution": "VPinMAME script authors", "excerpts": [excerpt("runtime-vpx.md", "Bally.vbs/core.vbs key and callback constants")]},
        {"id": RUNTIME, "kind": "runtime_scenario", "uri": "external:pinmame-review-artifacts/bally.medusa.1981/harness", "revision": REVISION, "locator": "Fresh isolated-state runs explore-solenoid-run.json33ac9471b831c8e938139652d467d2c4d3b43fab2ddc2b3a83f9d88e1f0097f9 and explore-gameplay-run.jsonc8b776f3720ff1e6e4f4ab08b5f35f869b707cf9caa45258cdd02b3829da1f1c; pinned DLL8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5; ROM hash/member provenance and limitations in excerpt", "license": "Derived factual observations; no ROM/NVRAM redistributed", "attribution": "Local LibPinMAME harness; legal user-supplied medusa.zip", "excerpts": [excerpt("runtime-vpx.md", "Service numbers, relay-gate state, isolated responses and trace hashes")]},
    ]
    by_id = {source["id"]: source for source in sources}
    by_id[MANUAL]["excerpts"].append(excerpt("manual-geometry.md", "PDF18 Figure V, coarse recorded measurement and affine controls"))
    by_id[SCHEMATIC]["excerpts"][1]["reviewed"] = True
    by_id[PARTS]["acquired_at"] = "2026-10-29T11:44:44.245434Z"
    for identifier in [SCRIPT, TABLE]:
        by_id[identifier]["acquired_at"] = "2026-10-29T11:29:07.000405Z"
    sources.append({
        "id": PHOTOS, "kind": "human_review",
        "uri": "external:pinmame-review-artifacts/bally.medusa.1981/photos",
        "revision": "IPDB1565 and Pinside Medusa gallery inspection, 2026-10-29",
        "sha256": "d4ac7a2c9a1fa9406bd2bc8b2633a287f14ec6fc2ef6b5b53047569955843ddd",
        "acquired_at": "2026-10-29T11:34:24Z",
        "locator": "Manifest of nine IPDB originals, 42 Pinside thumbnails, four full Pinside views and two derived contact sheets; direct photo pages, resource paths, hashes and limitations in excerpt",
        "license": "Photographer copyrights; originals and contact sheets retained outside Git",
        "attribution": "IPDB: Frank Ersfeld, Philippe Thibault, Mark Steinman, Mike Mahaffey; Pinside member gallery contributors",
        "excerpts": [excerpt("photos.md", "Verified machine1565; physical zipper/display/flipper observations and socket-survey limits")],
    })
    sources.extend([
        {
            "id": MESH, "kind": "vpx_table",
            "uri": "external:pinmame-review-artifacts/bally.medusa.1981/world-obj/Medusa (Bally 1981).obj",
            "revision": "vpxtool git:v0.33.3 export obj --units vpu",
            "sha256": "aa38d3de5c283f8dbc02800c07c5817c201ca982aeaf1d58955eda5dfb36981e",
            "acquired_at": "2026-10-29T12:23:30Z",
            "locator": "Exact retained VPX world export, 11210362 bytes; 21 Bulb-Wedge-Small bodies and four independently positioned bumper-cap controls; all bounds in committed bulb seed",
            "license": "NOASSERTION; derived community-table mesh retained outside Git",
            "attribution": "JPSalas and credited table/model contributors; vpxtool exporter",
            "excerpts": [excerpt("mesh-bulbs.md", "Complete rear-bar bulb inventory, coordinate derivation and controls")],
        },
        {
            "id": "manual-lamps.medusa", "kind": "manual",
            "uri": "https://www.ipdb.org/files/1565/Bally_1981_Medusa_Lamps_Schematic.pdf",
            "source_id": "1565", "revision": "W-1182-35 Medusa A5 lamp driver",
            "sha256": "68f4c9fea27200b80457a4eee164026d725bbf9f719df258c29728064805dd1b",
            "original_filename": "Bally_1981_Medusa_Lamps_Schematic.pdf",
            "acquired_at": "2026-10-29T11:31:07.276801Z",
            "locator": "Single-sheet copy of the A5 lamp drawing, same factual rows as paginated schematic PDF5; rendered/OCR retained; duplicate scan, not independent authority",
            "excerpts": [excerpt("schematic-a5-a3.md", "A5 portion, all four decoder channels and connector branches")],
            **common,
        },
    ])
    sources.append({
        "id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": PROFILE_REVISION, "acquired_at": "2026-12-24T13:39:06Z",
        "locator": "Controller profile pinmame.by35 as last changed at the revision given: the public ranges, and the profile-local identities 1-4 for general illumination, which no controller output drives",
        "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors",
    })
    sources.append({
        "id": AUX_SCAN, "kind": "rom_static_analysis", "uri": f"internal:{AUX_SCAN_PATH.relative_to(ROOT).as_posix()}", "revision": REVISION, "sha256": digest(AUX_SCAN_PATH), "acquired_at": "2026-12-24T16:34:09Z",
        "locator": "tools/by35_auxiliary_lamp_scan.py over the program ROMs of medusa and medusaa: the only loop that writes lamp data to the auxiliary board counts its selectors from 0 to 7. acquired_at is when the result was generated",
        "license": "NOASSERTION", "attribution": "Local analysis of the user-authorized ROM corpus; ROM bytes remain external",
    })
    sources.append({
        "id": COLOSSUS, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME_SUMMARY_PATH.relative_to(ROOT).as_posix()}", "revision": REVISION, "sha256": digest(RUNTIME_SUMMARY_PATH), "acquired_at": "2026-12-24T17:21:28Z",
        "locator": "Two runs from empty NVRAM that complete the right bank six times: the single Colossus lamp lit before each completion and the score it pays. acquired_at is when the second run ended",
        "license": "NOASSERTION", "attribution": "Local LibPinMAME harness; user-authorized ROM corpus",
    })
    seeds = {"light-bar-back": "medusa-1981-cameras.json", "light-bar-ruler": "medusa-1981-cameras.json", "cpr-assembled": "medusa-1981-cameras.json and medusa-1981-photo-register.json", "old-top": "medusa-1981-cameras.json and medusa-1981-photo-register.json"}
    for page, (post, acquired, name, sha256, shows) in PHOTO_RECORDS.items():
        reads = "" if page == "light-bar-wiring" else f" The pixel reads and the fits are in tools/seeds/bally/{seeds.get(page, 'medusa-1981-photo-register.json')}."
        sources.append({
            "id": photo_source(page), "kind": "human_review", "uri": PINSIDE + post, "acquired_at": acquired, "sha256": sha256, "original_filename": name,
            "locator": f"Photograph in post {post}: {shows} Retained as external:pinmame-manuals/by-machine/{MACHINE_ID}/pinside/{name}.{reads}",
            "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": "Pinside contributor",
            **({"excerpts": [excerpt("photos-pinside.md", "Wire colours, light bar and socket observations of the sixteen photographs")]} if page in {"light-bar-wiring", "cpr-underside-wired", "old-underside-wired"} else {}),
        })
    return sources


def build_definition() -> dict:
    outputs = build_outputs()
    relationships = [{"id": f"relationship.expander-{n}", "kind": "relay_gated", "source": "lamp.main-34", "destination": SOLENOID_IDS[n], "provenance": provenance(SCHEMATIC, SCRIPT, RUNTIME)} for n in sorted(PAIRED)]
    for n in [46, 48]:
        relationships.append({"id": f"relationship.enable-{n}", "kind": "relay_gated", "source": "solenoid.continuous-19", "destination": f"flipper.{'right' if n == 46 else 'left'}-{n}", "provenance": provenance(CORE, SCHEMATIC)})
    return {"format": "pinmame-machine-definition", "schema_version": 2,
            "machine": {"id": MACHINE_ID, "name": "Medusa", "manufacturer": "Bally", "year": 1981, "kind": "physical_pinball", "model_number": "1245", "ipdb_id": 1565, "opdb_id": "G4xXQ-MDWW1", "playfield": {"width": 952, "height": 1974, "units": "vpx", "provenance": provenance(TABLE)}},
            "controller": {"platform": "pinmame.by35", "hardware_generation": "0x0000000400000", "inversion_applied_by_emulator": True},
            "coverage": {"status": "author_ready", "missing": [], "dimensions": dict.fromkeys(("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "display_inventory", "spatial_placement"), "validated")},
            "drivers": [{"id": "medusa", "description": "Medusa", "manufacturer": "Bally", "year": "1981", "flags": 0, "physical_compatibility": "identical", "variant_notes": "Production Bally game1245."}, {"id": "medusaa", "clone_of": "medusa", "description": "Medusa (Free Play)", "manufacturer": "Bally / Oliver", "year": "2004", "flags": 0, "physical_compatibility": "identical", "variant_notes": "Oliver free-play firmware uses init_medusa, identical controller, display and sound ROMs; its2004 firmware date is not a physical edition. Debug-only medusaf is absent from the pinned public catalog and is not added."}],
            "inputs": build_inputs(), "outputs": sorted(outputs, key=lambda o: (o["binding"]["group"], o["binding"]["device"])), "displays": build_displays(), "mechanisms": build_mechanisms(), "relationships": relationships,
            "sources": build_sources(), "conflicts": [], "knowledge": {"path": NOTE_PATH.relative_to(ROOT).as_posix(), "status": "complete"}}


PROJECTIONS = [
    {"devices": [f"switch.matrix-{n}" for n in (37, 38, 39, 40)] + [SOLENOID_IDS[n] for n in (9, 10, 11, 12)], "class": "skirt switch and coil of a thumper bumper, both at the bumper's centre"},
    {"devices": [SOLENOID_IDS[n] for n in (2, 3)], "class": "the reset coil of a target bank at one of its middle targets (target C of the right bank, target 4 of the seven); the coil hangs below the wood and is not measured"},
    {"devices": [SOLENOID_IDS[n] for n in (3, 4, 5, 6)], "class": "a knockdown coil at the drop target it releases"},
    {"devices": [SOLENOID_IDS[n] for n in (1, 2)], "class": "the zipper's latch and reset coils at the mechanism's leaf switch below the board"},
    {"devices": [SOLENOID_IDS[8], "switch.matrix-8", "switch.matrix-19"], "class": "the kicker and the switch of the outhole and of the saucer share the hole"},
    {"devices": [f"switch.matrix-{n}" for n in (1, 2, 3, 4, 12, 13, 14, 42, 43, 44, 45, 46, 47, 48)], "class": "a target that stands in a larger opening is compared with the opening and not with a mark of its own"},
    {"devices": [f"switch.matrix-{n}" for n in (25, 26, 28)], "class": "a wire gate halfway between the two bearings of its wire; the leaf switch sits beside it"},
    {"devices": ["every playfield lamp below an insert"], "class": "the lamp at the centre of its insert"},
    {"devices": [f"lamp.aux-{n}" for n in BULBS if n != 60] + ["lamp.main-60", "lamp.main-47", "gi.general-illumination"], "class": "bulbs of the rear light bar and its bracket: the table's x and the rear edge, y 0. The bar stands on the back panel; the photographs put its bulbs up to 0.03 behind the edge of the board. The last device only for `.back-target-left` and `.back-target-right`"},
]
EXCLUDED_OBJECTS = [
    "BallRelease and Drain are the table's serve anchor and ball catcher, not the outhole.",
    "l14 and l46 stand at each other's inserts: the position of each is used for the other lamp.",
    "l59 lies on the table's apron, 0.022 from the measured credit indicator socket.",
    "l47b and l47d are drawn as lamp 47 by the table; they are the two general illumination sockets of the bracket.",
    "The table's gi and flipperlight lights are helpers. Those that stand near a measured socket serve as checks. gi22 and gi29 lie 0.021 from the rear slingshot sockets, more than the limit, and are not used.",
    "The gate triggers sw25, sw25a, sw26 and sw28 lie up to 0.04 beside the measured gates and are not used.",
]


def build_report(definition: dict) -> dict:
    devices = definition["inputs"] + definition["outputs"] + definition["displays"]
    placements = [item for device in devices for item in device["spatial"].get("placements", [])]
    elsewhere: dict[str, list[str]] = {}
    for device in devices:
        if device["spatial"]["status"] == "not_applicable":
            elsewhere.setdefault(device["spatial"]["reason"], []).append(device["id"])
    return {
        "format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID, "status": "author_ready",
        "coverage": {"status": "author_ready", "missing": []},
        "coordinate_convention": {"space": "playfield", "x": "x/952; 0=left, 1=right in player view", "y": "y/1974; 0=rear/backglass end, 1=apron end in player view", "source_bounds": {"left": 0, "top": 0, "right": 952, "bottom": 1974}},
        "definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
        "transformation": "table objects: pinmame_game_defs.spatial.extract_spatial_candidates, raw/bounds rounded to six places, wall drag-point mean; measured parts: homographies and cameras of the seeds, three places",
        "source_hashes": {
            "vpx_table_sha256": TABLE_HASH, "script_sha256": SCRIPT_HASH, "extraction_manifest_sha256": MANIFEST_HASH, "manual_sha256": MANUAL_HASH, "schematics_sha256": SCHEMATIC_HASH, "photograph_manifest_sha256": PINSIDE_MANIFEST_HASH,
            "photo_register_seed_sha256": digest(PHOTO_SEED_PATH), "front_register_seed_sha256": digest(FRONT_SEED_PATH), "camera_seed_sha256": digest(CAMERA_SEED_PATH), "bulb_seed_sha256": digest(BULBS_PATH),
        },
        "extraction": {"file_count": 836, "byte_count": 10173989},
        "placement_count": len(placements), "placement_status_counts": {"validated": len(placements)},
        "not_applicable": elsewhere,
        "table_points": {
            "rule": "Each table object used for a placement must lie within the limit of the same insert, slot or hole on the playfield picture, or generation fails. An object that stands in a larger opening must lie inside it.",
            "limit": PHOTO_SEED["table_checks"]["limit"], "offsets": TABLE_OFFSETS, "openings": PHOTO_SEED["table_checks"]["openings"],
        },
        "photo_register": {
            "rule": f"The frame is the table's playfield picture. Each photograph is fitted to it with a least-squares homography over at least {playfield_register.MIN_CONTROLS} controls, without the controls within {playfield_register.HOLD_OUT} of the measured part. Every check of a position on another page must lie within the limit. The front register uses parts as controls that the first one has measured.",
            "limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"], "pages": REGISTER["pages"], "front_pages": FRONT_REGISTER["pages"], "positions": POSITIONS,
        },
        "cameras": {
            "rule": "Parts above or below the board are located from two photographs. A part with a table object must lie within the limit of it; any other must lie inside the ground that the controls and the checked parts cover.",
            "limit": CAMERA_SEED["limit"], "pixel_limit": CAMERA_SEED["pixel_limit"], "photos": CAMERAS["photos"], "parts": CAMERAS["parts"],
        },
        "light_bar": {"rule": "Horizontal distance between the table's bulb and the photographs: nine lit bulbs at the bar's height, the row of 21 sockets from behind, and the bracket's three sockets.", "x_limit": CAMERA_SEED["bar"]["x_limit"], "pitch_limit": CAMERA_SEED["bar"]["pitch_limit"], "offsets": LIGHT_BAR},
        "rejected_measurements": [{"device": "switch.matrix-8", "candidate": list(outhole_projection()), "reason": "Fit of the manual's location drawing, Figure V. It puts the outhole behind the Shield post; the photographs of both boards measure it at the front edge."}],
        "projections": PROJECTIONS, "excluded_objects": EXCLUDED_OBJECTS, "unresolved": [],
        "promotion_decision": "Author ready: every playfield device has a validated placement, from a table point that the playfield confirms or from photographs of the machine, and no authoring question is open.",
    }


def report_markdown(report: dict) -> str:
    positions, parts = report["photo_register"]["positions"], report["cameras"]["parts"]
    counts = ", ".join(f"{len(ids)} {reason}" for reason, ids in sorted(report["not_applicable"].items()))
    figures = report["photo_register"]["pages"]
    bar = report["light_bar"]["offsets"]

    def offsets(item: dict) -> str:
        return ", ".join(f"{check['offset']}" + (" (extrapolated)" if check.get("enclosed") is False else "") for check in item["checks"])

    lines = [
        "# Medusa (Bally 1981) spatial audit", "",
        f"Coverage: **author_ready**. {report['promotion_decision']}", "",
        f"The coordinate frame is the retained table by JPSalas at SHA-256 `{TABLE_HASH}` (extraction of 836 files, 10,173,989 bytes, canonical manifest `{MANIFEST_HASH}`), 952 x 1974. Table coordinates carry six places, measured ones three.", "",
        f"There are {report['placement_count']} placements, all validated. Every other device carries a `not_applicable` record ({counts}).", "",
        "## Table points checked against the playfield", "",
        f"The table draws a cleaned scan of the bare board edge to edge. Readers who had not seen any table data measured its inserts, slots and holes. {len(TABLE_OFFSETS)} table objects were compared with the part they stand for: the largest offset is {max(TABLE_OFFSETS.values())}, the limit {report['table_points']['limit']}. {len(OPENING_OBJECTS)} more stand in larger openings, and each lies inside its opening.", "",
        "The comparison also shows which insert each light of the table stands at. Lamps 14 and 46 stand at each other's inserts: the table lights the insert marked 90 for lamp 14, which the wiring sheets name 30K. The ROM decides it. In two runs it pays 30,000 while lamp 14 is lit and 90,000 while lamp 46 is lit (`evidence/runtime/by35/medusa-1981-colossus-bonus.json`).", "",
        "## Parts measured on photographs", "",
        "One owner moved a Medusa from its original board to a reproduction board and photographed both from above and below. The two boards are independent pieces of wood, so a hole that agrees on both is not a slip of one of them.", "",
        "| Page | Picture | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |",
        *(f"| `{key}` | {PHOTO_SEED['pages'][key]['locator']} | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in figures.items()), "",
        f"Every check of a position lies within {report['photo_register']['limit']}. A position that the controls do not surround passes the extrapolation test of `docs/SPATIAL.md` on one page of each board.", "",
        "| Position | x | y | Check offsets |", "| --- | ---: | ---: | --- |",
        *(f"| `{key}` | {item['x']} | {item['y']} | {offsets(item)} |" for key, item in sorted(positions.items())), "",
        "### Extrapolated positions", "",
        "Beyond the hull: how far the controls leave the part outside. Hold-out: how far outside the remaining controls the held-out ones lay, and the worst error of their prediction.", "",
        "| Position | Pages apart | Page | Beyond the hull | Hold-out | Controls held out | Worst error |", "| --- | ---: | --- | ---: | ---: | ---: | ---: |",
        *(f"| `{key}` | {claim['disagreement']} | `{page}` | {row['beyond_hull']} | {row.get('hold_out_distance', '-')} | {row.get('held_out', '-')} | {row.get('worst_held_out_error', row.get('leave_one_out_max', '-'))} |" for key, item in sorted(positions.items()) if (claim := item.get("extrapolation")) for page, row in claim["pages"].items()), "",
        "## Raised and hanging parts", "",
        "The gates, the spinner and the upper flippers stand above the board, the zipper's leaf switch and the panel tilt hang below it. Each was located from two photographs, one of each board.", "",
        "| Part | x | y | Height | Largest pixel distance | Table object |", "| --- | ---: | ---: | ---: | ---: | --- |",
        *(f"| `{key}` | {part['x']} | {part['y']} | {part['height']} | {part['largest_pixels']} | {part['object'] + ', ' + str(part['offset']) if 'object' in part else '-'} |" for key, part in parts.items()), "",
        "The stack of the panel tilt is graded high on the reproduction board and low on the original one, where loose wiring covers its blade; the two lines of sight still meet within " + f"{parts['panel-tilt']['largest_pixels']} pixels.", "",
        "## Rear light bar", "",
        f"The 21 bulbs of the bar and the three of its bracket stand on the back panel, behind the board. The table models the 21 bodies. Nine of them are lit on the photograph of the finished board and lie at most {max(bar['lit'].values())} beside the table's bulbs; the row of sockets photographed from behind has the table's spacing within {max(bar['back'].values())}; the bracket's three sockets lie at most {max(bar['bracket'].values())} from the table's lights behind the back targets. Their y is given as the rear edge, 0.", "",
        "## Rejected", "",
        *(f"- `{item['device']}`: {item['reason']}" for item in report["rejected_measurements"]), "",
        "## Projections", "",
        *(f"- {', '.join(f'`{device}`' if ' ' not in device else device for device in item['devices'])}: {item['class']}." for item in report["projections"]), "",
        "## Excluded objects", "",
        *(f"- {item}" for item in report["excluded_objects"]), "",
    ]
    return "\n".join(lines)


def verify_retained_evidence() -> None:
    """An explicitly supplied root must be complete; no-root use stays portable."""
    checks = {
        "PINMAME_VPX_SOURCES_ROOT": {"bally/medusa-1981/Medusa (Bally 1981).vpx": TABLE_HASH, "bally/medusa-1981/extracted-vpxtool/script.vbs": SCRIPT_HASH, "bally/medusa-1981/extracted-vpxtool/manifest.json": MANIFEST_HASH},
        "PINMAME_MANUALS_ROOT": {"by-machine/bally.medusa.1981/Bally_1981_Medusa_Manual.pdf": MANUAL_HASH, "by-machine/bally.medusa.1981/Bally_1981_Medusa_Schematics_paginated.pdf": SCHEMATIC_HASH, "by-machine/bally.medusa.1981/Bally-Parts-Catalog-1981.pdf": PARTS_HASH},
        "PINMAME_REVIEW_ARTIFACTS_ROOT": {"bally.medusa.1981/harness/explore-solenoid-run.json": "33ac9471b831c8e938139652d467d2c4d3b43fab2ddc2b3a83f9d88e1f0097f9", "bally.medusa.1981/harness/explore-gameplay-run.json": "c8b776f3720ff1e6e4f4ab08b5f35f869b707cf9caa45258cdd02b3829da1f1c"},
    }
    for env, files in checks.items():
        if root := os.environ.get(env):
            for relative, expected in files.items():
                path = Path(root) / relative
                if not path.is_file() or digest(path) != expected:
                    raise ValueError(f"Missing or changed retained Medusa evidence: {path}")
    if root := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
        from build_external_evidence_manifest import check_manifest
        check_manifest(Path(root) / "bally/medusa-1981/extracted-vpxtool", "medusa")
    if root := os.environ.get("PINMAME_MANUALS_ROOT"):
        from build_external_evidence_manifest import check_manifest
        photos = Path(root) / "by-machine/bally.medusa.1981/pinside"
        if check_manifest(photos, MACHINE_ID) != PINSIDE_MANIFEST_HASH:
            raise ValueError(f"Missing or changed retained Medusa photographs: {photos}")
    if root := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
        from build_external_evidence_manifest import check_manifest
        check_manifest(Path(root) / "bally.medusa.1981/photos", "medusa")
        obj = Path(root) / load_json(BULBS_PATH)["relative_path"]
        if not obj.is_file() or digest(obj) != load_json(BULBS_PATH)["source_sha256"]:
            raise ValueError(f"Missing or changed retained Medusa mesh: {obj}")


def validate_definition(definition: dict) -> None:
    """Reject incomplete electrical tables before any generated file is written."""
    from pinmame_game_defs.schema_validation import validate_against_schema
    from pinmame_game_defs.validation import validate_machine

    expected = {
        "pinmame.input.switch": {-7, -6, -5} | set(range(1, 49)) | set(range(81, 89)),
        "pinmame.input.dip": set(range(1, 33)),
        "pinmame.output.solenoid": set(range(1, 16)) | {17, 18, 19, 20, 45, 46, 47, 48},
        "pinmame.output.lamp": {n for n in range(1, 129) if n % 16},
        "physical.output.gi": {1, 2, 4},
    }
    devices = definition["inputs"] + definition["outputs"]
    for group, addresses in expected.items():
        actual = [d["binding"]["device"] for d in devices if d["binding"]["group"] == group]
        if len(actual) != len(addresses) or set(actual) != addresses:
            raise ValueError(f"Incomplete or duplicate Medusa address table: {group}")
    errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", MACHINE_ID)
    errors += validate_against_schema(load_json(GEOMETRY_PATH), ROOT / "schemas/vpx-spatial-candidates.schema.json", "Medusa geometry")
    errors += validate_machine(definition, ROOT)
    if errors:
        raise ValueError("Invalid Medusa curator inputs: " + "; ".join(str(e) for e in errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--regenerate", action="store_true")
    parser.add_argument("--replace", action="store_true", help="let --regenerate replace a changed author-ready definition")
    args = parser.parse_args()
    try:
        if PARTIAL_PATH.exists():
            raise ValueError(f"Refusing: a partial definition of the machine exists at {PARTIAL_PATH}; remove it by hand")
        verify_retained_evidence()
        definition = build_definition()
        validate_definition(definition)
        report = build_report(definition)
        expected = {DEFINITION_PATH: canonical_bytes(definition), NOTE_PATH: NOTE_SEED.read_bytes(), REPORT_PATH: canonical_bytes(report), REPORT_MD_PATH: report_markdown(report).encode("utf-8")}
        if args.check:
            for path, payload in expected.items():
                if not path.is_file() or path.read_bytes() != payload:
                    raise ValueError(f"Medusa curator drift: {path.relative_to(ROOT)}")
        else:
            if DEFINITION_PATH.exists() and DEFINITION_PATH.read_bytes() != expected[DEFINITION_PATH] and not args.replace:
                raise ValueError(f"Refusing to overwrite a changed author-ready definition: {DEFINITION_PATH}")
            for path, payload in expected.items():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(payload)
        print("Medusa artifacts match deterministic curator" if args.check else "Regenerated Medusa artifacts")
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

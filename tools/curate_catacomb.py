"""Deterministically curate Stern Catacomb from pinned, reviewed evidence.

Generation never reads a user's table, ROM, manual or photograph. The optional
verifier checks those retained originals separately, with the photograph reads,
the drawing callouts and the lamp behaviour the record relies on.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catacomb_data as data
import drawing_callouts
import playfield_register
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.spatial import _round_point

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.catacomb.1981"
DEFINITION = Path("machines/author-ready/stern/catacomb-1981.json")
PARTIAL = Path("machines/partial/stern/catacomb-1981.json")
SEED = Path("tools/seeds/stern/catacomb-1981.json")
FACTS = Path("tools/seeds/stern/catacomb-1981-facts.json")
NOTE = Path("knowledge/stern/catacomb-1981.md")
NOTE_SEED = Path("tools/seeds/stern/catacomb-1981-knowledge.md")
REPORT = Path("reports/spatial/stern/catacomb-1981.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/stern/catacomb-1981.json")
PHOTO_REGISTER = Path("tools/seeds/stern/catacomb-1981-photo-register.json")
PHOTO_REGISTER_SHA256 = "94f64be85c21e02a92457e6e599272452101cfdcfc8251b82e90cd13ad8a99d8"
CALLOUTS = Path("tools/seeds/stern/catacomb-1981-callouts.json")
CALLOUTS_SHA256 = "6b752912524756d1e04c651c1fc6908c7ab3c4c14c7d1e1fb4bca6d61632d4fa"
DRAWING_CALLOUTS = "review.catacomb.drawing-callouts"
CONTROLLER = "controller-profile.pinmame-stern-mpu200"
BACKBOX_LAMPS = (13, 45, 61, 63)
UNFITTED_LAMPS = {2: "J1-19", 29: "J2-23"}
# photo-register page -> source record; the board picture is the table's own playfield picture
PAGE_SOURCES = {"board-picture": "table.catacomb", "bare-underside": "photo.catacomb.bare-underside", "bare-top": "photo.catacomb.bare-top",
                "wired-underside": "photo.catacomb.wired-underside", "second-wired-underside-front": "photo.catacomb.second-underside-front",
                "second-wired-underside-rear": "photo.catacomb.second-underside-rear"}
WIRED = ("photo.catacomb.wired-underside", "photo.catacomb.second-underside-front", "photo.catacomb.second-underside-rear")
RELAY = ("photo.catacomb.backbox-relay", "photo.catacomb.backbox-relay-wide", "photo.catacomb.backbox-relay-earlier")
RUNWAY = ("photo.catacomb.wired-underside", "photo.catacomb.runway-590900", "photo.catacomb.runway-2506292", "photo.catacomb.runway-2506391")
PHYSICAL_TO_PUBLIC = dict(enumerate((2, 1, 6, 7, 3, 4, 5, 8, 11, 12, 14, 13, 9, 10, 19, 15, 17, 20, 18), 1))
BANKS = {"a": (14, 15, 16), "b": (22, 23, 24), "c": (30, 31, 32), "d": (38, 39, 40)}
# Switch -> (placement name, register position, table object the register checks there or None for the
# register's own measurement). The two ends of a slingshot are listed rear contact first.
SWITCH_PLACES = {
    4: [("sw4", "contact.spinner", None)], 5: [("sw5", "contact.spinner-lane-gate", None)],
    9: [("Bumper1", "opening.bumper-top", "Bumper1")], 10: [("Bumper2", "opening.bumper-bottom", "Bumper2")],
    11: [("UpperSlingshot", "contact.sling-top-rear", None), ("front-contact", "contact.sling-top-front", None)],
    12: [("LeftSlingshot", "contact.sling-left-rear", None), ("front-contact", "contact.sling-left-front", None)],
    13: [("RightSlingshot", "contact.sling-right-rear", None), ("front-contact", "contact.sling-right-front", None)],
    17: [("Drain", "opening.out-hole", None)], 27: [("sw27", "target.27", "sw27")], 28: [("sw28", "button.star", "sw28")],
    36: [("sw36", "hole.kickout-left", "sw36")], 37: [("sw37", "hole.kickout-right", "sw37")],
    **{n: [(f"sw{n}", f"lane.{n}", f"sw{n}")] for n in (18, 19, 20, 21, 25, 26, 29)}}
# Placed on their table objects; the factory's location drawing decides them.
DRAWN_SWITCHES = {33: "BallRelease", 34: "Slot1", 35: "Slot2", **{n: f"sw{n}" for bank in BANKS.values() for n in bank}}
COIL_NAMES = {1: "Top thumper bumper", 2: "Bottom thumper bumper", 3: "Top slingshot",
              4: "Left slingshot", 5: "Right slingshot", 6: "Knocker", 7: "Left kickout hole",
              8: "Right kickout hole", 9: "Outhole reflex", 10: "Outhole turnstyle",
              11: "Drop bank A reset", 12: "Drop bank B reset", 13: "Drop bank C reset", 14: "Drop bank D reset",
              15: "Unused Q16 driver", 17: "Unused Q17 driver", 18: "Unused Q19 driver",
              19: "Main flipper enable relay", 20: "Backbox playfield enable"}
COIL_PLACES = {1: ("Bumper1", "opening.bumper-top", "Bumper1"), 2: ("Bumper2", "opening.bumper-bottom", "Bumper2"),
               3: ("UpperSlingshot", "arm.sling-top", None), 4: ("LeftSlingshot", "arm.sling-left", None), 5: ("RightSlingshot", "arm.sling-right", None),
               7: ("sw36", "hole.kickout-left", "sw36"), 8: ("sw37", "hole.kickout-right", "sw37"), 9: ("Drain", "opening.out-hole", None),
               **{n: (f"bank-{bank}-projection", f"bank.{bank}", None) for n, bank in enumerate("abcd", 11)}}

ROLES = {"switch.self-test": ["service.test"], "switch.mpu-diagnostic-s33": ["service.test"],
         "switch.matrix-01": ["cabinet.coin-1"], "switch.matrix-02": ["cabinet.coin-2"], "switch.matrix-03": ["cabinet.coin-3"],
         "switch.matrix-06": ["cabinet.start"], "switch.matrix-07": ["cabinet.tilt"], "switch.matrix-08": ["flipper.lower.left.button"],
         "switch.flipper-82": ["flipper.lower.right.button"], "switch.flipper-84": ["flipper.lower.left.button"],
         "switch.direct-3": ["service.reset"], "switch.direct-4": ["cabinet.backbox-toy"], "switch.direct-5": ["cabinet.slam-tilt"],
         "device.knocker": ["cabinet.knocker"], "device.main-flipper-enable-relay": ["game.on", "flipper.enable"],
         "device.backbox-playfield-enable": ["cabinet.backbox-toy"], "device.backbox-whip-coil": ["cabinet.backbox-toy"]}


def prov(*refs: str, status: str = "validated") -> dict:
    return {"status": status, "source_refs": list(refs)}


def slug(text: str) -> str:
    import re
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def na(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def point(raw: dict, name: str) -> tuple[float, float]:
    row = next(x for x in raw["objects"] if x["object"].casefold() == name.casefold())
    # Match the repository helper: wall drag-point centroid, otherwise center/position.
    if row["type"] == "Wall":
        pts = row["drag_points"]
        return tuple(sum(x[k] for x in pts) / len(pts) for k in ("x", "y"))
    p = row.get("center", row.get("position"))
    return p["x"], p["y"]


def mesh_point(raw: dict, name: str) -> tuple[float, float]:
    return data.mesh_center(next(x for x in raw["meshes"] if x["object"] == name))


def located(raw: dict, identifier: str, role: str, points: list[tuple[str, tuple[float, float]]]) -> dict:
    return {"status": "observed", "placements": [
        {"id": f"{identifier}.{role}.{slug(name)}", "role": role, "space": "playfield",
         "x": data.normalize(raw, *xy)[0], "y": data.normalize(raw, *xy)[1],
         "provenance": prov("table.catacomb", "extraction.catacomb", "script.catacomb", status="observed")}
        for name, xy in points]}


def register_objects(raw: dict) -> dict[str, tuple[float, float]]:
    """Normalized centres of every table object the photo register names, and the mean of each bank's targets."""
    bounds = raw["table_bounds"]
    scale = lambda p: ((p[0] - bounds["left"]) / (bounds["right"] - bounds["left"]), (p[1] - bounds["top"]) / (bounds["bottom"] - bounds["top"]))
    points = {row["object"]: scale(point(raw, row["object"])) for row in raw["objects"]}
    points |= {mesh["object"]: scale(data.mesh_center(mesh)) for mesh in raw["meshes"]}
    for bank, addresses in BANKS.items():
        targets = [points[f"sw{address}"] for address in addresses]
        points[f"bank.{bank}"] = tuple(sum(target[i] for target in targets) / len(targets) for i in (0, 1))
    return points


def load_register(root: Path = ROOT) -> tuple[dict, dict, dict]:
    if data.sha256(root / PHOTO_REGISTER) != PHOTO_REGISTER_SHA256:
        raise ValueError("the Catacomb photo-register reads differ from the reviewed seed")
    seed, objects = load_json(root / PHOTO_REGISTER), register_objects(data.load_raw(root / "tools/seeds/stern/catacomb-1981-raw.json"))
    register = playfield_register.evaluate(seed, objects)
    weak = [key for key, item in register["positions"].items() if not (item["enclosed"] or "extrapolation" in item)]
    if weak:
        raise ValueError(f"no controls enclose these Catacomb positions: {weak}")
    return seed, register, objects


PHOTO_SEED, REGISTER, OBJECTS = load_register()


def placed(identifier: str, role: str, places: list[tuple[str, str, str | None]], *refs: str) -> dict:
    """Validated placements: the table object the photographs check, or the register's own measurement."""
    placements = []
    for name, key, obj in places:
        item, checks = REGISTER["positions"][key], PHOTO_SEED["positions"][key]["checks"]
        if obj is not None and {"object": obj} not in checks:
            raise ValueError(f"the photo register does not check {obj} at {key}")
        x, y = (_round_point(value) for value in OBJECTS[obj]) if obj else (item["x"], item["y"])
        sources = ["table.catacomb", *(PAGE_SOURCES[check["page"]] for check in checks if "page" in check), *refs]
        placements.append({"id": f"{identifier}.{role}.{slug(name)}", "role": role, "space": "playfield", "x": x, "y": y, "provenance": prov(*dict.fromkeys(sources))})
    return {"status": "validated", "placements": placements}


def aliases(group: str, number: int, legacy: bool = False) -> list[dict]:
    result = [{"namespace": f"pinmame.{group}", "value": str(number)}]
    if legacy:
        result += [{"namespace": "vpe-legacy.switch", "value": value}
                   for value in dict.fromkeys((str(number), f"{number:02}", f"{number:03}"))]
    return result


def inputs(raw: dict) -> list[dict]:
    result = []
    for number, label, used in ((-7, "Self test", True), (-6, "MPU S33 / CPU diagnostic NMI", True), (-5, "Unfitted sound diagnostic", False)):
        physical = number in (-7, -6)
        result.append({"id": f"switch.{slug(label)}", "label": label, "kind": "switch" if physical else "virtual",
                       "binding": {"group": "pinmame.input.switch", "device": number},
                       "aliases": aliases("switch", number), "availability": "used" if used else "unused",
                       "normally_closed": False, "pulse": True,
                       "physical": {"location": "Inside coin door" if number == -7 else "MPU board in backbox" if number == -6 else "Emulator diagnostics",
                                    "notes": "Normally-open coin-door self-test button." if number == -7 else "On-board S33 MEMORY CLEAR is a normally-open pushbutton to ground on U9 pin 6 (NMI). PinMAME public -6 asserts this NMI. The separate door memory-clear contact is physical direct input 3 at A4J3-5; no shared electrical path or firmware clearing outcome is inferred." if number == -6 else "ST300V has no diagnostic callback for -5."},
                       "provenance": prov("core.catacomb", "manual.catacomb", "schematic.catacomb"),
                       "spatial": na("cabinet_or_service" if physical else "virtual", "core.catacomb", "manual.catacomb", "schematic.catacomb")})
        if physical:
            result[-1]["physical"]["switch_type"] = "button"
        if number == -6:
            result[-1]["id"] = "switch.mpu-diagnostic-s33"
            result[-1]["wiring"] = {"board": "MPU-200 A4", "control_connection": "U9-6 (NMI)", "return_connection": "Ground"}
    for row in raw["manual"]["pdf_18_switch_identification"]:
        n = int(row["switch_no"])
        label = row["description"].replace('"', '').title()
        notes = "Printed switch numbers are public matrix addresses, independently observed in the ROM's switch test."
        physical = {"location": "Cabinet" if n in (1,2,3,6,7,8) else "Main playfield", "switch_type": "leaf"}
        if n in (1,2,3): physical["switch_type"] = "microswitch"
        if n in (6,8): physical["switch_type"] = "button"
        if n == 7: physical["switch_type"] = "tilt"
        if n == 8:
            notes += " Manual p12 identifies the left cabinet button stopping bank lights. The modern 2.0.1 script asserts and clears matrix input 8 from LeftFlipperKey, agreeing with the manual. Only the older archive table uses RightFlipperKey for matrix input 8; that older table defect does not change physical identity."
        if n in {x for bank in BANKS.values() for x in bank}:
            bank = next(b for b, ns in BANKS.items() if n in ns)
            position = ("top", "middle", "bottom")[BANKS[bank].index(n)]
            label += f" / Backbox {bank.upper()} {position} rollover"
            physical["quantity"] = 2
            physical["location"] = "Playfield drop target and parallel backbox rollover"
            notes += " Two normally-open physical contacts share one matrix input; only the target is placed in playfield space. The backbox contact carries a .05 capacitor."
            notes += " The target is placed at its own table object, which the location drawing's callout confirms; the mean of the bank's targets lies on the bank's slot in the bare boards."
        if n in (33,34,35):
            notes += " Ball-count contact in the three-ball runway; initial occupied state follows the retained table. A wire-form leaf contact reaches the ball through the runway's opening. Placed at the ball position of the retained table, which the location drawing confirms."
        if n in (11,12,13):
            physical["quantity"] = 2
            notes += " Two leaf contacts, one behind each end of the rubber, share the address: both bare boards have a hole for each, and the wired undersides show a leaf switch at both. The table has one wall for the whole slingshot. Placed at the two holes, rear one first."
        if n == 4:
            notes += " Placed at the hole beside the spinner through which its long leaf switch reaches the target's wire from below. The target itself turns in the lane to the left; the table's spinner object stands at (0.116031, 0.377065)."
        if n == 5:
            notes += " Placed at the hole beside the lane through which the leaf switch below the board reaches the gate's wire. The table's trigger stands in the lane at (0.124683, 0.167065)."
        if n == 17:
            notes += " Placed at the centre of the opening under the apron in which the drained ball rests. The reflex coil's arm strikes through the same opening."
        bus = row["drawn_common_bus"]
        wire, connection = bus.split(" (")
        wiring = {"board": "MPU-200 A4", "control_wire": wire, "control_connection": "A4" + connection.rstrip(")"),
                  "return_connection": "A4" + row["jack_no"]}
        if row["wire_color"]:
            wiring["return_wire"] = row["wire_color"]
        else:
            notes += " The manual switch10 wire-color cell is genuinely blank; no pattern is used to fill it."
        physical["notes"] = notes
        item = {"id": f"switch.matrix-{n:02}", "label": label, "kind": "switch",
                "binding": {"group": "pinmame.input.switch", "device": n}, "aliases": aliases("switch", n, True),
                "availability": "used", "normally_closed": False, "pulse": n in (4,9,10,11,12,13,27,28),
                "physical": physical, "wiring": wiring, "provenance": prov("manual.catacomb", "schematic.catacomb", "runtime.catacomb")}
        if n == 8:
            item["provenance"]["source_refs"] += ["script.catacomb", "archive-table.catacomb"]
        if n in SWITCH_PLACES:
            item["spatial"] = placed(item["id"], "sensor", SWITCH_PLACES[n], "manual.catacomb")
        elif n in DRAWN_SWITCHES:
            obj = DRAWN_SWITCHES[n]
            item["spatial"] = located(raw, item["id"], "sensor", [(obj, point(raw, obj))])
        else:
            item["spatial"] = na("cabinet_or_service", "manual.catacomb")
        if n in (4, 5, 11, 12, 13):
            item["provenance"]["source_refs"] += WIRED
        if n in (33,34,35):
            item["initial_active"] = True
            item["provenance"]["source_refs"] += RUNWAY
        result.append(item)
    for n in (81,82,83,84):
        used = n in (82,84)
        label = {81:"Unfitted upper right flipper",82:"Right cabinet flipper button",83:"Unfitted upper left flipper",84:"Left cabinet flipper button"}[n]
        result.append({"id": f"switch.flipper-{n}", "label": label, "kind": "switch" if used else "virtual",
                       "binding": {"group": "pinmame.input.switch", "device": n}, "aliases": aliases("switch", n),
                       "availability": "used" if used else "unused", "normally_closed": False, "pulse": False,
                       "physical": {"location": "Cabinet", "notes": "Generic flipper-column positions; the MPU matrix read cannot select this synthetic column. Lower button bits drive paired synthetic outputs."},
                       "spatial": na("cabinet_or_service" if used else "virtual", "core.catacomb", "manual.catacomb"),
                       "provenance": prov("core.catacomb", "manual.catacomb", "runtime.catacomb")})
    dip_rows = raw["manual"]["pdf_9_switch_assignments"]
    for n in range(1,33):
        row = next(r for r in dip_rows if str(n) in r["mpu_switch_numbers"].split(","))
        unused = row["label"] == "NOT USED"
        result.append({"id": f"dip.option-{n:02}", "label": f"MPU option {n}: {row['label']}", "kind": "dip_switch",
                       "binding": {"group": "pinmame.input.dip", "device": n}, "aliases": [],
                       "availability": "unused" if unused else "used",
                       "physical": {"switch_type": "dip", "location": "MPU-200 option banks S1-S32", "notes": "See the complete source tables, preserving each chart's bit order; no default DIP state is imposed."},
                       "spatial": na("dip_switch", "manual.catacomb"), "provenance": prov("manual.catacomb", "core.catacomb")})
    for n, label, obj in ((1,"Left main flipper EOS","LeftFlipper"),(2,"Right main flipper EOS","RightFlipper"),
                           (3,"Door memory-clear contact",None),(4,"Backbox flipper EOS",None),
                           (5,"Front-door slam contact",None)):
        item = {"id": f"switch.direct-{n}", "label": label, "kind": "switch", "availability": "used",
                "binding": {"group": "physical.input.direct", "device": n}, "aliases": [], "normally_closed": n in (1,2,4),
                "physical": {"location": "Main flipper assembly" if obj else "Backbox / cabinet", "switch_type": "button" if n == 3 else "leaf",
                             "notes": "Physical contact outside the public switch API. The contact sits on the flipper assembly and is placed at the hole of the flipper shaft; the controller does not model EOS current or timing."},
                "provenance": prov("manual.catacomb", "schematic.catacomb")}
        if n == 3:
            item["physical"] = {"location":"Inside coin door", "switch_type":"button",
                                "notes":"Separate normally-open door MEMORY CLEAR contact, also called S33 in the assembly drawing. The cabinet sheet routes A4J3-5 (W) through it to A3J2-7 (Y-R). This remote contact is distinct from the MPU's on-board S33 NMI button at public -6; no PinMAME transport is inferred for the door contact."}
            item["wiring"] = {"board":"MPU-200 A4 / SDU A3", "control_connection":"A4J3-5", "control_wire":"W", "return_connection":"A3J2-7", "return_wire":"Y-R"}
        if n == 5:
            item["physical"] = {"location":"Front coin door", "switch_type":"tilt",
                                "notes":"Separate normally-open slam contact: factory manual PDF18 routes MPU J4-13 B-O through this contact to SDU J2-7 Y-R. The cabinet drawing PDF2 shows its open rest position. Generic stern.vbs calls matrix8 slam, but Catacomb uses matrix8 for the left button; no public binding is inferred for this hard-wired contact."}
            item["wiring"] = {"board":"MPU-200 A4 / SDU A3", "control_connection":"A4J4-13", "control_wire":"B-O", "return_connection":"A3J2-7", "return_wire":"Y-R"}
        item["spatial"] = placed(item["id"], "sensor", [(obj, "shaft.flipper-left" if n == 1 else "shaft.flipper-right", None)], "manual.catacomb") if obj else na("cabinet_or_service", "manual.catacomb")
        result.append(item)
    return result


def outputs(raw: dict) -> list[dict]:
    result = []
    physical_rows = {int(r["id_number"]):r for r in raw["manual"]["pdf_21_solenoid_identification"] if r["id_number"]}
    for physical, n in PHYSICAL_TO_PUBLIC.items():
        row = physical_rows[physical]
        unused = n in (15,17,18)
        identifier = f"device.{slug(COIL_NAMES[n])}"
        item = {"id": identifier, "label": COIL_NAMES[n], "kind": "relay" if n in (17,18,19,20) else "coil",
                "binding": {"group": "pinmame.output.solenoid", "device": n},
                "aliases": aliases("solenoid", n) + [{"namespace":"manual.self-test","value":str(physical)}],
                "availability": "unused" if unused else "used", "provenance": prov("manual.catacomb", "schematic.catacomb", "runtime.catacomb")}
        notes = f"Factory driver {row['trans_number']}; test number {physical} is distinct from public {n}."
        if unused:
            notes += " This machine's table prints N/U. The ROM pulses it during its diagnostic sweep; that pulse does not prove a fitted load."
            item["spatial"] = na("unused", "manual.catacomb", "runtime.catacomb")
        elif n in (6,19,20):
            item["spatial"] = na("internal_nonvisual" if n == 19 else "cabinet_or_service", "manual.catacomb", "schematic.catacomb")
        elif n in COIL_PLACES:
            item["spatial"] = placed(identifier, "effect", [COIL_PLACES[n]], "manual.catacomb")
            notes += (" Placed at the bumper's centre; the coil hangs below the board." if n in (1,2) else
                      " Placed at the slot of the kicker arm, between the two leaf contacts." if n in (3,4,5) else
                      " Placed at the hole; the coil hangs below the board beside it." if n in (7,8) else
                      " Placed at the centre of the opening through which the arm strikes the ball. The coil lies on the board under the apron beside it." if n == 9 else
                      f" Placed at the centre of the bank's slot, where the reset bar lifts targets {BANKS['abcd'[n-11]]}; the coil hangs below the board beside it.")
        else:
            item["spatial"] = located(raw, identifier, "effect", [("BallRelease", point(raw, "BallRelease"))])
            item["provenance"]["source_refs"] += RUNWAY
            notes += " The turnstyle wheel is at the right end of the ball runway, with the coil below it. Placed at the ball position beside the wheel, which the location drawing confirms."
        item["physical"] = {"location": "Cabinet/backbox" if n in (6,19,20) else "Playfield / under playfield", "notes": notes}
        if not unused:
            item["wiring"] = {"board": "SDU-100 A3", "driver_transistor": row["trans_number"],
                              "control_connection": "A3" + row["jack"], "control_wire": row["wire_color"]}
            part = "B-27-2300" if n in (11,12,13,14) else "J-26-1500" if n in (3,4,5) else "J-26-1200" if n in (1,2) else "N-26-1200" if n == 6 else "J-28-2300" if n in (7,8,9,10) else None
            if part: item["physical"]["part_number"] = part
        if n == 6: item["physical"]["notes"] += " Cabinet sheet p2 prints B-Y; the machine's coil table and SDU sheet print G-B at J2-5. Structured wiring follows the agreeing latter sources."
        if n == 19:
            # The table's J1-8/9 entries are switched contact leads, not the relay-coil drive.
            item["wiring"] = {"board":"SDU-100 A3", "driver_transistor":"Q15"}
            item["physical"]["notes"] += " Q15 drives the on-board K1 enable relay; the manual J1-8/G and J1-9/O continuation describes its main-flipper contact leads. No external relay-coil connector is asserted."
        if n == 20:
            item["provenance"]["source_refs"] += RELAY
            item["physical"].update(location="Back of the back-box playfield, above the flipper", quantity=1)
            item["physical"]["notes"] += " Q18 drives a plug-in relay. Photographs show its R-W wire and the BLU-W 43 V feed on the relay's coil, and the red-yellow and black wires of the flipper's return circuit on its contact, as p23 draws them. The ROM holds the output on for the whole back-box phase; the right button then fires the flipper through the closed contact."
        result.append(item)
    for n, obj, side in ((46,"RightFlipper","right"),(48,"LeftFlipper","left")):
        item = {"id": f"device.{side}-flipper", "label": f"{side.title()} main flipper", "kind": "coil", "availability": "used",
                "binding": {"group":"pinmame.output.solenoid","device":n},"aliases":aliases("solenoid",n),
                "physical":{"location":"Playfield", "quantity":1, "part_number":"J-25-475/34-4500",
                            "notes":"One dual-winding assembly. Placed at the hole of the flipper shaft. The paired synthetic power/held outputs rise together for the full enabled button closure; they do not measure winding current or EOS timing."},
                "spatial":placed(f"device.{side}-flipper","effect",[(obj,f"shaft.flipper-{side}",None)],"manual.catacomb"),
                "provenance":prov("manual.catacomb","core.catacomb","runtime.catacomb")}
        result.append(item)
        result.append({"id":f"signal.{side}-flipper-power-mirror","label":f"{side.title()} synthetic flipper power mirror","kind":"virtual","availability":"used",
                       "binding":{"group":"pinmame.output.solenoid","device":n-1},"aliases":aliases("solenoid",n-1),
                       "physical":{"notes":"Synthetic paired state of the same flipper assembly, not another physical coil."},
                       "spatial":na("virtual","core.catacomb"),"provenance":prov("core.catacomb","runtime.catacomb")})
    result.append({"id":"device.backbox-whip-coil","label":"Hard-wired backbox flipper coil","kind":"coil","availability":"used",
                   "binding":{"group":"physical.output.direct","device":1},"aliases":[],
                   "physical":{"location":"Backbox","part_number":"J-25-600/34-4500","quantity":1,"notes":"Right-button-driven dual-winding coil behind the factory relay contact. PinMAME publishes no address for its strokes; output 20 only enables it."},
                   "spatial":na("cabinet_or_service","manual.catacomb"),"provenance":prov("manual.catacomb","photos.catacomb")})
    for key, row in raw["lamp_rows"].items():
        n = int(key); printed = row["printed_table_row"]; unfitted = printed is None
        label = printed["description"].replace('"','').title() if printed else f"Unused lamp driver {row['diagram']['transistor']}"
        identifier = f"lamp.scr-{row['diagram']['transistor'].lower()}"
        item = {"id":identifier,"label":label,"kind":"lamp","availability":"unused" if unfitted else "used",
                "binding":{"group":"pinmame.output.lamp","device":n},"aliases":aliases("lamp",n),
                "wiring":{"board":"LDA-100 A5","driver_transistor":row["diagram"]["transistor"]},
                "provenance":prov("schematic.catacomb","script.catacomb","runtime.catacomb") if unfitted else prov("schematic.catacomb","script.catacomb")}
        if unfitted:
            item["wiring"]["control_connection"] = "A5"+UNFITTED_LAMPS[n]
            item["physical"] = {"notes":f"The load table has no row for this output, whose line ends at {UNFITTED_LAMPS[n]}. No wire is in that pin on the original lamp driver board of a photographed machine, while its neighbours carry the table's colours. The other rows use up all 54 inserts of the board, and no other bulb hangs on a driver output. "
                                + ("In play the ROM never lights it. In attract mode it blinks with 4, 6, 8, 10, 12 and 14: it is the empty place of a block of decoder codes. The light the retained table binds to it, near the left apron, is the table's own." if n == 2 else "The ROM drives it only in its own lamp test, never in attract mode or play.")}
            item["provenance"]["source_refs"] += ["photo.catacomb.lamp-driver-harness", "photo.catacomb.bare-underside", "photo.catacomb.bare-top"]
            item["spatial"] = na("unused", "schematic.catacomb", "photo.catacomb.lamp-driver-harness", "runtime.catacomb")
        else:
            item["wiring"].update(control_connection="A5"+printed["jack_lda"]+"-"+printed["jack_pin_no"],control_wire=printed["wire_color"])
            item["physical"] = {"location":"Backbox" if n in BACKBOX_LAMPS else "Playfield", "part_number":"8A-101 (#44)",
                                "notes":f"Factory IC/code {printed['ic']}/{printed['code']}, pin{printed['ic_pin_no']}; one named circuit, not a render-object count."}
            if n in BACKBOX_LAMPS:
                item["spatial"] = na("cabinet_or_service","schematic.catacomb","photos.catacomb")
                item["roles"] = ["cabinet.backglass"]
            else:
                matches = data.mapped_lights(raw,n)
                if not matches: raise ValueError(f"named playfield lamp has no mapped light: {n}")
                bulb = f"bulb{n}"
                item["spatial"] = placed(identifier,"emitter",[(bulb,f"insert.lamp-{n:02}",bulb)],"schematic.catacomb")
                item["physical"]["quantity"] = 1
            if n == 11:
                item["physical"].update(quantity=2,location="Playfield insert and backbox legend")
                item["physical"]["notes"] += " Two endpoints J1-26 and J2-21; one playfield placement, one backbox emitter outside this space."
            if printed["jack_lda"] == "J2" and n not in (*BACKBOX_LAMPS,11):
                item["physical"]["notes"] += " Connector block says TO BACK BOX, but the named insert and physical photographs put this load on the playfield; connector routing is not physical-location authority."
            if n in (15, 31, 47):
                item["physical"]["notes"] += " The three spinner inserts stand in a row beside the spinner; the sheet's TOP is the rear one and BOTTOM the front one."
        result.append(item)
    result += general_illumination(raw)
    return result


GI_ALWAYS_ON = "No relay, driver or switch is drawn in the feed and PinMAME publishes no address for it: the string is lit whenever the game has power."
# physical address, id, label, role, location, bus and return (pin, wire or None), volts, notes
GI_STRINGS = [
    (2, "gi.back-box-j3-11", "Back-box general illumination, feed J3-11", "cabinet.backglass", "Back-box light panel", ("A2J3-11", None), ("A2J3-2", None), 5.9,
     "One of the two feeds of the light panel, drawn at 5.9 VAC on the standard wiring diagram. The retained sheets print no wire colours for it. No source gives the number of bulbs or says which feed lights which of them."),
    (3, "gi.back-box-j3-10", "Back-box general illumination, feed J3-10", "cabinet.backglass", "Back-box light panel", ("A2J3-10", None), ("A2J3-1", None), 5.9,
     "The other feed of the light panel, drawn at 5.9 VAC on the standard wiring diagram, which prints its bus as `A2 -10` and its return as `A3J3-1`; the connector list puts the bus on A2J3 pin 10 and the return on A2J3 pin 1. The retained sheets print no wire colours for it."),
    (4, "gi.coin-door", "Coin-door general illumination", "cabinet.coin-door", "Coin door", ("A2J2-1", "Y-B"), ("A2J2-5", "G-R"), 7.3,
     "The cabinet sheet names the load `FRONT DOOR LITES` and gives no number of bulbs. The transformer sheet feeds the bus from its 7.3 VAC winding."),
]


def general_illumination(raw: dict) -> list[dict]:
    sockets = raw["collections"]["GIBulbPrims"]
    places = [(name, "gi.socket-" + name[-3:], name) for name in sockets] + [("bumperbulb1", "opening.bumper-top", "bumperbulb1"), ("bumperbulb2", "opening.bumper-bottom", "bumperbulb2")]
    if len(sockets) != 21 or {key for _, key, _ in places if key.startswith("gi.")} != {key for key in REGISTER["positions"] if key.startswith("gi.")}:
        raise ValueError("the Catacomb playfield illumination census changed")

    def string(address: int, identifier: str, label: str, bus: tuple, back: tuple, volts: float, physical: dict, *refs: str) -> dict:
        wiring = {"board": "TA-100 rectifier board A2", "power_connection": bus[0], "return_connection": back[0], "voltage_type": "ac", "nominal_voltage_v": volts}
        if bus[1]:
            wiring.update(power_wire=bus[1], return_wire=back[1])
        return {"id": identifier, "label": label, "kind": "gi", "availability": "used", "binding": {"group": "physical.output.gi", "device": address},
                "aliases": [{"namespace": "manual.address", "value": bus[0]}], "physical": physical, "wiring": wiring, "provenance": prov("schematic.catacomb", *refs, CONTROLLER)}

    playfield = string(1, "gi.transformer-illumination", "Playfield general illumination", ("A2J1-8", "W"), ("A2J1-1", "R"), 6, {
        "location": "Playfield", "quantity": len(places),
        "notes": f"{len(sockets)} bulbs stand in drilled holes under the plastics and red lane guides and behind the drop-target banks, and one is in the cap of each thumper bumper. Photographs show a bulb or its socket at every one of these holes. No lamp row names any of them. The star button is unlit: its button does not glow on lit machines and no underside shows a socket there, so the retained table's glow under it is not a bulb. The playfield sheet prints 6 VAC and the transformer sheet a 7.3 VAC winding. {GI_ALWAYS_ON}"},
        "photo.catacomb.stripped-top", "photo.catacomb.unpopulated-top", "photo.catacomb.gallery-rear", "photo.catacomb.lit-lanes", "photo.catacomb.lit-rear", "photo.catacomb.lit-front", "photo.catacomb.lit-top", *WIRED, "table.catacomb")
    playfield["spatial"] = placed("gi.transformer-illumination", "emitter", places, "schematic.catacomb")
    result = [playfield]
    for address, identifier, label, role, location, bus, back, volts, notes in GI_STRINGS:
        item = string(address, identifier, label, bus, back, volts, {"location": location, "notes": f"{notes} {GI_ALWAYS_ON}"}, *(["photos.catacomb"] if role == "cabinet.backglass" else []))
        item["roles"] = [role]
        item["spatial"] = na("cabinet_or_service", "schematic.catacomb")
        result.append(item)
    return result


def mechanisms() -> list[dict]:
    rows = []
    def add(identifier,label,kind,actuators,sensors,behavior,status="validated"):
        rows.append({"id":"mechanism."+identifier,"label":label,"kind":kind,"actuators":actuators,"sensors":sensors,
                     "behavior":behavior,"provenance":prov("manual.catacomb","script.catacomb","runtime.catacomb",status=status)})
    for i,(bank,ns) in enumerate(BANKS.items(),11):
        add("bank-"+bank,"Three-target bank "+bank.upper(),"drop_target_bank",["device.drop-bank-"+bank+"-reset"],
            [f"switch.matrix-{n:02}" for n in ns],
            "Three targets latch down independently; the bank reset lifts all three and opens their contacts. All down spots the rotating color/number. Startup resets every bank. Each contact is paralleled with its own backbox rollover. A jammed target can hold that shared input and mask the rollover; keep contacts closed until reset. No physical speed or pulse duration is inferred from animation.")
    add("ball-feed","Three-ball runway and outhole reflex","kicker",["device.outhole-reflex","device.outhole-turnstyle"],
        [f"switch.matrix-{n:02}" for n in (17,33,34,35)],
        "A drained ball rests in the out-hole opening under the apron and closes 17; output 9 kicks it into the runway, a channel right of the out-hole that holds three balls and slopes toward the turnstyle wheel at its right end. Switch 33 is the serve position beside the wheel, 34 the middle one and 35 the one next to the out-hole, which empties first. Output 10 turns the wheel and releases a ball to the shooter lane. Start expects three balls and resets banks; the table starts with 33-35 occupied. Move switches with the ball: a coil does not directly actuate a remote runway sensor. A missing ball or a held drain contact can prevent a normal serve. The hand plunger is passive.")
    for side,n in (("left",36),("right",37)):
        add(side+"-captive-hole",side.title()+" captive-ball hole","kicker",["device."+side+"-kickout-hole"],[f"switch.matrix-{n:02}"],
            "A ball stays on the hole switch while captive; another ball can be served. Completing a color releases captive balls, or defers release to the next turn when completed in the backbox. An isolated switch closure need not eject immediately. The kick clears the local switch only as the ball leaves; a jam can leave it held.")
    for side,n,direct in (("right",82,2),("left",84,1)):
        add(side+"-flipper",side.title()+" main flipper","other",[f"device.{side}-flipper"],
            [f"switch.flipper-{n}",f"switch.direct-{direct}"],
            "Cabinet button energizes a dual-winding coil through K1. A normally-closed hard-wired EOS changes the winding circuit near full travel; spring return restores rest after release. Output19 enables main flippers and drops at end-of-ball/backbox phase. Synthetic paired outputs do not measure winding or EOS state. A failed EOS/contact/relay can change travel or cause heating; no virtual timing calibration is claimed.")
    add("main-flipper-enable","Shared main-flipper enable circuit","other",["device.main-flipper-enable-relay"],[],
        "One K1 relay enables both main-flipper circuits. It is owned once here and relates to both coils through explicit relay_gated relationships. The ROM raises public19 at Start and drops it before the backbox feature; these are enable states, not flipper strokes.")
    add("backbox-bagatelle","Retained-ball backbox bagatelle","other",["device.backbox-whip-coil","device.backbox-playfield-enable"],
        ["switch.direct-4","switch.matrix-08"]+[f"switch.matrix-{n:02}" for bank in BANKS.values() for n in bank],
        "One retained yellow ball returns to the bottom whip arm. A right-button-driven dual-winding flipper throws it around the right guide, through the passive upper wireform gate and into four columns of three rollovers, then back to rest. Courtesy and earned shots follow bonus. The left button stops bank lamps using matrix input 8; the modern 2.0.1 script agrees, while only the older archive table incorrectly writes switch 8 from RightFlipperKey. Public output 20 remains enabled through strokes while main-flipper enable 19 is off. Factory p23 draws the contact of a relay in the flipper's return, and photographs of the relay show the wire of Q18 on its coil: output 20 closes the relay, and only then does the right button reach the flipper. A stuck rollover or retained target contact can mask a score; a displaced passive gate can misroute or trap the ball. Physical timing and stroke strength remain table-owned.")
    rows[-1]["provenance"]["source_refs"] += ["archive-table.catacomb", *RELAY]
    add("spinner-and-gate","Spinner lane and passive gate","gate",[],["switch.matrix-04","switch.matrix-05"],
        "A ball through the left lane turns the spinner, which pulses switch 4 repeatedly; the one-way gate at the rear end of the lane records traversal on switch 5 and swings back by itself. It scores/collects the lit award. Neither has a controller-driven actuator; the star-button and stand-up targets likewise return mechanically, not through a solenoid callback.")
    for n,sw in ((1,9),(2,10),(3,11),(4,12),(5,13)):
        add("reflex-"+str(sw),COIL_NAMES[n],"other",["device."+slug(COIL_NAMES[n])],[f"switch.matrix-{sw:02}"],
            "Ball closure of the local normally-open switch causes the ROM to pulse this mechanism's own coil, confirmed in isolation. Spring return restores the assembly. A coil pulse is not a measured sensor actuation or a calibrated physical force.")
    return rows


def source_records(facts: dict) -> list[dict]:
    revision = facts["pinmame_revision"]; a = facts["artifacts"]
    def excerpt(name,locator,image=None,derivation=None):
        e={"id":"excerpt.catacomb."+slug(name.removesuffix(".md")),"path":facts["excerpts"][name]["path"],
           "sha256":facts["excerpts"][name]["sha256"],"locator":locator,"method":"mixed","transcribed_by":"Curator transcription, checked against retained source text and rendered drawings","reviewed":True}
        if image: e.update(image=facts["excerpts"][image]["path"],image_sha256=facts["excerpts"][image]["sha256"],image_derivation=derivation)
        return e
    common={"license":"NOASSERTION; retained for local research, originals not redistributed","attribution":"Stern Electronics, Inc.; hosted by IPDB; retrieved through Internet Archive Wayback Machine","source_id":"469"}
    manual={"id":"manual.catacomb","kind":"manual","uri":"https://web.archive.org/web/20250119091324id_/https://www.ipdb.org/files/469/Stern_1981_Catacomb_Manual.pdf",
            "locator":"Verified IPDB469 Catacomb, model147, https://www.ipdb.org/machine.cgi?id=469 ; original https://www.ipdb.org/files/469/Stern_1981_Catacomb_Manual.pdf ; PDF pages4,6-23. "+a["manual"]["path"],
            "sha256":a["manual"]["sha256"],"original_filename":"Stern_1981_Catacomb_Manual.pdf","acquired_at":a["manual"]["acquired_at"],**common,
            "excerpts":[excerpt("manual-tables.md","PDF pages7,9-21; entire cited tables"),excerpt("backbox-flipper-wiring.md","PDF23 / printed22, Figure8-4","backbox-flipper-wiring.webp","Stern_1981_Catacomb_Manual.pdf page 23, crop box 0.65,0.22,1,0.95, scanned page rendered at its native resolution (embedded image xref 110, 606px across 8.42in), rendered at 72 dpi, grayscale, 213x578 WebP quality 80"),
                        excerpt("service-locations.md","PDF4 / printed3, separate MPU and coin-door MEMORY CLEAR callouts","service-locations.webp","Stern_1981_Catacomb_Manual.pdf page 4, crop box 0.01,0.06,0.92,0.64, scanned page rendered at its native resolution (embedded image xref 15, 606px across 8.42in), rendered at 72 dpi, grayscale, 552x456 WebP quality 80")]}
    schematic={"id":"schematic.catacomb","kind":"manual","uri":"https://web.archive.org/web/20250119091418id_/https://www.ipdb.org/files/469/Stern_1981_Catacomb_Schematics.pdf",
               "locator":"IPDB469 https://www.ipdb.org/machine.cgi?id=469 ; original https://www.ipdb.org/files/469/Stern_1981_Catacomb_Schematics.pdf ; native Catacomb playfield p3, LDA p6, MPU p7, SDU p9 and common sheets1/2/10. "+a["schematic"]["path"],
               "sha256":a["schematic"]["sha256"],"original_filename":"Stern_1981_Catacomb_Schematics.pdf","acquired_at":a["schematic"]["acquired_at"],**common,
               "excerpts":[excerpt("lamp-driver.md","PDF6 full printed table and drawn decoder/connector lines; rotated source raster derives155dpi, not fixed200","lamp-connectors.webp","Stern_1981_Catacomb_Schematics.pdf page 6, crop box 0.53,0.17,0.66,0.77 of the page, rendered at 155 dpi with pdftoppm, reduced to 333px wide grayscale, quality 75 WebP"),
                           excerpt("schematics.md","PDF3 physical GI branch; raster-derived159dpi","playfield-gi-wiring.webp","Stern_1981_Catacomb_Schematics.pdf page 3, crop box 0.17,0.66,0.36,0.85 of the page, rendered at 159 dpi with pdftoppm, reduced to 500px wide grayscale, quality 75 WebP"),
                           excerpt("mpu-nmi.md","PDF7, MPU-200 drawing340-602-S, on-board S33 to U9-6 NMI","mpu-nmi.webp","Stern_1981_Catacomb_Schematics.pdf page 7, crop box 0.22,0.26,0.43,0.51, scanned page rendered at its native resolution (embedded image xref 50, 2628px across 10.69in), rendered at 246 dpi, grayscale, 855x720 WebP quality 80"),
                           excerpt("general-illumination.md","PDF1, 2, 3 and 10: every general-illumination feed and the A2 connector lists"),
                           excerpt("door-service.md","PDF2, CABINET AND FRONT DOOR WIRING, service contacts","door-service.webp","Stern_1981_Catacomb_Schematics.pdf page 2, crop box 0.035,0.007,0.31,0.105, scanned page rendered at its native resolution (embedded image xref 20, 2520px across 10.91in), rendered at 231 dpi, grayscale, 1052x266 WebP quality 80")]}
    table_common={"license":"NOASSERTION; community table retained locally, not redistributed","attribution":"UnclePaulie; Hauntfreaks scan; Redbone graphics; VPW testing; prior HSM/lander code","acquired_at":a["table"]["acquired_at"]}
    return [manual,schematic,
        {"id":"identity.catacomb","kind":"human_review","uri":"https://web.archive.org/web/20250119091248id_/https://www.ipdb.org/machine.cgi?id=469","sha256":a["ipdb_page"]["sha256"],"source_id":"469","acquired_at":a["ipdb_page"]["acquired_at"],"license":"NOASSERTION","attribution":"Internet Pinball Database contributors","locator":"Verified Catacomb, Stern Electronics, October1981, model147, MPU200; original machine page https://www.ipdb.org/machine.cgi?id=469 ; retained "+a["ipdb_page"]["path"]},
        {"id":"archive-table.catacomb","kind":"vpx_table","uri":"retained:stern/catacomb-1981/Catacomb (Stern 1981).vpx","sha256":a["archive_table"]["sha256"],"revision":"0.9","known_working":False,"license":"NOASSERTION; local table retained, not redistributed","attribution":"32assassin; embedded metadata credits mfuegemann's VP9 version","locator":a["archive_table"]["path"]+"; retained extraction "+a["archive_extraction"]["sha256"]+"; duplicate sw2_Dropped handlers are a table defect; modern2.0.1 takes precedence","excerpts":[excerpt("vpx-runtime.md","Supplemental local table and rejected binding defects")]},
        {"id":"table.catacomb","kind":"vpx_table","uri":"https://vpuniverse.com/files/file/21750-catacomb-stern-1981/","revision":"2.0.1, 2024-09-27","sha256":a["table"]["sha256"],"locator":a["table"]["path"]+"; geometry observed, physical fitment reconciled only where stated",**table_common,"excerpts":[excerpt("vpx-runtime.md","Exact retained bounds, bindings, modeled bulbs and limitations")]},
        {"id":"script.catacomb","kind":"vpx_script","uri":"https://vpuniverse.com/files/file/21750-catacomb-stern-1981/","revision":"2.0.1","sha256":"177b7d10a092f82b8b8f00faee2c495eed5cb1353f01bccb20a529ef344055c5","locator":"extracted/script.vbs:270 vpmMapLights AllLamps; 727-741 callbacks; 747-870 ball/feed/backbox; 1138-1456 switches/targets; 5007-5071 legend handlers",**table_common,"excerpts":[excerpt("vpx-runtime.md","Runtime bindings and exact physical-versus-render boundary")]},
        {"id":"core.catacomb","kind":"pinmame_core","uri":"https://github.com/vpinball/pinmame/tree/"+revision,"revision":revision,"license":"GPL-2.0-or-later","attribution":"PinMAME contributors","locator":"src/wpc/stgames.c:1145-1177, INITGAME, dispst7; by35.c by35_lampStrobe, pia1b_w, SWITCH_UPDATE; by35.h BY35_SWCPUDIAG; core.c core_updateSw; core.h FLIP_SW; gen.h GEN_STMPU200; src/libpinmame/libpinmame.cpp:875-955 segment-derived DMD", "excerpts":[excerpt("core-runtime.md","by35.h:230; by35.c:475-481; libpinmame.cpp:875-955")]},
        *[{"id":"library."+name+".catacomb","kind":"vpx_script","uri":"retained:"+a[name+"_vbs"]["path"],"sha256":a[name+"_vbs"]["sha256"],"acquired_at":a[name+"_vbs"]["acquired_at"],"revision":"VBS v3.61 header","license":"NOASSERTION; retained local library, not redistributed","attribution":"VPinMAME script contributors","locator":a[name+"_vbs"]["path"],"excerpts":[excerpt("libraries.md","Actual retained core.vbs and stern.vbs key handlers, constants and game-specific limits")]} for name in ("core","stern")],
        {"id":"extraction.catacomb","kind":"vpx_table","uri":"retained:stern/catacomb-1981/vpu-2.0.1/extracted/manifest.json","sha256":a["extraction"]["sha256"],"revision":"vpxtool git:v0.33.3","locator":"Official build_external_evidence_manifest: case-sensitive sorted POSIX paths with byte size and SHA256; canonical compact sorted JSON plus LF; "+str(a["extraction"]["file_count"])+" files, "+str(a["extraction"]["total_bytes"])+" bytes; world OBJ "+a["world_obj"]["sha256"],**table_common},
        {"id":"runtime.catacomb","kind":"runtime_scenario","uri":"retained:catacomb-1981/harness/manifest.json","sha256":a["runtime"]["sha256"],"revision":revision,"locator":a["runtime"]["path"]+"; compact observations "+RUNTIME.as_posix()+"; five fresh-state runs; library "+facts["library_sha256"]+"; ROM "+facts["rom_archive_sha256"],"license":"MIT tooling; original ROM rights retained, no ROM bytes redistributed","attribution":"PinMAME contributors; Stern Electronics; local authorized ROM corpus","excerpts":[excerpt("vpx-runtime.md","ROM-output and displayed-number observations, excluding host readback")]},
        {"id":"photos.catacomb","kind":"human_review","uri":"https://pinside.com/pinball/forum/topic/catacomb-1","sha256":a["photo_manifest"]["sha256"],"acquired_at":a["photo_manifest"]["acquired_at"],"license":"NOASSERTION; photographs retained locally only","attribution":"Chicanelane and Pinside gallery contributors; IPDB photograph credited on retained source page","locator":a["photo_manifest"]["path"]+" gives original image URLs/times/hashes; ad168655 photos0/1/7/8/11; IPDB469 image49161; actual primary visual inspection, the first review of the machine's photographs","excerpts":[excerpt("photos.md","Reviewed physical photographs and exact limitations")]},
        *photo_records(facts, excerpt),
        {"id":DRAWING_CALLOUTS,"kind":"human_review","uri":"internal:"+CALLOUTS.as_posix(),"sha256":CALLOUTS_SHA256,"license":"NOASSERTION","rights":"NOASSERTION","attribution":"pinmame-game-defs contributors","locator":"Factory location-drawing callout check of the manual's switch drawing (PDF page 19) and solenoid drawing (PDF page 22): every callout transcribed independently from gridded tiles of 216 dpi renders without table data, verified by overlay, with per-page control and callout fits; a table placement whose own callout lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). Reads, overlays and tiles are retained under external:pinmame-review-artifacts/"+PHOTO_SEED["retained_artifacts"]["directory"]+"/callouts with a pinned manifest."},
        {"id":CONTROLLER,"kind":"human_review","uri":"internal:controllers/pinmame/stern-mpu200.json","revision":"repository","license":"MIT","attribution":"pinmame-game-defs curation","locator":"Stern MPU-200 controller profile: matrix 1-40, diagnostics, option switches 1-32, decoder and continuous solenoids, discrete SCR lamps, physical direct inputs and uncontrolled G.I. strings 1-4"}]


def photo_records(facts: dict, excerpt) -> list[dict]:
    register = set(PAGE_SOURCES.values())
    return [{"id":row["id"],"kind":"human_review","uri":row["page"],"sha256":row["sha256"],"original_filename":Path(row["path"]).name,"acquired_at":row["acquired_at"],
             "license":"NOASSERTION","rights":"Rights not asserted; retained locally for curation and not redistributed","attribution":row["attribution"],
             "locator":f"Pinside picture {row['picture']}: {row['shows']}. Retained as {row['path']}.",
             "excerpts":[excerpt("photo-register.md","Positions of the openings, slots and sockets") if row["id"] in register else excerpt("playfield-photographs.md","What the photographs show of lamps, illumination, relay and runway")]}
            for row in facts["photographs"]]


def name_the_photographs(definition: dict, decisions: dict) -> None:
    """Say what validates a placement whose callout lands beyond the limit."""
    photographs = set(PAGE_SOURCES.values()) - {"table.catacomb"}
    for device in [*definition["inputs"], *definition["outputs"]]:
        placements = device.get("spatial", {}).get("placements", [])
        for item in placements:
            if decisions["placements"].get(item["id"], {"agrees": True})["agrees"]:
                continue
            target = "this placement" if len(placements) == 1 else f"placement {item['id']}"
            old = f", so {target} stays validated."
            if old not in device["physical"]["notes"] or not photographs & set(item["provenance"]["source_refs"]):
                raise ValueError(f"nothing says what validates {item['id']}")
            device["physical"]["notes"] = device["physical"]["notes"].replace(old, f"; the drawing therefore does not confirm {target}, which the photographs validate.")


def callout_seed(root: Path = ROOT) -> dict:
    if data.sha256(root / CALLOUTS) != CALLOUTS_SHA256:
        raise ValueError("the Catacomb drawing callouts differ from the reviewed seed")
    return load_json(root / CALLOUTS)


def unvalidated_placements(definition: dict) -> list[dict]:
    return [{"id": item["id"], "status": item["provenance"]["status"]} for device in [*definition["inputs"], *definition["outputs"]]
            for item in device.get("spatial", {}).get("placements", []) if item["provenance"]["status"] != "validated"]


def build_report(definition: dict, facts: dict, raw: dict, root: Path = ROOT) -> dict:
    seed = callout_seed(root)
    decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
    statuses, excluded, unplaced = {}, {}, []
    for device in [*definition["inputs"], *definition["outputs"]]:
        spatial = device.get("spatial")
        if spatial is None:
            unplaced.append(device["id"])
        elif spatial["status"] == "not_applicable":
            excluded[spatial["reason"]] = excluded.get(spatial["reason"], 0) + 1
        else:
            for item in spatial["placements"]:
                status = item["provenance"]["status"]
                statuses[status] = statuses.get(status, 0) + 1
    drawn = sorted(p["id"] for device in [*definition["inputs"], *definition["outputs"]] for p in device.get("spatial", {}).get("placements", [])
                   if not (set(PAGE_SOURCES.values()) - {"table.catacomb"}) & set(p["provenance"]["source_refs"]))
    return {"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
            "coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
            "promotion_decision": "Promoted: photographs of four boards or the factory's location drawings validate every placement, no used playfield device is unplaced and no conflict is open.",
            "coordinate_convention": {"space": "playfield", "source_bounds": raw["table_bounds"], "x": "(x-left)/(right-left); 0=left, 1=right", "y": "(y-top)/(bottom-top); 0=rear/backglass, 1=apron/player"},
            "definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
            "artifacts": facts["artifacts"], "extraction_manifest_algorithm": "tools/build_external_evidence_manifest.py; case-sensitive POSIX paths sorted, each size/SHA256; sorted compact UTF8 JSON plus LF", "world_obj_units": "vpu",
            "geometry_fixture": {"path": "tools/seeds/stern/catacomb-1981-raw.json", "sha256": data.sha256(root / "tools/seeds/stern/catacomb-1981-raw.json")},
            "placement_count": sum(statuses.values()), "placement_statuses": statuses, "not_applicable_counts": dict(sorted(excluded.items())),
            "unplaced_physical_devices": unplaced, "unvalidated_placements": unvalidated_placements(definition), "open_conflicts": [],
            "photo_register": {"seed": PHOTO_REGISTER.as_posix(), "seed_sha256": PHOTO_REGISTER_SHA256, "limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "reads_left_out": PHOTO_SEED["reads_left_out"], "retained_artifacts": PHOTO_SEED["retained_artifacts"],
                               "rule": "The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. "
                                       f"No check may miss by more than {PHOTO_SEED['limit']}, and a fit leaves out every control within {playfield_register.HOLD_OUT} of the position it checks. "
                                       "Controls must surround a position in one photograph that checks it, or photographs of two different boards must agree on it outside their controls.",
                               "sources": PAGE_SOURCES, "pages": REGISTER["pages"], "positions": REGISTER["positions"], "open_holes": REGISTER["open_holes"],
                               "largest_offset": max(check["offset"] for item in REGISTER["positions"].values() for check in item["checks"])},
            "callout_check": drawing_callouts.summary(seed, decisions, CALLOUTS.as_posix(), CALLOUTS_SHA256),
            "drawing_only": {key: {name: decisions["placements"][key][name] for name in ("control_offset", "callout_offset")} for key in drawn},
            "projections": [
                {"devices": ["switch.matrix-04", "switch.matrix-05"], "reason": "The hole beside the wire through which the leaf switch below the board reaches it."},
                {"devices": ["switch.matrix-11", "switch.matrix-12", "switch.matrix-13"], "reason": "The holes of the two leaf contacts, rear one first."},
                {"devices": ["device.top-slingshot", "device.left-slingshot", "device.right-slingshot"], "reason": "The slot of the kicker arm."},
                {"devices": ["switch.matrix-17", "device.outhole-reflex"], "reason": "The centre of the opening under the apron in which the drained ball rests and through which the reflex arm strikes."},
                {"devices": ["device.outhole-turnstyle"], "reason": "The ball position beside the turnstyle wheel, which is also the upper runway contact."},
                {"devices": [f"device.drop-bank-{bank}-reset" for bank in BANKS], "reason": "The centre of the bank's slot, where the reset bar lifts the targets."},
                {"devices": ["device.left-kickout-hole", "device.right-kickout-hole", "device.top-thumper-bumper", "device.bottom-thumper-bumper"], "reason": "The centre of the hole or bumper; the coil hangs below the board."},
                {"devices": ["device.left-flipper", "device.right-flipper", "switch.direct-1", "switch.direct-2"], "reason": "The holes of the flipper shafts."},
                {"devices": ["gi.transformer-illumination"], "reason": "The two bulbs in the bumper caps are placed at the bumper centres."},
            ],
            "excluded_object_classes": [
                "sw4 and sw5: the turning target and a trigger in the lane, not the leaf switches below the board",
                "UpperSlingshot, LeftSlingshot, RightSlingshot: one wall per slingshot, where the machine has two contacts and a kicker arm",
                "Drain: the table's ball-collection kicker, near the centre of the out-hole opening",
                "lN and lNa: render doubles of the inserts' bulbs; the bulb meshes stand for the lamps",
                "l2: the light the table binds to lamp 2, an output without a load",
                "the members of the GI collection: light maps and glow helpers, among them the glow under the unlit star button",
                "TriggerB14 to TriggerB40 and the VR mirrors: rendering of the back-box playfield",
            ]}


def render_report(report: dict) -> str:
    register, check, a = report["photo_register"], report["callout_check"], report["artifacts"]
    positions = register["positions"]
    reached = {key: item["extrapolation"] for key, item in positions.items() if "extrapolation" in item}
    return "\n".join([
        "# Catacomb (Stern, 1981) spatial audit", "",
        f"Coverage: **{report['coverage']['status']}**.", "",
        f"Placements: {', '.join(f'{count} {status}' for status, count in report['placement_statuses'].items())}. Cabinet, back-box, option-switch and unused devices carry controlled `not_applicable` records "
        f"({', '.join(f'{count} {reason}' for reason, count in report['not_applicable_counts'].items())}).", "",
        f"The geometry source is the retained `Catacomb (Stern 1981) v2.0.1.vpx`, SHA-256 `{a['table']['sha256']}`. Its extraction (vpxtool git:v0.33.3, {a['extraction']['file_count']} files, {a['extraction']['total_bytes']} bytes) has manifest `{a['extraction']['sha256']}`. "
        "A table object is rounded to six places; a position measured on the board picture to three.", "",
        "## Photographs", "",
        f"{register['rule']} [Method and reads](../../../evidence/excerpts/stern.catacomb.1981/photo-register.md)", "",
        "| Page | Source | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |",
        *(f"| `{key}` | `{register['sources'][key]}` | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in register["pages"].items()), "",
        f"The largest offset of any check is {register['largest_offset']}. The bare underside is a reproduction playfield; the other photographs show originals.", "",
        "These positions lie outside the controls of their photographs. Two different boards agree on each:", "",
        *(f"- `{key}`: the two photographs differ by {claim['disagreement']} ({playfield_register.extrapolation_figures(claim)})." for key, claim in sorted(reached.items())), "",
        "## Factory drawings", "",
        f"{check['validated']} of {check['checked']} checked placements lie within {check['limit']} of their own number on the manual's switch and solenoid drawings."
        + (" The drawings do not confirm " + ", ".join(f"`{key}`" for key in sorted(check["not_validated"])) + "; the photographs decide these." if check["not_validated"] else ""), "",
        "These placements rest on their table objects and one factory drawing each. The photographs carry the parts only as groups: the mean of a bank's targets lies on the bank's slot in the board, and the middle runway position on the runway's opening.", "",
        "| Placement | Offset under the control fit | Offset under the callout fit |", "| --- | ---: | ---: |",
        *(f"| `{key}` | {item['control_offset']} | {item['callout_offset']} |" for key, item in report["drawing_only"].items()), "",
        "## Holes of the board", "",
        "Every hole of lamp-socket size and every slot on the board has its position or is explained:", "",
        *(f"- ({hole['x']}, {hole['y']}): {'`' + hole['position'] + '`' if 'position' in hole else hole['part']}." for hole in register["open_holes"]), "",
        "## Projections", "", *(f"- {', '.join(f'`{device}`' for device in item['devices'])}: {item['reason']}" for item in report["projections"]), "",
        "## Table objects left out", "", *(f"- {item}." for item in report["excluded_object_classes"]), "",
    ])


def build(root: Path = ROOT) -> dict[Path, bytes]:
    raw=data.load_raw(root/"tools/seeds/stern/catacomb-1981-raw.json"); facts=load_json(root/FACTS)
    for record in facts["excerpts"].values():
        p=root/record["path"]
        if data.sha256(p)!=record["sha256"]: raise ValueError(f"excerpt digest mismatch: {p}")
    machine=copy.deepcopy(facts["machine"]);machine.update(kind="physical_pinball",model_number="147",playfield={"width":952.941,"height":1976.471,"units":"vpx","provenance":prov("table.catacomb")})
    drivers=copy.deepcopy(facts["drivers"])
    for d in drivers:
        d["physical_compatibility"]="identical"
        d["variant_notes"]="Same GEN_STMPU200, dispst7 and ST300V hardware contract. "+({"catacomb":"Production firmware.","catacofp":"Free-play program changes U5 only; no hardware revision.","cataconb":"2021 tournament firmware suppresses the after-ball bagatelle, described upstream as a quick unpolished hack; it does not remove fitted hardware or create a 2021 physical edition."}[d["id"]])
    ins=inputs(raw); outs=outputs(raw)
    devices={device["id"]:device for device in ins+outs}
    for identifier,roles in ROLES.items():
        devices[identifier]["roles"]=list(roles)
    displays=[]
    for i,start,width,label in ((0,1,7,"Player1 score"),(1,9,7,"Player2 score"),(2,17,7,"Player3 score"),(3,25,7,"Player4 score"),(4,35,2,"Credits"),(5,38,2,"Ball in play / match")):
        displays.append({"id":f"display.{i}","label":label,"kind":"segment","controller_index":i,"segment_start":start,"width":width,"height":1,"physical_location":"cabinet_or_service","spatial":na("cabinet_or_service","manual.catacomb","core.catacomb"),"provenance":prov("manual.catacomb","core.catacomb","photos.catacomb")})
    relationships=[{"id":f"relationship.main-enable-{side}","kind":"relay_gated","source":"device.main-flipper-enable-relay","destination":f"device.{side}-flipper","provenance":prov("manual.catacomb","schematic.catacomb")} for side in ("left","right")]
    relationships.append({"id":"relationship.backbox-enable-whip","kind":"relay_gated","source":"device.backbox-playfield-enable","destination":"device.backbox-whip-coil","provenance":prov("manual.catacomb","schematic.catacomb",*RELAY)})
    definition={"format":"pinmame-machine-definition","schema_version":2,"machine":machine,
                "coverage":{"status":"author_ready","missing":[],"dimensions":{"catalog_identity":"validated","address_enumeration":"validated","semantic_naming":"validated","physical_wiring":"validated","mechanisms":"validated","variant_coverage":"validated","recreation_knowledge":"validated","spatial_placement":"validated","diagnostic_enumeration":"validated","runtime_observation":"observed","causal_exercise":"observed","emulator_normalization":"validated"}},
                "controller":{"platform":"pinmame.stern-mpu200","hardware_generation":"0x1000000","inversion_applied_by_emulator":True},
                "drivers":drivers,"inputs":ins,"outputs":outs,"displays":displays,"mechanisms":mechanisms(),"relationships":relationships,
                "sources":source_records(facts),"knowledge":{"path":NOTE.as_posix(),"status":"complete"},"conflicts":[]}
    name_the_photographs(definition, drawing_callouts.apply_to_definition(definition, callout_seed(root), DRAWING_CALLOUTS))
    if unvalidated_placements(definition):
        raise ValueError(f"nothing validates these Catacomb placements: {unvalidated_placements(definition)}")
    spatial=build_report(definition, facts, raw, root)
    runtime={"format":"pinmame-machine-evidence","version":1,
             "extractor":{"id":"tools/curate_catacomb.py","version":1},
             "source":{"kind":"runtime_scenario","repository":"https://github.com/vpinball/pinmame",
                       "revision":facts["pinmame_revision"],"path":"catacomb-1981/harness/manifest.json",
                       "sha256":facts["artifacts"]["runtime"]["sha256"],"license":"MIT tooling; original ROM rights retained",
                       "attribution":"PinMAME contributors; Stern Electronics; authorized local ROM corpus","quality":"observed"},
             "driver_ids":["catacomb"],"machine_ids":[MACHINE_ID],"switches":[],"outputs":[],"states":[],"mechanisms":[],"recreation_notes":[],
             "runtime":{"game":"catacomb","rom_archive_sha256":facts["rom_archive_sha256"],
                        "emulator":{"binary":"builds/pinmame-46e1a01a/Release/pinmame64.dll","sha256":facts["library_sha256"],"built_from_revision":facts["pinmame_revision"]},
                        "raw_runs":[{"name":r["path"],"sha256":r["sha256"],"scenario_path":r["retained_scenario_path"],"scenario_sha256":r["scenario_sha256"],
                                     "action_count":r["action_count"],"self_test_pulses":{"self-test":1,"coil-test":4,"switch-test":5}.get(name,0),
                                     "nvram_initialization":"New isolated state directory; no NVRAM or switch state inherited from another run."} for name,r in facts["runtime"].items()],
                        "command_template":"python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game catacomb --rom-path <authorized-read-only-ROM-root> --work-dir <new-isolated-state> --scenario tools/harness-scenarios/stern/catacomb-<name>.json --output <review-root>/catacomb-1981/harness/<name>.json",
                        "observations":{"lamp_addresses_seen":sorted({n for r in facts["runtime"].values() for n in r["lamp_addresses"]}),
                                        "solenoid_addresses_seen":sorted({n for r in facts["runtime"].values() for n in r["solenoid_addresses"]}),
                                        "gi_addresses_seen":[],"service_language":"numeric seven-segment diagnostics",
                                        "physical_service_solenoid_to_public":{str(k):v for k,v in PHYSICAL_TO_PUBLIC.items()},
                                        "named_action_observations":[{"label":f"Isolated playfield switch {sw}","input_kind":"switch","input_address":sw,
                                                                      "observed_switch_addresses":[],"active_solenoid_addresses":[],"transitioned_solenoid_addresses":[sol],
                                                                      "result":"observed"} for sw,sol in ((9,1),(10,2),(11,3),(12,4),(13,5),(17,9))]}}}
    note=(root/NOTE_SEED).read_bytes()
    return {DEFINITION:canonical_bytes(definition),SEED:canonical_bytes(definition),NOTE:note,REPORT:canonical_bytes(spatial),REPORT_MD:render_report(spatial).encode("utf-8"),RUNTIME:canonical_bytes(runtime)}


def check(root: Path = ROOT) -> None:
    if (root/PARTIAL).exists(): raise ValueError("a partial Catacomb definition is present beside the author-ready one")
    for path,expected in build(root).items():
        actual=root/path
        if not actual.is_file() or actual.read_bytes()!=expected: raise ValueError(f"curator drift: {path}")


def lamp_behaviour(runs: dict[str, dict]) -> None:
    """Neither unnamed output is lit in play: 2 blinks only in attract mode as part of a decoder block, 29 only in the lamp test."""
    for name in ("gameplay", "bagatelle"):
        lamps = [event for event in runs[name]["events"] if event["event"] == "lamp"]
        started = next(event["time_s"] for event in runs[name]["events"] if event["event"] == "switch" and event["number"] == 6 and event["state"])
        edges = [(event["time_s"], event["state"]) for event in lamps if event["number"] == 2]
        if any(event["number"] == 29 for event in lamps) or not edges or edges[-1][0] > started or edges[-1][1]:
            raise ValueError(f"Catacomb lamps 2 or 29 are driven in play: {name}")
        for time, state in edges:
            for other in (4, 6, 8, 10, 12, 14):
                if not any(event["number"] == other and event["state"] == state and abs(event["time_s"] - time) < 0.05 for event in lamps):
                    raise ValueError(f"Catacomb lamp {other} does not blink with 2 at {time}: {name}")


def verify_external(root: Path = ROOT) -> None:
    """Fail on any supplied bad root; skip only roots not supplied."""
    raw=data.load_raw(root/"tools/seeds/stern/catacomb-1981-raw.json");facts=load_json(root/FACTS)
    roots={k:Path(os.environ[e]) if os.environ.get(e) else None for k,e in (("vpx-sources","PINMAME_VPX_SOURCES_ROOT"),("manuals","PINMAME_MANUALS_ROOT"),("review-artifacts","PINMAME_REVIEW_ARTIFACTS_ROOT"))}
    for p in roots.values():
        if p is not None and not p.is_dir():raise ValueError(f"invalid evidence root: {p}")
    if roots["vpx-sources"] or roots["review-artifacts"]:
        data.verify_sources(raw,vpx_root=roots["vpx-sources"],review_root=roots["review-artifacts"])
    for key,record in facts["artifacts"].items():
        rel=Path(record["path"]);external=roots.get(rel.parts[0])
        if external is not None and data.sha256(external.joinpath(*rel.parts[1:]))!=record["sha256"]:raise ValueError(f"artifact digest mismatch: {key}")
    from build_external_evidence_manifest import check_manifest,build_manifest
    for key in ("extraction","archive_extraction","runtime","placement_evidence"):
        record=facts["artifacts"][key];rel=Path(record["path"]);external=roots.get(rel.parts[0])
        if external is None:continue
        directory=external.joinpath(*rel.parts[1:]).parent
        if check_manifest(directory,"catacomb")!=record["sha256"]:raise ValueError(f"manifest digest mismatch: {key}")
        m=build_manifest(directory,"catacomb")
        if (len(m["files"]),sum(x["size"] for x in m["files"]))!=(record["file_count"],record["total_bytes"]):raise ValueError(f"manifest counts mismatch: {key}")
    for page in PHOTO_SEED["pages"].values():
        key,path=page["path"].split(":",1)
        if roots[key] is not None and data.sha256(roots[key]/path)!=page["image"]["sha256"]:raise ValueError(f"photo register image changed: {path}")
    if PHOTO_SEED["retained_artifacts"]["manifest_sha256"]!=facts["artifacts"]["placement_evidence"]["sha256"]:raise ValueError("the photo register names another evidence manifest")
    drawing_callouts.verify_retained(callout_seed(root),root,roots["manuals"],roots["review-artifacts"])
    review=roots["review-artifacts"]
    if review is not None:
        for name,record in facts["runtime"].items():
            run=review/record["path"]
            if data.sha256(run)!=record["sha256"]:raise ValueError(f"runtime mismatch: {name}")
            trace=load_json(run)
            if trace["failure"] is not None or trace["library_sha256"]!=facts["library_sha256"]:raise ValueError(f"invalid runtime: {name}")
        photo_manifest=review/"catacomb-1981/photo-research/parts-ad-manifest.json"
        lamp_behaviour({name:load_json(review/facts["runtime"][name]["path"]) for name in ("gameplay","bagatelle")})
        for row in facts["photographs"]:
            if data.sha256(review.joinpath(*Path(row["path"]).parts[1:]))!=row["sha256"]:raise ValueError(f"photograph changed: {row['id']}")
        for record in load_json(photo_manifest):
            photograph=photo_manifest.parent/record["file"]
            if photograph.stat().st_size!=record["bytes"] or data.sha256(photograph)!=record["sha256"]:
                raise ValueError(f"photo resource mismatch: {photograph}")
    for name,record in facts["runtime"].items():
        scenario=root/record["scenario_path"]
        if data.sha256(scenario)!=record["repository_scenario_sha256"]:raise ValueError(f"repository scenario mismatch: {name}")
        if review is not None:
            original=review/record["retained_scenario_path"]
            if data.sha256(original)!=record["scenario_sha256"] or load_json(original)!=load_json(scenario):
                raise ValueError(f"retained scenario mismatch: {name}")


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true");parser.add_argument("--regenerate",action="store_true");parser.add_argument("--verify-evidence",action="store_true")
    args=parser.parse_args()
    if args.verify_evidence:verify_external()
    if args.regenerate:
        for path,payload in build().items():
            target=ROOT/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(payload)
        (ROOT/PARTIAL).unlink(missing_ok=True)
    else:check()
    print("Catacomb: deterministic definition verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

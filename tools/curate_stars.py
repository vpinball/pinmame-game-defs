#!/usr/bin/env python3
"""Deterministic Stars curation; no external reads during generation.

--verify-evidence separately checks retained bytes, photographs included, and
recomputes the traces. Neither generation nor checking blesses a changed
evidence hash.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_machine
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.spatial import _item_point, _round_point
from build_external_evidence_manifest import build_manifest, check_manifest
from summarize_stars_runtime import build as runtime_build, COIL_TEST
import drawing_callouts
import playfield_register

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.stars.1978"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = Path("machines/author-ready/stern/stars-1978.json")
PARTIAL = Path("machines/partial/stern/stars-1978.json")
SEED = Path("tools/seeds/stern/stars-1978.json")
EVIDENCE = Path("tools/seeds/stern/stars-1978-evidence.json")
LAMPS = Path("tools/seeds/stern/stars-1978-lamps.json")
COIL_DECODER = Path("tools/seeds/stern/stars-1978-coil-decoder.json")
CALLOUTS = Path("tools/seeds/stern/stars-1978-callouts.json")
PHOTO_REGISTER = Path("tools/seeds/stern/stars-1978-photo-register.json")
PROVENANCE = Path("tools/seeds/stern/stars-1978-provenance.json")
KNOWLEDGE_SEED = Path("tools/seeds/stern/stars-1978-knowledge.md")
KNOWLEDGE = Path("knowledge/stern/stars-1978.md")
REPORT = Path("reports/spatial/stern/stars-1978.json")
REPORT_MD = Path("reports/spatial/stern/stars-1978.md")
RUNTIME = Path("evidence/runtime/stern/stars-diagnostics-and-gameplay.json")
CORE = "pinmame.stars.46e1a01a"
MANUAL = "manual.stars.103"
SCRIPT = "vpx-script.stars.primary"
TABLE = "vpx-table.stars.bord-1.0.2"
DRAWING_CALLOUTS = "review.stars.drawing-callouts"
CONTROLLER = "controller-profile.pinmame-stern-mpu100"
AWARD_RUNS = "runtime.stars.special-award"
TRACE = "runtime.stars.original"
IDENTITY = "ipdb.stars.2366"
# photo-register page -> source record; the board picture is the table's own playfield picture
PAGE_SOURCES = {"board-picture": TABLE, "nos-top": "photo.stars.nos-top", "nos-underside": "photo.stars.nos-underside", "grey-underside": "photo.stars.grey-underside",
                "wired-underside": "photo.stars.wired-underside", "second-wired-underside": "photo.stars.second-wired-underside"}
WIRED = ("photo.stars.wired-underside", "photo.stars.second-wired-underside")
LIT = ("photo.stars.lit-machine", "photo.stars.lit-machine-second")
PANELS = ("photo.stars.light-panel-lit", "photo.stars.light-panel-front", "photo.stars.light-panel-rear", "photo.stars.restored-light-panel-front",
          "photo.stars.restored-light-panel-rear", "photo.stars.restored-light-panel-rear-earlier")
STAR_INSERTS = ("photo.stars.nos-top", "photo.stars.inserts-rear", "photo.stars.inserts-front-right", "photo.stars.inserts-front-left")
CONNECTORS = ("photo.stars.lamp-connector-j1", "photo.stars.lamp-connector-j3")
SWITCHES = {
    1: "Left spinner", 4: "Left outlane", 5: "Left return lane", 6: "Credit button",
    7: "Tilt", 8: "Outhole", 9: "Coin 3 right", 10: "Coin 2 center", 11: "Coin 1 left",
    12: "Right outlane", 13: "Right return lane", 15: "Bonus rollovers", 16: "Slam contacts",
    17: "Right spinner", 20: "Star 5", 21: "Star 4", 22: "Star 3", 23: "Star 2", 24: "Star 1",
    25: "Ten point rebounds", 27: "Drop target 5", 28: "Drop target 2", 29: "Drop target 6",
    30: "Drop target 4", 31: "Drop target 3", 32: "Drop target 1",
    36: "Right slingshot", 37: "Left slingshot", 38: "Thumper bumper",
}
COILS = {
    1: ("Ten point chime", "Q2", "A3J2-4 / A3J1-3", "W-B"),
    2: ("Hundred point chime", "Q1", "A3J2-9 / A3J1-2", "W-O"),
    3: ("Thousand point chime", "Q5", "A3J2-10", "W-BRN"),
    4: ("Ten thousand point chime", "Q6", "A3J2-11", "W-G"),
    5: ("Unfitted momentary driver 5", "Q7", "A3J2-12", ""),
    6: ("Knocker", "Q3", "A3J3-4 / A3J2-5", "BLU-Y"),
    7: ("Outhole kicker", "Q4", "A3J1-5", "BRN-Y"),
    8: ("Unfitted momentary driver 8", "Q8", "A3J5-10", ""),
    9: ("Left drop bank reset", "Q13", "A3J5-12", "R-W"),
    10: ("Upper right drop bank reset", "Q14", "A3J5-11", "O-W"),
    11: ("Unfitted momentary driver 11", "Q9", "A3J5-9", ""),
    12: ("Unfitted momentary driver 12", "Q10", "A3J5-15", ""),
    13: ("Thumper bumper", "Q12", "A3J5-13", "B-BLU"),
    14: ("Right slingshot", "Q11", "A3J5-14", "B-Y"),
    15: ("Left slingshot", "Q16", "A3J5-8 / A3J2-6 / A3J3-7", "R-B"),
    17: ("Unfitted continuous PB4", "Q17", "A3J5-7", ""),
    18: ("Coin lockout", "Q19", "A3J2-8", "Y-W"),
    19: ("Flipper enable relay", "Q15", "On-board flipper enable relay terminal 8", ""),
    20: ("Unfitted continuous PB7", "Q18", "A3J5-3 / A3J2-15 / A3J3-9", ""),
}
UNFITTED_COILS = {5, 8, 11, 12, 17, 20}
CABINET = {6, 7, 9, 10, 11}
DROP_SWITCHES = {27, 28, 29, 30, 31, 32}
BANKS = {"left": (32, 28, 31), "right": (30, 27, 29)}
# Switch -> (register position, table object the register checks there or None for its own measurement), one per contact.
SWITCH_PLACES = {
    1: [("contact.spinner-left", None)], 17: [("contact.spinner-right", None)], 8: [("opening.out-hole", None)],
    4: [("lane.4", "sw4")], 5: [("lane.5", "sw5")], 12: [("lane.12", "sw12")], 13: [("lane.13", "sw13")],
    15: [("button.rollover-rear", "sw15a"), ("button.rollover-front", "sw15b")], 16: [("mount.slam", None)],
    **{n: [(f"slot.target-{n}", None)] for n in range(20, 25)}, 25: [(f"contact.rebound-{n}", None) for n in range(1, 8)],
    36: [("contact.sling-right-rear", None), ("contact.sling-right-front", None)],
    37: [("contact.sling-left-rear", None), ("contact.sling-left-front", None)], 38: [("opening.bumper", "bumper1")]}
SWITCH_NOTES = {
    1: "Placed at the hole beside the spinner through which its long leaf switch reaches the spinner's wire from below. The target itself turns in the lane.",
    17: "Placed at the hole beside the spinner through which its long leaf switch reaches the spinner's wire from below. The target itself turns in the lane.",
    8: "One ball begins on the outhole switch. Placed at the centre of the opening under the apron in which the drained ball rests; the wire of the switch reaches into it from the side.",
    15: "Two star rollover buttons share the address, the rear one first. Each has its own leaf switch below the board and its own bulb (lamp 8).",
    16: "Three contacts share the address: coin door, tilt board and underside of the playfield. Only the last has a place on the playfield. It is a weighted leaf switch left of the left flipper, placed at its bracket.",
    25: "Seven leaf contacts behind the rubbers share the address. Each is placed at the hole through which its leaves reach the rubber.",
    36: "Two leaf contacts, one behind each end of the rubber, share the address. Placed at their two holes, the rear one first. Both older retained tables swap the two slingshot switch numbers. The factory map and the isolated ROM responses settle right = 36 with coil 14; bord 1.0.2 agrees.",
    37: "Two leaf contacts, one behind each end of the rubber, share the address. Placed at their two holes, the rear one first. Both older retained tables swap the two slingshot switch numbers. The factory map and the isolated ROM responses settle left = 37 with coil 15; bord 1.0.2 agrees.",
    38: "Placed at the centre of the bumper; the skirt closes the contact below the board."}
COIL_PLACES = {
    7: ("opening.out-hole", None, "Placed at the centre of the opening through which the kicker's arm strikes the ball."),
    9: ("bank.left", None, "Placed at the centre of the bank's slot, where the reset bar lifts targets 1, 2 and 3."),
    10: ("bank.right", None, "Placed at the centre of the bank's slot, where the reset bar lifts targets 4, 5 and 6."),
    13: ("opening.bumper", "bumper1", "Placed at the bumper's centre; the coil hangs below the board."),
    14: ("arm.sling-right", None, "Placed at the slot of the kicker arm, between the two leaf contacts."),
    15: ("arm.sling-left", None, "Placed at the slot of the kicker arm, between the two leaf contacts.")}
COIL_PARTS = {**dict.fromkeys((1, 2, 3, 4), "N-31-2000"), 6: "N-26-1200", 7: "J-26-1200", 9: "B-27-2300", 10: "B-27-2300", 13: "J-26-1200",
              14: "J-26-1500", 15: "J-26-1500", 18: "C-36-5500"}
# Lamps with two bulbs: the register positions and the table objects, in placement order.
TWO_BULBS = {6: "star", 7: "star", 22: "star", 38: "star", 54: "star", 8: "button", 24: "lane", 25: "lane"}
# bord 1.0.2 gives these five lights another special lamp's number: lamp -> object at its insert
SPECIAL_OBJECTS = {1: "L2", 2: "L49", 17: "L1", 33: "L17", 49: "L33"}
# star target switch -> (star lamp, special lamp), from the original ROM
STAR_TARGETS = {24: (6, 1), 23: (38, 17), 22: (7, 33), 21: (22, 49), 20: (54, 2)}
LAMP_LABELS = {8: "2) Advance Bonus"}
BACKBOX_BULBS = {13: 2, 45: 2}
ROLES = {"switch.self-test": ["service.test"], "switch.mpu-diagnostic-s33": ["service.test"], "switch.tilt": ["cabinet.tilt"], "switch.credit-button": ["cabinet.start"],
         "switch.coin-3-right": ["cabinet.coin-3"], "switch.coin-2-center": ["cabinet.coin-2"], "switch.coin-1-left": ["cabinet.coin-1"], "switch.slam-contacts": ["cabinet.slam-tilt"],
         "switch.right-flipper-button": ["flipper.lower.right.button"], "switch.left-flipper-button": ["flipper.lower.left.button"],
         **{f"output.{name}-chime": ["cabinet.chime"] for name in ("ten-point", "hundred-point", "thousand-point", "ten-thousand-point")},
         "output.knocker": ["cabinet.knocker"], "output.coin-lockout": ["cabinet.coin-lockout"], "output.flipper-enable-relay": ["game.on", "flipper.enable"]}
GI_ALWAYS_ON = "No relay, driver or switch is drawn in the feed and PinMAME publishes no address for it: the string is lit whenever the game has power."
GI_SOCKETS = {1: "Light013", 2: "Light012", 3: "Light011", 4: "Light010", 5: "Light001", 6: "Light014", 7: None, 8: None, 9: "Light008", 10: "Light015",
              11: "Light005", 12: "Light009", 13: "Light004", 14: "Light019", 15: None, 16: "Light002", 19: "Light017", 20: "Light016"}
# physical address, id, label, role, location, bus and return (pin, wire), volts, bulbs, notes, sources
GI_STRINGS = [
    (2, "gi.back-box-j3-11", "Back-box general illumination, feed J3-11", "cabinet.backglass", "Back-box light panel", ("A2J3-11", "R"), ("A2J3-2", "W"), 5.9, 11,
     "One of the two strings of the light panel: eleven bulbs on the red and white wires.", PANELS),
    (3, "gi.back-box-j3-10", "Back-box general illumination, feed J3-10", "cabinet.backglass", "Back-box light panel", ("A2J3-10", "O"), ("A2J3-1", "G"), 5.9, 11,
     "The other string of the light panel: eleven bulbs on the orange and green wires, on the hinge side. The wiring diagram prints 13 beside its lamp symbol, which neither photographed panel has, and its return as `A3J3-1`; both connector lists put the return on A2J3-1.", PANELS),
    (4, "gi.coin-door", "Coin-door general illumination", "cabinet.coin-door", "Coin door", ("A2J2-1", "Y-B"), ("A2J2-5", "G-R"), 7.3, 2,
     "Two bulbs behind the coin entries. The cabinet sheet draws one lamp symbol without a name. The transformer sheet feeds the bus from its 7.3 VAC winding.", ("photo.stars.coin-door", *LIT)),
]
DIP_LABELS = {
    **{i: "Center coin chute pricing" for i in range(1, 6)}, 6: "High score award", 7: "Balls per game",
    8: "Chime melody", **{i: "Right coin chute pricing" for i in range(9, 14)},
    14: "Not used", 15: "High game to date", 16: "Left coin chute pricing",
    17: "Maximum credits", 18: "Maximum credits", 19: "Maximum credits", 20: "Credit display",
    21: "Match feature", 22: "Bonus countdown", 23: "Not used", 24: "Target sets down for triple bonus",
    25: "Two or four player operation", 26: "Extra ball enable", 27: "Multiplayer enable bulletin 8",
    28: "Not used", 29: "Not used", 30: "Star special selection", 31: "Special award", 32: "Special award",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def slug(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def prov(*refs: str, status: str = "validated") -> dict:
    return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def device(channel: str, address: int, label: str, kind: str, refs: tuple[str, ...],
           availability: str = "used", group: str | None = None, status: str = "validated") -> dict:
    group = group or f"pinmame.{'input' if channel in ('switch', 'dip') else 'output'}.{channel}"
    aliases = [{"namespace": f"pinmame.{channel}", "value": str(address)}] if group.startswith("pinmame.") else []
    if channel in ("switch", "solenoid", "lamp") and address > 0 and group.startswith("pinmame."):
        aliases += [{"namespace": "vpe-legacy." + ("coil" if channel == "solenoid" else channel), "value": v}
                    for v in dict.fromkeys((str(address), f"{address:02}", f"{address:03}"))]
    prefix = {"solenoid": "output", "dip": "dip"}.get(channel, channel)
    return {"id": prefix + "." + slug(label), "label": label, "kind": kind,
            "binding": {"group": group, "device": address}, "aliases": aliases,
            "availability": availability, "provenance": prov(*refs, status=status)}


def register_objects(evidence: dict) -> dict[str, tuple[float, float]]:
    """Normalized centres of the bord table's objects, and the mean of each bank's targets."""
    table = evidence["tables"]["bord-1.0.2"]
    bounds = table["bounds"]
    points = {name: ((o["x"] - bounds["left"]) / (bounds["right"] - bounds["left"]), (o["y"] - bounds["top"]) / (bounds["bottom"] - bounds["top"]))
              for name, o in table["objects"].items()}
    for bank, addresses in BANKS.items():
        points[f"bank.{bank}"] = tuple(sum(points[f"sw{n}"][i] for n in addresses) / 3 for i in (0, 1))
    return points


class Places:
    """The photo register, evaluated against the bord table's objects."""

    def __init__(self, root: Path) -> None:
        self.seed = load_json(root / PHOTO_REGISTER)
        self.objects = register_objects(load_json(root / EVIDENCE))
        self.register = playfield_register.evaluate(self.seed, self.objects)
        weak = [key for key, item in self.register["positions"].items() if not (item["enclosed"] or "extrapolation" in item)]
        if weak:
            raise RuntimeError(f"no controls enclose these Stars positions: {weak}")

    def placed(self, identifier: str, role: str, places: list[tuple[str, str | None]], *refs: str) -> dict:
        """Validated placements: the table object the photographs check, or the register's own measurement."""
        placements = []
        for i, (key, obj) in enumerate(places, 1):
            item, checks = self.register["positions"][key], self.seed["positions"][key]["checks"]
            if obj is not None and {"object": obj} not in checks:
                raise RuntimeError(f"the photo register does not check {obj} at {key}")
            x, y = (_round_point(value) for value in self.objects[obj]) if obj else (item["x"], item["y"])
            sources = [TABLE, *(PAGE_SOURCES[check["page"]] for check in checks if "page" in check), *refs]
            placements.append({"id": f"{identifier}.{role}.{i}", "role": role, "space": "playfield", "x": x, "y": y, "provenance": prov(*sources)})
        return {"status": "validated", "placements": placements}

    def drawn(self, identifier: str, role: str, obj: str) -> dict:
        """A placement on its table object, observed until the factory's location drawing confirms it."""
        x, y = (_round_point(value) for value in self.objects[obj])
        return {"status": "observed", "placements": [{"id": f"{identifier}.{role}.1", "role": role, "space": "playfield", "x": x, "y": y,
                                                      "provenance": prov(TABLE, MANUAL, status="observed")}]}


def _round3(value: float) -> float:
    return round(value, 3)


def star_colour(target: int) -> str:
    return {24: "purple", 23: "green", 22: "yellow", 21: "white", 20: "amber"}[target]


def lamp_places(address: int) -> list[tuple[str, str]]:
    if address in SPECIAL_OBJECTS:
        return [(f"insert.lamp-{address:02}", SPECIAL_OBJECTS[address])]
    kind = TWO_BULBS.get(address)
    if kind == "star":
        return [(f"insert.lamp-{address:02}-target", f"L{address}"), (f"insert.lamp-{address:02}-row", f"L{address}a")]
    if kind == "lane":
        return [(f"insert.lamp-{address:02}-left", f"L{address}a"), (f"insert.lamp-{address:02}-right", f"L{address}")]
    if kind == "button":
        return [("button.rollover-rear", "sw15a"), ("button.rollover-front", "sw15b")]
    return [(f"insert.lamp-{address:02}", f"L{address}")]


def lamp(row: dict, places: Places) -> dict:
    address = row["public"]
    named = [e for e in row["endpoints"] if e["label"] != "[blank]"]
    blank = [e for e in row["endpoints"] if e["label"] == "[blank]"]
    circuit = f"Decoder U{row['decoder']} selector {row['selector']} drives {row['scr']} through {row['resistor']}."
    wiring = {"board": "Lamp driver A5", "driver_transistor": row["scr"], "drive_connection": " / ".join(e["pin"] for e in row["endpoints"])}
    if not named:
        pin = blank[0]["pin"]
        item = device("lamp", address, f"Unused lamp driver {row['scr']}", "lamp", (MANUAL, CORE, *CONNECTORS), "unused")
        item["id"] = f"lamp.unidentified-lamp-driver-{address}"
        item.update(wiring=wiring, spatial=na("unused", MANUAL))
        item["physical"] = {"notes": f"{circuit} Its only pin, {pin}, has no name on the lamp driver sheet or on the harness sheet, the playfield's lamp list does not mention it, and it is empty on the photographed connector. No insert is left for it. The ROM's lamp test still drives the output."}
        return item
    endpoint, = named
    printed = endpoint.get("printed", endpoint)
    backbox = endpoint["pin"].startswith("A5J2-")
    item = device("lamp", address, LAMP_LABELS.get(address, endpoint["label"].title()), "lamp", (MANUAL, CORE))
    item["id"] = "lamp." + slug(printed["label"].title())
    item["wiring"] = {**wiring, "drive_wire": endpoint["wire"], "power_connection": "A2J3-6" if backbox else "A2J1-7", "power_wire": "BLU"}
    notes = [circuit]
    for e in blank:
        notes.append(f"The output's second pin, {e['pin']}, " + ("is printed N.U. on the harness sheet." if e["pin"].startswith("A5J2-") else "has no name on the lamp driver sheet or the harness sheet and is empty on the photographed connector.") + " It carries nothing.")
    target = next((n for n, lamps in STAR_TARGETS.items() if address in lamps), None)
    if target:
        star, special = STAR_TARGETS[target]
        what = (f"lights with the first hit on star target {25-target} (switch {target})" if address == star and address != 6 else
                "is lit when a game starts; the other four targets light the other four stars, which leaves this one to star target 1 (switch 24)" if address == star else
                f"is lit when a hit on star target {25-target} (switch {target}) pays the special")
        notes.append(f"The lamp driver sheet and the harness sheets print {printed['label']} for this pin. In the original ROM the lamp {what}, and the star insert beside that target is {star_colour(target)} on photographs. "
                     f"The factory's correction sheet prints {endpoint['should_read']['label']}" + (" here" if endpoint["should_read"]["label"] == endpoint["label"] else ": it exchanges the names of lamps 22 and 49, and the ROM and the inserts decide against it") + ".")
        if endpoint["wire"] != printed["wire"]:
            notes.append(f"The wire is {endpoint['wire']}, as on the correction sheet and the photographed connector; the other sheets print {printed['wire']}.")
        notes.append("The device ID keeps the colour of the uncorrected sheets, under which the lamp was first published.")
        item["provenance"]["source_refs"] += [AWARD_RUNS, *STAR_INSERTS]
        if address in (22, 49):
            item["provenance"]["source_refs"].append(CONNECTORS[0 if address == 22 else 1])
        if address == star:
            notes.append(f"Two bulbs: the star beside the target first, then the star of the same colour in the row at the right spinner.")
        else:
            wrong = {1: 17, 2: 1, 17: 33, 33: 49, 49: 2}[address]
            notes.append(f"Placed at {SPECIAL_OBJECTS[address]}, the bord 1.0.2 light at this insert. That table binds the lamp to its object L{address}, which stands at the insert of lamp {wrong}.")
    if address == 8:
        notes.append("Two bulbs, one below each star rollover button, the rear one first. The row's 2) counts them. bord 1.0.2 has two lights at each button.")
        item["provenance"]["source_refs"] += [*WIRED, *LIT]
    if address in (24, 25):
        notes.append("Two bulbs, the left lane first.")
    if address in (27, 45, 60):
        notes.append("The virtual-reality back glass of bord 1.0.2 takes lamp 45 for Match and lamp 60 for Game Over; the factory wires Match to 27 and Game Over to 45.")
    if backbox:
        quantity = BACKBOX_BULBS.get(address, 1)
        notes.append(f"{'Two bulbs' if quantity == 2 else 'One bulb'} behind its legend on the light panel.")
        item.update(roles=["cabinet.backglass"], spatial=na("cabinet_or_service", MANUAL))
        item["provenance"]["source_refs"] += PANELS
        location = "Back-box light panel"
    else:
        item["spatial"] = places.placed(item["id"], "emitter", lamp_places(address))
        quantity, location = len(item["spatial"]["placements"]), "Playfield"
    item["physical"] = {"quantity": quantity, "location": location, "notes": " ".join(notes)}
    return item


def general_illumination(places: Places) -> list[dict]:
    if {f"gi.socket-{n:02}" for n in GI_SOCKETS} != {key for key in places.register["positions"] if key.startswith("gi.")}:
        raise RuntimeError("the Stars playfield illumination census changed")

    def string(address: int, identifier: str, label: str, bus: tuple, back: tuple, volts: float, physical: dict, *refs: str) -> dict:
        return {"id": identifier, "label": label, "kind": "gi", "availability": "used", "binding": {"group": "physical.output.gi", "device": address},
                "aliases": [{"namespace": "manual.address", "value": bus[0]}], "physical": physical,
                "wiring": {"board": "Transformer and rectifier board A2", "power_connection": bus[0], "power_wire": bus[1], "return_connection": back[0], "return_wire": back[1], "voltage_type": "ac", "nominal_voltage_v": volts},
                "provenance": prov(MANUAL, *refs, CONTROLLER)}

    playfield = string(1, "gi.general-illumination", "Playfield general illumination", ("A2J1-8", "W"), ("A2J1-1", "R"), 6, {
        "location": "Playfield", "quantity": len(GI_SOCKETS) + 1,
        "notes": f"{len(GI_SOCKETS)} bulbs stand in drilled holes under the plastics and behind the drop-target banks, and one is in the cap of the thumper bumper. Photographs from below show the socket at every hole but two; the drop-target mechanisms cover those, and bulbs glow there on the lit machine. "
                 f"The older retained tables have bulbs at two more places, GI_33 and GI_35, where no board has a hole. The playfield sheet prints 6 VAC and the transformer sheet a 7.3 VAC winding. {GI_ALWAYS_ON}"}, *WIRED, *LIT, TABLE)
    playfield["spatial"] = places.placed(playfield["id"], "emitter", [(f"gi.socket-{n:02}", obj) for n, obj in GI_SOCKETS.items()] + [("opening.bumper", "bumper1")])
    # The numbers follow the sockets; 17 and 18 belonged to the two bulbs that no board has.
    for number, item in zip([*GI_SOCKETS, 21], playfield["spatial"]["placements"], strict=True):
        item["id"] = f"{playfield['id']}.emitter.{number}"
    result = [playfield]
    for address, identifier, label, role, location, bus, back, volts, bulbs, notes, refs in GI_STRINGS:
        item = string(address, identifier, label, bus, back, volts, {"location": location, "quantity": bulbs, "notes": f"{notes} {GI_ALWAYS_ON}"}, *refs)
        item.update(roles=[role], spatial=na("cabinet_or_service", MANUAL))
        result.append(item)
    return result


def photo_records(metadata: dict) -> list[dict]:
    pages = set(PAGE_SOURCES.values())
    records = []
    for row in metadata["photographs"]:
        name, locator = ("photo-register", "Positions of the openings, slots and sockets") if row["id"] in pages else ("playfield-photographs", "What the photographs show of lamps, illumination and switches")
        path = f"evidence/excerpts/{MACHINE_ID}/{name}.md"
        records.append({"id": row["id"], "kind": "human_review", "uri": row["page"], "sha256": row["sha256"], "original_filename": Path(row["path"]).name, "acquired_at": row["acquired_at"],
                        "license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed", "attribution": row["attribution"],
                        "locator": f"Pinside picture {row['picture']}: {row['shows']}. Retained as {row['path']}.",
                        "excerpts": [{"id": f"excerpt.stars.{name}", "path": path, "sha256": metadata["portable_sha256"][path], "locator": locator, "method": "mixed",
                                      "transcribed_by": "Curator reading of the retained photographs", "reviewed": True}]})
    return records


def placed_items(definition: dict) -> list[dict]:
    return [item for device_ in [*definition["inputs"], *definition["outputs"]] for item in device_.get("spatial", {}).get("placements", [])]


def unvalidated_placements(definition: dict) -> list[dict]:
    return [{"id": item["id"], "status": item["provenance"]["status"]} for item in placed_items(definition) if item["provenance"]["status"] != "validated"]


def name_the_photographs(definition: dict, decisions: dict) -> None:
    """Say what validates a placement whose callout lands beyond the limit."""
    photographs = set(PAGE_SOURCES.values()) - {TABLE}
    for item in [*definition["inputs"], *definition["outputs"]]:
        placements = item.get("spatial", {}).get("placements", [])
        for place in placements:
            if decisions["placements"].get(place["id"], {"agrees": True})["agrees"]:
                continue
            target = "this placement" if len(placements) == 1 else f"placement {place['id']}"
            old = f", so {target} stays validated."
            if old not in item["physical"]["notes"] or not photographs & set(place["provenance"]["source_refs"]):
                raise RuntimeError(f"nothing says what validates {place['id']}")
            item["physical"]["notes"] = item["physical"]["notes"].replace(old, f"; the drawing therefore does not confirm {target}, which the photographs validate.")


def build_definition(root: Path = ROOT) -> dict:
    metadata = load_json(root / PROVENANCE)
    sources = metadata["sources"] + photo_records(metadata)
    places = Places(root)
    bounds = load_json(root / EVIDENCE)["tables"]["bord-1.0.2"]["bounds"]
    inputs, outputs, mechanisms, relationships = [], [], [], []
    for n, label, kind, availability in ((-7, "Self test", "switch", "used"), (-6, "MPU diagnostic S33", "switch", "used"),
                                         (-5, "Unfitted sound diagnostic", "virtual", "unused")):
        item = device("switch", n, label, kind, (CORE, MANUAL), availability)
        item["spatial"] = na("virtual" if n == -5 else "cabinet_or_service", CORE, MANUAL)
        item["physical"] = {"notes": "SNDBRD_NONE has no sound diagnostic handler or fitted electronic sound board." if n == -5 else
                            "Separate normally-open service pushbutton; not a matrix position."}
        if n != -5:
            item.update(normally_closed=False, pulse=False)
            item["physical"].update(switch_type="button", quantity=1, location="Coin door" if n == -7 else "MPU board")
        if n == -6:
            item["aliases"].append({"namespace": "manual.mpu", "value": "S33"})
            item["physical"]["notes"] += " Factory Figure 3 locates S33 on the MPU. The adjustment instructions use it to clear the selected bookkeeping/high-game value. The pinned by35 CPU-diagnostic branch drives NMI and explicitly uses lisy35_get_SW_S33 in its hardware-backed branch. This record represents that one physical service button, separate from coin-door self test; it does not promise an unconditional bookkeeping-clear API."
        inputs.append(item)
    for address in range(1, 49):
        used = address in SWITCHES
        item = device("switch", address, SWITCHES.get(address, f"Unfitted matrix {address}"), "switch", (MANUAL, CORE, TRACE),
                      "used" if used else "unused")
        item["aliases"].append({"namespace": "manual.self-test", "value": str(address)})
        if not used:
            item["spatial"] = na("unused", MANUAL, CORE)
            item["physical"] = {"notes": "The factory matrix marks N/U, or this is beyond its five fitted columns. The ROM diagnostic recognizes all 1-40, including unfitted positions; recognition does not establish a physical contact. The diagnostic did not name 41-48."}
        else:
            item.update(normally_closed=False, pulse=address in {1, 17, 20, 21, 22, 23, 24, 25, 36, 37, 38})
            item["physical"] = {"switch_type": "button" if address == 6 else "tilt" if address in (7, 16) else "leaf",
                                "notes": "Normally-open matrix contact in the factory schematic. Public 1 means closure; no second inversion."}
            if address in DROP_SWITCHES:
                item["physical"]["notes"] += " Drop contacts remain closed while down, and open when reset raises the targets."
            if address in CABINET:
                item["physical"]["location"] = "Cabinet / coin door"
                item["spatial"] = na("cabinet_or_service", MANUAL)
            else:
                if address in DROP_SWITCHES:
                    item["spatial"] = places.drawn(item["id"], "sensor", f"sw{address}")
                    item["physical"]["notes"] += " Placed at the target of the retained table. The mean of the bank's three targets lies on the bank's slot in the bare boards."
                else:
                    item["spatial"] = places.placed(item["id"], "sensor", SWITCH_PLACES[address], MANUAL)
                    item["provenance"]["source_refs"] += [ref for ref in WIRED if address in {1, 8, 15, 16, 17, 25, 36, 37}]
                item["physical"]["location"] = "Playfield and cabinet" if address == 16 else "Playfield"
                if address in SWITCH_NOTES:
                    item["physical"]["notes"] += " " + SWITCH_NOTES[address]
                if address == 8:
                    item["initial_active"] = True
            if address in (7, 15, 16, 25, 36, 37):
                item["physical"]["quantity"] = {15: 2, 16: 3, 25: 7}.get(address, 2)
            if address not in CABINET and address != 16:
                strobe, row = divmod(address - 1, 8)
                item["wiring"] = {"board": "MPU A4", "control_connection": f"A4J2-{strobe+1}",
                                  "control_wire": ("W-R", "BRN-W", "W-BLU", "W-Y", "Y-R")[strobe],
                                  "return_connection": f"A4J2-{row+8}",
                                  "return_wire": ("BRN", "GREY", "W-O", "W-B", "W-G", "W-BRN", "BRN-Y", "O")[row]}
        inputs.append(item)
    for address in range(81, 89):
        used = address in (82, 84)
        side = "Right" if address == 82 else "Left"
        item = device("switch", address, side + " flipper button" if used else f"Unused generic flipper position {address}",
                      "switch", (CORE, SCRIPT, TRACE, MANUAL), "used" if used else "unused")
        item["spatial"] = na("cabinet_or_service" if used else "unused", CORE, MANUAL)
        item["physical"] = {"notes": "The ROM never reads this generic column. Lower button bits still control PinMAME's synthetic flipper pairs. Other positions have no fitted Stars contact or reachable ROM row."}
        if used:
            item.update(normally_closed=False, pulse=False)
            item["physical"].update(location="Cabinet", quantity=1, switch_type="button")
        inputs.append(item)
    for address, label in DIP_LABELS.items():
        item = device("dip", address, f"S{address} {label}", "dip_switch", (MANUAL, "bulletin.stars.8", CORE),
                      "unused" if address in {14, 23, 28, 29} else "used")
        item["spatial"] = na("dip_switch", MANUAL, CORE)
        item["physical"] = {"switch_type": "dip", "location": "MPU board",
                            "notes": "Configuration ordinal, independent of the playfield switch with this number. Four banks of eight. Manual corrections apply to S16 and S15; Bulletin 8 supersedes N/U at S27 and requires ON for multiplayer. No default state is invented."}
        inputs.append(item)
    for address, side in ((1, "Left"), (2, "Right")):
        item = device("switch", address, side + " flipper EOS", "switch", (MANUAL,), group="physical.input.direct")
        item.update(normally_closed=True, pulse=False)
        item["physical"] = {"switch_type": "leaf", "quantity": 1, "location": "Playfield flipper assembly",
                            "notes": "Normally-closed bypass across the power winding, opening near end of stroke. No public switch callback. Placed at the hole of the flipper shaft."}
        item["spatial"] = places.placed(item["id"], "sensor", [(f"shaft.flipper-{side.lower()}", side + "Flipper")], MANUAL)
        inputs.append(item)
    for address, (label, transistor, connector, wire) in COILS.items():
        unused = address in UNFITTED_COILS
        item = device("solenoid", address, label, "virtual" if unused else "relay" if address == 19 else "coil",
                      (MANUAL, CORE, TRACE, "bulletin.stars.9") if address < 16 else (MANUAL, CORE, TRACE), "unused" if unused else "used")
        item["wiring"] = {"board": "Solenoid driver A3", "driver_transistor": transistor, "drive_connection": connector}
        if wire:
            item["wiring"].update(drive_wire=wire, nominal_voltage_v=43, voltage_type="dc")
        if address in COIL_TEST:
            item["aliases"].append({"namespace": "manual.self-test", "value": str(COIL_TEST[address])})
        item["physical"] = {"notes": "Factory N/U output. The ROM service sweep still pulses momentary positions; PB4/PB7 also pulse briefly during power-up port initialization, without a documented load." if unused else
                            "Public binding comes from the ROM's own numbered coil test, independently exercised in play where applicable; the printed test number is not the public address."}
        if address < 16:
            item["physical"]["notes"] += " Public address is the U2 selector plus one. Native PDF25/26 collector paths identify every connector branch; Engineering Bulletin9 corroborates the CA3081 base/collector pins. The decoder, collector routes, numbered fitted loads and ROM test agree."
        if address in {5, 8, 11, 12}:
            item["physical"]["notes"] += " The printed test number is blank; public routing is derived from the decoder and collector path without filling that printed cell."
        if address in {1, 2, 6, 15}:
            item["physical"]["notes"] += " The additional connector branches are explicitly N/U. The drive wire describes the named fitted load branch; no wire colour or extra fitted load is assigned to the N/U branches."
        if address == 19:
            item["wiring"].update(power_connection="A3J3-5", power_wire="Y-W", nominal_voltage_v=43, voltage_type="dc")
            item["physical"]["notes"] += " Q15 collector drives on-board relay terminal8. Terminal7 receives +43V through A3J3-5; that connector is the relay supply, not an off-board collector output."
        if address == 20:
            item["physical"]["notes"] += " Q18 collector branches to A3J5-3, A3J2-15 and A3J3-9, all printed N/U."
        if address in COIL_PARTS:
            item["physical"]["part_number"] = COIL_PARTS[address]
        if address == 13:
            item["physical"]["notes"] += " The machine has one bumper. The connector list of the wiring diagram names J5-9 LEFT BUMPER and J5-13 RIGHT BUMPER; the game's own solenoid sheet has N/U and TOP BUMPER there."
        if address in COIL_PLACES:
            key, obj, note = COIL_PLACES[address]
            item["spatial"] = places.placed(item["id"], "effect", [(key, obj)], MANUAL)
            item["physical"].update(quantity=1, location="Playfield", notes=item["physical"]["notes"] + " " + note)
        else:
            item["spatial"] = na("virtual" if unused else "internal_nonvisual" if address == 19 else "cabinet_or_service", MANUAL, CORE)
            if not unused:
                item["physical"].update(quantity=1, location="Cabinet" if address != 19 else "Backbox solenoid driver board")
            if address in (1, 2, 3, 4):
                item["provenance"]["source_refs"].append("photo.stars.cabinet")
        outputs.append(item)
    for address, side in ((45, "Right"), (46, "Right"), (47, "Left"), (48, "Left")):
        duplicate = address in (45, 47)
        item = device("solenoid", address, side + (" flipper duplicate state" if duplicate else " flipper"),
                      "virtual" if duplicate else "coil", (CORE, SCRIPT, TRACE, MANUAL))
        item["physical"] = {"notes": "Synthetic pair rises together for the enabled button closure. This is not measured power/hold winding or EOS timing; only one physical flipper exists per side."}
        if duplicate:
            item["spatial"] = na("virtual", CORE)
        else:
            item["physical"].update(quantity=1, location="Playfield")
            item["physical"]["part_number"] = "J-25-500/34-5050"
            item["physical"]["notes"] += " Placed at the hole of the flipper shaft."
            item["spatial"] = places.placed(item["id"], "effect", [(f"shaft.flipper-{side.lower()}", side + "Flipper")], MANUAL)
        outputs.append(item)
    outputs += [lamp(row, places) for row in load_json(root / LAMPS)] + general_illumination(places)
    ins = {i["binding"]["device"]: i["id"] for i in inputs if i["binding"]["group"] == "pinmame.input.switch"}
    outs = {i["binding"]["device"]: i["id"] for i in outputs if i["binding"]["group"] == "pinmame.output.solenoid"}
    for name, coil, switches in (("Left drop bank", 9, [32, 28, 31]), ("Upper right drop bank", 10, [30, 27, 29])):
        mechanisms.append({"id": "mechanism." + slug(name), "label": name, "kind": "drop_target_bank",
                           "actuators": [outs[coil]], "sensors": [ins[n] for n in switches], "assembly_part_number": "D-393-3",
                           "behavior": "Three independently latched targets. A hit closes its contact until this bank's common reset coil raises it and opens its contacts. Factory and retained script give the target order. The ROM resets both banks on startup; both reset outputs fire when either bank is completed in the retained gameplay sequence. The factory rules and S24 determine later triple-bonus completion conditions. No numeric mechanical timing or modeled jam sensor is established.",
                           "provenance": prov(MANUAL, SCRIPT, TRACE)})
        for n in switches:
            relationships.append({"id": f"relationship.reset-{coil}-opens-{n}", "kind": "inverted", "source": outs[coil], "destination": ins[n], "provenance": prov(MANUAL, SCRIPT, TRACE)})
    for label, kind, actuators, sensors, behavior in [
        ("Outhole and shooter feed", "kicker", [outs[7]], [ins[8]], "One ball drains onto the outhole contact, bonus is counted and the kicker feeds the manual shooter lane. Release 8 when the ball leaves the opening. One ball is in play at a time; there is no trough."),
        ("Thumper bumper", "kicker", [outs[13]], [ins[38]], "Ball closes switch 38; ROM fires coil 13. Physical ring/skirt mechanism returns mechanically."),
        ("Left slingshot", "kicker", [outs[15]], [ins[37]], "The rubber closes 37 at either end; the ROM fires coil 15, whose arm kicks through the slot between the two contacts."),
        ("Right slingshot", "kicker", [outs[14]], [ins[36]], "The rubber closes 36 at either end; the ROM fires coil 14, whose arm kicks through the slot between the two contacts."),
        ("Left spinner", "rotary", [], [ins[1]], "Passive spinning target, one closure per contact actuation. No motor or home sensor."),
        ("Right spinner", "rotary", [], [ins[17]], "Passive spinning target, one closure per contact actuation. No motor or home sensor."),
        ("Manual plunger", "other", [], [], "Player-powered shooter serves one ball. No launch coil or shooter-lane switch is listed; strength is table-owned."),
        ("Chime unit", "other", [outs[n] for n in range(1, 5)], [], "Four electromechanical chime coils for 10, 100, 1000 and 10000. The fourth is EXTRA CHIME on the schematic. No electronic sound board or feedback switch."),
        ("Left flipper", "other", [outs[48]], [ins[84], "switch.left-flipper-eos"], "Cabinet button and enable relay switch a dual-winding flipper. Normally-closed EOS bypass opens near full stroke. Synthetic 47/48 do not simulate real EOS or winding timing."),
        ("Right flipper", "other", [outs[46]], [ins[82], "switch.right-flipper-eos"], "Cabinet button and enable relay switch a dual-winding flipper. Normally-closed EOS bypass opens near full stroke. Synthetic 45/46 do not simulate real EOS or winding timing."),
    ]:
        mechanisms.append({"id": "mechanism." + slug(label), "label": label, "kind": kind,
                           "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov(MANUAL, SCRIPT, TRACE)})
    mechanisms.append({"id": "mechanism.star-targets", "label": "Star targets and moving special", "kind": "other", "actuators": [], "sensors": [ins[n] for n in STAR_TARGETS],
                       "behavior": "Five passive stand-up targets. " + " ".join(f"Target {25-n} (switch {n}) lights the {star_colour(n)} stars, lamp {star}, beside it and in the row at the right spinner; its special is lamp {special}." for n, (star, special) in STAR_TARGETS.items())
                                   + " In every run the game started with the purple star lit. When all five are lit, the special comes on at target 1 and moves to the next target with every 500-point score, in the order 1, 2, 3, 4, 5. A hit on the target whose special is lit pays it. Options S30 to S32 set the award and whether the special goes out after it.",
                       "provenance": prov(MANUAL, AWARD_RUNS, *STAR_INSERTS)})
    for n in (45, 46, 47, 48):
        relationships.append({"id": f"relationship.enable-{n}", "kind": "relay_gated", "source": outs[19], "destination": outs[n], "provenance": prov(CORE, MANUAL, TRACE)})
    displays = [{"id": f"display.player-{i+1}", "label": f"Player {i+1}", "kind": "segment", "controller_index": i,
                 "segment_start": 2+8*i, "width": 6, "height": 1, "physical_location": "cabinet_or_service",
                 "spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(MANUAL, CORE)} for i in range(4)]
    for index, label, start in ((4, "Credits", 35), (5, "Ball in play and match", 38)):
        displays.append({"id": "display." + slug(label), "label": label, "kind": "segment", "controller_index": index,
                         "segment_start": start, "width": 2, "height": 1, "physical_location": "cabinet_or_service",
                         "spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(MANUAL, CORE)})
    drivers = metadata["drivers"]
    result = {"format": "pinmame-machine-definition", "schema_version": 2,
              "machine": {"id": MACHINE_ID, "name": "Stars", "manufacturer": "Stern", "year": 1978, "kind": "physical_pinball",
                          "model_number": "103", "ipdb_id": 2366, "opdb_id": "GrXEW-MDEwr",
                          "playfield": {"width": _round3(bounds["right"]), "height": _round3(bounds["bottom"]), "units": "vpx", "provenance": prov(TABLE)}},
              "controller": {"platform": "pinmame.stern-mpu100", "hardware_generation": "0x800000", "inversion_applied_by_emulator": True},
              "drivers": drivers, "inputs": inputs, "outputs": outputs, "displays": displays, "mechanisms": mechanisms,
              "relationships": relationships, "sources": sources, "conflicts": [],
              "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"},
              "coverage": {"status": "author_ready", "missing": [],
                           "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated",
                                          "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated",
                                          "recreation_knowledge": "validated", "emulator_normalization": "validated",
                                          "diagnostic_enumeration": "validated", "runtime_observation": "observed", "causal_exercise": "observed",
                                          "spatial_placement": "validated"}}}
    devices = {item["id"]: item for item in inputs + outputs}
    for identifier, roles in ROLES.items():
        devices[identifier]["roles"] = list(roles)
    seed = load_json(root / CALLOUTS)
    name_the_photographs(result, drawing_callouts.apply_to_definition(result, seed, DRAWING_CALLOUTS))
    if unvalidated_placements(result):
        raise RuntimeError(f"nothing validates these Stars placements: {unvalidated_placements(result)}")
    if unresolved_conflicts(result):
        raise RuntimeError("Stars unexpected unresolved conflict")
    return result


def lamp_inventory(rows: list[dict]) -> dict:
    blank = lambda row: [e for e in row["endpoints"] if e["label"] == "[blank]"]
    partial = [r for r in rows if 0 < len(blank(r)) < len(r["endpoints"])]
    return {"output_count": len(rows), "endpoint_count": sum(len(r["endpoints"]) for r in rows),
            "unnamed_outputs": [r["public"] for r in rows if len(blank(r)) == len(r["endpoints"])],
            "blank_endpoint_count": sum(len(blank(r)) for r in rows),
            "partially_named_outputs": {str(r["public"]): blank(r) for r in partial},
            "blank_split_endpoint_count": sum(len(blank(r)) for r in partial)}


def lamp_inventory_summary(inventory: dict) -> str:
    return (f"{len(inventory['unnamed_outputs'])} of the {inventory['output_count']} outputs drive nothing, and {inventory['blank_split_endpoint_count']} others have a second connector pin "
            f"that carries nothing. These are the {inventory['blank_endpoint_count']} pins without a name.")


def build_report(definition: dict, root: Path = ROOT) -> dict:
    evidence, places = load_json(root / EVIDENCE), Places(root)
    metadata = load_json(root / PROVENANCE)
    seed = load_json(root / CALLOUTS)
    decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
    statuses, excluded = {}, {}
    for item in placed_items(definition):
        statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1
    devices = definition["inputs"] + definition["outputs"]
    for item in devices:
        if item["spatial"]["status"] == "not_applicable":
            excluded[item["spatial"]["reason"]] = excluded.get(item["spatial"]["reason"], 0) + 1
    drawn = sorted(p["id"] for p in placed_items(definition) if not (set(PAGE_SOURCES.values()) - {TABLE}) & set(p["provenance"]["source_refs"]))
    register, bord = places.register, evidence["tables"]["bord-1.0.2"]
    return {"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
            "coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
            "promotion_decision": "Promoted: photographs of the board or the factory's location drawing validate every placement, no used playfield device is unplaced and no conflict is open.",
            "coordinate_convention": {"space": "playfield", "source_bounds": bord["bounds"], "x": "(x-left)/(right-left); 0=left, 1=right", "y": "(y-top)/(bottom-top); 0=rear/backglass, 1=apron/player"},
            "definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
            "geometry_source": {"table": TABLE, "table_sha256": bord["table_sha256"], "manifest_sha256": bord["manifest_sha256"], "files": bord["files"], "bytes": bord["bytes"]},
            "evidence": evidence, "runtime": RUNTIME.as_posix(), "placement_evidence": metadata["placement_evidence"],
            "lamp_inventory": lamp_inventory(load_json(root / LAMPS)),
            "coil_decoder_routing": {"seed": COIL_DECODER.as_posix(), "sha256": sha256(root / COIL_DECODER), "readings": load_json(root / COIL_DECODER)},
            "placement_count": sum(statuses.values()), "placement_statuses": statuses, "not_applicable_counts": dict(sorted(excluded.items())),
            "unplaced_physical_devices": [item["id"] for item in devices if "spatial" not in item], "unvalidated_placements": unvalidated_placements(definition), "open_conflicts": [],
            "photo_register": {"seed": PHOTO_REGISTER.as_posix(), "seed_sha256": sha256(root / PHOTO_REGISTER), "limit": places.seed["limit"], "read_by": places.seed["read_by"],
                               "reads_left_out": places.seed["reads_left_out"], "retained_artifacts": places.seed["retained_artifacts"],
                               "rule": "The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. "
                                       f"No check may miss by more than {places.seed['limit']}, and a fit leaves out every control within {playfield_register.HOLD_OUT} of the position it checks. "
                                       "Controls must surround a position in one photograph that checks it, or photographs of two different boards must agree on it outside their controls.",
                               "sources": PAGE_SOURCES, "pages": register["pages"], "positions": register["positions"], "open_holes": register["open_holes"],
                               "largest_offset": max(check["offset"] for item in register["positions"].values() for check in item["checks"])},
            "callout_check": drawing_callouts.summary(seed, decisions, CALLOUTS.as_posix(), sha256(root / CALLOUTS)),
            "drawing_only": {key: {name: decisions["placements"][key][name] for name in ("control_offset", "callout_offset")} for key in drawn},
            "projections": [
                {"devices": ["switch.left-spinner", "switch.right-spinner"], "reason": "The hole beside the spinner through which the leaf switch below the board reaches its wire."},
                {"devices": ["switch.ten-point-rebounds", "switch.left-slingshot", "switch.right-slingshot"], "reason": "The holes of the leaf contacts."},
                {"devices": ["switch.slam-contacts"], "reason": "The bracket of the weighted switch below the board."},
                {"devices": ["output.left-slingshot", "output.right-slingshot"], "reason": "The slot of the kicker arm."},
                {"devices": ["switch.outhole", "output.outhole-kicker"], "reason": "The centre of the opening under the apron in which the drained ball rests and through which the kicker's arm strikes."},
                {"devices": ["output.left-drop-bank-reset", "output.upper-right-drop-bank-reset"], "reason": "The centre of the bank's slot, where the reset bar lifts the targets."},
                {"devices": ["switch.thumper-bumper", "output.thumper-bumper"], "reason": "The centre of the bumper."},
                {"devices": ["output.left-flipper", "output.right-flipper", "switch.left-flipper-eos", "switch.right-flipper-eos"], "reason": "The holes of the flipper shafts."},
                {"devices": ["gi.general-illumination"], "reason": "The bulb in the bumper cap is placed at the bumper's centre."}],
            "excluded_object_classes": [
                "sw1 and sw17: the turning targets, not the leaf switches below the board",
                "sw25: one wall for seven contacts",
                "leftslingshot, rightslingshot: one wall per slingshot, where the machine has two contacts and a kicker arm",
                "DRAIN: the table's ball-collection kicker beside the out-hole opening",
                "tsw20 to tsw24: the faces of the star targets; the placements are their slots",
                "L8, L8a, L8b, L8c: glows around the two rollover buttons; the placements are the buttons",
                "all objects of the two older tables, whose geometry the photographs do not check, among them GI_33 and GI_35, bulbs where no board has a hole"]}


def render_report(report: dict) -> str:
    register, check_, table = report["photo_register"], report["callout_check"], report["geometry_source"]
    positions = register["positions"]
    reached = {key: item["extrapolation"] for key, item in positions.items() if "extrapolation" in item}
    return "\n".join([
        "# Stars (Stern, 1978) spatial audit", "",
        f"Coverage: **{report['coverage']['status']}**.", "",
        f"Placements: {', '.join(f'{count} {status}' for status, count in report['placement_statuses'].items())}. Cabinet, back-box, option-switch and unused devices carry controlled `not_applicable` records "
        f"({', '.join(f'{count} {reason}' for reason, count in report['not_applicable_counts'].items())}).", "",
        f"The geometry source is the retained bord 1.0.2 table, SHA-256 `{table['table_sha256']}`. Its extraction (vpxtool git:v0.33.3, {table['files']} files, {table['bytes']} bytes) has manifest `{table['manifest_sha256']}`. "
        "A table object is rounded to six places; a position measured on the board picture to three.", "",
        "## Photographs", "",
        f"{register['rule']} [Method and reads](../../../evidence/excerpts/stern.stars.1978/photo-register.md)", "",
        "| Page | Source | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |",
        *(f"| `{key}` | `{register['sources'][key]}` | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in register["pages"].items()), "",
        f"The largest offset of any check is {register['largest_offset']}.", "",
        "These positions lie outside the controls of their photographs. The unused playfield and the stripped one agree on each:", "",
        *(f"- `{key}`: the two photographs differ by {claim['disagreement']} ({playfield_register.extrapolation_figures(claim)})." for key, claim in sorted(reached.items())), "",
        "## Factory drawings", "",
        f"{check_['validated']} of {check_['checked']} checked placements lie within {check_['limit']} of their own number on the manual's switch and solenoid drawings."
        + (" The drawings do not confirm " + ", ".join(f"`{key}`" for key in sorted(check_["not_validated"])) + "; the photographs decide these." if check_["not_validated"] else ""), "",
        "These placements rest on their table objects and the switch drawing alone. The photographs carry the targets only as groups: the mean of a bank's targets lies on the bank's slot in the board.", "",
        "| Placement | Offset under the control fit | Offset under the callout fit |", "| --- | ---: | ---: |",
        *(f"| `{key}` | {item['control_offset']} | {item['callout_offset']} |" for key, item in report["drawing_only"].items()), "",
        "## Holes of the board", "",
        "Every hole of lamp-socket size and every slot on the board has its position or is explained:", "",
        *(f"- ({hole['x']}, {hole['y']}): {'`' + hole['position'] + '`' if 'position' in hole else hole['part']}." for hole in register["open_holes"]), "",
        "## Projections", "", *(f"- {', '.join(f'`{item}`' for item in row['devices'])}: {row['reason']}" for row in report["projections"]), "",
        "## Table objects left out", "", *(f"- {item}." for item in report["excluded_object_classes"]), "",
    ])


def verify_portable(root: Path = ROOT) -> None:
    metadata = load_json(root / PROVENANCE)
    for path, digest in metadata["portable_sha256"].items():
        if not (root / path).is_file() or sha256(root / path) != digest:
            raise RuntimeError(f"Stars pinned portable evidence missing or changed: {path}")
    lamps = load_json(root / LAMPS)
    if {r["public"] for r in lamps} != {16*d+s+1 for d in range(4) for s in range(15)}:
        raise RuntimeError("Stars lamp decoder inventory is incomplete")
    pins = [e["pin"] for r in lamps for e in r["endpoints"]]
    if len(pins) != 68 or len(set(pins)) != 68:
        raise RuntimeError("Stars lamp connector branches collide")


def products(root: Path = ROOT) -> dict[Path, bytes]:
    verify_portable(root)
    definition = build_definition(root)
    errors = validate_machine(definition, root)
    if errors:
        raise RuntimeError("Invalid Stars: " + "; ".join(errors))
    report = build_report(definition, root)
    return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition),
            KNOWLEDGE: (root / KNOWLEDGE_SEED).read_text(encoding="utf-8").replace("{{LAMP_INVENTORY}}", lamp_inventory_summary(report["lamp_inventory"])).encode("utf-8"),
            REPORT: canonical_bytes(report), REPORT_MD: render_report(report).encode("utf-8")}


def check(root: Path = ROOT) -> None:
    if (root / PARTIAL).exists():
        raise RuntimeError("a partial Stars definition is present beside the author-ready one")
    for path, payload in products(root).items():
        if not (root / path).is_file() or (root / path).read_bytes() != payload:
            raise RuntimeError(f"Stars deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
    for path, payload in products(root).items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(payload)
    (root / PARTIAL).unlink(missing_ok=True)


def special_awards(run: dict) -> tuple[dict[int, int], dict[int, list[int]]]:
    """Read one special-award run: the star lamp each target lights, and the special lamps lit when a hit pays."""
    specials, lit, stars, paid = {special for _, special in STAR_TARGETS.values()}, set(), {}, {}
    steps = {step["step"]: step for step in run["steps"]}
    current, seen = None, set()
    for event in run["events"]:
        number = event.get("number")
        if event["event"] == "switch" and "step" in event:
            current = event["step"]  # an output belongs to the last switch written before it
        step = steps.get(current, {"label": ""})
        label, target = step["label"], step.get("switch")
        if event["event"] == "solenoid" and number == 4 and event["state"] and label.startswith("target ") and current not in seen:
            seen.add(current)
            paid.setdefault(target, []).append(sorted(lit & specials))
        if event["event"] == "lamp":
            (lit.add if event["state"] else lit.discard)(number)
            if event["state"] and label.startswith("light star of target ") and number in {star for star, _ in STAR_TARGETS.values()}:
                stars[target] = number
    return stars, paid


def verify_evidence(root: Path = ROOT) -> None:
    check(root)
    names = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")
    if any(not os.environ.get(n) for n in names):
        raise RuntimeError("All three Stars external evidence roots must be configured")
    vpx, manuals, review = (Path(os.environ[n]) for n in names)
    evidence = load_json(root / EVIDENCE)
    library = review.parent / "builds/pinmame-46e1a01a/Release/pinmame64.dll"
    if sha256(library) != "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5":
        raise RuntimeError("Stars retained pinned native binary changed")
    for tag, table in evidence["tables"].items():
        original = vpx / table["table_path"]
        extraction = original.parent / f"{tag}-extracted"
        manifest = build_manifest(extraction, "stars")
        if (check_manifest(extraction, "stars"), len(manifest["files"]), sum(f["size"] for f in manifest["files"])) != (table["manifest_sha256"], table["files"], table["bytes"]):
            raise RuntimeError(f"Stars {tag} extraction manifest changed")
        if sha256(original) != table["table_sha256"] or sha256(extraction / "script.vbs") != table["script_sha256"]:
            raise RuntimeError(f"Stars {tag} retained table/script changed")
        if tag == "bord-1.0.2":
            bindings = {}
            for match in re.finditer(r"(?im)^\s*NFadeLm\s+(\d+)\s*,\s*(\w+)", (extraction / "script.vbs").read_text(encoding="utf-8")):
                bindings.setdefault(match[1], []).append(match[2])
            gi = next(c["items"] for c in load_json(extraction / "collections.json") if c["name"].casefold() == "gi")
            lights = [data["Light"] for path in (extraction / "gameitems").glob("Light.*.json") if "Light" in (data := load_json(path))]
            meshes = sorted(light["name"] for light in lights if light.get("show_bulb_mesh"))
            if (bindings, gi, len(lights), meshes) != (table["lamp_bindings"], table["gi_collection"], table["light_count"], table["visible_bulb_mesh_lights"]):
                raise RuntimeError("Stars bord render bindings or bulb-mesh inventory changed")
        for name, point in table["objects"].items():
            path = extraction / point["file"]
            raw = load_json(path)[point["type"]]
            if sha256(path) != point["sha256"] or _item_point(point["type"], raw) != (point["x"], point["y"], point["method"]):
                raise RuntimeError(f"Stars {tag} geometry changed: {name}")
            for flag in ("show_bulb_mesh", "is_bulb_light", "falloff_radius", "has_static_bulb_mesh", "is_backglass"):
                if flag in point and raw.get(flag) != point[flag]:
                    raise RuntimeError(f"Stars {tag} lamp evidence changed: {name} {flag}")
    for manual in evidence["manuals"]:
        if sha256(manuals / manual["path"]) != manual["sha256"]:
            raise RuntimeError(f"Stars manual changed: {manual['path']}")
    drawing_callouts.verify_retained(load_json(root / CALLOUTS), root, manuals, review)
    metadata, register = load_json(root / PROVENANCE), load_json(root / PHOTO_REGISTER)
    placement = metadata["placement_evidence"]
    directory = review.joinpath(*Path(placement["path"]).parts[1:]).parent
    manifest = build_manifest(directory, "stars")
    if (check_manifest(directory, "stars"), len(manifest["files"]), sum(f["size"] for f in manifest["files"])) != (placement["sha256"], placement["file_count"], placement["total_bytes"]):
        raise RuntimeError("Stars placement evidence manifest changed")
    if register["retained_artifacts"]["manifest_sha256"] != placement["sha256"]:
        raise RuntimeError("the Stars photo register names another evidence manifest")
    for page in register["pages"].values():
        if sha256(review / page["path"].split(":", 1)[1]) != page["image"]["sha256"]:
            raise RuntimeError(f"Stars photo register image changed: {page['path']}")
    for row in metadata["photographs"]:
        if sha256(review.joinpath(*Path(row["path"]).parts[1:])) != row["sha256"]:
            raise RuntimeError(f"Stars photograph changed: {row['id']}")
    for target, (_, special) in STAR_TARGETS.items():
        run = load_json(directory / f"special-award/special-{target}.json")
        if run["failure"] is not None or run["library_sha256"] != sha256(library) or run["scenario"]["sha256"] != sha256(root / f"tools/harness-scenarios/stern/stars-special-{target}.json"):
            raise RuntimeError(f"wrong Stars special-award run: {target}")
        stars, paid = special_awards(run)
        if stars != {n: star for n, (star, _) in STAR_TARGETS.items() if n != 24} or set(paid) != {target} or any(lit != [special] for lit in paid[target]):
            raise RuntimeError(f"Stars special-award result changed: {target}: {stars} {paid}")
    for source in evidence["retained_review_sources"]:
        if sha256(review / source["path"]) != source["sha256"]:
            raise RuntimeError(f"Stars retained source changed: {source['path']}")
    retrace = load_json(review / evidence["collector_retrace"]["path"])
    for source in retrace["sources"].values():
        native = manuals / "by-machine" / MACHINE_ID / "ipdb-2366/native-renders" / Path(source["path"]).name
        if sha256(native) != source["sha256"]:
            raise RuntimeError(f"Stars collector retrace native render changed: {native}")
    for source in evidence["source_files"]:
        repository = review.parent / "source-checkouts" / source["repository"]
        if subprocess.check_output(["git", "-C", str(repository), "rev-parse", "HEAD"], text=True).strip() != source["revision"]:
            raise RuntimeError(f"Stars source checkout revision changed: {repository}")
        if subprocess.check_output(["git", "-C", str(repository), "status", "--porcelain"], text=True).strip():
            raise RuntimeError(f"Stars source checkout dirty: {repository}")
        if sha256(repository / source["path"]) != source["sha256"]:
            raise RuntimeError(f"Stars pinned source bytes changed: {source['path']}")
    if canonical_bytes(runtime_build(review / MACHINE_ID / "harness")) != (root / RUNTIME).read_bytes():
        raise RuntimeError("Stars retained traces disagree with compact evidence")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--regenerate", action="store_true")
    mode.add_argument("--verify-evidence", action="store_true")
    args = parser.parse_args()
    (check if args.check else verify_evidence if args.verify_evidence else generate)()
    print("Stars deterministic curation verified" if args.check or args.verify_evidence else "Stars definition regenerated")


if __name__ == "__main__":
    main()

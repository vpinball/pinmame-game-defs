#!/usr/bin/env python3
"""Build the Embryon definition from pinned, individually reviewed evidence.

The physical places come from ``embryon_board``, the wiring from ``embryon_wiring``, the lamps from
``embryon_lamps`` and the notes from ``embryon_words``.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
import embryon_board
import embryon_wiring
import embryon_words as words
from embryon_lamps import build_lamps, A5, A9, AUX_SCAN, WIRING
OUTPUT = ROOT / "machines/author-ready/bally/embryon-1981.json"
RETIRED_PARTIAL = ROOT / "machines/partial/bally/embryon-1981.json"
EXCERPT = ROOT / "evidence/excerpts/bally.embryon.1981/manual-page-22.md"
EXCERPT_HASH = "c14ef79af27575a7ee6afb6294a572ce4e2d4a0196453efef549753d9b0af7e8"
DIP_EXCERPT = ROOT / "evidence/excerpts/bally.embryon.1981/manual-pages-10-12.md"
DIP_HASH = "0e656994fde3a60cf8444100d071aa44e175eae6b4c58d9fcd2d085193447eef"
IDENTITY_EXCERPT = ROOT / "evidence/excerpts/bally.embryon.1981/ipdb-identity.md"
IDENTITY_HASH = "c141ea6d227a23f10bfb39af9471271a4fb2f489fec0f9316efc765d2911994b"
TEXT_SEEDS = {
    ROOT / "tools/seeds/bally/embryon-1981-harness.json":
        (ROOT / "evidence/runtime/by35/embryon-1981-harness.json", "973da065183f08e72af6e1be27a15f732fd697e58d422f964064d0d9518c104c"),
    ROOT / "tools/seeds/bally/embryon-1981-knowledge.md":
        (ROOT / "knowledge/bally/embryon-1981.md", "0ecf886758d7d3fd0c199a06e7f77465c2136033fc099a06e02a33e81f1c4ebc"),
    ROOT / "tools/seeds/bally/embryon-1981-spatial.md":
        (ROOT / "reports/spatial/bally/embryon-1981.md", "e2da95dd857e041931d231a16e699a0df4efcd19d3a9f3b68511706fe3e7c372"),
}
MANUAL = "manual.embryon"
CORE = "pinmame.embryon"
SCRIPT = "vpx.embryon.local"
RUN = "runtime.embryon.solenoid"
GEOMETRY = "vpx.embryon.geometry"
SWITCH_SCHEMATIC = "schematic.embryon.switch"
SOLENOID_SCHEMATIC = "schematic.embryon.solenoid"
FLIP_RUN = "runtime.embryon.flippers"
CABINET_SCHEMATIC = "schematic.embryon.cabinet"
MPU_SCHEMATIC = "schematic.embryon.mpu"
SOUND_SCHEMATIC = "schematic.embryon.sound"
LIBRARY = "vpx.embryon.core-library"
MODERN = "vpx.embryon.modern"
MODERN_GEOMETRY = "vpx.embryon.modern-geometry"
RESET_RUN = "runtime.embryon.single-drop"
RESET_EVIDENCE = ROOT / "tools/seeds/bally/embryon-1981-single-drop.json"
RESET_HASH = "5647ec3ddf6aef15447f55613cd21b16946c55d8f25af86f2c0c448a8bc84f12"
BULB_SEED = ROOT / "tools/seeds/bally/embryon-1981-bulbs.json"
BULB_HASH = "0d51b6ea72f44fe2614c33bb7db8f5e411f0915c0e31b58f3b184b3b96deb759"
EXTRA_EVIDENCE = {
    "manual-page-22.md": EXCERPT_HASH,
    "main-lamp-map.md": "eed9c4006786573c2b068729ec159183a99aaf44a7f02effbd2dab0215ebc31f",
    "schematic-connector-tables.md": "20fce0d00600458c4e4d0154c673100a6568f1a1306d459a6a0a64eb42d04c86",
    "switch17-series.md": "6409bd5fdd46fda346bfa511b09235a37dd1313ee7ae93f7bb8af05c95688f86",
    "runtime-bindings.md": "31af93923fb45cd97ea27fc08089c05565467fdd31db2b4f267dd1750e98a99d",
    "manual-rules.md": "bf7cbd4125535a83888cbb4bbe3006943453b80fb4c94ce5ca1ea8f58316ddaf",
    "manual-parts.md": "b4fe5355f52abdbb7705d9d68060b8530dd0c5080df539093565e46d105c3678",
    "modeled-bulbs.md": "e79dc4b1a549fd0be174bab6565cf48bb98c4880dd7ed974a337734a5faf282f",
    "solenoid-fitment.md": "6a33002c610a4eef78d384bff00927a28aea92aede636aecee37f9676eb5c36b",
    "switch-column-fitment.md": "d2d844b9fae76d459b96ca98aa286f38cab23276cfffc4ba8e31272f7c3d6d66",
    "wiring-sheets.md": "d462e39b3b738538dd9012f67abea7ac1fbb7f919465710ccc70a2f90e841f84",
    "service-polarity.md": "1be91e315ce7261a615a1d26d6c26861ac2ee193aa651ac7bbf6e351d141968a",
}
FLIP_EVIDENCE = ROOT / "tools/seeds/bally/embryon-1981-flipper-tilt.json"
FLIP_HASH = "25ec5e35da735039d290f55a77e86f292394d71e6cd6885bb66385395dee57aa"
BACKBOX_SCHEMATIC = "schematic.embryon.backbox"
PROFILE = "controller-profile.pinmame-by35"
GAMEPLAY = "runtime.embryon.gameplay"
GAMEPLAY_EVIDENCE = ROOT / "tools/seeds/bally/embryon-1981-gameplay.json"
AUX_SCAN_EVIDENCE = ROOT / "tools/seeds/bally/embryon-1981-auxiliary-lamp-scan.json"
SPATIAL_SEED = ROOT / "tools/seeds/bally/embryon-1981-spatial.json"
SPATIAL_HASH = "5a75c8017c9cc0d2cf5429dd60e6ace5ee63a258d4b003da94cdeb1039bc515c"
RUNTIME_EVIDENCE = ROOT / "tools/seeds/bally/embryon-1981-solenoid-self-test.json"
RUNTIME_HASH = "acf96625f0f544dd3c1fa7491c311f000e7159493b8cfb9be657c1ed49280b02"

SWITCHES = [
    "10 point rebound", "Rollover buttons", "Right flipper button", "Saucer",
    "Left and right of outhole", "Credit button", "Tilt", "Outhole",
    "Coin III right", "Coin I left", "Coin II middle", "A rollover",
    "B rollover", "Right outlane", "Left outlane", "Slam",
    "Single drop target and back target", "Spinner", "Top center rollover",
    "Top drop target upper", "Top drop target center", "Top drop target lower",
    "1 rollover", "2 rollover", "Left drop target upper", "Left drop target center",
    "Left drop target lower", "Left side captive ball target", "Center right upper target",
    "Center right lower target", "Center left lower target", "Center left upper target",
    "Right center inside target", "Left center inside target", "Right slingshot",
    "Left slingshot", "Right bottom thumper bumper", "Right top thumper bumper",
    "Left bottom thumper bumper", "Left top thumper bumper",
]
COILS = {
    1: (9, "Single drop target reset"), 2: (10, "Left three-bank reset"),
    3: (11, "Top three-bank reset"), 4: (12, "Saucer"), 5: (8, "Outhole kicker"),
    6: (7, "Knocker"), 10: (3, "Left top thumper bumper"),
    11: (4, "Left bottom thumper bumper"), 12: (5, "Right top thumper bumper"),
    13: (6, "Right bottom thumper bumper"), 14: (1, "Left slingshot"),
    15: (2, "Right slingshot"), 18: (13, "Coin lockout"),
    19: (14, "Flipper enable relay"), 20: (15, "Right outlane flipper"),
}
COIL_PARTS = {
    1: "AO-27-1300", 2: "NO26-1900", 3: "NO26-1900", 4: "AO-27-1300",
    5: "AO-27-1300", 6: "AR-26-1200", 10: "AN-26-1200", 11: "AN-26-1200",
    12: "AN-26-1200", 13: "AN-26-1200", 14: "AO-26-1200", 15: "AO-26-1200",
    18: "FO-36-7000", 20: "AO-27-1300", 46: "AQ-25-500/34-4500", 48: "AQ-25-500/34-4500",
}
DIP_LABELS = {
    6: "Top drop target feature adjustment", 7: "Bonus value memory",
    8: "Bonus multiplier memory", 14: "Top feature lane arrow memory",
    15: "Single drop target value memory", 16: "Left three-drop value memory",
    21: "Center outside target lights per hit", 22: "Center outside target memory",
    23: "1 and 2 lane memory", 24: "A and B lane memory",
    25: "Maximum credits bit 1", 26: "Maximum credits bit 2",
    27: "Credit display", 28: "Match feature", 29: "Replays per game",
    30: "Game-over attract voice", 31: "Balls per game bit 1", 32: "Balls per game bit 2",
}


def provenance(*refs: str, status: str = "candidate") -> dict:
    return {"status": status, "source_refs": list(refs)}


def na(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason,
            "provenance": provenance(*refs)}


def item(group: str, address: int, label: str, kind: str, availability: str,
         refs: tuple[str, ...]) -> dict:
    namespace = {"switch": "pinmame.switch", "dip": "pinmame.dip",
                 "solenoid": "pinmame.solenoid", "lamp": "pinmame.lamp"}[group]
    direction = "input" if group in ("switch", "dip") else "output"
    return {"id": f"{group}.{address if address >= 0 else 'minus-' + str(-address)}",
            "label": label, "kind": kind, "availability": availability,
            "binding": {"group": f"pinmame.{direction}.{group}", "device": address},
            "aliases": [{"namespace": namespace, "value": str(address)}],
            "provenance": provenance(*refs)}


GAMEPLAY_RUNS = (GAMEPLAY + ".embryon-run-1", GAMEPLAY + ".embryon-run-2")
ALWAYS_ON = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."


def general_illumination(board: embryon_board.Board, prov) -> list[dict]:
    """The three uncontrolled lighting circuits: playfield, back box and coin door."""
    transformer = {"board": "Transformer and rectifier A2, uncontrolled", "nominal_voltage_v": 5.9, "voltage_type": "ac"}
    count = len(embryon_board.GI_PLACES)
    rows = [
        ("general-illumination", 1, "Playfield General Illumination", "Playfield", count, SWITCH_SCHEMATIC, None,
         f"{ALWAYS_ON} The playfield sheet prints no count. The {count} sockets were counted on the undersides: every socket there belongs either to a switched lamp or to this list. Four of them share the slots of the slingshots with the leaf contacts.",
         {"power_wire": "10 (A2J1-4), 70 (A2J1-1)", "power_connection": "A2J1-4, A2J1-1", "return_wire": "40 (A2J1-6), 50 (A2J1-3)", "return_connection": "A2J1-6, A2J1-3"}),
        ("back-box", 2, "Back Box General Illumination", "Back box insert A1", None, BACKBOX_SCHEMATIC, "cabinet.backglass",
         f"{ALWAYS_ON} The back box sheet leaves the count empty.",
         {"power_wire": "10, 70", "power_connection": "A2J4-8, A2J4-9", "return_wire": "50, 40", "return_connection": "A2J4-1, A2J4-4"}),
        ("coin-door", 4, "Coin Door General Illumination", "Coin door", 3, CABINET_SCHEMATIC, "cabinet.coin-door",
         f"{ALWAYS_ON} The cabinet sheet draws three lamps.",
         {"power_wire": "38", "power_connection": "A2J2-6", "return_wire": "41", "return_connection": "A2J2-3"}),
    ]
    result = []
    for name, device, label, location, quantity, sheet_id, role, notes, wires in rows:
        d = {"id": f"gi.{name}", "label": label, "kind": "gi", "availability": "used", "binding": {"group": "physical.output.gi", "device": device}, "aliases": [],
             "physical": {"location": location, "notes": notes}, "provenance": provenance(sheet_id, PROFILE), "wiring": {**transformer, **wires}}
        if quantity:
            d["physical"]["quantity"] = quantity
        if role:
            d["roles"] = [role]
            d["spatial"] = na("cabinet_or_service", sheet_id)
        else:
            board.place(d, embryon_board.GI_PLACES, "emitter", prov, None, sheet_id)
            worst = max(check["offset"] for place in embryon_board.GI_PLACES for check in board.positions[place]["checks"])
            scan_only = [str(index + 1) for index, place in enumerate(embryon_board.GI_PLACES) if place in board.on_scan_only()]
            d["physical"]["notes"] = f"{notes} The positions are the openings of the sockets, read on the scan of an original playfield; photographs put each within {worst:.3f}. For placements {' and '.join(scan_only)} the controls of the photographs do not surround the point, so these rest on the scan; placement 22 lies outside them too, but photographs of two machines agree there within 0.003."
            d["provenance"]["source_refs"].extend(["photo.embryon.underside", "photo.embryon.underside-front", "photo.embryon.underside-middle", "photo.embryon.underside-rear"])
        result.append(d)
    return result


def build(board: embryon_board.Board | None = None) -> dict:
    for path, digest in [(BULB_SEED, BULB_HASH), (RESET_EVIDENCE, RESET_HASH)]:
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Pinned Embryon evidence changed: {path}")
    if not EXCERPT.is_file() or hashlib.sha256(EXCERPT.read_bytes()).hexdigest() != EXCERPT_HASH:
        raise ValueError("candidate manual excerpt missing or changed")
    if hashlib.sha256(IDENTITY_EXCERPT.read_bytes()).hexdigest() != IDENTITY_HASH:
        raise ValueError("IPDB identity excerpt changed")
    if hashlib.sha256(DIP_EXCERPT.read_bytes()).hexdigest() != DIP_HASH:
        raise ValueError("candidate DIP excerpt changed")
    if hashlib.sha256(SPATIAL_SEED.read_bytes()).hexdigest() != SPATIAL_HASH:
        raise ValueError("spatial source seed changed")
    if hashlib.sha256(RUNTIME_EVIDENCE.read_bytes()).hexdigest() != RUNTIME_HASH:
        raise ValueError("compact runtime evidence changed")
    if hashlib.sha256(FLIP_EVIDENCE.read_bytes()).hexdigest() != FLIP_HASH:
        raise ValueError("compact flipper evidence changed")
    for name, digest in EXTRA_EVIDENCE.items():
        if hashlib.sha256((EXCERPT.parent / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"excerpt missing or changed: {name}")
    inp = []
    for n, label in enumerate(SWITCHES, 1):
        d = item("switch", n, label, "switch", "used", (MANUAL, CORE, SWITCH_SCHEMATIC))
        d["provenance"] = provenance(MANUAL, CORE, SWITCH_SCHEMATIC, status="validated")
        d["aliases"] += [{"namespace": "vpe-legacy.switch", "value": v}
                         for v in dict.fromkeys((str(n), f"{n:02}", f"{n:03}"))]
        d["aliases"].append({"namespace": "manual.self-test", "value": f"{n:02}"})
        d["normally_closed"] = False
        d["wiring"] = embryon_wiring.switch_wiring(n)
        d["physical"] = {"notes": words.SWITCH_NOTES[n], "location": "Cabinet side" if n == 3 else "Cabinet or coin door" if n in embryon_wiring.CABINET_SWITCHES else "Playfield"}
        if n in words.SWITCH_TYPES:
            d["physical"]["switch_type"] = words.SWITCH_TYPES[n]
        quantity = {1: 4, 2: 3, 5: 2, 7: 3, 16: 2, 17: 2, 35: 2, 36: 2}.get(n)
        if quantity:
            d["physical"]["quantity"] = quantity
        if n in (3, 6, 9, 10, 11, 16):
            d["spatial"] = na("cabinet_or_service", MANUAL, CABINET_SCHEMATIC)
        if n in (3, 7, *embryon_wiring.CABINET_SWITCHES):
            d["provenance"]["source_refs"].append(CABINET_SCHEMATIC)
        inp.append(d)
    for n in range(41, 49):
        d = item("switch", n, f"Unwired switch column position {n}", "switch", "unused", (CORE, MANUAL, SWITCH_SCHEMATIC, SOLENOID_SCHEMATIC))
        d["physical"] = {"notes": "Manual page 22 lists positions 1-40; Embryon's W-1192-29c fits only ST0-ST4. PinMAME can read a sixth column via PB7, but the machine uses that line for Flipsave output 20, with no sixth-column contacts fitted."}
        d["spatial"] = na("unused", MANUAL, SWITCH_SCHEMATIC)
        inp.append(d)
    for n, label in [(-7, "Self test"), (-6, "CPU diagnostic"), (-5, "Sound diagnostic")]:
        physical_source = {-7: CABINET_SCHEMATIC, -6: MPU_SCHEMATIC, -5: SOUND_SCHEMATIC}[n]
        d = item("switch", n, label, "switch", "used", (CORE, physical_source, "manual.embryon.color"))
        d["normally_closed"] = False
        d["spatial"] = na("cabinet_or_service", CORE, physical_source, "manual.embryon.color")
        inp.append(d)
    for n in range(81, 89):
        used = n in (82, 84)
        d = item("switch", n, {82: "Right flipper button", 84: "Left flipper button"}.get(n, f"Unused flipper column bit {n}"), "switch", "used" if used else "unused", (CORE, FLIP_RUN, "manual.embryon.color") if used else (CORE,))
        d["spatial"] = na("cabinet_or_service", CORE, "manual.embryon.color") if used else na("unused", CORE)
        if used:
            d["normally_closed"] = False
            side, wire, pin = ("right", "10", "A3J2-1") if n == 82 else ("left", "20", "A3J2-2")
            d["physical"] = {"switch_type": "button", "location": "Cabinet side", "notes": f"The contact of the {side} cabinet button that feeds the flipper, wired to the solenoid driver and not to the switch matrix. PinMAME reads it on its flipper column."}
            d["wiring"] = {"board": "Solenoid driver A3", "control_wire": wire, "control_connection": pin, "return_wire": "70", "return_connection": "A2J2-2"}
        inp.append(d)
    for n in range(1, 33):
        label = DIP_LABELS.get(n)
        if label is None:
            chute = 1 if n <= 5 else 3 if n <= 13 else 2
            label = f"Coin chute {chute} pricing bit {n}"
        d = item("dip", n, label, "dip_switch", "used", (CORE, MANUAL))
        d["physical"] = {"switch_type": "dip", "location": "MPU A4, back box", "notes": words.DIP_NOTES.get(n, "One of the switches that set the credits per coin of this chute; the manual gives a table of combinations and no meaning for a single switch.")}
        d["spatial"] = na("dip_switch", CORE)
        inp.append(d)
    out = []
    for n in list(range(1, 16)) + list(range(17, 21)):
        if n in COILS:
            test, label = COILS[n]
            d = item("solenoid", n, label, "relay" if n == 19 else "coil", "used", (MANUAL, RUN))
            d["provenance"] = provenance(MANUAL, RUN, SOLENOID_SCHEMATIC, status="validated")
            d["aliases"].append({"namespace": "manual.self-test", "value": f"{test:02}"})
            d["physical"] = {"notes": words.COIL_NOTES[n], "location": {6: "Cabinet", 18: "Coin door", 19: "Solenoid driver A3, back box"}.get(n, "Playfield")}
            if n in embryon_wiring.COILS:
                d["wiring"] = embryon_wiring.coil_wiring(n)
                d["provenance"]["source_refs"].append(CABINET_SCHEMATIC if n in (6, 18) else SWITCH_SCHEMATIC)
            d["provenance"]["source_refs"].extend(GAMEPLAY_RUNS)
            if n in (6, 18, 19):
                d["spatial"] = na("internal_nonvisual" if n == 19 else "cabinet_or_service", MANUAL)
        else:
            d = item("solenoid", n, f"Unfitted output {n}", "coil", "unused", (CORE, RUN, SOLENOID_SCHEMATIC))
            d["spatial"] = na("unused", SOLENOID_SCHEMATIC)
            if n == 17:
                d["provenance"] = provenance(CORE, RUN, FLIP_RUN, RESET_RUN + "-1", RESET_RUN + "-2", SOLENOID_SCHEMATIC, status="validated")
                d["physical"] = {"notes": "Embryon's solenoid sheet marks the PB4/CONT.2 load N/U. All four raw runs show a shared 17-20 boot pulse, each rising/falling callback set within 1 ms before scenario switch actions. Pinned by35.c:357-359 complements PIA1:B's high nibble (data ^= 0xf0) and maps the whole bank via (data & 0xf0)<<12; exact timestamps and source hash are in the compact solenoid seed. The no-load drawing plus explained public bank behavior supports unused 17. The precise firmware instruction and why the ROM initializes the bank are untraced; transitions do not establish physical fitment."}
        out.append(d)
    for n, label in [(45, "Right flipper duplicate"), (46, "Right flippers"),
                     (47, "Left flipper duplicate"), (48, "Left flipper")]:
        d = item("solenoid", n, label, "virtual" if n in (45, 47) else "coil", "used", (CORE, SCRIPT, FLIP_RUN))
        d["physical"] = {"notes": "The pair is synthetic and held together; it does not measure winding or EOS timing."}
        if n in (45, 47):
            d["spatial"] = na("virtual", CORE)
        else:
            d["physical"] = {"quantity": 2 if n == 46 else 1, "location": "Playfield", "notes": words.COIL_NOTES[n]}
            d["wiring"] = embryon_wiring.coil_wiring(n)
            d["provenance"]["source_refs"].extend([MANUAL, SWITCH_SCHEMATIC, CABINET_SCHEMATIC])
        out.append(d)
    out.extend(build_lamps(item, na, provenance))
    for d in inp:
        d["provenance"]["status"] = "validated"
        if d["binding"]["group"] == "pinmame.input.switch" and d["binding"]["device"] in (82, 84):
            d["provenance"] = provenance(CORE, FLIP_RUN, SOLENOID_SCHEMATIC, CABINET_SCHEMATIC, "manual.embryon.color", status="validated")
        if d["binding"]["group"] == "pinmame.input.switch" and d["binding"]["device"] in words.SWITCH_ROLES:
            d["roles"] = [words.SWITCH_ROLES[d["binding"]["device"]]]
    for d in out:
        if d["binding"]["group"] == "pinmame.output.solenoid" and d["binding"]["device"] in COIL_PARTS:
            d.setdefault("physical", {})["part_number"] = COIL_PARTS[d["binding"]["device"]]
            if MANUAL not in d["provenance"]["source_refs"]:
                d["provenance"]["source_refs"].append(MANUAL)
        if d["binding"]["group"] == "pinmame.output.solenoid" and d["binding"]["device"] in words.COIL_ROLES:
            d["roles"] = [words.COIL_ROLES[d["binding"]["device"]]]
        if d["binding"]["group"] == "pinmame.output.solenoid" and d["binding"]["device"] in (18, 19):
            d["provenance"]["source_refs"].append(MODERN)
        d["provenance"]["status"] = "validated"
    board = board or embryon_board.Board(ROOT)

    def prov(*refs: str, status: str) -> dict:
        return provenance(*refs, status=status)

    bulb_data = json.loads(BULB_SEED.read_bytes())
    table_bulbs: dict[int, list[dict]] = {}
    for row in bulb_data["bulbs"]:
        table_bulbs.setdefault(row["output"], []).append(row)
    for device in inp:
        n = device["binding"]["device"]
        if device["binding"]["group"] == "pinmame.input.switch" and n in embryon_board.SWITCH_PLACES:
            board.place(device, embryon_board.SWITCH_PLACES[n], "sensor", prov, None, SWITCH_SCHEMATIC, MANUAL)
    for device in out:
        n = device["binding"]["device"]
        if device["binding"]["group"] == "pinmame.output.solenoid" and n in embryon_board.COIL_PLACES:
            board.place(device, embryon_board.COIL_PLACES[n], "effect", prov, None, SWITCH_SCHEMATIC, MANUAL)
        if device["binding"]["group"] == "pinmame.output.lamp" and device["availability"] == "used" and "spatial" not in device:
            names = embryon_board.LAMP_PLACES.get(n, (f"lamp-{n}",))
            old = [f"placement.lamp-{n}-{row['object'].lower().replace('_', '-')}" for row in table_bulbs.get(n, [])]
            identifiers = old + [f"placement.{device['id']}-{index + 1}" for index in range(len(old), len(names))]
            board.place(device, names, "emitter", prov, identifiers, *((SWITCH_SCHEMATIC,) if n < 65 else (WIRING, A9)))
            device["physical"].update(quantity=len(names), location="Playfield")
    out.extend(general_illumination(board, prov))
    for d in inp + out:
        d["provenance"]["source_refs"] = list(dict.fromkeys(d["provenance"]["source_refs"]))
        for record in (d, d.get("spatial", {})):
            if "provenance" in record:
                record["provenance"]["status"] = "validated"
    displays = []
    for index, (label, start, width) in enumerate([(f"Player {n}", 2 + (n-1)*8, 6) for n in range(1, 5)] + [("Credits", 35, 2), ("Match and ball in play", 38, 2)]):
        displays.append({"id": f"display.{index+1}", "label": label, "kind": "segment",
                         "controller_index": index, "segment_start": start, "width": width,
                         "physical_location": "cabinet_or_service", "spatial": na("cabinet_or_service", CORE, MANUAL),
                         "provenance": provenance(CORE, MANUAL, *GAMEPLAY_RUNS, status="validated")})
        displays[-1]["spatial"]["provenance"]["status"] = "validated"
    driver_data = [("embryon", "Embryon", "1981", "Bally"), ("embryona", "Embryon (Free Play)", "2004", "Bally / Oliver"),
                   ("embryonb", "Embryon (7-digit conversion rev. 1)", "2002", "Bally / Oliver"),
                   ("embryonc", "Embryon (7-digit conversion rev. 8)", "2004", "Bally / Oliver"),
                   ("embryond", "Embryon (7-digit conversion rev. 9)", "2004", "Bally / Oliver"),
                   ("embryone", "Embryon (7-digit conversion rev. 92)", "2011", "Bally")]
    drivers = []
    for driver, description, year, manufacturer in driver_data:
        d = {"id": driver, "description": description, "year": year, "manufacturer": manufacturer,
             "flags": 0, "physical_compatibility": "identical" if driver == "embryon" else "compatible"}
        d["variant_notes"] = words.VARIANT_NOTES[driver]
        if driver != "embryon":
            d.update(clone_of="embryon",
                     display_overrides=[{"target": f"display.{i+1}", "segment_start": 1+i*8, "width": 7,
                                         "provenance": provenance(CORE, status="validated")} for i in range(4)])
        drivers.append(d)
    sources = [
        {"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450", "locator": "src/wpc/by35games.c:1207-1259; by35.c:240-249 sixth-column read and 331-359 PIA1:B continuous-bank mapping (especially 357-359); by35.c SHA-256 91df5b0c8a8ba19c017fec5ea45b7a4e2b911f2a56b9a793de7ad1caddd6f6e2", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
        {"id": "ipdb.embryon.783", "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=783", "sha256": "76abab82caebe21f3c28a9f6b2783e3eebd31140bd8826d579419df79b5aaff1", "locator": "Retained browser capture ipdb-machine-783.json; IPDB 783 identity, date and model", "source_id": "783", "acquired_at": "2026-11-06T18:15:39.880Z", "attribution": "Internet Pinball Database", "license": "NOASSERTION", "excerpts": [{"id": "ipdb-identity", "locator": "Identity and notable features", "path": IDENTITY_EXCERPT.relative_to(ROOT).as_posix(), "sha256": IDENTITY_HASH, "method": "mixed", "transcribed_by": "curator, visually verified", "reviewed": False}]},
        {"id": MANUAL, "kind": "manual", "uri": "https://arcarc.xmission.com/Pinball/PDF%20Pinball%20Manuals%20and%20Schematics/Embryon.pdf", "sha256": "bca8ac2a339d9b49631f579d90c516cae2713fec5cfe149c2024a7ed23eb03f2", "original_filename": "Embryon.pdf", "acquired_at": "2026-11-06T18:07:59.826928Z", "locator": "PDF pages 6, 8–12 and 22; retained as Embryon-arcarc.pdf", "license": "NOASSERTION", "attribution": "Bally Manufacturing; scan retained from arcarc", "excerpts": [{"id": "manual-page-22", "locator": "PDF page 22", "path": EXCERPT.relative_to(ROOT).as_posix(), "sha256": EXCERPT_HASH, "method": "mixed", "transcribed_by": "curator, visually verified", "reviewed": True}, {"id": "manual-pages-10-12", "locator": "PDF pages 10–12; dense pricing rows pending full cell review", "path": DIP_EXCERPT.relative_to(ROOT).as_posix(), "sha256": DIP_HASH, "method": "model", "transcribed_by": "curator, unreviewed transcription", "reviewed": False}]},
        {"id": SCRIPT, "kind": "vpx_script", "uri": "external:vpx-sources/bally/embryon-1981/local-v1.4/extraction/script.vbs", "sha256": "60703a639ca2d19a2a4caf2501e2ae62c38c4e76c568f58aa64e9aa2661fde75", "locator": "Embedded script, callbacks and ball stacks; extraction manifest 77e7c44ae196fed770dc82cbf2adedd0f725a409ee5230e10818b02d5b9ccae9", "license": "NOASSERTION", "attribution": "ICPjuggla, OldSkoolGamer, Herweh and contributors", "known_working": True},
        {"id": GEOMETRY, "kind": "vpx_table", "uri": "external:vpx-sources/bally/embryon-1981/local-v1.4/Embryon(Bally 1980)VPXv1.4.vpx", "sha256": "a759546a3b9f2f9b8fa204ac1c81e25526462abd94c0d757a1063b9acc94a5c2", "locator": "Retained extraction, canonical manifest SHA-256 77e7c44ae196fed770dc82cbf2adedd0f725a409ee5230e10818b02d5b9ccae9; bounds 1257 by 1974; exact centers in tools/seeds/bally/embryon-1981-spatial.json", "license": "NOASSERTION", "attribution": "VPX table authors"},
        {"id": RUN, "kind": "runtime_scenario", "uri": "external:review-artifacts/embryon-1981/harness/solenoid-run-1.json", "sha256": "afdc30c3cd55e345e1b1bb53f158967599840bc5277945f75dbaa7ea96ada3ba", "locator": "Fresh ROM service-test display and public solenoid transitions; compact service mapping and all-four-run startup_continuous_bank summary in tools/seeds/bally/embryon-1981-solenoid-self-test.json SHA-256 " + RUNTIME_HASH},
    ]
    def excerpt(name: str, locator: str, reviewed: bool = False) -> dict:
        transcribed_by = "curator, visually verified" if reviewed else "curator, unreviewed transcription"
        return {"id": name[:-3], "locator": locator,
                "path": (EXCERPT.parent / name).relative_to(ROOT).as_posix(),
                "sha256": EXTRA_EVIDENCE[name], "method": "mixed",
                "transcribed_by": transcribed_by,
                "reviewed": reviewed}

    archive = "https://www.ipdb.org/files/783/embryon_schematics.zip"
    def sheet(source_id: str, filename: str, digest: str, locator: str, excerpts: list[dict]) -> dict:
        return {"id": source_id, "kind": "manual", "uri": f"external:manuals/by-machine/bally.embryon.1981/ipdb-schematics/{filename}", "source_id": "783",
                "sha256": digest, "original_filename": filename,
                "locator": f"IPDB 783 zip member {filename} from {archive}; archive SHA-256 c92a259d772ae57e6e99e3b62135307c76e71f281536ce0e7daa8fa01aa67029; {locator}",
                "license": "NOASSERTION", "attribution": "Bally Manufacturing; Internet Pinball Database", "excerpts": excerpts}
    sources.extend([
        sheet(A5, "lamp.tif", "7e618f66ec4844a71114e2af264aaa9f4d92b32342ee30789faf348ad320315f", "A5 decoder and connector branches", [excerpt("main-lamp-map.md", "A5 main decoder, loads and J4", True), excerpt("schematic-connector-tables.md", "A5 J1/J2/J3 connector labels")]),
        sheet(A9, "lampaux.tif", "21e883165297b2052e364249eac59d64a2b1aaad3cffdb30f0d6e8c7d34dc9f9", "A9 decoder and output labels", [excerpt("schematic-connector-tables.md", "A9 outputs")]),
        sheet(WIRING, "wiring1.tif", "470792c15ef8907ab1524634b99ce787472a10d3a0eed87125c518f3c18618f5", "W-1255 feature lamp harness", [excerpt("schematic-connector-tables.md", "W-1255 feature lamp harness")]),
        sheet(SWITCH_SCHEMATIC, "switch.tif", "cd75ab89604b39a2b755f46ae2c3d4682ac50f982ef78b028e0cff92c2d0383f", "W-1192-29c switch wiring", [excerpt("switch17-series.md", "Single-drop and back-target series circuit", True), excerpt("switch-column-fitment.md", "W-1192-29c: five ST0-ST4 branches on A4J2 pins 1-5; Flipsave coil circuit", True), excerpt("wiring-sheets.md", "W-1192-29c, all rows", True)]),
        sheet(BACKBOX_SCHEMATIC, "wiring2.tif", "f93f47176a0192d0c8b687fd8f40ae94b76943396ebbc77d07483dd306060e45", "W-1187-29c wire color code, insert lamps and general illumination", [excerpt("wiring-sheets.md", "W-1187-29c, color code and insert rows", True)]),
        sheet(SOLENOID_SCHEMATIC, "sol.tif", "cbda1f7f1c2f184f1ec339aa6ff0716ca40ae02684c8a06ceb5b5475dee7bd43", "Solenoid outputs and N/U positions", [excerpt("solenoid-fitment.md", "Decoder fitment", True)]),
        sheet(CABINET_SCHEMATIC, "switch1.tif", "8395c33a4cd59785f39b546e5dca73b35a6049e2463062606980997a0e041496", "W-1186-12c TEST SW and RIGHT/LEFT FLIPPER SWITCH contacts", [excerpt("service-polarity.md", "W-1186-12c cabinet contacts", True), excerpt("wiring-sheets.md", "W-1186-12c, all rows", True)]),
        sheet(MPU_SCHEMATIC, "mpu.tif", "edb79950e418341c862666e69eef28f8292bbd641a8eb8622fbaca9a485477f3", "W-1181-3c S33 ACTIVITY above U9", [excerpt("service-polarity.md", "W-1181-3c S33 contact", True)]),
        sheet(SOUND_SCHEMATIC, "sound.tif", "d364f4e7c2483f200d96e484c4ce3fd20c9799ac760fa71bd542fc0dd77410d8", "W-1230-1 SW1 TEST SW beside U1", [excerpt("service-polarity.md", "W-1230-1 SW1 contact", True)]),
        {"id": "manual.embryon.color", "kind": "manual", "uri": "https://www.ipdb.org/files/783/Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf", "source_id": "783", "sha256": "55c800db586661821e84300aaf57fa24d825a492e78a94d41130b5916dcbe07b", "original_filename": "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf", "acquired_at": "2026-11-06T18:12:29.351736Z", "locator": "IPDB game https://www.ipdb.org/machine.cgi?id=783; PDF 39 cabinet, 40 playfield, 51 solenoid, 47 main lamps, 50 auxiliary, 52 flasher; primary switch17 crop SHA-256 0f3c12798feb96f6450b63bf3a67259d6c7e72951830dc8a13dfe44740f62b0b", "license": "NOASSERTION", "attribution": "Bally Manufacturing; Internet Pinball Database", "excerpts": [excerpt("switch17-series.md", "PDF page 40 series circuit", True), excerpt("main-lamp-map.md", "PDF pages 40, 47 and 52 main and flasher wiring", True)]},
        {"id": LIBRARY, "kind": "vpx_script", "uri": "external:vpx-sources/bally/embryon-1981/libraries/core.vbs", "sha256": "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69", "locator": "vpmTimer.Update, PulseSw and cvpmDropTarget.SolDropUp; retained from user VPinMAME script library", "license": "NOASSERTION", "attribution": "VPinMAME core.vbs contributors", "excerpts": [excerpt("runtime-bindings.md", "Timer and switch 17 workaround")]},
        {"id": MODERN, "kind": "vpx_script", "uri": "external:vpx-sources/bally/embryon-1981/unclepaulie-2.0.2/extraction/script.vbs", "sha256": "7c4630d1d1805020b24b578013a5ad3255ee943495a6931c69ec2c7a427d503e", "acquired_at": "2026-11-06T18:23:53.543Z", "locator": "UpdateDTLamps and UpdateVRLamps; release https://vpuniverse.com/files/file/15595-embryon-bally-1981-w-vr-room/; source VPX SHA-256 b825e72293a452017a28f5ece39ed71b8fd6ab28edfdf6d0aef9addb14e5bb83; extraction manifest b54f92817455a7da1716c7929adafab4bf96acfe3a30093d87fa2649eede89d8", "license": "NOASSERTION", "attribution": "UnclePaulie and contributors", "excerpts": [excerpt("runtime-bindings.md", "Backbox callbacks and GI proxy")]},
        {"id": FLIP_RUN, "kind": "runtime_scenario", "uri": "external:review-artifacts/embryon-1981/harness/flipper-run-1.json", "sha256": "5edf495a5eab7262fcd3fb9d7d7ae3d7506f193bf705d2ac8c376e2c22e647b7", "locator": "Held button and tilt snapshots; compact tools/seeds/bally/embryon-1981-flipper-tilt.json SHA-256 " + FLIP_HASH + "; boot bank 17-20: tools/seeds/bally/embryon-1981-solenoid-self-test.json:startup_continuous_bank SHA-256 " + RUNTIME_HASH},
    ])
    next(s for s in sources if s["id"] == SCRIPT)["excerpts"] = [excerpt("runtime-bindings.md", "Ball stacks, callbacks and switch 17")]
    manual_source = next(s for s in sources if s["id"] == MANUAL)
    manual_source["excerpts"].extend([excerpt("manual-rules.md", "PDF pages 6, 8 and 9", True),
                                      excerpt("manual-parts.md", "PDF page 25 ASSEMBLY COILS region", True),
                                      excerpt("service-polarity.md", "PDF page 35, printed page 30, sound-module heading", True)])
    manual_source["locator"] = "PDF pages 6, 8–12, 22, 25 and 35; retained as Embryon-arcarc.pdf"
    dip_excerpt = next(e for e in manual_source["excerpts"] if e["id"] == "manual-pages-10-12")
    dip_excerpt.update(locator="PDF pages 10–12, all option and pricing tables", method="mixed",
                       transcribed_by="curator, visually verified cell by cell", reviewed=True)
    next(s for s in sources if s["id"] == "ipdb.embryon.783")["excerpts"][0]["reviewed"] = True
    for source_id in (A5, A9, WIRING):
        for e in next(s for s in sources if s["id"] == source_id)["excerpts"]:
            e.update(reviewed=True, transcribed_by="curator, visually verified")
    modern_source = next(s for s in sources if s["id"] == MODERN)
    modern_source["known_working"] = True
    next(s for s in sources if s["id"] == CORE)["excerpts"] = [excerpt("runtime-bindings.md", "by35.c:134–166, 261 and 277; lamp data capture and separate address latches", True), excerpt("solenoid-fitment.md", "by35.c:331-359, especially 357-359; PIA1:B continuous bank", True), excerpt("switch-column-fitment.md", "by35.c:240-249; sixth switch-column select via PB7", True), excerpt("service-polarity.md", "by35.h:229-231; by35.c:475-484; by35games.c:1207; by35snd.c:464-465,591-593; core.h:332,352-354; core.c:2209", True)]
    modern_source["excerpts"].append(excerpt("modeled-bulbs.md", "Lampz callbacks, FlInitBumper and GIMidLane", True))
    sources.append({"id": MODERN_GEOMETRY, "kind": "vpx_table",
        "uri": "external:vpx-sources/bally/embryon-1981/unclepaulie-2.0.2/download/Embryon (Bally 1981) w VR Room v2.0.2.vpx",
        "sha256": "b825e72293a452017a28f5ece39ed71b8fd6ab28edfdf6d0aef9addb14e5bb83",
        "attribution": "UnclePaulie and contributors", "license": "NOASSERTION",
        "locator": "VPX v2.0.2; vpxtool git:v0.33.3 export obj --units vpu; OBJ SHA-256 " + bulb_data["obj_sha256"] + "; canonical extraction manifest " + bulb_data["manifest_sha256"],
        "excerpts": [excerpt("modeled-bulbs.md", "Individual bulb meshes and independently positioned controls", True)]})
    reset_data = json.loads(RESET_EVIDENCE.read_bytes())
    for i, run in enumerate(reset_data["runs"], 1):
        sources.append({"id": RESET_RUN + f"-{i}", "kind": "runtime_scenario",
            "uri": "external:review-artifacts/embryon-1981/" + run["raw_path"], "sha256": run["raw_sha256"],
            "locator": "Fresh state, two physical switch-17 break/restoration sequences; compact tools/seeds/bally/embryon-1981-single-drop.json SHA-256 " + RESET_HASH + "; boot bank 17-20: tools/seeds/bally/embryon-1981-solenoid-self-test.json:startup_continuous_bank SHA-256 " + RUNTIME_HASH})
    gameplay = json.loads(GAMEPLAY_EVIDENCE.read_bytes())
    for name, run in gameplay["runs"].items():
        sources.append({"id": f"{GAMEPLAY}.{name}", "kind": "runtime_scenario", "uri": f"external:review-artifacts/embryon-1981-gameplay/{name}.json", "sha256": run["raw_sha256"],
            "acquired_at": "2026-12-25T00:18:56Z", "locator": f"Fresh-state gameplay run of {run['game']}: every playfield switch, both locks, Flipsave, end of ball and tilt; scenario tools/harness-scenarios/by35/embryon-gameplay.json; summary {GAMEPLAY_EVIDENCE.relative_to(ROOT).as_posix()} by tools/embryon_gameplay.py"})
    sources.append({"id": AUX_SCAN, "kind": "rom_static_analysis", "uri": "internal:" + AUX_SCAN_EVIDENCE.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(AUX_SCAN_EVIDENCE.read_bytes()).hexdigest(),
        "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450", "acquired_at": "2026-12-24T23:55:00Z", "license": "NOASSERTION", "attribution": "Local analysis and runs of the user-authorized ROM corpus; ROM bytes remain external",
        "locator": "tools/by35_auxiliary_lamp_scan.py over the program ROMs of embryon and embryona-embryond, whose CRC32 it checks: the lamp interrupt's loop strobes the auxiliary board with selectors 0-7 and is the only code that sends it lamp data. embryone's ROMs were not available"})
    sources.append({"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/by35.json", "revision": "f17369b57ca2683db4d6ad2e0ee228ef8e156325", "acquired_at": "2026-12-24T13:39:06Z",
        "license": "NOASSERTION", "attribution": "pinmame-game-defs contributors", "locator": "Controller profile pinmame.by35 as last changed at the revision given: the profile-local identities 1-4 for general illumination, which no controller output drives"})
    sources.extend(embryon_board.photo_sources(ROOT))
    color_source = next(s for s in sources if s["id"] == "manual.embryon.color")
    # Literal render_excerpt_image.py stdout; pinned-toolchain byte reproduction
    # is retained externally in crop-reproduction/.
    color_source["locator"] += "; PDF 39 cabinet service contacts, 45 sound SW1, 46 MPU S33; crop renderer: PyMuPDF 1.28.2, Pillow 12.3.0, libwebp 1.6.0"
    crops = [
        ("switch17-series.md", "switch17-series-p40.webp", "0f3c12798feb96f6450b63bf3a67259d6c7e72951830dc8a13dfe44740f62b0b", "40, crop box 0.05,0.66,0.38,0.91",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 40, crop box 0.05,0.66,0.38,0.91, scanned page rendered at its native resolution (embedded image xref 145, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 1276x1090 WebP quality 80"),
        ("main-lamp-map.md", "a10-flasher.webp", "b1a629d56b24fbe635293cb9ff6a1a03109cf65808de785277fc03f01d390e0f", "52, crop box 0.25,0.2,0.75,0.8",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 52, crop box 0.25,0.2,0.75,0.8, scanned page rendered at its native resolution (embedded image xref 182, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 3060x1651 WebP quality 80"),
        ("solenoid-fitment.md", "solenoid-unfitted.webp", "760cd88f3278d190dfdf520326ea0a15ddba4313481e39b86cb179dabf56a23b", "51, crop box 0.38,0.41,0.62,0.84",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 51, crop box 0.38,0.41,0.62,0.84, scanned page rendered at its native resolution (embedded image xref 180, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 2193x793 WebP quality 80"),
        ("solenoid-fitment.md", "solenoid-continuous.webp", "f4aa5846e7dc629d87408f7d451b332802e5693aa6bf1ec9dba5346096268411", "51, crop box 0.06,0.045,0.43,0.44",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 51, crop box 0.06,0.045,0.43,0.44, scanned page rendered at its native resolution (embedded image xref 180, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 2015x1222 WebP quality 80"),
        ("service-polarity.md", "service-cabinet-switches.webp", "c710ff968f18779a582d229af2e2d795c645ef7ccfcb39d3c40bc6789f221fcc", "39, crop box 0.56,0.43,0.82,0.96",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 39, crop box 0.56,0.43,0.82,0.96, scanned page rendered at its native resolution (embedded image xref 143, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 2703x859 WebP quality 80"),
        ("service-polarity.md", "cpu-diagnostic-contact.webp", "07900bc0aa7dc973eaacc18787e634a2a34869446c055ba6b14bed6d71c77e64", "46, crop box 0.15,0.66,0.41,0.745",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 46, crop box 0.15,0.66,0.41,0.745, scanned page rendered at its native resolution (embedded image xref 166, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 435x859 WebP quality 80"),
        ("service-polarity.md", "sound-diagnostic-contact.webp", "7f614255f0761b49c637b62652087894f11806c8b6695137299bbc4be36d27c5", "45, crop box 0.11,0.7,0.27,0.8",
         "Bally_1981_Embryon_English_Manual_in_color_with_paginated_schematics.pdf page 45, crop box 0.11,0.7,0.27,0.8, scanned page rendered at its native resolution (embedded image xref 159, 3328px across 11.10in), rendered at 300 dpi, grayscale, rotated 270 degrees counter-clockwise, 511x529 WebP quality 80"),
    ]
    color_source["excerpts"] = []
    for name, image_name, digest, region, derivation in crops:
        image_path = EXCERPT.parent / image_name
        if hashlib.sha256(image_path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Drawing crop missing or changed: {image_name}")
        e = excerpt(name, "PDF page " + region, True)
        e.update(id=image_name[:-5], image=image_path.relative_to(ROOT).as_posix(), image_sha256=digest,
                 image_derivation=derivation)
        color_source["excerpts"].append(e)
    single_drop = next(d for d in inp if d["id"] == "switch.17")
    single_drop["provenance"]["source_refs"].extend([RESET_RUN + "-1", RESET_RUN + "-2"])
    mechanisms = [{"id": f"mechanism.{name}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior,
                   "provenance": provenance(MANUAL, SCRIPT, SWITCH_SCHEMATIC, *GAMEPLAY_RUNS, *((RESET_RUN + "-1", RESET_RUN + "-2") if name == "single-drop" else (FLIP_RUN,) if name == "flippers" else ()), status="validated")}
                  for name, label, kind, actuators, sensors, behavior in words.MECHANISMS]
    return {"format": "pinmame-machine-definition", "schema_version": 2,
            "machine": {"id": "bally.embryon.1981", "name": "Embryon", "manufacturer": "Bally", "year": 1981, "kind": "physical_pinball", "model_number": "1222", "ipdb_id": 783, "opdb_id": "G4qk7-MNEjx", "playfield": {"width": 1257, "height": 1974, "units": "vpx", "provenance": provenance(GEOMETRY, status="validated")}},
            "coverage": {"status": "author_ready", "missing": [],
                         "dimensions": {name: "validated" for name in ("address_enumeration", "catalog_identity", "display_inventory", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage")}},
            "controller": {"platform": "pinmame.by35", "hardware_generation": "0x400000", "inversion_applied_by_emulator": True}, "drivers": drivers, "inputs": inp, "outputs": out, "displays": displays, "mechanisms": mechanisms, "relationships": [], "sources": sources,
            "knowledge": {"path": "knowledge/bally/embryon-1981.md", "status": "complete"}}


def render_report(text: str) -> str:
    """Fill the spatial report's tables from the register that ``build`` places the devices with."""
    board = embryon_board.Board(ROOT)
    build(board)
    tables = embryon_board.report_tables(board, json.loads(SPATIAL_SEED.read_bytes()), json.loads(BULB_SEED.read_bytes()))
    for name, value in tables.items():
        if "{{" + name + "}}" not in text:
            raise ValueError(f"the spatial report lacks the table {name}")
        text = text.replace("{{" + name + "}}", value)
    if "{{" in text:
        raise ValueError("the spatial report names an unknown table")
    return text


def main() -> None:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and the committed files")
    mode.add_argument("--regenerate", action="store_true", help="Write the definition, the knowledge note, the spatial report and the runtime bundle")
    args = parser.parse_args()
    if RETIRED_PARTIAL.exists():
        raise SystemExit("The retired partial definition is still present")
    payload = (json.dumps(build(), indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    outputs = {OUTPUT: payload}
    for seed, (target, digest) in TEXT_SEEDS.items():
        data = seed.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise SystemExit(f"Pinned seed changed: {seed}")
        outputs[target] = render_report(data.decode("utf-8")).encode("utf-8") if "/spatial/" in target.as_posix() else data
    if args.check:
        for target, data in outputs.items():
            if not target.is_file() or target.read_bytes() != data:
                raise SystemExit(f"Embryon artifact drift: {target}")
        print("Embryon artifacts are current")
    else:
        for target, data in outputs.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)


if __name__ == "__main__":
    main()

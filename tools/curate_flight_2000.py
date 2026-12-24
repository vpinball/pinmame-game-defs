"""Regenerate the Flight 2000 definition and its spatial audit from pinned inputs."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import Counter
from pathlib import Path

from pinmame_game_defs.identifiers import slug
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_bytes
from pinmame_game_defs.spatial import extract_spatial_candidates

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_external_evidence_manifest import build_manifest, check_manifest  # noqa: E402
import flight_2000_data as data  # noqa: E402
import playfield_register  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
ID = "stern.flight-2000.1980"
SLUG = "flight-2000-1980"
CONVERSION_ID = "pinstar.gamatron.1985"
SEEDS = ROOT / "tools/seeds/stern"
EXCERPTS = ROOT / "evidence/excerpts" / ID
DEFINITION = Path(f"machines/author-ready/stern/{SLUG}.json")
PARTIAL = Path(f"machines/partial/stern/{SLUG}.json")
CONVERSION = Path("machines/partial/pinstar/gamatron-1985.json")
KNOWLEDGE = Path(f"knowledge/stern/{SLUG}.md")
CONVERSION_NOTE = Path("knowledge/pinstar/gamatron-1985.md")
REPORT = Path(f"reports/spatial/stern/{SLUG}")
VPX = Path("stern") / SLUG
VPX_NAME = "Flight 2000 (Stern 1980).vpx"
VPX_VERSION = "vpxtool git:v0.33.3"
CORE = "pinmame.core.mpu200.46e1a01a"
MANUAL = "manual.flight-2000.instruction"
SCHEMATIC = "manual.flight-2000.schematics"
SCRIPT = "vpx-script.flight-2000.bord-2-0"
TABLE = "vpx-table.flight-2000.bord-2-0"
UPPER_PHOTO = "photo.flight-2000.ipdb-15827"
LOCK_PHOTO = "photo.flight-2000.ipdb-15842"
SERVE_PHOTOS = ("photo.flight-2000.ipdb-49151", "photo.flight-2000.ipdb-49153")
RUNTIME = "runtime.flight-2000.service"
STOCK_DIPS = "rom-analysis.flight-2000.stock-dip23"
DIP_RUNTIME = "runtime.flight-2000.dip23-boot"
DIP_FREE_RUNTIME = "runtime.flight-2000.free-play-dip23-boot"
IDLEMAN_33 = "release.flight-2000.idleman-v33"
IDLEMAN_3347 = "release.flight-2000.idleman-3347m"
MODIFIED_DRIVER_SOURCES = {"flight2m": IDLEMAN_33, "flight2mb": IDLEMAN_3347}
WALKER_PHOTO = "photo.flight-2000.mathazar-launcher"
ENTRY_PHOTO = "photo.flight-2000.mathazar-entry-contact"
STOCK_GAME = "runtime.flight-2000.stock-game"
STOCK_BOOT = "runtime.flight-2000.stock-boot"
GI_ORIGINAL_PHOTO = "photo.flight-2000.mathazar-old-playfield"
GI_TEST_PHOTO = "photo.flight-2000.mathazar-rebuilt-gi"
GI_REGISTRATION = "followup-mechanism-primary/followup-spatial/spatial-candidates.json"
LAMP_TECH_CHART = "reference.flight-2000.inkochnito-tech-chart"
PROFILE = "controller-profile.pinmame-stern-mpu200"
STRIPPED_UNDERSIDE = "photo.flight-2000.mathazar-stripped-underside"
SECOND_UNDERSIDE = "photo.flight-2000.second-machine-underside"
SECOND_FRONT = "photo.flight-2000.second-machine-underside-front"
REBUILT_UNDERSIDE = "photo.flight-2000.mathazar-rebuilt-underside"
REBUILT_FRONT = "photo.flight-2000.mathazar-rebuilt-front"
BUMPER_PHOTO = "photo.flight-2000.mathazar-bumpers"
LANE_PHOTO = "photo.flight-2000.mathazar-apollo-lane"
BACK_BOX_PHOTOS = tuple(f"photo.flight-2000.mathazar-back-box-{name}" for name in ("bare", "lit", "chain"))
# photo-register page -> source record. The bare-board scan is the table's own playfield picture.
PAGE_SOURCES = {
    "board-scan": TABLE, "stripped-underside": STRIPPED_UNDERSIDE, "wired-underside": SECOND_UNDERSIDE,
    "rebuilt-front-underside": REBUILT_UNDERSIDE, "assembled": GI_TEST_PHOTO, "assembled-front": REBUILT_FRONT,
    "stripped-upper": UPPER_PHOTO,
}
REGISTER_SEED = SEEDS / f"{SLUG}-photo-register.json"
# Digest of the reviewed pixel reads. A changed read needs a new review.
REGISTER_SEED_SHA256 = "1c2ad2693b1893d601bd700d793960578ed9e7b3cafc563c1d338dcc955b65db"
RUNTIME_EVIDENCE = ROOT / "evidence/runtime/stern/flight-2000-service.json"
FOLLOWUP_SUMMARIES = tuple(
    RUNTIME_EVIDENCE.with_name(f"flight-2000-{name}.json")
    for name in ("stock", "free-play-dip23")
)
FOLLOWUP_PACKET = "followup-harness-packet.json"


def provenance(*refs: str, status: str = "validated") -> dict:
    return {"source_refs": list(refs), "status": status}


def not_applicable(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def excerpt_rows(name: str) -> list[list[str]]:
    text = (EXCERPTS / name).read_text(encoding="utf-8")
    return [[value.strip() for value in line.split("|")[1:-1]]
            for line in text.splitlines() if line.startswith("| ")][2:]


def device(prefix: str, label: str, kind: str, group: str, address: int,
           prov: dict, availability: str = "used") -> dict:
    aliases = []
    if group.startswith("pinmame."):
        aliases.append({"namespace": f"pinmame.{group.rsplit('.', 1)[-1]}", "value": str(address)})
    return {
        "id": f"{prefix}.{slug(label)}", "label": label, "kind": kind,
        "binding": {"group": group, "device": address}, "aliases": aliases,
        "provenance": prov, "availability": availability,
    }


def load_register(geometry: dict) -> dict:
    seed = load_json(REGISTER_SEED)
    if hashlib.sha256(canonical_bytes(seed)).hexdigest() != REGISTER_SEED_SHA256:
        raise ValueError("The photo-register reads differ from the reviewed seed")
    return evaluate_register(seed, geometry)


def evaluate_register(seed: dict, geometry: dict) -> dict:
    register = playfield_register.evaluate(seed, {name: (item["x"], item["y"]) for name, item in geometry.items()})
    # Every socket seen on the stripped underside must be a feature lamp or belong to the uncontrolled string.
    sockets = sorted(hole.get("position", "") for hole in register["open_holes"] if hole["page"] == "stripped-underside")
    lamps = [f"lamp.{n}" for n in data.LAMP_ROWS if n not in data.BACKBOX_LAMPS]
    strings = [name for name in register["positions"] if name.startswith("gi.")]
    if sockets != sorted(lamps + strings):
        raise ValueError("The socket census does not account for every playfield socket")
    return register


def register_point(register: dict, geometry: dict, name: str) -> tuple[dict, list[str]]:
    """Coordinate and sources of a register position. A table object keeps its own coordinate, which the photographs confirm."""
    position = register["positions"][name]
    pages = [position["page"], *(check["page"] for check in position["checks"] if "page" in check)]
    refs = [TABLE, *(PAGE_SOURCES[page] for page in pages if PAGE_SOURCES[page] != TABLE)]
    anchor = f"Light.L{name.removeprefix('lamp.')}" if name.startswith("lamp.") else data.OBJECTS.get(name)
    if anchor is None:
        return {"x": position["x"], "y": position["y"]}, refs
    if not any(check.get("object") == anchor for check in position["checks"]):
        raise ValueError(f"The photo register no longer checks {name} against {anchor}")
    return {"x": geometry[anchor]["x"], "y": geometry[anchor]["y"]}, refs


def placement(identifier: str, role: str, register: dict, geometry: dict, name: str, *refs: str) -> dict:
    """A placement from the photo register, validated only when controls enclose the measurement and a check of it."""
    point, photos = register_point(register, geometry, name)
    enclosed = register["positions"][name]["enclosed"]
    return {"id": identifier, "space": "playfield", "role": role, **point,
            "provenance": provenance(*photos, *refs, status="validated" if enclosed else "observed")}


def locate(item: dict, role: str, points: tuple, register: dict, geometry: dict, *refs: str) -> None:
    placements = [placement(f"{item['id']}.{role}.{suffix}", role, register, geometry, name, *refs) for suffix, name in points]
    states = {entry["provenance"]["status"] for entry in placements}
    item["spatial"] = {"status": "validated" if states == {"validated"} else "observed", "placements": placements}


def build_inputs(register: dict, geometry: dict) -> list[dict]:
    switches = "pinmame.input.switch"
    result = []
    for address, label, notes in (
        (-7, "Self test", "Normally open inside-door switch. A4J3-1 to A3J2-7."),
        (-6, "MPU diagnostic S33", "MPU pushbutton pulls the NMI line low."),
        (-5, "Sound diagnostic / voice selection", "PinMAME routes the generic sound diagnostic state into the ST300 voice-select handler."),
    ):
        physical = address != -5
        item = device("switch" if physical else "input", label, "switch" if physical else "virtual",
                      switches, address, provenance(CORE, MANUAL))
        item["spatial"] = not_applicable("cabinet_or_service" if physical else "virtual", CORE, MANUAL)
        item["physical"] = {"notes": notes}
        if physical:
            item.update(normally_closed=False, roles=["service.test"], pulse=False)
            item["physical"]["switch_type"] = "button"
        result.append(item)

    rows = excerpt_rows("switch-identification.md")
    if [int(row[0]) for row in rows] != list(range(1, 41)):
        raise ValueError("The switch source must account for every matrix address")
    for address, label in enumerate(data.SWITCH_LABELS, 1):
        _, strobe, strobe_pin, wire, pin, _, cap = rows[address - 1]
        item = device("switch", label, "switch", switches, address, provenance(MANUAL, SCHEMATIC, CORE))
        item["aliases"].append({"namespace": "manual.self-test", "value": str(address)})
        item["normally_closed"] = False
        item["pulse"] = address in data.MOMENTARY_SWITCHES
        item["wiring"] = {"board": "A4 MPU-200", "control_wire": strobe,
                          "control_connection": f"A4{strobe_pin}", "return_wire": wire.strip("-"),
                          "return_connection": f"A4{pin}"}
        if address > 3:
            item["wiring"]["return_component"] = "1N4004"
        notes = []
        if cap == "yes":
            notes.append("The factory switch chart marks a .05 capacitor.")
        if address in data.SCHEMATIC_SWITCH_RETURNS:
            notes.append(f"The playfield circuit prints {data.SCHEMATIC_SWITCH_RETURNS[address]} on A4{pin}.")
        if address == 39:
            item["physical"] = {"switch_type": "leaf"}
            item["provenance"] = provenance(MANUAL, SCHEMATIC, CORE, SCRIPT, ENTRY_PHOTO, STOCK_GAME)
            notes.append("The wireform closes on entry and clears the ball when it parks at the first finger.")
        if 9 <= address <= 12:
            item["provenance"] = provenance(MANUAL, SCHEMATIC, CORE, SECOND_UNDERSIDE, SECOND_FRONT)
        if address == 40:
            notes.append("The factory rules use this separate rollover to release the next ball after qualification.")
        if notes:
            item.setdefault("physical", {})["notes"] = " ".join(notes)
        if address in data.SWITCH_NOTES:
            physical = item.setdefault("physical", {})
            physical["notes"] = " ".join(filter(None, (physical.get("notes"), data.SWITCH_NOTES[address])))
        if address in data.CABINET_SWITCHES:
            item["spatial"] = not_applicable("cabinet_or_service", MANUAL)
            item["roles"] = [data.CABINET_ROLES[address]]
            item.setdefault("physical", {})["location"] = "Cabinet / coin door"
        else:
            points = data.SWITCH_PLACEMENTS[address]
            locate(item, "sensor", points, register, geometry, SCRIPT, MANUAL)
            item.setdefault("physical", {})["quantity"] = len(points)
        if address == 17:
            item["physical"]["notes"] += " The lower rollover and both rear stand-ups share this matrix address."
        result.append(item)

    for address, label in (
        (81, "Reserved right EOS position"), (82, "Right flipper cabinet button"),
        (83, "Reserved left EOS position"), (84, "Left flipper cabinet button"),
    ):
        used = address in (82, 84)
        item = device("switch", label, "switch", switches, address, provenance(CORE, MANUAL),
                      "used" if used else "unused")
        item["spatial"] = not_applicable("cabinet_or_service" if used else "unused", CORE, MANUAL)
        if used:
            item.update(normally_closed=False, pulse=False, roles=[data.CABINET_ROLES[address]])
            item["physical"] = {"switch_type": "button", "location": "Cabinet side"}
        result.append(item)

    for address, side in enumerate(("Left", "Right"), 1):
        item = device("switch", f"{side} hard-wired flipper EOS", "switch", "physical.input.direct",
                      address, provenance(SCHEMATIC))
        item["normally_closed"] = True
        item["physical"] = {
            "switch_type": "leaf", "quantity": 1, "location": f"{side} under-playfield flipper assembly",
            "notes": "The series bypass contact opens at end of stroke and transfers current through the hold winding.",
        }
        locate(item, "sensor", ((f"flipper-{side.lower()}flipper", f"flipper.{side.lower()}"),), register, geometry, SCHEMATIC)
        result.append(item)

    item = device("switch", "Door memory clear", "switch", "physical.input.direct", 3, provenance(SCHEMATIC, MANUAL))
    item.update(normally_closed=False, roles=["service.reset"], spatial=not_applicable("cabinet_or_service", SCHEMATIC),
                physical={"switch_type": "button", "notes": "Remote bookkeeping reset at A4J3-5."})
    result.append(item)

    for address in range(1, 33):
        refs = (CORE, MANUAL)
        if address == 23:
            refs += (STOCK_DIPS, DIP_RUNTIME, DIP_FREE_RUNTIME, IDLEMAN_33, IDLEMAN_3347)
        item = device("dip", data.DIP_LABELS[address], "dip_switch", "pinmame.input.dip", address,
                      provenance(*refs))
        item.update(spatial=not_applicable("dip_switch", CORE, MANUAL),
                    physical={"location": "MPU board", "switch_type": "dip"})
        if address == 23:
            item["physical"]["notes"] = (
                "Bank 3 bit 6. On flight2k and flightfp this bit participates in the all-DIPs-off boot test "
                "and has no individual gameplay option. On flight2m and flight2mb, ON makes the center Special "
                "award an extra ball. OFF uses DIP 31/32, which also select the outlane award in either setting."
            )
        result.append(item)
    return result


def build_coils(register: dict, geometry: dict) -> list[dict]:
    coils = "pinmame.output.solenoid"
    rows = excerpt_rows("solenoid-identification.md")
    result = []
    for address, (q, label, anchor) in data.COILS.items():
        number, transistor, connector, wire, _ = rows[q - 1]
        if (number, transistor) != (str(q), f"Q{q}"):
            raise ValueError(f"Coil source row does not match Q{q}")
        item = device("coil" if address != 19 else "relay", label, "coil" if address != 19 else "relay",
                      coils, address, provenance(CORE, MANUAL, SCHEMATIC))
        item["aliases"].append({"namespace": "manual.solenoid-test", "value": str(q)})
        item["wiring"] = {"board": "A3 SDU", "driver_transistor": transistor,
                          "drive_connection": f"A3{connector}", "drive_wire": wire}
        if address in data.COIL_PARTS:
            item["physical"] = {"part_number": data.COIL_PARTS[address]}
        if address == 4:
            item["physical"]["notes"] = "The coil circuit and SDU drawing both print G-R at this connection. The recorded wire is the game's own load chart, which gives G-P."
        if address in (5, 6):
            item["physical"]["notes"] = "The factory specifies J-26-1500. The coils on two photographed machines are marked J-26-1200."
            item["provenance"] = provenance(CORE, MANUAL, SCHEMATIC, BUMPER_PHOTO, SECOND_UNDERSIDE)
        if address == 9:
            item["physical"]["assembly_part_number"] = "B-758"
            item["physical"]["notes"] = "The factory specifies J-26-1500. The dismantled restoration example has a J-28-2300, with installation history unverified. The point is the second slot of the lane, where the walker bar's first finger comes through and holds the ball."
            item["provenance"] = provenance(CORE, MANUAL, SCHEMATIC, WALKER_PHOTO, LANE_PHOTO)
        if address == 10:
            item["physical"]["notes"] = "The point is the kicker opening at the right end of the trough slot. A machine with the solenoid above the wood, such as serial 598, has a separate opening for the kicker arm and its trough slot lies further left."
        if address in (18, 19):
            item["spatial"] = not_applicable("cabinet_or_service", MANUAL)
            item["roles"] = ["cabinet.coin-door" if address == 18 else "cabinet.relay"]
        if address in (7, 15):
            item["physical"]["notes"] = "The reset bar lifts the whole bank. The point is the bank's middle target."
        if address in (17, 20):
            item["physical"]["notes"] = "The point is the wide front end of the lane slot, where the kicker arm works."
        if anchor:
            refs = (SCRIPT, SCHEMATIC, *SERVE_PHOTOS) if address == 10 else (SCRIPT, SCHEMATIC)
            locate(item, "effect", (anchor,), register, geometry, *refs)
        result.append(item)

    for address, side, winding in ((45, "Right", "power"), (46, "Right", "hold"),
                                   (47, "Left", "power"), (48, "Left", "hold")):
        item = device("coil", f"{side} flipper {winding}", "coil", coils, address, provenance(CORE, SCHEMATIC))
        item["physical"] = {
            "part_number": "J-25-475/34-4500",
            "notes": "One winding of a dual-winding flipper assembly. PinMAME asserts both synthetic outputs together. Physical EOS timing is independent.",
        }
        locate(item, "effect", ((f"flipper-{side.lower()}flipper", f"flipper.{side.lower()}"),), register, geometry, SCHEMATIC)
        result.append(item)
    return result


def check_lamp_rows() -> None:
    assigned = sorted(number for numbers in data.LAMP_ROWS.values() for number in numbers)
    if assigned != list(range(1, len(excerpt_rows("lamp-wiring.md")) + 1)):
        raise ValueError("Each factory lamp load row must be assigned exactly once")


def build_lamps(register: dict, geometry: dict) -> list[dict]:
    rows = excerpt_rows("lamp-wiring.md")
    decoder_rows = excerpt_rows("decoder-routing.md")[1:5]
    if len(rows) != 60 or len(decoder_rows) != 4:
        raise ValueError("Incomplete factory lamp transcription")
    result = []
    for bank, (decoder, scrs) in enumerate(decoder_rows):
        if decoder != f"Lamp U{bank + 1}" or len(scrs.split(", ")) != 15:
            raise ValueError(f"Incomplete SCR decode for {decoder}")
        for offset, scr in enumerate(scrs.split(", "), 1):
            address = bank * 16 + offset
            selected = [rows[n - 1] for n in data.LAMP_ROWS.get(address, ())]
            discrepant = data.DISPUTED_LAMP_WIRING.get(address)
            if address == 47:
                if scr != "Q31" or selected:
                    raise ValueError("Q31 must have an empty factory load assignment")
                refs = (CORE, MANUAL, SCHEMATIC, LAMP_TECH_CHART, SCRIPT, RUNTIME)
                item = device("lamp", "Q31 unfitted lamp output", "lamp", "pinmame.output.lamp", address,
                              provenance(*refs), "unused")
                item["wiring"] = {"board": "A5 LDA-100", "driver_transistor": scr, "drive_connection": "J2-2"}
                item["physical"] = {"notes": "The board appears to print J2-2 for both Q31 and Q3. The factory load list gives Q3's backbox Shoot Again as J2-21. Q31's exact pin remains uncertain. The technical chart gives J2-2 with no load or wire color. The factory roster and named-function crosswalk support no fitted load on Q31. Stock burn-in and lamp tests still pulse it."}
                item["spatial"] = not_applicable("unused", MANUAL, SCHEMATIC, LAMP_TECH_CHART)
                result.append(item)
                continue
            label = data.LAMP_LABELS.get(address, selected[0][0].capitalize())
            refs = (CORE, MANUAL, SCHEMATIC, SCRIPT)
            if address in data.LAMP_RULE_TRACE:
                refs += (STOCK_GAME,)
            item = device("lamp", label, "lamp", "pinmame.output.lamp", address, provenance(*refs))
            item["wiring"] = {"board": "A5 LDA-100", "driver_transistor": scr}
            item["physical"] = {"quantity": len(selected)}
            if discrepant:
                item["physical"]["notes"] = discrepant
            _, wire, jack, pin = selected[-1]
            item["wiring"].update(drive_connection=f"{jack}-{int(pin)}", drive_wire=wire)
            if address == 11:
                item["physical"]["notes"] = "The factory roster puts Q3's playfield Shoot Again at J1-26 and its backbox Shoot Again at J2-21. The board drawing appears to print J2-2 on both the Q3 and Q31 lines. The placement is the playfield socket; the second bulb is in the back box."
            if address in data.BACKBOX_LAMPS:
                item["spatial"] = not_applicable("cabinet_or_service", MANUAL)
                item["roles"] = ["cabinet.backglass"]
            else:
                locate(item, "emitter", ((f"light-l{address}", f"lamp.{address}"),), register, geometry, SCRIPT, MANUAL)
            result.append(item)
    return result + build_general_illumination(register, geometry)


def build_general_illumination(register: dict, geometry: dict) -> list[dict]:
    names = [name for name in register["positions"] if name.startswith("gi.")]
    names.sort(key=lambda name: (name.removeprefix("gi.") not in data.GI_PUBLISHED, name))
    item = device("gi", "Transformer-fed general illumination", "gi", "physical.output.gi", 1,
                  provenance(SCHEMATIC, STRIPPED_UNDERSIDE, SECOND_UNDERSIDE, GI_TEST_PHOTO, BUMPER_PHOTO, PROFILE))
    item["wiring"] = {"board": "A2 rectifier", "power_wire": "W", "power_connection": "A2J1-8",
                      "return_wire": "R", "return_connection": "A2J1-1", "nominal_voltage_v": 7.3, "voltage_type": "ac"}
    points = [placement(f"gi.{data.GI_PUBLISHED.get(name.removeprefix('gi.'), name.removeprefix('gi.'))}", "emitter",
                        register, geometry, name, SCHEMATIC) for name in names]
    points += [placement(f"gi.{name}-bumper-cap", "emitter", register, geometry, f"bumper.{name}", BUMPER_PHOTO, SCHEMATIC)
               for name in ("upper", "lower")]
    item["physical"] = {"quantity": len(points), "location": "Playfield", "notes": (
        f"{len(names)} bulbs stand in drilled holes and one in the body of each thumper bumper. The stripped underside shows "
        f"{len(names) + sum(1 for name in register['positions'] if name.startswith('lamp.'))} sockets; the factory load list has a "
        f"row for each of the others and none for these or for the bumpers. The transformer sheet gives a 7.3 VAC winding behind F5 (20 A); "
        f"the playfield sheet prints 6 VAC. " + data.GI_ALWAYS_ON)}
    states = {point["provenance"]["status"] for point in points}
    item["spatial"] = {"status": "validated" if states == {"validated"} else "observed", "placements": points}
    result = [item]
    for address, identifier, label, feed, feed_wire, back, back_wire, role, location, notes in data.GI_STRINGS:
        photos = BACK_BOX_PHOTOS if role == "cabinet.backglass" else ()
        item = device("gi", identifier, "gi", "physical.output.gi", address, provenance(SCHEMATIC, *photos, PROFILE))
        item.update(label=label, roles=[role], physical={"location": location, "notes": notes},
                    spatial=not_applicable("cabinet_or_service", SCHEMATIC),
                    wiring={"board": "A2 rectifier", "power_wire": feed_wire, "power_connection": feed, "return_wire": back_wire,
                            "return_connection": back, "nominal_voltage_v": 7.3, "voltage_type": "ac"})
        result.append(item)
    return result


def build_displays() -> list[dict]:
    labels = ("Player 1", "Player 2", "Player 3", "Player 4", "Credits", "Match / ball in play")
    return [
        {"id": f"display.{slug(label)}", "label": label, "kind": "segment",
         "controller_index": index, "segment_start": start, "width": width, "height": 1,
         "physical_location": "cabinet_or_service", "spatial": not_applicable("cabinet_or_service", CORE, MANUAL),
         "provenance": provenance(CORE, MANUAL, RUNTIME)}
        for index, (label, start, width) in enumerate(zip(labels, (1, 9, 17, 25, 35, 38), (7, 7, 7, 7, 2, 2)))
    ]


def build_mechanisms(inputs: list[dict], coils: list[dict]) -> list[dict]:
    switches = {item["binding"]["device"]: item["id"] for item in inputs
                if item["binding"]["group"] == "pinmame.input.switch"}
    solenoids = {item["binding"]["device"]: item["id"] for item in coils}
    result = []
    for identifier, label, kind, part, outputs, sensors, behavior in data.MECHANISMS:
        references = [MANUAL, SCHEMATIC, SCRIPT]
        if identifier == "ball-walker":
            references.extend((LOCK_PHOTO, WALKER_PHOTO, ENTRY_PHOTO, STOCK_GAME, STOCK_BOOT))
        if identifier in {"first-stage", "second-stage"}:
            references.append(STOCK_GAME)
        if identifier == "outhole-serve":
            references.extend((*SERVE_PHOTOS, STOCK_GAME, STOCK_BOOT))
        item = {"id": f"mechanism.{identifier}", "label": label, "kind": kind,
                "actuators": [solenoids[n] for n in outputs], "sensors": [switches[n] for n in sensors],
                "behavior": behavior, "provenance": provenance(*references)}
        if part:
            item["assembly_part_number"] = part
        result.append(item)
    return result


def build_flight(seed: dict, geometry: dict, register: dict) -> dict:
    inputs = build_inputs(register, geometry)
    coils = build_coils(register, geometry)
    outputs = coils + build_lamps(register, geometry)
    ready = not open_devices(inputs + outputs)
    drivers = []
    for driver in seed["drivers"]:
        identifier = driver["id"]
        if identifier == "gamatron":
            continue
        notes = data.DRIVER_NOTES[identifier]
        source = MODIFIED_DRIVER_SOURCES.get(identifier)
        if source:
            notes += f" Author documentation [{source}]. Retained runtime traces cover flight2k and flightfp."
        drivers.append(dict(driver, physical_compatibility="compatible" if source else "identical", variant_notes=notes))
    return {
        "format": "pinmame-machine-definition", "schema_version": 2,
        "machine": {
            "id": ID, "name": "Flight 2000", "manufacturer": "Stern", "year": 1980, "model_number": "128",
            "kind": "physical_pinball", "ipdb_id": 887, "opdb_id": "G48kY-MDxRV",
            "playfield": {
                "width": seed["geometry"]["bounds"]["right"] - seed["geometry"]["bounds"]["left"],
                "height": seed["geometry"]["bounds"]["bottom"] - seed["geometry"]["bounds"]["top"],
                "units": "vpx", "provenance": provenance(TABLE),
            },
        },
        "controller": {"platform": "pinmame.stern-mpu200", "hardware_generation": "0x1000000",
                       "inversion_applied_by_emulator": True},
        "drivers": drivers,
        "inputs": inputs, "outputs": outputs, "displays": build_displays(),
        "mechanisms": build_mechanisms(inputs, coils), "relationships": [], "conflicts": [],
        "sources": seed["sources"],
        "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"},
        "coverage": {"status": "author_ready" if ready else "partial",
                     "missing": [] if ready else ["spatial_placement"],
                     "dimensions": {
                         "catalog_identity": "validated", "address_enumeration": "validated",
                         "semantic_naming": "validated", "physical_wiring": "validated",
                         "display_inventory": "validated", "mechanisms": "validated", "variant_coverage": "validated",
                         "recreation_knowledge": "validated", "spatial_placement": "validated" if ready else "observed",
                     }},
    }


def open_devices(devices: list[dict]) -> list[str]:
    """Devices without a place, or with a place no enclosed photograph confirms."""
    return [item["id"] for item in devices if item.get("spatial", {}).get("status") not in ("validated", "not_applicable")]


PROJECTIONS = {
    "drop_bank_resets": "Outputs 7 and 15 lift a whole bank; each is placed on the bank's middle target.",
    "drop_trips": "Outputs 8 and 11 to 14 pull one target each and are placed on that target.",
    "flippers": "The pivot stands for both windings and for the end-of-stroke contact below it.",
    "walker": "Output 9 pulls the bar below the lane; it is placed on the second slot, where the first finger holds the ball.",
    "trough": "Contacts 34 and 35 are the points where the two microswitch wires cross the trough slot. Contact 33 is the kicker opening its blade crosses.",
    "bumper_caps": "The two bumper bulbs stand in the bumper bodies and are placed on the bumper centres.",
}


def build_report(definition: dict, definition_bytes: bytes, seed: dict, register: dict) -> tuple[dict, bytes]:
    all_devices = definition["inputs"] + definition["outputs"] + definition["displays"]
    placements = [placement for item in all_devices for placement in item["spatial"].get("placements", [])]
    offsets = [check["offset"] for position in register["positions"].values() for check in position["checks"] if "object" in check]
    sockets = [hole for hole in register["open_holes"] if hole["page"] == "stripped-underside"]
    census = [hole for hole in register["open_holes"] if hole["page"] == "board-scan"]
    open_ids = open_devices(all_devices)
    ready = definition["coverage"]["status"] == "author_ready"
    report = {
        "format": "pinmame-spatial-audit" if ready else "pinmame-spatial-blockers", "version": 1, "machine_id": ID,
        "coverage": {key: definition["coverage"][key] for key in ("status", "missing")},
        "definition_sha256": hashlib.sha256(definition_bytes).hexdigest(),
        "coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view", "y": "0=rear/backglass end, 1=apron end in player view"},
        "transformation": f"x = x_vpu / {seed['geometry']['bounds']['right']}, y = y_vpu / {seed['geometry']['bounds']['bottom']}, six decimal places, for table objects. Register positions are pixel / image size on the table's own scan of the bare board, three decimal places.",
        "evidence": seed["vpx"],
        "source_hashes": {"photo_register_seed_sha256": file_sha256(REGISTER_SEED), "vpx_table_sha256": seed["vpx"]["sha256"],
                          "extraction_manifest_sha256": seed["vpx"]["manifest_sha256"]},
        "placement_status_counts": dict(sorted(Counter(entry["provenance"]["status"] for entry in placements).items())),
        "not_applicable_counts": dict(sorted(Counter(item["spatial"]["reason"] for item in all_devices if item["spatial"]["status"] == "not_applicable").items())),
        "unvalidated_placements": [entry["id"] for entry in placements if entry["provenance"]["status"] != "validated"],
        "unplaced_physical_devices": [item["id"] for item in all_devices if item.get("availability") == "used"
                                      and item["spatial"].get("reason") == "unused"],
        "photo_register": {
            "method": f"Points read by a reader without the table data. Each photograph is fitted to the scan by a homography over slots, holes, cut-outs or inserts. Every check must lie within {register['limit']}, and the fit leaves out the controls within {playfield_register.HOLD_OUT} of the position it measures or checks.",
            "sources": PAGE_SOURCES, "pages": register["pages"], "positions": register["positions"], "open_holes": register["open_holes"],
        },
        "general_illumination": {"playfield_sockets_seen": len(sockets),
                                 "feature_lamp_sockets": sum(1 for hole in sockets if hole["position"].startswith("lamp.")),
                                 "uncontrolled_sockets": sum(1 for hole in sockets if hole["position"].startswith("gi.")),
                                 "bumper_bulbs": 2, "back_box_bulbs": 39},
        "projection_disclosures": PROJECTIONS,
        "unfitted_lamp_public_addresses": [item["binding"]["device"] for item in definition["outputs"]
                                           if item["binding"]["group"] == "pinmame.output.lamp"
                                           and item["kind"] == "lamp" and item["availability"] == "unused"],
        "disputed_lamp_wiring": sorted(data.DISPUTED_LAMP_WIRING),
        "promotion_decision": "Promoted: a photograph confirms every placement inside its controls, and no used playfield device is unplaced." if ready
                              else "Not promotable: the listed placements have no enclosed confirmation.",
    }
    note = [
        "# Flight 2000 spatial audit" if ready else "# Flight 2000 spatial blockers", "",
        f"Coverage is **{definition['coverage']['status'].replace('_', ' ')}**. {report['promotion_decision']}", "",
        "## Frame and method", "",
        "The frame is the retained bord 2.0 table, 1122 × 2115 units, whose playfield picture is a scan of a bare board. Six photographs of four boards are fitted to that scan and check it.",
        "A placement with a table object keeps the object's coordinate. The table lacks or misplaces the slingshot contacts and arms, the spinner contacts, the walker, the trough contacts and most of the general illumination; those points are read on the scan or on a photograph.",
        "[Method and reads](../../../evidence/excerpts/stern.flight-2000.1980/photo-register.md)", "",
        "| Photograph | Controls | Largest residual | Largest leave-one-out miss |", "| --- | ---: | ---: | ---: |",
    ]
    note += [f"| `{PAGE_SOURCES[page]}` | {row['controls']} | {row['residual_max']} | {row['leave_one_out_max']} |"
             for page, row in register["pages"].items() if row["controls"]]
    note += [
        "", f"The {len(offsets)} table objects lie at most {max(offsets)} from the scanned parts. Every check on a photograph stays within {register['limit']}.",
        "", "## Census", "",
        f"The stripped underside shows {len(sockets)} lamp sockets: {report['general_illumination']['feature_lamp_sockets']} belong to feature lamps and {report['general_illumination']['uncontrolled_sockets']} to the uncontrolled string. The scan shows {len(census)} dark holes, of which {sum(1 for hole in census if 'part' in hole)} are not devices:",
        "",
    ]
    note += [f"- ({hole['x']}, {hole['y']}): {hole['part']}." for hole in census if "part" in hole]
    note += ["", "## Projections", ""] + [f"- {text}" for text in PROJECTIONS.values()]
    if open_ids:
        note += ["", "## Open devices", ""] + [f"- `{identifier}`" for identifier in open_ids]
    note += [
        "", "## Unfitted lamp output", "",
        "Public 47 drives the physical Q31 SCR during stock service tests. The factory load roster and named-function crosswalk support no fitted lamp. The A5J2-2 reading remains uncertain because the board drawing appears to repeat it on Q3. [Lamp evidence](../../../evidence/excerpts/stern.flight-2000.1980/lamp-followup.md)",
    ]
    return report, ("\n".join(note) + "\n").encode("utf-8")


def verify_followup_runtime(review: Path) -> None:
    packet_path = review / FOLLOWUP_PACKET
    packet = load_json(packet_path)
    packet_digest = file_sha256(packet_path)
    entries = {entry["directory"]: entry for entry in packet["runs"]}
    for summary_path in FOLLOWUP_SUMMARIES:
        summary = load_json(summary_path)
        runtime = summary["runtime"]
        game = runtime["game"]
        if summary["source"]["sha256"] != packet_digest:
            raise ValueError(f"Retained runtime packet changed: {summary_path.name}")
        for run in runtime["raw_runs"]:
            retained = run["retained_from"]
            entry = entries.pop(retained)
            directory = review / retained
            trace_path = directory / "trace.json"
            scenario_path = directory / entry["scenario_file"]
            trace = load_json(trace_path)
            replay = load_json(ROOT / run["scenario_path"])
            replay.setdefault("game", game)
            archives = {item["filename"]: item["sha256"] for item in entry["archives_in_authorized_library"]}
            if (
                check_manifest(directory, game) != entry["manifest_sha256"]
                or file_sha256(trace_path) != run["sha256"] or run["sha256"] != entry["trace_sha256"]
                or file_sha256(scenario_path) != entry["scenario_sha256"]
                or trace["scenario"]["sha256"] != entry["scenario_sha256"]
                or load_json(scenario_path) != replay
                or file_sha256(directory / "command.txt") != entry["command_sha256"]
                or (directory / "command.txt").read_text(encoding="utf-8").strip() != entry["command"]
                or trace["failure"] is not None or trace["game"] != game or entry["game"] != game
                or trace["library_sha256"] != runtime["emulator"]["sha256"]
                or entry["library_sha256"] != runtime["emulator"]["sha256"]
                or entry["pinmame_revision"] != runtime["emulator"]["built_from_revision"]
                or archives[f"{game}.zip"] != runtime["rom_archive_sha256"]
                or entry["service_language"] != runtime["observations"]["service_language"]
                or trace["initial_switches"] != run["initial_switches"]
                or len(trace["steps"]) != run["action_count"]
                or len(trace["snapshots"]) != run["snapshot_count"]
            ):
                raise ValueError(f"Retained Flight 2000 run differs from its compact evidence: {retained}")
            if "bank3" in entry:
                initial = directory / "initial.nv"
                initial_bytes = bytes(256 + 40) + bytes((0, 0, entry["bank3"], 0, 0, 0))
                if initial.read_bytes() != initial_bytes or file_sha256(initial) != entry["initial_nvram_sha256"]:
                    raise ValueError(f"Retained DIP comparison state changed: {retained}")
    if entries:
        raise ValueError(f"Missing compact Flight 2000 runtime runs: {', '.join(entries)}")


def verify_external(seed: dict, require: bool = False) -> None:
    roots = {
        "vpx": os.environ.get("PINMAME_VPX_SOURCES_ROOT"),
        "manuals": os.environ.get("PINMAME_MANUALS_ROOT"),
        "review": os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"),
    }
    if require and not all(roots.values()):
        raise ValueError("Set the VPX, manuals and review-artifacts evidence roots")
    for kind, root in roots.items():
        if root:
            for relative, digest in seed["retained"][kind].items():
                if file_sha256(Path(root) / relative) != digest:
                    raise ValueError(f"Retained {kind} artifact changed: {relative}")
    if roots["review"]:
        runtime = load_json(RUNTIME_EVIDENCE)
        if check_manifest(Path(roots["review"]) / ID / "service-occupied", "flight2k") != runtime["source"]["sha256"]:
            raise ValueError("Retained Flight 2000 service manifest changed")
        verify_followup_runtime(Path(roots["review"]) / ID)
        registration = load_json(Path(roots["review"]) / ID / GI_REGISTRATION)
        register_seed = load_json(REGISTER_SEED)
        for page in register_seed["pages"].values():
            kind, relative = page["path"].split(":", 1)
            root = {"review-artifacts": roots["review"], "vpx-sources": roots["vpx"]}[kind]
            if root and file_sha256(Path(root) / relative) != page["image"]["sha256"]:
                raise ValueError(f"Photo-register image changed: {relative}")
        for point, retained in zip(seed["rear_gi"], registration["placements"], strict=True):
            if point != {key: retained[key] for key in point} or not retained["inside_control_convex_hull"]:
                raise ValueError(f"Retained rear GI measurement changed: {point['position_id']}")
    if roots["vpx"]:
        vpx_dir = Path(roots["vpx"]) / VPX
        extracted = vpx_dir / "extracted"
        manifest = build_manifest(extracted, "flight2k")
        files = manifest["files"]
        if (check_manifest(extracted, "flight2k") != seed["vpx"]["manifest_sha256"]
                or len(files) != seed["vpx"]["file_count"]
                or sum(entry["size"] for entry in files) != seed["vpx"]["file_bytes"]):
            raise ValueError("Retained extraction manifest changed")
        actual = extract_spatial_candidates(extracted, vpx_dir / VPX_NAME, VPX_VERSION)
        selected = {f"{item['type']}.{item['name']}": item for item in actual["objects"]}
        for name, stored in seed["geometry"]["objects"].items():
            if selected[name] != stored:
                raise ValueError(f"Retained VPX coordinate changed: {name}")
        if actual["bounds"] != seed["geometry"]["bounds"]:
            raise ValueError("Retained VPX bounds changed")


def products() -> dict[Path, bytes]:
    seed = load_json(SEEDS / f"{SLUG}-evidence.json")
    for source in seed["sources"]:
        if source["uri"].startswith("internal:evidence/runtime/"):
            if file_sha256(ROOT / source["uri"].removeprefix("internal:")) != source["sha256"]:
                raise ValueError(f"Compact runtime evidence changed: {source['id']}")
        for excerpt in source.get("excerpts", []):
            if file_sha256(ROOT / excerpt["path"]) != excerpt["sha256"]:
                raise ValueError(f"Reviewed excerpt changed: {excerpt['path']}")
    for summary_path in FOLLOWUP_SUMMARIES:
        for run in load_json(summary_path)["runtime"]["raw_runs"]:
            if file_sha256(ROOT / run["scenario_path"]) != run["scenario_sha256"]:
                raise ValueError(f"Portable Flight 2000 scenario changed: {run['scenario_path']}")
    geometry = seed["geometry"]["objects"]
    check_lamp_rows()
    register = load_register(geometry)
    for source_id, page in ((PAGE_SOURCES[key], page) for key, page in load_json(REGISTER_SEED)["pages"].items() if key != "board-scan"):
        if next(source["sha256"] for source in seed["sources"] if source["id"] == source_id) != page["image"]["sha256"]:
            raise ValueError(f"The photo register and the source record name different files: {source_id}")
    # An earlier, separate reading of three sockets on the old playfield must still agree.
    for point in seed["rear_gi"]:
        name = next(key for key, value in data.GI_PUBLISHED.items() if point["position_id"] == f"gi.{value}")
        here = register["positions"][f"gi.{name}"]
        if playfield_register.distance((here["x"], here["y"]), (point["normalized_x"], point["normalized_y"])) > register["limit"]:
            raise ValueError(f"The two readings of {point['position_id']} differ")
    definition = build_flight(seed, geometry, register)
    definition_bytes = canonical_bytes(definition)
    report, report_md = build_report(definition, definition_bytes, seed, register)
    return {
        DEFINITION: definition_bytes,
        KNOWLEDGE: (SEEDS / f"{SLUG}-knowledge.md").read_bytes(),
        REPORT.with_suffix(".json"): canonical_bytes(report),
        REPORT.with_suffix(".md"): report_md,
        CONVERSION: canonical_bytes(load_json(SEEDS / "gamatron-1985.json")),
        CONVERSION_NOTE: (SEEDS / "gamatron-1985-knowledge.md").read_bytes(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--verify-evidence", action="store_true")
    args = parser.parse_args()
    if (ROOT / Path(CONVERSION.as_posix().replace("/partial/", "/author-ready/"))).exists():
        raise SystemExit(f"Refusing to overwrite an author-ready definition: {CONVERSION}")
    if (ROOT / PARTIAL).exists():
        raise SystemExit(f"Remove the retired partial definition: {PARTIAL}")
    if args.verify_evidence:
        verify_external(load_json(SEEDS / f"{SLUG}-evidence.json"), require=True)
    built = products()
    if json.loads(built[DEFINITION])["coverage"]["status"] != "author_ready":
        raise SystemExit("Refusing to demote the author-ready definition: a placement has lost its confirmation")
    if not args.check and (ROOT / DEFINITION).exists() and (ROOT / DEFINITION).read_bytes() != built[DEFINITION]:
        raise SystemExit(f"Refusing to overwrite a changed author-ready definition: {DEFINITION}")
    for relative, payload in built.items():
        path = ROOT / relative
        if args.check:
            if not path.is_file() or path.read_bytes() != payload:
                raise SystemExit(f"Stale Flight 2000 product: {relative}")
        else:
            write_bytes(path, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

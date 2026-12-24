#!/usr/bin/env python3
"""Deterministic, fail-closed Seawitch curation.

Reviewed facts, table geometry, photograph reads, drawing callouts and provenance
are pinned inputs. Generation does not read external roots or recalculate evidence
hashes to bless drift. --check checks all products and excerpts; --verify-evidence
checks exact retained sources, every extraction file, the photographs and reads and
the independently recomputed runtime bundle.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.conflicts import unresolved_conflicts
from pinmame_game_defs.spatial import _round_point
from pinmame_game_defs.validation import validate_machine
from build_external_evidence_manifest import check_manifest, build_manifest
import drawing_callouts
import playfield_register
import seawitch_data as data

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = data.MACHINE_ID
DEFINITION = Path("machines/author-ready/stern/seawitch-1980.json")
PARTIAL = Path("machines/partial/stern/seawitch-1980.json")
SEED = Path("tools/seeds/stern/seawitch-1980.json")
GEOMETRY = Path("tools/seeds/stern/seawitch-1980-geometry.json")
PHOTO_REGISTER = Path("tools/seeds/stern/seawitch-1980-photo-register.json")
PHOTO_REGISTER_SHA256 = "635dfcf78825b3c717a20baee6cf86e171b8af9b687b5f0411ee94ec3759cd30"
CALLOUTS = Path("tools/seeds/stern/seawitch-1980-callouts.json")
CALLOUTS_SHA256 = "772d0252e59f553453836ef74986360335c53a138ada884962c7c21aa09e4b31"
CROPS = Path("tools/seeds/stern/seawitch-1980-crops.json")
PROVENANCE = Path("tools/seeds/stern/seawitch-1980-provenance.json")
KNOWLEDGE_SEED = Path("tools/seeds/stern/seawitch-1980-knowledge.md")
KNOWLEDGE = Path("knowledge/stern/seawitch-1980.md")
REPORT = Path("reports/spatial/stern/seawitch-1980.json")
REPORT_MD = Path("reports/spatial/stern/seawitch-1980.md")
RUNTIME = Path("evidence/runtime/stern/seawitch-diagnostics-and-gameplay.json")
CORE = "pinmame.core.97aa922bf8e4"
MANUAL = "manual.seawitch.1980"
SCHEMATIC = "manual.seawitch.schematics"
TABLE = "vpx-table.seawitch.archive-2-0-0"
SCRIPT = "vpx-script.seawitch.archive-2-0-0"
SELF_TEST = "runtime.seawitch.self-test"
SWITCH_TEST = "runtime.seawitch.switch-test"
GAMEPLAY = "runtime.seawitch.gameplay"
IPDB = "ipdb.seawitch.2089"
WIRED_UNDERSIDE = "photo.seawitch.52422"
ORIGINAL_TOP = "photo.seawitch.original-top"
STRIPPED_UNDERSIDE = "photo.seawitch.stripped-underside"
GI_UNDERSIDE = "photo.seawitch.illumination-underside"
HARNESS_UNDERSIDE = "photo.seawitch.harness-underside"
REWIRED_UNDERSIDE = "photo.seawitch.rewired-underside"
LIT_TOP = "photo.seawitch.lit-top"
LIT_CLOSE = "photo.seawitch.lit-close"
LIT_BEFORE = "photo.seawitch.lit-before-restoration"
GALLERY = "photo.seawitch.gallery-upper-right"
OUTHOLE_PHOTOS = ("photo.seawitch.out-hole-1", "photo.seawitch.out-hole-2", "photo.seawitch.out-hole-3")
DRAWING_CALLOUTS = "review.seawitch.drawing-callouts"
CONTROLLER = "controller-profile.pinmame-stern-mpu200"
# photo-register page -> source record; the board picture is the table's own playfield picture
PAGE_SOURCES = {"board-picture": TABLE, "original-top": ORIGINAL_TOP, "stripped-underside": STRIPPED_UNDERSIDE, "wired-underside": WIRED_UNDERSIDE}
PHOTO_DIRECTORY = "photos/pinside"
PHOTO_MANIFEST_SHA256 = "ea3bc15b5759894e9e7640dbbba54f5e7e0570c53167487ae48a0c8fdc5afb4d"
READS_DIRECTORY = "seawitch-1980/photo-reads-2026-12-25"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def slug(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def provenance(*refs: str, status: str = "validated") -> dict:
    return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def aliases(channel: str, address: int) -> list[dict]:
    provider_channel = "solenoid" if channel == "coil" else channel
    result = [{"namespace": f"pinmame.{provider_channel}", "value": str(address)}]
    if address > 0 and channel in ("switch", "coil", "lamp"):
        result += [{"namespace": f"vpe-legacy.{channel}", "value": value}
                   for value in dict.fromkeys((str(address), f"{address:02}", f"{address:03}"))]
    return result


def table_objects(root: Path = ROOT) -> dict[str, tuple[float, float]]:
    """Normalized centres of the pinned table objects, and the mean of each drop bank's targets."""
    geometry = load_json(root / GEOMETRY)
    left, top = geometry["bounds"]["left"], geometry["bounds"]["top"]
    points = {name: ((obj["x"] - left) / data.TABLE_WIDTH, (obj["y"] - top) / data.TABLE_HEIGHT) for name, obj in geometry["objects"].items()}
    for bank, (_, addresses, _) in data.BANKS.items():
        targets = [points[f"sw{address}"] for address in addresses]
        points[f"bank.{bank}"] = (sum(x for x, _ in targets) / len(targets), sum(y for _, y in targets) / len(targets))
    return points


OBJECTS = table_objects()


def load_register(path: Path = ROOT / PHOTO_REGISTER) -> tuple[dict, dict]:
    seed = load_json(path)
    if hashlib.sha256(canonical_bytes(seed)).hexdigest() != PHOTO_REGISTER_SHA256:
        raise RuntimeError("The Seawitch photo-register reads differ from the reviewed seed")
    register = playfield_register.evaluate(seed, OBJECTS)
    weak = [key for key, item in register["positions"].items() if not (item["enclosed"] or "extrapolation" in item)]
    if weak:
        raise RuntimeError(f"No controls enclose these Seawitch positions: {weak}")
    return seed, register


PHOTO_SEED, REGISTER = load_register()


def placement(identifier: str, role: str, index: int, key: str, name: str | None, *refs: str) -> dict:
    """One validated placement: the named table object the register checks, or the register's own measurement."""
    item, checks = REGISTER["positions"][key], PHOTO_SEED["positions"][key]["checks"]
    if name is not None and {"object": name} not in checks:
        raise RuntimeError(f"The photo register does not check {name} at {key}")
    x, y = (_round_point(value) for value in OBJECTS[name]) if name else (item["x"], item["y"])
    sources = [TABLE, *(PAGE_SOURCES[check["page"]] for check in checks if "page" in check)]
    return {"id": f"{identifier}.{role}.{index}", "role": role, "space": "playfield", "x": x, "y": y, "provenance": provenance(*sources, *refs)}


def located(identifier: str, role: str, places: list[tuple[str, str | None]], *refs: str) -> dict:
    return {"status": "validated", "placements": [placement(identifier, role, index, key, name, *refs) for index, (key, name) in enumerate(places, 1)]}


def drop_target(identifier: str, address: int) -> dict:
    """A drop target's own table object, observed until the location drawing confirms it."""
    x, y = OBJECTS[f"sw{address}"]
    return {"status": "observed", "placements": [{"id": f"{identifier}.sensor.1", "role": "sensor", "space": "playfield", "x": _round_point(x), "y": _round_point(y),
                                                  "provenance": provenance(TABLE, SCRIPT, MANUAL, ORIGINAL_TOP, status="observed")}]}


def build_inputs() -> list[dict]:
    result = []
    for address, label, kind, availability in [(-7, "Self test", "switch", "used"), (-6, "MPU S33 / CPU diagnostic NMI", "switch", "used"), (-5, "ST300 sound diagnostic / voice-select state", "virtual", "used")]:
        identifier = {-7: "switch.self-test", -6: "switch.mpu-diagnostic-s33", -5: "input.sound-diagnostic-voice-select"}[address]
        item = {"id": identifier, "label": label, "kind": kind, "binding": {"group": "pinmame.input.switch", "device": address},
                "aliases": aliases("switch", address), "availability": availability,
                "provenance": provenance(CORE, MANUAL, SCHEMATIC), "spatial": na("virtual" if address == -5 else "cabinet_or_service", CORE, MANUAL),
                "physical": {"notes": "The generic sound-diagnostic input is consumed by the ST300 st300_switch_w handler, which stores voiceSw for st300_ctrl_w; it is a meaningful emulator route. No fitted Seawitch sound-diagnostic button is established here. Do not infer physical fitment from that route."}}
        if address in (-7, -6):
            item.update(normally_closed=False, pulse=False, roles=["service.test"])
            item["physical"].update(switch_type="button", location="Inside coin door" if address == -7 else "MPU board",
                                    notes="Self Test: normally-open coin-door button A4J3-1 (R) to A3J2-7 (Y-R)." if address == -7 else "On-board S33 pushbutton pulls the 6800 NMI input low in the MPU circuit. PinMAME's generic CPU Diagnostic input asserts that NMI. The assembly drawing calls S33 MEMORY CLEAR. Its separate remote door contact at A4J3-5 is recorded outside the public matrix API; no equivalence of those two electrical paths is assumed.")
        result.append(item)

    for address, label in enumerate(data.SWITCH_LABELS, 1):
        unused = address in data.UNUSED_SWITCHES
        identifier = "switch." + (f"unused-{address}" if unused else slug(label))
        item = {"id": identifier, "label": label, "kind": "switch",
                "binding": {"group": "pinmame.input.switch", "device": address}, "aliases": aliases("switch", address) + [{"namespace": "manual.self-test", "value": str(address)}],
                "availability": "unused" if unused else "used", "provenance": provenance(MANUAL, SCHEMATIC, CORE, SWITCH_TEST)}
        if unused:
            item["physical"] = {"notes": "The game's switch-identification table explicitly marks this position unused (26 literally 'No Used'); its test number still appears in the ROM's full matrix sweep. No physical contact is inferred from ROM recognition."}
            item["spatial"] = na("unused", MANUAL, SCHEMATIC)
        else:
            item.update(normally_closed=False, pulse=address in {5, 9, 10, 12, 13, 14, 17, 18, 19, 20})
            switch_type = "tilt" if address in (7, 8) else "button" if address in (4, 6, 25) else "leaf"
            item["physical"] = {"switch_type": switch_type, "notes": "Normally-open contact in this game's matrix/cabinet drawing, with a series 1N4004 diode. The unmasked BY35 row-read path and the ROM's switch diagnostic agree: use public 1 for closure; do not invert the public state again."}
            if address in data.CABINET_SWITCHES:
                wire, pin = data.CABINET_RETURNS[address]
                item["wiring"] = {"board": "MPU A4", "control_wire": "R-Y", "control_connection": "A4J3-2", "return_wire": wire, "return_connection": f"A4J3-{pin}"}
                item["physical"]["location"] = "Cabinet / coin door / tilt board"
                item["spatial"] = na("cabinet_or_service", MANUAL, SCHEMATIC)
                if address == 7:
                    item["physical"].update(quantity=2, notes="Roll tilt and pendulum tilt share public 7 (manual p19); both are normally open on the cabinet drawing. Tilt drops flipper-enable relay public 19 in the retained game.")
                    item["roles"] = ["cabinet.tilt"]
                if address == 8:
                    item["physical"]["notes"] += " The location page (p19) lists two contacts under NOT ON PLAYFIELD, `8 TILT BOARD` and `8 DOOR`, and draws none on the playfield. The operating text (p5), a paragraph shared by Stern's manuals of the time, says there is a slam switch on the front door, one on the tilt board and one on the playfield, and that an operator may fit more. No quantity is asserted. Every contact shares public address 8, so a recreation loses nothing by leaving a playfield contact out."
                    item["roles"] = ["cabinet.slam-tilt"]
                if address in (1, 2, 3):
                    item["roles"] = [f"cabinet.coin-{address}"]
                if address == 6:
                    item["roles"] = ["cabinet.start"]
            else:
                strobe, row = divmod(address - 1, 8)
                sw, sp = data.STROBES[strobe]
                rw, rp = data.RETURNS[row]
                item["wiring"] = {"board": "MPU A4", "control_wire": sw, "control_connection": f"A4J2-{sp}", "return_wire": rw, "return_connection": f"A4J2-{rp}"}
                item["spatial"] = located(identifier, "sensor", data.SWITCH_PLACES[address], MANUAL) if address in data.SWITCH_PLACES else drop_target(identifier, address)
                item["provenance"]["source_refs"] += [SCRIPT, GAMEPLAY]
                if address in (12, 13):
                    item["physical"]["quantity"] = 2
                    item["provenance"]["source_refs"] += [ORIGINAL_TOP, WIRED_UNDERSIDE]
                    item["physical"]["notes"] += " Two leaf contacts, one behind each end of the rubber, share the address: a bare original board has a slot for each, and the wired underside shows a leaf switch at both. The table has one wall for the whole slingshot. Placed at the two slots, rear one first."
                if address == 5:
                    item["provenance"]["source_refs"] += [STRIPPED_UNDERSIDE, GI_UNDERSIDE]
                    item["physical"]["notes"] += " Placed at the hole beside the spinner through which its long leaf switch reaches the target's wire from below. The target itself turns above the lane to the right of that hole; the table's spinner object stands at (0.808996, 0.421728)."
                if address == 13:
                    item["physical"]["notes"] += " Retained 2.0.0 table defect: RightSlingShot_Slingshot pulses 42, outside the game's matrix. Factory switch 13 and the ROM response (public coil 5) settle the correct binding."
                if address == 33:
                    item["initial_active"] = True
                    item["provenance"]["source_refs"] += OUTHOLE_PHOTOS
                    item["physical"]["notes"] += " Single-ball out-hole switch starts closed with the ball present. Its wire reaches the ball through the same opening under the apron as the kicker arm, and the contact is placed at the centre of that opening. The table's Drain object lies on the opening's left end."
                if address in (4, 25):
                    item["physical"].update(part_number="4B-275", quantity=1)
                if address in {21, 22, 23, 24, 29, 30, 31, 32, 38, 39, 40}:
                    item["physical"]["notes"] += " Latches closed while its drop target is down; release after the bank reset physically raises it. Placed at the target's own table object. The location drawing's callout confirms it, and the mean of the bank's targets lies on the bank's slot in a bare original board."
        result.append(item)

    for address, side in ((82, "right"), (84, "left"), (81, "upper-right"), (83, "upper-left")):
        used = address in (82, 84)
        identifier = "switch." + side + "-flipper-button" if used else "input.unused-" + side + "-flipper-position"
        item = {"id": identifier, "label": side.title().replace("-", " ") + (" flipper button" if used else " generic flipper position (unused)"),
                "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": address},
                "aliases": aliases("switch", address), "availability": "used" if used else "unused",
                "provenance": provenance(CORE, MANUAL, SCHEMATIC, GAMEPLAY),
                "spatial": na("cabinet_or_service" if used else "unused", CORE, MANUAL),
                "physical": {"notes": "Two cabinet buttons each operate two physical flippers. The driver declares FLIP_SW(FLIP_L) only; the upper generic positions have no independent button and cannot reach the CPU's row-read path. Upper physical flippers share the lower callback of their side. This is a static read-path proof, corroborated by the game probe; absence of a transition alone is not the proof."}}
        if used:
            item.update(normally_closed=False, pulse=False, roles=[f"flipper.lower.{side}.button"])
            item["physical"].update(switch_type="button", quantity=1)
            item["wiring"] = {"board": "Hard-wired cabinet flipper circuit", "control_connection": "A3J2-2" if side == "left" else "A3J2-1", "control_wire": "BLU" if side == "left" else "R"}
        result.append(item)

    for address, label in sorted(data.DIPS.items()):
        result.append({"id": f"dip.option-{address}", "label": label, "kind": "dip_switch",
                       "binding": {"group": "pinmame.input.dip", "device": address}, "aliases": aliases("dip", address) + [{"namespace": "manual.address", "value": f"S{address}"}],
                       "availability": "unused" if address in (5, 13) else "used", "physical": {"switch_type": "dip", "location": "MPU option-switch banks in backbox", "notes": "Physical S1-S32 option switch. Grouped pricing/award settings and every printed ON/OFF combination are retained in the options excerpt; S33 is a separate memory-clear pushbutton."},
                       "provenance": provenance(MANUAL, CORE), "spatial": na("dip_switch", MANUAL)})
    for address, side in ((1, "left"), (2, "right")):
        identifier = f"switch.{side}-flipper-winding-bypass-contacts"
        result.append({"id": identifier, "label": f"{side.title()} flipper winding-bypass EOS contacts", "kind": "switch", "binding": {"group": "physical.input.direct", "device": address},
                       "aliases": [{"namespace": "manual.address", "value": f"{side}-flipper-eos"}], "availability": "used", "normally_closed": True,
                       "physical": {"switch_type": "leaf", "quantity": 2, "notes": "One winding-bypass contact is drawn on each of the two dual-winding flippers on this side. Closed bypass at rest, opens at stroke to insert the hold winding. These hard-wired contacts are not MPU switches. Placed at the holes of the lower and upper flipper shafts. The extra E.O.S.-labelled series marks in the pair returns are preserved in the circuit excerpt; no independent public channel or additional contact quantity is inferred from those marks."},
                       "provenance": provenance(MANUAL, SCHEMATIC), "spatial": located(identifier, "sensor", data.FLIPPER_PLACES[side], MANUAL)})
    result.append({"id": "switch.remote-memory-clear", "label": "Remote S33 memory clear", "kind": "switch",
                   "binding": {"group": "physical.input.direct", "device": 3}, "aliases": [{"namespace": "manual.address", "value": "remote-s33"}],
                   "roles": ["service.reset"], "availability": "used", "normally_closed": False, "pulse": False,
                   "physical": {"switch_type": "button", "location": "Inside coin door", "notes": "Normally-open MEMORY CLEAR S33 contact on the cabinet sheet, A4J3-5 W to A3J2-7 Y-R. The MPU sheet labels J3-5 EXT. BOOKKEEPING RESET. It is distinct from matrix switches and the separately drawn on-board NMI pushbutton. This profile-local physical binding has no controller transport; no ROM effect is claimed from a host matrix write."},
                   "wiring": {"board": "MPU external bookkeeping-reset circuit", "control_connection": "A4J3-5", "control_wire": "W", "return_connection": "A3J2-7", "return_wire": "Y-R"},
                   "provenance": provenance(MANUAL, SCHEMATIC, CORE), "spatial": na("cabinet_or_service", MANUAL, SCHEMATIC)})
    return result


def build_outputs() -> list[dict]:
    result = []
    physical_to_public = dict(zip(data.PUBLIC_TO_Q, data.SOLENOID_ADDRESSES))
    for q, label, connection, wire, part, _ in data.COILS:
        address = physical_to_public[q]
        unused = label == "OPEN"
        kind = "relay" if q == 15 else "coil"
        identifier = f"output.unfitted-solenoid-{address}" if unused else kind + "." + slug(label)
        note = f"Physical SDU transistor/test position Q{q}; public {address}. The public order is derived from this game's U2 74154 and PB4-PB7 wiring, then checked against burn-in and the isolated gameplay actions."
        if unused:
            note += " Factory chart prints OPEN and the driver drawing supplies no load. Burn-in still pulses it without establishing a fitted coil."
            if address in (17, 20):
                note += " The gameplay run also records [1, 0] during boot stabilization, before any scripted input. These are startup transitions on continuous PIA PB4/PB7 lines, exposed by by35.c pia1b_w's inverted high-nibble export, rather than diagnostic-only activity. No particular ROM instruction or fitted load is inferred."
            else:
                note += " Its retained activity is the diagnostic decoder sweep."
        if q == 3:
            note += " Cabinet drawing prints B-Y, whereas the SDU connector annotation prints G-B for this same knocker. Structured wire follows the game's cabinet wiring; this wiring-detail disagreement does not change identity or fitment."
        if q == 14:
            note += " The table callback ejects ballrelease in the shooter lane. That kicker is a virtual serve destination, not the physical out-hole coil. Placed at the centre of the opening through which the kicker arm strikes the ball."
        if q in (4, 8, 13):
            note += " Placed at the centre of its bank's slot, where the reset bar lifts the targets; the coil hangs below the board beside it."
        if q in (6, 7):
            note += " Placed at the slot of the kicker arm, between the two leaf contacts."
        wiring = {"board": "SDU B-432-FJ A3", "driver_transistor": f"Q{q}", "drive_connection": "A3" + connection,
                  "nominal_voltage_v": 43, "voltage_type": "dc"}
        if wire:
            wiring["drive_wire"] = wire
        physical = {"notes": note}
        if part:
            physical["part_number"] = part
            physical["quantity"] = 1
        item = {"id": identifier, "label": label if not unused else f"OPEN SDU Q{q}", "kind": kind,
                "binding": {"group": "pinmame.output.solenoid", "device": address},
                "aliases": aliases("coil", address) + [{"namespace": "manual.self-test", "value": str(q)}, {"namespace": "manual.address", "value": f"SDU-Q{q}"}],
                "availability": "unused" if unused else "used", "physical": physical, "wiring": wiring,
                "provenance": provenance(SCHEMATIC, MANUAL, CORE, SELF_TEST, GAMEPLAY)}
        if unused:
            item["spatial"] = na("unused", MANUAL, SCHEMATIC, SELF_TEST)
        elif q in (3, 19):
            item["roles"] = ["cabinet.knocker" if q == 3 else "cabinet.coin-door"]
            item["spatial"] = na("cabinet_or_service", MANUAL, SCHEMATIC)
        elif q == 15:
            item["spatial"] = na("internal_nonvisual", MANUAL, SCHEMATIC)
            item["roles"] = ["game.on", "flipper.enable"]
        else:
            item["spatial"] = located(identifier, "effect", [data.COIL_PLACES[q]], MANUAL)
            if q == 14:
                item["provenance"]["source_refs"] += OUTHOLE_PHOTOS
        result.append(item)

    for side, held, power in (("right", 46, 45), ("left", 48, 47)):
        identifier = f"coil.{side}-flippers"
        result.append({"id": identifier, "label": f"{side.title()} flippers (lower and upper)", "kind": "coil",
                       "binding": {"group": "pinmame.output.solenoid", "device": held}, "aliases": aliases("coil", held), "availability": "used",
                       "physical": {"quantity": 2, "notes": "Lower coil J-25-475/34-4500 and upper coil J-25-600/34-4500 (factory parts list). Two physical flippers share this side's button and callback. The physical +43 V circuit is gated by SDU Q15's relay. PinMAME's paired outputs are simultaneous held button states; they do not model winding current, EOS timing or an independent upper flipper command."},
                       "wiring": {"board": "Hard-wired flipper pair", "drive_connection": "A3J1-8" if side == "left" else "A3J1-9", "drive_wire": "G" if side == "left" else "O", "power_connection": "A2J1-6", "power_wire": "BLU-W", "nominal_voltage_v": 43, "voltage_type": "dc"},
                       "provenance": provenance(MANUAL, SCHEMATIC, CORE, SCRIPT, GAMEPLAY), "spatial": located(identifier, "effect", data.FLIPPER_PLACES[side], MANUAL)})
        result.append({"id": f"output.{side}-flipper-power-state", "label": f"{side.title()} synthetic flipper power state", "kind": "virtual",
                       "binding": {"group": "pinmame.output.solenoid", "device": power}, "aliases": aliases("coil", power), "availability": "used",
                       "physical": {"notes": f"Meaningful synthetic state, asserted and released with {held} for the full enabled button closure. This is not another physical coil, nor a measured power winding."},
                       "provenance": provenance(CORE, GAMEPLAY), "spatial": na("virtual", CORE, GAMEPLAY)})

    q_to_public = {q: 16*k + a + 1 for k, group in enumerate(data.DECODER_SCRS) for a, q in enumerate(group)}
    loads: dict[int, list[tuple]] = {}
    for label, wire, jack, pin in data.LAMP_ROWS:
        q = data.LDA_CONNECTORS[jack][int(pin)]
        loads.setdefault(q_to_public[q], []).append((label, wire, jack, int(pin)))
    for q, address in sorted(q_to_public.items(), key=lambda row: row[1]):
        rows = loads.get(address, [])
        known = bool(rows)
        label = "Shoot again (playfield and backbox)" if len(rows) == 2 else rows[0][0].capitalize() if known else f"Unused lamp driver SCR Q{q}"
        identifier = "lamp." + ("shoot-again" if len(rows) == 2 else slug(rows[0][0]) if known else f"unresolved-scr-q{q}")
        k, s = divmod(address - 1, 16)
        note = f"Discrete SCR Q{q}, decoder U{k+1} output S{s}, resistor R{q}; public {address}."
        if known:
            note += " Game-specific printed load: " + "; ".join(f"{r[0]} ({r[2]}-{r[3]}, {r[1]})" for r in rows) + "."
            if address == 11:
                note += " The driver list calls J2-21 SHOOT AGAIN (INSERT); the separate bottom row and playfield sheet identify J1-26 as PLAYFIELD, so INSERT is the backbox insert-panel lamp. The two locations share Q3."
        else:
            note += (" Neither of this game's two lamp lists, on the Lamp Driver Schematic and on the playfield sheet, has a row for it. The rows also use up every feature lamp of the board: its 50 inserts, its two double-loop triangles (one row) and the "
                     "top star button take exactly the 52 rows of the playfield sheet, and the only other bulb without a row, at the runway star button, hangs on the general-illumination string (wired undersides).")
            note += (" In play the ROM switches public 51 only together with the eleven loop-value lamps, on and off at the same instants: it is the empty twelfth place of that block of three decoder codes on four decoders."
                     if address == 51 else " The ROM drives it only in its own lamp test; it never changes in attract mode or play in the retained game.")
        wiring = {"board": "LDA-100 B-431 A5", "driver_transistor": f"Q{q}", "drive_connection": "; ".join(f"A5{r[2]}-{r[3]}" for r in rows) if known else "; ".join(f"A5{jack}-{pin}" for jack, pins in data.LDA_CONNECTORS.items() for pin, scr in pins.items() if scr == q)}
        if known:
            wiring["drive_wire"] = rows[0][1]
        physical = {"notes": note}
        if known:
            physical["part_number"] = "#44 (8A-101)"
        backbox = address in data.BACKBOX_LAMPS
        item = {"id": identifier, "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": address},
                "aliases": aliases("lamp", address) + [{"namespace": "manual.address", "value": f"LDA-Q{q}"}],
                "availability": "used" if known else "unused", "physical": physical, "wiring": wiring,
                "provenance": provenance(SCHEMATIC, CORE, SELF_TEST, GAMEPLAY)}
        if len(rows) == 2:
            physical["location"] = "Playfield and back-box insert panel"
            physical["notes"] += " The placement is the playfield insert. No source gives the number of bulbs behind the back-box legend, so no quantity is stated."
        elif backbox:
            physical["location"] = "Backbox insert panel"
            item["roles"] = ["cabinet.backglass"]
            item["spatial"] = na("cabinet_or_service", MANUAL, SCHEMATIC, IPDB)
        elif known:
            physical["quantity"] = len(data.LAMP_PLACES[address])
        if not known:
            item["spatial"] = na("unused", SCHEMATIC, SELF_TEST, GAMEPLAY)
            item["provenance"]["source_refs"] += [ORIGINAL_TOP, WIRED_UNDERSIDE, GI_UNDERSIDE, REWIRED_UNDERSIDE]
        elif not backbox:
            item["spatial"] = located(identifier, "emitter", [(key, LAMP_OBJECT[address, key]) for key in data.LAMP_PLACES[address]], SCHEMATIC)
            if address == 4:
                physical["notes"] += " One output lights both 2X LOOP VALUE triangles, one at each end of the loop; an original board has the two windows and the wired underside a bulb below each."
            if address == 18:
                physical["notes"] += " The bulb hangs on a bracket at the edge of the button's opening and shines through the star; it is placed at the opening."
            if address in data.LOOP_LAMPS - {18}:
                physical["notes"] += " The sheet counts the loop inserts from the front: its unnumbered row is the front insert and 5th the rear one. In attract mode the ROM sends one light down both sides of the loop, and it starts at the rear star button, goes to the 5th pair and ends at the unnumbered one."
            if address in (7, 23, 39, 55):
                switch = {55: 17, 39: 18, 23: 19, 7: 20}[address]
                physical["notes"] += f" It is the lamp of stand-up target {switch}: in the retained game the ROM lights it in answer to that switch alone."
            if address in data.SPINNER_TABLE_BINDING:
                physical["notes"] += (f" Table defect: the four spinner value inserts are bound in reverse, so the light at this insert follows lamp {data.SPINNER_TABLE_BINDING[address]}. The sheet's BOTTOM is the front insert and TOP the rear one. "
                                      "A photograph of a restored machine in attract mode shows the front insert alone of the four lit, together with the three INCREASE X inserts, extra ball 2, the right return lane, SHOOT AGAIN and the loop triangles; the ROM has exactly those of these lamps on with public 8. "
                                      "On two machines the wires at the two front sockets are dark and those at the two rear ones light, as the sheet's B-W and BRN-R, W-BLU and YEL-G ask.")
                item["provenance"]["source_refs"] += [LIT_CLOSE, WIRED_UNDERSIDE, HARNESS_UNDERSIDE, REWIRED_UNDERSIDE]
        result.append(item)
    result += build_general_illumination()
    return result


# Public lamp and insert -> the table light the photo register checks there.
LAMP_OBJECT = {(address, key): next((check["object"] for check in reversed(PHOTO_SEED["positions"][key]["checks"]) if "object" in check), None)
               for address, keys in data.LAMP_PLACES.items() for key in keys}

GI_ALWAYS_ON = "No relay, driver or switch is drawn in the feed and PinMAME publishes no address for it: the string is lit whenever the game has power."
# physical address, id, label, role, location, bus wire and pin, return wire and pin, volts, notes
GI_STRINGS = [
    (2, "gi.back-box-red-white", "Back-box general illumination, red and white feed", "cabinet.backglass", "Back-box light panel", ("R", "A2J3-11"), ("W", "A2J3-2"), 5.9,
     "One of the two feeds of the light panel, drawn at 5.9 VAC on the wiring diagram. No source gives the number of bulbs or says which feed lights which of them."),
    (3, "gi.back-box-orange-green", "Back-box general illumination, orange and green feed", "cabinet.backglass", "Back-box light panel", ("O", "A2J3-10"), ("G", "A2J3-1"), 5.9,
     "The other feed of the light panel, drawn at 5.9 VAC on the wiring diagram, which prints its return as `A3J3-1`; the connector list puts the green return on A2J3 pin 1."),
    (4, "gi.coin-door", "Coin-door general illumination", "cabinet.coin-door", "Coin door", ("Y-B", "A2J2-1"), ("G-R", "A2J2-5"), 7.3,
     "The cabinet sheet names the load `FRONT DOOR LITES` and gives no number of bulbs. The transformer sheet feeds the bus from its 7.3 VAC winding."),
]


def build_general_illumination() -> list[dict]:
    keys = sorted(key for key in REGISTER["positions"] if key.startswith("gi.socket-"))
    places = [*keys, "button.runway", "opening.bumper-top", "opening.bumper-left", "opening.bumper-right"]
    if len(keys) != data.GI_SOCKETS:
        raise RuntimeError("The Seawitch playfield illumination census changed")
    identifier = "gi.general-illumination"
    points = [placement(identifier, "emitter", index, key, None, SCHEMATIC, GI_UNDERSIDE, REWIRED_UNDERSIDE) for index, key in enumerate(places, 1)]

    def item(address: int, identifier: str, label: str, wires: tuple, volts: float, physical: dict, refs: list[str]) -> dict:
        bus, back = wires
        return {"id": identifier, "label": label, "kind": "gi", "binding": {"group": "physical.output.gi", "device": address},
                "aliases": [{"namespace": "manual.address", "value": bus[1]}], "availability": "used", "physical": physical,
                "wiring": {"board": "TA-100 rectifier board A2", "power_wire": bus[0], "power_connection": bus[1], "return_wire": back[0], "return_connection": back[1], "voltage_type": "ac", "nominal_voltage_v": volts},
                "provenance": provenance(*refs)}

    playfield = item(1, identifier, "Playfield general illumination", (("W", "A2J1-8"), ("R", "A2J1-1")), 6, {
        "location": "Playfield", "quantity": len(points),
        "notes": f"{len(keys)} bulbs stand in drilled holes under the plastics and the drop-target banks, one hangs at the opening of the runway star button and one is in the cap of each thumper bumper. No lamp row names any of them. The playfield sheet prints 6 VAC and the transformer sheet a 7.3 VAC winding. {GI_ALWAYS_ON}"},
        [SCHEMATIC, ORIGINAL_TOP, STRIPPED_UNDERSIDE, WIRED_UNDERSIDE, GI_UNDERSIDE, HARNESS_UNDERSIDE, REWIRED_UNDERSIDE, LIT_TOP, LIT_BEFORE, GALLERY, TABLE, CONTROLLER])
    playfield["aliases"].append({"namespace": "manual.address", "value": "GEN. ILLUM"})
    playfield["spatial"] = {"status": "validated", "placements": points}
    result = [playfield]
    for address, name, label, role, location, bus, back, volts, notes in GI_STRINGS:
        string = item(address, name, label, (bus, back), volts, {"location": location, "notes": f"{notes} {GI_ALWAYS_ON}"}, [SCHEMATIC, *([IPDB] if role == "cabinet.backglass" else []), CONTROLLER])
        string["roles"] = [role]
        string["spatial"] = na("cabinet_or_service", SCHEMATIC)
        result.append(string)
    return result


def build_mechanisms(inputs: list[dict], outputs: list[dict]) -> tuple[list[dict], list[dict]]:
    switches = {i["binding"]["device"]: i["id"] for i in inputs if i["binding"]["group"] == "pinmame.input.switch"}
    coils = {i["binding"]["device"]: i["id"] for i in outputs if i["binding"]["group"] == "pinmame.output.solenoid"}
    mechanisms, relationships = [], []
    def add(identifier, label, kind, actuators, sensors, behavior, part=None):
        item = {"id": identifier, "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior,
                "provenance": provenance(MANUAL, SCHEMATIC, CORE, SCRIPT, GAMEPLAY)}
        if part:
            item["assembly_part_number"] = part
        mechanisms.append(item)
    for name, label, addresses, coil, part in [("center", "Center four-target bank", [21,22,23,24],7,"D-580-4B"), ("left", "Left three-target bank", [38,39,40],8,"D-580-3A"), ("top-right", "Top right four-target bank", [29,30,31,32],9,"D-580-4B")]:
        add(f"mech.{name}-drop-bank", label, "drop_target_bank", [coils[coil]], [switches[a] for a in addresses],
            f"Targets {addresses} run highest to lowest in player view. Each target drops independently, latching its normally-open switch closed. One common reset bar/coil raises the whole bank, opening its switches. The known script's bank initializer explicitly preserves this membership (the left/right arrays are listed in reverse object order). At game start the ROM resets all three banks. Completing this bank in the retained game pulses public {coil}; a host holds targets down until that reset and then releases them. Targets start up. Repeat reset attempts with a held switch or a ball remaining in the out-hole are documented ROM behavior, not extra reset actuators. A target stuck down or a jammed reset bar leaves its sensor closed; reproduce the physical feedback rather than clearing it on a timer. Bank completion spots the corresponding loop/extra-ball award and advances the bonus multiplier when its increase lamp is on. Physical reset-pulse width and target animation remain table tuning.", part)
        for address in addresses:
            relationships.append({"id": f"rel.reset-{name}-{address}", "kind": "pulse", "source": coils[coil], "destination": switches[address], "provenance": provenance(MANUAL, SCHEMATIC, SCRIPT, GAMEPLAY)})
    add("mech.outhole-and-launch", "Single-ball drain, outhole and manual launch", "kicker", [coils[10]], [switches[33]],
        "One ball and no storage trough. Drain routes the ball onto switch 33; initialize it occupied. Credit/start resets the three banks and kicks the out-hole until the ball leaves 33. Its physical eject feeds the shooter lane, where the player operates the manual plunger. The table's ballrelease kicker is the virtual destination of this feed, not another physical coil or switch. A ball still holding 33 produces repeat out-hole and bank-reset pulses; do not keep 33 closed after a successful serve. On drain the ROM counts bonus, advances player/ball and serves again; an earned extra ball is played immediately without advancing player/ball. Tilt suppresses that ball's bonus and flippers, returning to normal at the next serve. No powered plunger, shooter-lane sensor, multiball trough or eject-position feedback is fitted in these sources.")
    add("mech.spinner", "Right spinner", "rotary", [], [switches[5]], "Free-spinning target A-563-13, target/wire 14A-7-12. Each revolution closes switch 5 briefly; no coil or home sensor. Ball passes the spinner in the right runway. The four value lamps describe the ROM's value ladder; initial score is 200 plus 200 per lit value, up to 1,000 (manual p10).", "A-563-13")
    for address, label in ((4,"Rear loop star roll-over"),(25,"Runway star roll-over")):
        add(f"mech.star-{address}", label, "other", [], [switches[address]], "Passive ball-operated roll-over button 4B-275. Normally open, closed while depressed; no actuator, latch or separate home sensor. The top button scores the lit loop value; the runway button adds 3,000 bonus and can collect special (manual p10).", "4B-275")
    for sw, coil, label in ((9,1,"Top thumper"),(10,2,"Left thumper"),(14,11,"Right thumper"),(12,4,"Left slingshot"),(13,5,"Right slingshot")):
        add("mech."+slug(label),label,"kicker",[coils[coil]],[switches[sw]],f"Ball displaces the skirt/rubber and closes switch {sw}; the ROM fires public {coil}, mechanically striking the ball away. Spring return opens the switch. This pairing is isolated in the retained game. No independent position sensor or motor. A stuck contact can repeatedly request action; preserve ROM drive timing, with mechanical speed table-owned.")
        relationships.append({"id": f"rel.switch-{sw}-coil-{coil}", "kind": "pulse", "source": switches[sw], "destination": coils[coil], "provenance": provenance(MANUAL, SCHEMATIC, GAMEPLAY)})
    for side, button, held in (("left",84,48),("right",82,46)):
        eos = f"switch.{side}-flipper-winding-bypass-contacts"
        add(f"mech.{side}-flipper-pair",f"{side.title()} lower/upper flipper pair","other",[coils[held]],[switches[button],eos],
            "Two spring-return dual-winding flippers: one lower by the apron and one upper beside its target bank. The single cabinet button and flipper-enable relay supply the side's circuit. Four winding-bypass contacts (two per side) are drawn across hold windings, conducting at rest and opening at stroke; they are hard-wired and absent from MPU switch tests. Preserve the factory E.O.S. series marks literally rather than inventing another public channel. The retained table moves both flippers of the side on its one lower callback. PinMAME asserts both synthetic outputs together throughout an enabled button closure and does not simulate physical current, EOS staging or independent upper motion; mechanical stroke/return timing is table-owned.")
        relationships.append({"id": f"rel.enable-{side}-flippers", "kind": "relay_gated", "source": coils[19], "destination": coils[held], "provenance": provenance(SCHEMATIC, CORE, GAMEPLAY)})
    add("mech.runway-gate", "Passive runway gate", "gate", [], [], "Ball-operated gate beside the upper-right flipper/runway, with no solenoid or sensor binding. The script's SLS/SLS2 handlers animate a one-way barrier from ball direction and passage, with no SolCallback. This is passive ball routing; do not invent a powered diverter or controller output. Gate travel speed in the table is a recreation parameter.")
    return mechanisms, relationships


def name_the_photographs(definition: dict, decisions: dict) -> None:
    """Say what validates a placement whose callout lands beyond the limit."""
    for device in [*definition["inputs"], *definition["outputs"]]:
        placements = device.get("spatial", {}).get("placements", [])
        for item in placements:
            if decisions["placements"].get(item["id"], {"agrees": True})["agrees"]:
                continue
            target = "this placement" if len(placements) == 1 else f"placement {item['id']}"
            old = f", so {target} stays validated."
            if old not in device["physical"]["notes"] or not (set(PAGE_SOURCES.values()) - {TABLE}) & set(item["provenance"]["source_refs"]):
                raise RuntimeError(f"Nothing says what validates {item['id']}")
            device["physical"]["notes"] = device["physical"]["notes"].replace(old, f"; the drawing therefore does not confirm {target}, which the photographs validate.")


def build_definition(root: Path = ROOT) -> dict:
    geometry = load_json(root / GEOMETRY)
    required_sources = {CORE, MANUAL, SCHEMATIC, TABLE, SCRIPT, SELF_TEST, SWITCH_TEST, GAMEPLAY, IPDB, CONTROLLER, DRAWING_CALLOUTS, GI_UNDERSIDE, HARNESS_UNDERSIDE, REWIRED_UNDERSIDE, LIT_TOP, LIT_CLOSE, LIT_BEFORE, GALLERY, *OUTHOLE_PHOTOS, *PAGE_SOURCES.values()}
    sources = load_json(root / PROVENANCE)["sources"]
    if not required_sources <= {source["id"] for source in sources}:
        raise RuntimeError("Seawitch provenance seed is incomplete")
    if len(data.SWITCH_LABELS) != 40 or set(data.DIPS) != set(range(1, 33)):
        raise RuntimeError("Seawitch switch/DIP inventory is incomplete")
    if {row[0] for row in data.COILS} != set(range(1, 20)) or len(data.COILS) != 19:
        raise RuntimeError("Seawitch SDU inventory is incomplete")
    if len(data.DECODER_SCRS) != 4 or any(len(group) != 15 for group in data.DECODER_SCRS) or {q for group in data.DECODER_SCRS for q in group} != set(range(1, 61)):
        raise RuntimeError("Seawitch LDA decoder inventory is incomplete or duplicated")
    if len(data.LAMP_ROWS) != 57 or geometry["bounds"] != {"left": 0, "top": 0, "right": 956, "bottom": 1979}:
        raise RuntimeError("Seawitch reviewed lamp table or coordinate frame is incomplete")
    if any((address in data.LAMP_PLACES) + (address in data.BACKBOX_LAMPS) + (address in data.UNFITTED_LAMPS) != 1 for address in range(1, 64) if address % 16):
        raise RuntimeError("Seawitch lamp places do not partition the sixty SCR outputs")
    inserts = [key for keys in data.LAMP_PLACES.values() for key in keys]
    if sorted(inserts) != sorted(key for key in REGISTER["positions"] if key.startswith(("insert.", "triangle.")) or key == "button.top"):
        raise RuntimeError("Seawitch lamp places do not use every insert of the board once")
    inputs, outputs = build_inputs(), build_outputs()
    mechanisms, relationships = build_mechanisms(inputs, outputs)
    drivers = []
    rows = [("seawitch", "Seawitch", "1980", "Stern"), ("seawitcha", "Seawitch (MOD rev. 5)", "2021", "Stern / Idleman"), ("seawitchb", "Seawitch (MOD rev. 6)", "2021", "Stern / Idleman"), ("seawitchc", "Seawitch (MOD rev. 7)", "2021", "Stern / Idleman"), ("seawitchd", "Seawitch (MOD rev. 8)", "2021", "Stern / Idleman"), ("seawitche", "Seawitch (MOD rev. 9)", "2023", "Stern / slochar"), ("seawitchf", "Seawitch (MOD rev. 9.3)", "2024", "Stern / slochar"), ("seawitfp", "Seawitch (Free Play)", "1980", "Stern")]
    for identifier, description, year, manufacturer in rows:
        item = {"id": identifier, "description": description, "year": year, "manufacturer": manufacturer, "flags": 0,
                "physical_compatibility": "identical", "variant_notes": "Same GEN_STMPU200, dispst7, FLIP_SW(FLIP_L), zero extra lamp columns/custom solenoids, ST300 and input_ports_st in the pinned per-driver declarations. Production hardware family; free-play/rules ROM revisions change firmware, not a physical edition. Only production seawitch was exercised; no measurements of modified-rule scoring are claimed."}
        if identifier != "seawitch":
            item["clone_of"] = "seawitch"
        drivers.append(item)
    displays = []
    for index, start, width, label in ((0,1,7,"Player 1"),(1,9,7,"Player 2"),(2,17,7,"Player 3"),(3,25,7,"Player 4"),(4,35,2,"Credits"),(5,38,2,"Match / ball in play")):
        displays.append({"id": "display."+slug(label), "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1,
                         "physical_location": "cabinet_or_service", "spatial": na("cabinet_or_service", MANUAL, CORE, IPDB), "provenance": provenance(MANUAL, CORE, GAMEPLAY)})
    definition = {"format": "pinmame-machine-definition", "schema_version": 2,
            "machine": {"id": MACHINE_ID, "name": "Seawitch", "manufacturer": "Stern", "year": 1980, "model_number": "123", "ipdb_id": 2089, "opdb_id": "GR6kB-MDz81", "kind": "physical_pinball",
                        "playfield": {"width": data.TABLE_WIDTH, "height": data.TABLE_HEIGHT, "units": "vpx", "provenance": provenance(TABLE)}},
            "controller": {"platform": "pinmame.stern-mpu200", "hardware_generation": "0x1000000", "inversion_applied_by_emulator": True},
            "coverage": {"status": "author_ready", "missing": [], "dimensions": {
                "catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "validated", "diagnostic_enumeration": "validated", "runtime_observation": "observed", "causal_exercise": "observed", "emulator_normalization": "validated"}},
            "drivers": drivers, "inputs": inputs, "outputs": outputs, "displays": displays, "mechanisms": mechanisms, "relationships": relationships,
            "sources": sources, "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
    name_the_photographs(definition, drawing_callouts.apply_to_definition(definition, callout_seed(root), DRAWING_CALLOUTS))
    open_places = [item["id"] for item in unvalidated_placements(definition)]
    if open_places:
        raise RuntimeError(f"Nothing validates these Seawitch placements: {open_places}")
    return definition


DROP_TARGETS = [f"switch.{slug(data.SWITCH_LABELS[address - 1])}.sensor.1" for _, addresses, _ in data.BANKS.values() for address in addresses]


def callout_seed(root: Path = ROOT) -> dict:
    if sha256(root / CALLOUTS) != CALLOUTS_SHA256:
        raise RuntimeError("The Seawitch drawing callouts differ from the reviewed seed")
    return load_json(root / CALLOUTS)


def build_report(definition: dict, root: Path = ROOT) -> dict:
    geometry = load_json(root / GEOMETRY)
    seed = callout_seed(root)
    decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"])
    statuses: dict[str, int] = {}
    excluded: dict[str, int] = {}
    unplaced = []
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
    return {"format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
            "coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
            "promotion_decision": "Promoted: photographs of two original boards or the factory's location drawing validate every placement, no used playfield device is unplaced and no conflict is open.",
            "coordinate_convention": {"space": "playfield", "source_bounds": geometry["bounds"], "x": f"x/{data.TABLE_WIDTH}; 0=left, 1=right", "y": f"y/{data.TABLE_HEIGHT}; 0=rear/backglass, 1=apron/player"},
            "definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(),
            "evidence": {"table_sha256": data.TABLE_SHA256, "script_sha256": data.SCRIPT_SHA256, "vpxtool": "git:v0.33.3", "extraction_path": "external:pinmame-vpx-sources/"+data.EXTRACTION_RELATIVE, "manifest_algorithm": "tools/build_external_evidence_manifest.py; case-sensitive POSIX path order, compact canonical JSON plus LF, root manifest files excluded", "manifest_sha256": data.EXTRACTION_SHA256, "file_count": data.EXTRACTION_FILES, "total_bytes": data.EXTRACTION_BYTES, "geometry_seed": GEOMETRY.as_posix(), "geometry_seed_sha256": sha256(root / GEOMETRY), "crop_metadata": CROPS.as_posix(), "crop_metadata_sha256": sha256(root / CROPS), "runtime": RUNTIME.as_posix(), "runtime_sha256": sha256(root / RUNTIME)},
            "placement_count": sum(statuses.values()), "placement_statuses": statuses, "not_applicable_counts": dict(sorted(excluded.items())),
            "unplaced_physical_devices": unplaced, "unvalidated_placements": unvalidated_placements(definition), "open_conflicts": [item["id"] for item in unresolved_conflicts(definition)],
            "photo_register": {"seed": PHOTO_REGISTER.as_posix(), "seed_sha256": sha256(root / PHOTO_REGISTER), "limit": PHOTO_SEED["limit"], "read_by": PHOTO_SEED["read_by"], "retained_artifacts": PHOTO_SEED["retained_artifacts"],
                               "rule": "The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. "
                                       f"No check may miss by more than {PHOTO_SEED['limit']}, and a fit leaves out every control within {playfield_register.HOLD_OUT} of the position it checks. "
                                       "Controls must surround a position in one photograph that checks it, or photographs of two different boards must agree on it outside their controls.",
                               "sources": PAGE_SOURCES, "pages": REGISTER["pages"], "positions": REGISTER["positions"], "open_holes": REGISTER["open_holes"],
                               "largest_offset": max(check["offset"] for item in REGISTER["positions"].values() for check in item["checks"])},
            "callout_check": drawing_callouts.summary(seed, decisions, CALLOUTS.as_posix(), sha256(root / CALLOUTS)),
            "drop_targets": {placement: {key: decision[key] for key in ("control_offset", "callout_offset")} for placement, decision in sorted(decisions["placements"].items()) if placement in DROP_TARGETS},
            "projections": [
                {"devices": ["switch.spinning-target"], "reason": "The hole beside the spinner through which the leaf switch below the board reaches the target's wire."},
                {"devices": ["switch.out-hole", "coil.out-hole-kicker"], "reason": "The centre of the opening under the apron that the kicker arm and the switch wire share."},
                {"devices": ["coil.center-bank-target-reset", "coil.left-bank-target-reset", "coil.top-right-bank-target-reset"], "reason": "The centre of the bank's slot, where the reset bar lifts the targets."},
                {"devices": ["coil.left-slingshot", "coil.right-slingshot"], "reason": "The slot of the kicker arm."},
                {"devices": ["coil.left-flippers", "coil.right-flippers", "switch.left-flipper-winding-bypass-contacts", "switch.right-flipper-winding-bypass-contacts"], "reason": "The holes of the flipper shafts (1 lower, 2 upper)."},
                {"devices": ["gi.general-illumination"], "reason": "Bulbs in the bumper caps are placed at the bumper centres, and the bulb at the runway star button at the button's opening."},
                {"devices": ["lamp.blue-roll-over-switch-lite-top"], "reason": "The bulb hangs at the edge of the top star button's opening and is placed at the opening."},
            ],
            "table_lamp_defects": {str(address): f"the table drives the light at this insert from lamp {other}" for address, other in data.SPINNER_TABLE_BINDING.items()},
            "excluded_object_classes": [
                "Drain: the table's ball-collection kicker, on the left end of the out-hole opening",
                "ballrelease: the shooter-lane kicker the script serves the ball from, a virtual destination rather than the out-hole kicker",
                "LeftSlingShot, RightSlingShot: one wall per slingshot, where the machine has two contacts and a kicker arm",
                "sw5: the turning target, not the leaf switch below the board",
                "SLS, SLS2: triggers of the passive runway gate, which has no controller binding",
                "the members of the GI collection: render and glow helpers; the bulbs of the real string come from photographs",
            ]}


def unvalidated_placements(definition: dict) -> list[dict]:
    return [{"id": item["id"], "status": item["provenance"]["status"]} for device in [*definition["inputs"], *definition["outputs"]]
            for item in device.get("spatial", {}).get("placements", []) if item["provenance"]["status"] != "validated"]


def render_report(report: dict) -> str:
    register, check = report["photo_register"], report["callout_check"]
    positions = register["positions"]
    reached = {key: item["extrapolation"] for key, item in positions.items() if "extrapolation" in item}
    lines = [
        "# Seawitch (Stern, 1980) spatial audit", "",
        f"Coverage: **{report['coverage']['status']}**.", "",
        f"Placements: {', '.join(f'{count} {status}' for status, count in report['placement_statuses'].items())}. Cabinet, back-box, option-switch, internal and unused devices carry controlled `not_applicable` records "
        f"({', '.join(f'{count} {reason}' for reason, count in report['not_applicable_counts'].items())}).", "",
        f"The geometry source is the retained `Seawitch (Stern 1980)2.0.0.vpx`, SHA-256 `{data.TABLE_SHA256}`, playfield {data.TABLE_WIDTH} x {data.TABLE_HEIGHT} units, embedded script SHA-256 `{data.SCRIPT_SHA256}`. "
        f"Its extraction (vpxtool git:v0.33.3, {data.EXTRACTION_FILES} files, {data.EXTRACTION_BYTES} bytes) has manifest `{data.EXTRACTION_SHA256}`. "
        "A table object is rounded to six places; a position measured on the board picture to three.", "",
        "## Photographs", "",
        f"{register['rule']} [Method and reads](../../../evidence/excerpts/stern.seawitch.1980/photo-register.md)", "",
        "| Page | Source | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |",
        *(f"| `{key}` | `{register['sources'][key]}` | {page['controls'] or 'the frame itself'} | {page.get('residual_max', '-')} | {page.get('leave_one_out_max', '-')} |" for key, page in register["pages"].items()), "",
        f"The largest offset of any check is {register['largest_offset']}.", "",
        "These positions lie outside the controls of their photographs. Two different boards agree on each:", "",
        *(f"- `{key}`: the two photographs differ by {claim['disagreement']} ({playfield_register.extrapolation_figures(claim)})." for key, claim in sorted(reached.items())), "",
        "## Factory drawings", "",
        f"{check['validated']} of {check['checked']} checked placements lie within {check['limit']} of their own number on the manual's switch and solenoid drawings."
        + (" The drawings do not confirm " + ", ".join(f"`{key}`" for key in sorted(check["not_validated"])) + "; the photographs decide these." if check["not_validated"] else ""), "",
        "The eleven drop targets rest on their table objects and this check. The photographs carry each bank as a whole: the mean of its targets lies on the slot in the board.", "",
        "| Drop target | Offset under the control fit | Offset under the callout fit |", "| --- | ---: | ---: |",
        *(f"| `{key}` | {item['control_offset']} | {item['callout_offset']} |" for key, item in report["drop_targets"].items()), "",
        "## General illumination", "",
        "The register's `gi.socket-*` positions are the bulbs of the playfield string in drilled holes, in the order of the device's placements. Every hole of lamp-socket size on the board has its part:", "",
        *(f"- ({hole['x']}, {hole['y']}): {'`' + hole['position'] + '`' if 'position' in hole else hole['part']}." for hole in register["open_holes"]), "",
        "## Lamps the table binds differently", "",
        *(f"- Lamp {address}: {note}." for address, note in report["table_lamp_defects"].items()), "",
        "## Projections", "", *(f"- {', '.join(f'`{device}`' for device in item['devices'])}: {item['reason']}" for item in report["projections"]), "",
        "## Table objects left out", "", *(f"- {item}." for item in report["excluded_object_classes"]), "",
    ]
    return "\n".join(lines)


def verify_portable_evidence(root: Path = ROOT) -> None:
    metadata = load_json(root / PROVENANCE)
    drawing_excerpts = {}
    for source in metadata["sources"]:
        for excerpt in source.get("excerpts", []):
            if "image" in excerpt:
                drawing_excerpts[excerpt["id"]] = excerpt
            for field, digest_field in (("path", "sha256"), ("image", "image_sha256")):
                if field in excerpt and (not (root / excerpt[field]).is_file() or sha256(root / excerpt[field]) != excerpt[digest_field]):
                    raise RuntimeError(f"Seawitch excerpt missing or changed: {excerpt[field]}")
    crops = load_json(root / CROPS)
    if {"excerpt.seawitch." + name for name in crops} != set(drawing_excerpts):
        raise RuntimeError("Seawitch crop metadata inventory disagrees with the drawing excerpts")
    for name, crop in crops.items():
        excerpt = drawing_excerpts["excerpt.seawitch." + name]
        if any(crop[field] != excerpt[field] for field in ("image", "image_sha256", "image_derivation")) or crop["bytes"] != (root / crop["image"]).stat().st_size:
            raise RuntimeError(f"Seawitch crop metadata changed: {name}")
    digests = {source.get("original_filename"): source.get("sha256") for source in metadata["sources"]}
    for page in PHOTO_SEED["pages"].values():
        if page.get("frame") != "table" and digests.get(Path(page["path"]).name) != page["image"]["sha256"]:
            raise RuntimeError("The Seawitch photo register and the source records name different files")
    if sha256(root / RUNTIME) != metadata["runtime_sha256"]:
        raise RuntimeError("Seawitch compact runtime evidence changed")


def lamp_behaviour(run: dict) -> None:
    """The lamp facts the record takes from the retained game: loop order, stand-up lamps, spinner groups and the empty place 51."""
    lamps = [event for event in run["events"] if event["event"] == "lamp"]
    edges = {address: [(event["time_s"], event["state"]) for event in lamps if event["number"] == address] for address in range(1, 64)}
    first = lambda address, after: next(time for time, state in edges[address] if state and time >= after)
    # one attract sweep: the rear star button, then the pairs from the 5th to the unnumbered one
    wave = [first(18, 11.5)]
    for left, right in ((2, 34), (49, 50), (33, 3), (17, 19), (1, 35)):
        wave.append(first(left, wave[-1]))
        if first(right, wave[-1]) > wave[-1] + 0.07:
            raise RuntimeError("Seawitch loop lamps do not run down both sides together")
    if wave != sorted(set(wave)) or wave[-1] - wave[0] > 0.6:
        raise RuntimeError("Seawitch attract sweep does not run from the rear of the loop to the front")
    closures = {event["number"]: event["time_s"] for event in run["events"] if event["event"] == "switch" and event["state"] and event["number"] in (17, 18, 19, 20)}
    for switch, pair in {17: {55, 56}, 18: {39, 40}, 19: {23, 24}, 20: {7, 8}}.items():
        lit = {event["number"] for event in lamps if event["state"] and closures[switch] <= event["time_s"] <= closures[switch] + 0.1}
        if lit != pair:
            raise RuntimeError(f"Seawitch stand-up {switch} lights {sorted(lit)}")
    # public 8 comes on in attract mode with the X inserts, extra ball 2 and the right return lane, never with the other groups
    for time, state in edges[8]:
        if state and time < 40:
            together = {event["number"] for event in lamps if event["state"] and event["time_s"] == time}
            if not {10, 12, 14, 43} <= together or together & {26, 28, 30, 42, 44, 46, 58, 60, 62, 59, 27}:
                raise RuntimeError(f"Seawitch lamp 8 comes on with another attract group at {time}")
    # the state of the attract photograph: these lamps on, their neighbours in the other groups off
    shown, dark, on, met = {4, 8, 10, 11, 12, 14, 25, 43}, {9, 24, 26, 27, 28, 30, 40, 42, 44, 46, 56, 58, 59, 60, 62}, set(), False
    for time in sorted({event["time_s"] for event in lamps if event["time_s"] < 40}):
        for event in lamps:
            if event["time_s"] == time:
                (on.add if event["state"] else on.discard)(event["number"])
        met = met or (time > 11 and shown <= on and not dark & on)
    if not met:
        raise RuntimeError("Seawitch attract mode never reaches the photographed lamp state")
    play = [edge for edge in edges[51] if edge[0] > 11]
    if len(play) != 2 or any(edge not in edges[address] for edge in play for address in data.LOOP_LAMPS):
        raise RuntimeError("Seawitch public 51 does not follow the loop block")


def verify_evidence(root: Path = ROOT) -> None:
    verify_portable_evidence(root)
    names = ("PINMAME_VPX_SOURCES_ROOT", "PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")
    if any(not os.environ.get(n) for n in names):
        raise RuntimeError("All Seawitch evidence roots must be configured for --verify-evidence")
    vpx, manuals, review = (Path(os.environ[n]) for n in names)
    extraction = vpx / data.EXTRACTION_RELATIVE
    digest = check_manifest(extraction, "seawitch")
    manifest = build_manifest(extraction, "seawitch")
    if (digest, len(manifest["files"]), sum(i["size"] for i in manifest["files"])) != (data.EXTRACTION_SHA256, data.EXTRACTION_FILES, data.EXTRACTION_BYTES):
        raise RuntimeError("Seawitch extraction identity changed")
    if sha256(vpx / data.TABLE_RELATIVE) != data.TABLE_SHA256 or sha256(extraction / "script.vbs") != data.SCRIPT_SHA256:
        raise RuntimeError("Seawitch retained table/script changed")
    for row in load_json(root / PROVENANCE)["external_manual_files"]:
        if sha256(manuals / "by-machine" / MACHINE_ID / row["filename"]) != row["sha256"]:
            raise RuntimeError(f"Seawitch manual/photo changed: {row['filename']}")
    photographs = manuals / "by-machine" / MACHINE_ID / PHOTO_DIRECTORY
    if check_manifest(photographs, "seawitch") != PHOTO_MANIFEST_SHA256:
        raise RuntimeError("Seawitch forum photographs changed")
    for source in load_json(root / PROVENANCE)["sources"]:
        if source.get("original_filename", "").startswith("pinside_forum_") and sha256(photographs / source["original_filename"]) != source["sha256"]:
            raise RuntimeError(f"Seawitch photograph changed: {source['original_filename']}")
    if check_manifest(review / READS_DIRECTORY, "seawitch") != PHOTO_SEED["retained_artifacts"]["manifest_sha256"]:
        raise RuntimeError("Seawitch photograph reads changed")
    if sha256(extraction / "images/Playfield.png") != PHOTO_SEED["pages"]["board-picture"]["image"]["sha256"]:
        raise RuntimeError("Seawitch board picture changed")
    drawing_callouts.verify_retained(callout_seed(root), root, manuals, review)
    lamp_behaviour(load_json(review / MACHINE_ID / "harness/gameplay/run.json"))
    native_path = review / MACHINE_ID / "native-and-rom-identity.json"
    if sha256(native_path) != load_json(root / PROVENANCE)["native_identity_sha256"]:
        raise RuntimeError("Seawitch native/ROM build identity record changed")
    native = load_json(native_path)
    if native["revision"] != data.PINMAME_REVISION or native["source_status"] or native["library_sha256"] != data.LIBRARY_SHA256 or native["rom_archive"]["sha256"] != data.ROM_SHA256:
        raise RuntimeError("Seawitch native/ROM identity disagrees with pinned evidence")
    library = review.parent / "builds/seawitch-pinned/Release/pinmame64.dll"
    if sha256(library) != data.LIBRARY_SHA256:
        raise RuntimeError("Seawitch retained native binary changed")
    from summarize_seawitch_runtime import build
    if canonical_bytes(build(review / MACHINE_ID / "harness")) != (root / RUNTIME).read_bytes():
        raise RuntimeError("Seawitch raw runtime evidence disagrees with the compact evidence")
    geometry = load_json(root / GEOMETRY)
    for name, obj in geometry["objects"].items():
        raw = load_json(extraction / obj["file"])
        value = raw.get(obj["type"], raw)
        from pinmame_game_defs.spatial import _item_point
        x, y, _ = _item_point(obj["type"], value)
        if (x, y) != (obj["x"], obj["y"]):
            raise RuntimeError(f"Seawitch coordinate drift: {name}")
        if obj["type"] == "Light" and (value["is_bulb_light"] or value["show_bulb_mesh"]):
            raise RuntimeError(f"Seawitch overlay classification drift: {name}")
    print("Seawitch retained files, complete extraction, coordinates and runtime match pinned evidence.")


def products(root: Path = ROOT) -> dict[Path, bytes]:
    verify_portable_evidence(root)
    definition = build_definition(root)
    errors = validate_machine(definition, root)
    if errors:
        raise RuntimeError("Invalid Seawitch contribution: " + "; ".join(errors))
    report = build_report(definition, root)
    return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition),
            KNOWLEDGE: (root / KNOWLEDGE_SEED).read_bytes(), REPORT: canonical_bytes(report), REPORT_MD: render_report(report).encode("utf-8")}


def check(root: Path = ROOT) -> None:
    if (root / PARTIAL).exists():
        raise RuntimeError("A partial Seawitch definition is present beside the author-ready one")
    for path, payload in products(root).items():
        if not (root / path).is_file() or (root / path).read_bytes() != payload:
            raise RuntimeError(f"Seawitch deterministic artifact missing or drifted: {path}")
    print("Seawitch definition, seed, knowledge, excerpts and spatial reports match the deterministic curator.")


def generate(root: Path = ROOT) -> None:
    for path, payload in products(root).items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(payload)
    (root / PARTIAL).unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--regenerate", action="store_true")
    mode.add_argument("--verify-evidence", action="store_true")
    args = parser.parse_args()
    if args.check:
        check()
    elif args.verify_evidence:
        verify_evidence()
    else:
        generate()


if __name__ == "__main__":
    main()

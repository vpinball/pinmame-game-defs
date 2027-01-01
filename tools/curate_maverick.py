"""Deterministically curate Data East Maverick The Movie (1994), Data East/Sega 3b, from reviewed evidence.

The complete printed regions in evidence/excerpts are the tabular input; the ROM's own service-test
readings are pinned in tools/seeds and evidence/runtime; maverick_places.json holds recomputable
observed geometry, and the callout seed holds the factory location drawings' transcribed callouts.
No external evidence is needed to regenerate. Optional evidence roots are verified fail-closed when
provided. A partial cannot overwrite an author-ready record.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.conflicts import unresolved_conflicts
import drawing_callouts
import maverick_play_runs as play_runs
from build_external_evidence_manifest import check_manifest
from pinmame_flipper_column import (
    flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes,
    VPM_DE_LIBRARY_SOURCE, VPM_DE_LIBRARY_URI, VPM_DE_SHA256,
)

ROOT = Path(__file__).resolve().parents[1]
KEY = "data-east.maverick.1994"
SLUG = "maverick-1994"
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
MANUAL = "manual.maverick.with-schematics"
CORE = "pinmame.maverick.core"
SCRIPT = "vpx-script.maverick.vpw-1-3"
TABLE = "vpx-table.maverick.vpw-1-3"
EXTRACTION = "vpx-extraction.maverick.vpw-1-3"
RUNTIME = "runtime.maverick.mav-402"
GEOMETRY = "geometry.maverick.vpw-1-3"
CALLOUTS = "drawing-callouts.maverick"
PLAY = "runtime.maverick.play-runs"
PHOTOS = "photographs.maverick.rear-left"
PHOTOS_DIRECTORY = "photos-2026-12-29"
PHOTOS_SHA = "a8129850b6447085e6a4327243fe7b6375094fd924786527939028a859d4b0ee"
DEFINITION_PATH = ROOT / f"machines/partial/data-east/{SLUG}.json"
SEED_PATH = ROOT / f"tools/seeds/data-east/{SLUG}.json"
READINGS_PATH = ROOT / f"tools/seeds/data-east/{SLUG}-runtime-readings.json"
CALLOUT_SEED = ROOT / f"tools/seeds/data-east/{SLUG}-callouts.json"
RUNTIME_PATH = ROOT / "evidence/runtime/data-east/maverick-mav_402-service-tests.json"
KNOWLEDGE_PATH = ROOT / f"knowledge/data-east/{SLUG}.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/data-east/{SLUG}.json"
PLACES_PATH = ROOT / "tools/maverick_places.json"
EXCERPTS = ROOT / "evidence/excerpts" / KEY
MISSING = ["spatial_placement"]
MANUAL_NAME = "Data_East_1994_Maverick_The_Movie_Game_Manual_with_paginated_schematics_OCR_searchable.pdf"
ACQUIRED = "2026-12-23T08:16:21Z"
MANUALS = {MANUAL_NAME: "427ff90b5c865d2feefac0261ccd39f3972c48d23e2f2055d062ee1672a50675"}
UNUSED_SWITCHES = {9, 10, 48}
CABINET_SWITCHES = {1, 2, 3, 4, 5, 6, 7, 8, 63, 64}
OPTO_SWITCHES = {45, 46, 56}
UNUSED_LAMPS = {13, 36}
CABINET_LAMPS = {63, 64}
SWITCH_LABELS = (
    "Plumb Bob Tilt|4th Coin Slot|Start Button|Right Coin Slot|Center Coin Slot|Left Coin Slot|Slam Tilt|"
    "Extra Ball Buy-in Button|Unused 9|Unused 10|Trough Ball 1 Left|Trough Ball 2|Trough Ball 3|Trough Ball 4 Right|"
    "Trough Ball 5 Release|Shooter Lane|Lower 5-Bank Drop Target 10 of Spades|Lower 5-Bank Drop Target Jack of Spades|"
    "Lower 5-Bank Drop Target Queen of Spades|Lower 5-Bank Drop Target King of Spades|"
    "Lower 5-Bank Drop Target Ace of Spades|Center 3-Bank Drop Target 8 of Clubs|Center 3-Bank Drop Target 8 of Diamonds|"
    "Center 3-Bank Drop Target 8 of Hearts|Upper 5-Bank Drop Target 3 of Spades|Upper 5-Bank Drop Target 4 of Spades|"
    "Upper 5-Bank Drop Target 5 of Diamonds|Upper 5-Bank Drop Target 6 of Spades|Upper 5-Bank Drop Target 7 of Spades|"
    "Captive Ball Stand-up Target|Vertical Up-Kicker|Ramp Exit Gate|Right 4-Bank Drop Target 9 of Spades|"
    "Right 4-Bank Drop Target 9 of Diamonds|Right 4-Bank Drop Target 9 of Clubs|Right 4-Bank Drop Target 9 of Hearts|"
    "Top Lane 1 Club|Top Lane 2 Diamond|Top Lane 3 Spade|Top Lane 4 Heart|Left Turbo Bumper|Center Turbo Bumper|"
    "Right Turbo Bumper|Right Ramp Entrance Gate|Paddle Wheel Front Lock Opto|Paddle Wheel Back Lock Opto|"
    "Right Return Lane|Unused 48|Right Outlane|Ramp Left Stand-up Target|Right Slingshot|Skill Launch Ball Position|"
    "Skill Shot 1|Skill Shot 2|Skill Shot 3|Paddle Wheel Entrance Opto|Left Outlane|Ramp Right Stand-up Target|"
    "Left Slingshot|Right Orbit Rollover|Left Orbit Rollunder|Left Return Lane|Left Flipper Button Matrix Copy|"
    "Right Flipper Button Matrix Copy"
).split("|")
LAMP_LABELS = (
    "Bank Heist Captive Ball|2 of Hearts|3 of Hearts|4 of Hearts|5 of Hearts|6 of Hearts|Jack of Spades 21|Raise Fold|"
    "Shoot Again|Lock 3|Special|Right Ramp Jackpot|Unused Lamp 13|Left Spot Card|Right Spot Card|1 Pair|21 When Lit|"
    "Poker Championship|Lock 2|Coop's Cash|Lauren Belle|Bank Heist Chip|Angel's Revenge|Stage Coach|Left Turbo Bumper|"
    "Center Turbo Bumper|Right Turbo Bumper|Lock 1|5 Million 1 Left|5 Million 2|5 Million 3|5 Million 4 Right|"
    "Skill Shot 1 Bottom|Skill Shot 2 Middle|Skill Shot 3 Top|Unused Lamp 36|10 of Clubs and Diamonds|Extra Ball|"
    "Right Orbit Dollar 4|Ramp Dollar 3|Top Lane 1 Club|Top Lane 2 Diamond|Top Lane 3 Spade|Top Lane 4 Heart|"
    "Ace of Spades|10 of Spades and Hearts|VUK Dollar 2|Left Orbit Dollar 1|Ramp Joker 1 Bottom|Ramp Joker 2 Middle|"
    "Ramp Joker 3 Top|Right Ramp Stage Coach|7 of Clubs|7 of Diamonds|6 of Clubs and Diamonds|7 of Hearts|4 of a Kind|"
    "3 of a Kind|Straight|Royal Flush|2 of Diamonds|2 of Clubs|Extra Ball Button|Start Button"
).split("|")
# Number, label and kind of every fitted driver; flashers 25-32 are the PPB's right-side loads 1R-8R.
COILS = {
    1: ("Trough Lockout", "coil"), 2: ("Ball Release to Shooter Lane", "coil"), 3: ("Skill Shot Launcher", "coil"),
    4: ("Upper 5-Bank Autodrop", "coil"), 5: ("Upper 5-Bank Reset", "coil"), 6: ("Center 3-Bank Reset", "coil"),
    7: ("Right 4-Bank Reset", "coil"), 8: ("Knocker", "coil"), 9: ("Ramp Diverter", "coil"),
    10: ("Left Right A-B Relay", "relay"), 11: ("General Illumination Relay", "gi"),
    12: ("Riverboat Lock Post", "coil"), 13: ("Lower 5-Bank Reset", "coil"), 14: ("Vertical Up-Kicker", "coil"),
    15: ("Paddle Wheel Ball Deflector", "coil"), 16: ("Paddle Wheel Motor", "motor"),
    17: ("Left Turbo Bumper", "coil"), 18: ("Center Turbo Bumper", "coil"), 19: ("Right Turbo Bumper", "coil"),
    20: ("Left Slingshot", "coil"), 21: ("Right Slingshot", "coil"), 22: ("Laser Kick Kickback", "coil"),
    25: ("Flasher 1R Skill Shot", "flasher"), 26: ("Flasher 2R Jokers", "flasher"), 27: ("Flasher 3R Turbo Bumpers", "flasher"),
    28: ("Flasher 4R Paddle Wheel", "flasher"), 29: ("Flasher 5R Lower Left 5-Bank", "flasher"),
    30: ("Flasher 6R Right Drop Targets", "flasher"), 31: ("Flasher 7R Center 3-Bank", "flasher"),
    32: ("Flasher 8R Left Side", "flasher"),
}
# PPB pins of drives 1-8 as the cabinet, backbox and playfield harness diagrams (PDF 74, 75, 76) number them, key on pin 4.
# The driver table (PDF 39) and PDF 40 instead number J2 and J9 1-8 like the coils. 3L leaves through J8.
J2_PINS = {1: 10, 2: 9, 4: 7, 5: 6, 6: 5, 7: 3, 8: 2}
J9_PINS = {n: n - 20 for n in range(25, 33)}
# Driver-table cells the game's own coil wiring diagrams (PDF 40 and 76) contradict, as those diagrams draw them.
DIAGRAM_WIRING = {
    5: {"board": "CPU", "driver_transistor": "Q42", "power_wire": "BRN", "power_connection": "PPB J 6-1, 2"},
    6: {"board": "CPU", "driver_transistor": "Q41", "power_wire": "BRN", "power_connection": "PPB J 6-1, 2"},
    10: {"control_connection": "CPU CN 12-2", "power_wire": "RED/WHT", "power_connection": "PS CN 3-5"},
    22: {"control_connection": "PPB J 8-12", "power_connection": "PPB J 7-3"},
}
# PDF 77 names the six special solenoids SP1-SP6; PDF 82 gives the CN3 pin of each PIA 11B port B bit.
SPECIAL_NAMES = {17: "SP4", 18: "SP2", 19: "SP1", 20: "SP3", 21: "SP5", 22: "SP6"}
CN3_PINS = {37: 9, 38: 8, 39: 7, 40: 5, 41: 4, 42: 3, 43: 2, 44: 1}
# The ROM prints the control wire before the power wire on these two COIL TEST entries.
CONTROL_WIRE_FIRST = {14, 22}
VARIANT_NOTE = ("All six drivers share init_mav / GEN_DEDMD64 / de_192x64DMD / FLIP6364 / SNDBRD_DE2S / S11_PRINTERLINE and the sound ROMs "
                "mavu7, mavu17 and mavu21; they differ in the CPU and display ROMs. ")
DRIVER_ROWS = (
    ("mav_402", "Maverick, The Movie (4.04, Display 4.02)", "Sega", "CPU 4.04 with display 4.02."),
    ("mav_401", "Maverick, The Movie (4.04, Display 4.01)", "Sega", "The root's CPU 4.04 with display 4.01."),
    ("mav_404g", "Maverick, The Movie (4.04 German, Display 4.00)", "Sega", "German CPU 4.04 with display 4.00."),
    ("mav_400", "Maverick, The Movie (4.00)", "Sega", "CPU and display 4.00."),
    ("mav_200", "Maverick, The Movie (2.00)", "Sega", "CPU and display 2.00. This release was not run; it falls between 1.00 and 4.00, which use the same hardware."),
    ("mav_100", "Maverick, The Movie (1.00)", "Data East", "CPU and display 1.00. Run in the harness: it draws a 192x64 display dated OCTOBER 5, 1994, and its COIL TEST names and fires 1L-8R and 09 at the root's addresses. PinMAME's comment that a prototype had a widebody playfield and a 128x32 display therefore does not describe this release."),
)
MERGED = "[merged with row above]"
# Harness runs as the notes name them, in the order the notes list them.
RUN_NAMES = {"coil-test-a": "the coil test", "coil-test-b": "the coil test", "cycling": "the cycling test",
             "ball-search": "the ball search", "release-100-coil-test": "release 1.00's coil test"}
PLAY_FACTS = load_json(play_runs.SEED)
CALLOUT_DATA = load_json(CALLOUT_SEED)
# Addresses the earlier record of this machine also exposed in the pinmame.coil namespace.
COIL_ALIASES = {*range(1, 10), *range(11, 23), *range(25, 33), 34, 46, 48}

GATE = PLAY_FACTS["ramp_gate"]["gate"]
# The rule the ROM applies to all four banks, and what the run with three banks showed.
BANK_RULE = (" The 4.04 ROM raises every bank that has a target down when it deals a new poker hand and when a ball starts, and tries up to three times. "
             "A completed bank that does not finish the hand stays down; in multiball a completed bank rises at once.")
BANK_RESET_NOTE = " In play it fires when a new poker hand is dealt, when a ball starts and, in multiball, as soon as the bank is completed."


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def prov(*refs, status="validated"): return {"status": status, "source_refs": list(dict.fromkeys(refs))}
def na(reason, *refs): return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}
def slug(text): return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
def clause(text): return text.rstrip(".")
# The numeric aliases the migrated game file declared; lamp numbers 125-132 there name the flashers 25-32.
LEGACY = {kind: {int(item["id"]) for item in load_json(ROOT / "games/maverick.json")[field]}
          for kind, field in (("switch", "switches"), ("solenoid", "coils"), ("lamp", "lamps"))}


def aliases(group, n, manual=None):
    result = [{"namespace": f"pinmame.{group}", "value": str(n)}] + ([{"namespace": "pinmame.coil", "value": str(n)}] if n in COIL_ALIASES and group == "solenoid" else []) + ([] if manual is None else [{"namespace": "manual.address", "value": manual}])
    if n in LEGACY[group]:
        kind = "coil" if group == "solenoid" else group
        result += [{"namespace": f"vpe-legacy.{kind}", "value": value} for value in dict.fromkeys((str(n), f"{n:02d}", f"{n:03d}"))]
    if group == "solenoid" and n + 100 in LEGACY["lamp"]:
        result += [{"namespace": namespace, "value": str(n + 100)} for namespace in ("pinmame.lamp", "vpe-legacy.lamp")]
    return result


def only_fired_in(n):
    """The sentence naming the service runs that drove output ``n``; the play runs are described separately."""
    runs = load_json(RUNTIME_PATH)["runtime"]["observations"]["runs"]
    fired = {name for name, run in runs.items() if n in run["solenoid_addresses_seen"]}
    if not fired or fired - set(RUN_NAMES):
        raise ValueError(f"output {n} fired outside the service tests and the ball search: {sorted(fired)}")
    names = list(dict.fromkeys(text for name, text in RUN_NAMES.items() if name in fired))
    return f" Of the service runs {', '.join(names[:-1])} and {names[-1]} fired it."


def table(filename, header):
    """The rows of the one markdown table in an excerpt whose header line is exactly ``header``."""
    lines = (EXCERPTS / filename).read_text(encoding="utf-8").splitlines()
    if lines.count(header) != 1:
        raise ValueError(f"expected one table {header!r} in {filename}")
    start = lines.index(header) + 2
    result = []
    for line in lines[start:]:
        if not line.startswith("| "):
            break
        result.append([x.strip() for x in line.strip().strip("|").split("|")])
    width = header.count("|") - 1
    if any(len(r) != width for r in result):
        raise ValueError(f"ragged table {header!r} in {filename}")
    return result


RENDERS = "Curator; direct visual verification of retained native-resolution renders"


def checked_excerpt(filename, locator, transcribed_by=RENDERS):
    path = EXCERPTS / filename
    return {"id": slug(path.stem), "locator": locator, "path": path.relative_to(ROOT).as_posix(),
            "sha256": sha(path), "method": "manual",
            "transcribed_by": transcribed_by, "reviewed": True}


def readings():
    """The ROM's own ACTIVE SWITCH, SINGLE LAMP and COIL TEST texts, pinned to frame digests in the readings seed."""
    found = {}
    for item in load_json(READINGS_PATH)["readings"]:
        if item["group"] in ("switch", "lamp", "solenoid"):
            found.setdefault((item["group"], item["address"]), item)
    return found


def spatial(key, identifier, role, places, *refs):
    hits = places["placements"].get(key, [])
    if not hits:
        return None
    sources = refs or (TABLE, SCRIPT, GEOMETRY)
    return {"status": "observed", "placements": [
        {"id": f"{identifier}.{role}.{i}", "role": role, "space": "playfield", "x": h["x"], "y": h["y"],
         "provenance": prov(*sources, status="observed")} for i, h in enumerate(hits, 1)]}


def add_measurements(device, key, role):
    """Append the sockets and sensors only the factory drawing locates, measured through its page fit."""
    names = [m for m in CALLOUT_DATA["measurements"] if m.startswith(f"{device['id']}.{role}.")]
    for name in sorted(names):
        x, y = drawing_callouts.measured(CALLOUT_DATA, name)
        device.setdefault("spatial", {"status": "observed", "placements": []})["placements"].append(
            {"id": name, "role": role, "space": "playfield", "x": x, "y": y, "provenance": prov(MANUAL, CALLOUTS, status="observed")})
    if names:
        device["physical"]["notes"] += f" {len(names)} of its placements {'is' if len(names) == 1 else 'are'} measured on the manual's location drawing, where the table has no usable object." if len(device["spatial"]["placements"]) > len(names) else " Its placement is measured on the manual's location drawing, where the table has no usable object."


def switch_type(n):
    return "tilt" if n in (1, 7) else "button" if n in (3, 8) else "other"


def coil_rows():
    rows = table("coils.md", "| Coil No. | Coil or Flashlamp Description | Drive Transistor (D.T.) | On Which Board? | D.T. Control Line | D.T. Control Line Connect | Power Line | Power Line Connection | Power Description | Coil or Flash Type |")
    resolved, previous = {}, None
    for row in rows:
        row = [previous[i] if cell == MERGED else cell for i, cell in enumerate(row)]
        resolved[row[0]] = previous = row
    return resolved


def build():
    switch_list = {int(r[0]): r for r in table("switches.md", "| Number | Description as printed | Part No. |")}
    switch_chart = {int(r[0]): r[3] for r in table("switches.md", "| Cell | Column | Row | Cell text as printed |")}
    lamp_chart = {int(r[0]): r[3] for r in table("lamps.md", "| Number | Column | Row | Cell text as printed |")}
    lamp_list = {int(r[0]): r[1] for r in table("lamps.md", "| Number | Description as printed |")}
    coils = coil_rows()
    sw_drive = [tuple(r[1:]) for r in table("switches.md", "| Column (Drive) | Transistor | Wire | Connector |")]
    sw_return = [tuple(r[1:]) for r in table("switches.md", "| Row (Return) | Wire | Connector |")]
    lamp_drive = [tuple(r[1:]) for r in table("lamps.md", "| Column | Transistor | Wire | Connector |")]
    lamp_return = [tuple(r[1:]) for r in table("lamps.md", "| Row | Transistor | Wire | Connector |")]
    if any(len(x) != 8 for x in (sw_drive, sw_return, lamp_drive, lamp_return)):
        raise ValueError("incomplete Maverick printed matrix headings")
    for name, grid in (("switch list", switch_list), ("switch chart", switch_chart), ("lamp chart", lamp_chart), ("lamp list", lamp_list)):
        if set(grid) != set(range(1, 65)):
            raise ValueError(f"incomplete Maverick printed {name}")
    if set(coils) != {f"{n}{s}" for n in range(1, 9) for s in "LR"} | {f"{n:02d}" for n in range(9, 23)}:
        raise ValueError("incomplete Maverick printed driver table")
    if len(SWITCH_LABELS) != 64 or len(LAMP_LABELS) != 64:
        raise ValueError("incomplete Maverick semantic inventory")
    rom = readings()
    places = load_json(PLACES_PATH)
    inputs, outputs = [], []

    for n in range(1, 65):
        number, description, part_cell = switch_list[n]
        label = SWITCH_LABELS[n - 1]
        identifier = "switch." + slug(label)
        col, row = (n - 1) // 8, (n - 1) % 8
        unused = n in UNUSED_SWITCHES
        part = part_cell if re.fullmatch(r"\d{3}-\d{4}-\d{2}", part_cell) else None
        reading = rom.get(("switch", n))
        notes = f"Switch matrix chart: {clause(switch_chart[n])}. Switch list: {clause(description)}; part {part_cell}."
        if reading:
            notes += f" The ROM's ACTIVE SWITCH TEST prints {reading['name']}, {reading['drive_wire']} {reading['return_wire']} {reading['number']}."
        notes += {
            15: " The release position at the right end of the trough, part 180-5118-00 where positions 11-14 carry 180-5119-00. The ROM calls it 6-BALL TROUGH #5 (VUK); output 2 feeds the ball to the shooter lane. Its placement is a projection onto the table's ball release kicker, which its script reads as 15; the location drawing covers the switch with a leaderless balloon and confirms nothing.",
            16: " The plunger lane rollover; a ball must also reach the skill launch position 52 before output 3 fires.",
            30: " The stand-up behind the captive ball under the riverboat, hidden by the upper bank's center three targets until they drop.",
            31: " The saucer at the upper left; output 14 lifts the ball. The manual's rules use it for Raise or Fold and for '21'.",
            32: " The gate at the end of the ramp, by the back panel.",
            44: " The gate at the ramp entrance; in the harness each closure flashed output 26.",
            47: " The rollover the drawing puts in the right return lane.",
            49: " The location drawing prints balloon 48 at this rollover, but the chart, the list and the ROM all print 48 Not Used and 49 Right Outlane.",
            52: " The ball position in front of the skill launch coil: \"Right Ramp Kick Big Bottom\" in the list, SKILL SHOT #1 (BOTTOM) in the ROM. In the harness a ball here fired output 3.",
            53: " SKILL SHOT #2 in the ROM, whose #1 is the launch position 52; the manual's lamps and overview number this one 1.",
            54: " SKILL SHOT #3 in the ROM, 2 in the manual.", 55: " SKILL SHOT #4 (TOP) in the ROM, 3 in the manual.",
            57: " In front of the Laser Kick under the arch; with 21 lit it fires output 22.",
            60: " In the harness a closure turned on 15, which lowers the paddle wheel ball deflector.",
            61: " In the harness the next closure here released 15, so the deflector rises again.",
        }.get(n, "")
        if 11 <= n <= 14:
            notes += " A ball rest in the trough under the metal arch, from 11 (left) to 14 (right), where lock-out 1 releases the ball toward 15. The table models the trough as a ball stack with no switch object, and the location drawing covers the switch with its balloon, so no position is asserted."
        if 17 <= n <= 29 or 33 <= n <= 36:
            notes += " Closed while its target is down."
        if n in (1, 3, 8):
            notes += " The cabinet diagram (PDF 74) draws this switch on drive GRN/GRY (CN8-9); the matrix chart, the switch list and the ROM put it on column 1, GRN-BRN (CN8-1), which the record follows."
        if n in OPTO_SWITCHES:
            notes += " An opto pair, transmitter 520-5102-00 and receiver 520-5103-00, whose receiver board is an open switch while the light falls on it and a closed switch while the beam is blocked (PDF 98)." + {
                45: " The ROM names it BOAT LOCK #1 (BOTTOM).", 46: " The ROM names it BOAT LOCK #2 (TOP).", 56: " It sees the ball enter the paddle wheel."}[n]
            notes += " In the harness the ROM's ACTIVE SWITCH TEST lists it only while the public level is 1, so public 1 is a ball in the beam."
        if n in (63, 64):
            notes += f" FLIP6364 copies {'84' if n == 63 else '82'} into this matrix address on every update, so drive that flipper-column button, not {n}; a direct write to {n} reads back 0 and the ROM shows NONE."
            notes += " The switch list routes the right cabinet button through the solid state flipper board to both the lower and the upper right flipper." if n == 64 else ""
        if n in (2, 4, 5, 6):
            notes += " A coin-door switch not drawn on the playfield."
        item = {"id": identifier, "label": label, "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": n},
                "aliases": aliases("switch", n, str(n)), "availability": "unused" if unused else "used",
                "provenance": prov(MANUAL, CORE, RUNTIME, *([] if unused or n in CABINET_SWITCHES - {1} else [SCRIPT])),
                "physical": {"notes": notes},
                "wiring": {"board": "CPU", "driver_transistor": sw_drive[col][0], "drive_wire": sw_drive[col][1],
                           "drive_connection": sw_drive[col][2], "return_wire": sw_return[row][0], "return_connection": sw_return[row][1]}}
        if not unused:
            item["normally_closed"] = False
            item["physical"]["switch_type"] = "opto" if n in OPTO_SWITCHES else switch_type(n)
            if part:
                item["physical"]["part_number"] = part
        if n in (63, 64):
            item["roles"] = [f"flipper.lower.{'left' if n == 63 else 'right'}.matrix-copy"]
        if unused:
            item["spatial"] = na("unused", MANUAL, RUNTIME)
        elif n in CABINET_SWITCHES:
            item["spatial"] = na("cabinet_or_service", MANUAL, CORE)
        elif (s := spatial(f"switch.{n}", identifier, "sensor", places)):
            item["spatial"] = s
        inputs.append(item)

    for n, label in ((-7, "Black Begin Test / Step Button"), (-6, "Green Forward/Reverse Button")):
        inputs.append({
            "id": f"switch.service-{'enter' if n == -7 else 'select'}", "label": label, "kind": "switch",
            "binding": {"group": "pinmame.input.switch", "device": n}, "aliases": aliases("switch", n),
            "availability": "used", "pulse": n == -7, "normally_closed": n == -6,
            "physical": {"switch_type": "button", "location": "inside coin door",
                         "notes": ("The manual's diagnostics steps tests with the STEP push-button switch; Black is DE_SWADVANCE -7. In the harness each Black press stepped to the next test title." if n == -7 else
                                   "The manual's FORWARD/REVERSE push-button switch (up = forward). des11 uses DE_COMPORTS, whose Green input toggles (COREPORT_BITTOG); de.vbs also toggles -6 on each key press. The harness held -6 at 1, which is REVERSE, the position in which Black opens the diagnostics. "
                                   "The cabinet diagram (PDF page 74) draws every contact open and does not say in which position this one closes. CPU sheet 1 (PDF page 81, printed 77) pulls CN14-4 up and gates it "
                                   "with the interrupt through an LS02, so the PIA's CB1 changes at every interrupt only while the contact is closed. s11.c changes CB1 at every interrupt only for "
                                   "public 0. So the contact is closed in FORWARD (up, public 0) and open in REVERSE (down, public 1).")},
            "provenance": prov(MANUAL, CORE, RUNTIME, VPM_DE_LIBRARY_SOURCE),
            "spatial": na("cabinet_or_service", MANUAL),
        })
    inputs.extend(flipper_column_inputs(
        flip_swno=(63, 64), flip_swno_text="FLIP6364 = FLIP_SWNO(63,64)", core_refs=(CORE,),
        button_refs=(SCRIPT, VPM_DE_LIBRARY_SOURCE, RUNTIME),
        button_notes={side: f"The table's key handler calls de.vbs vpmKeyDown, whose swL{'L' if side == 'left' else 'R'}Flip is {84 if side == 'left' else 82}; the harness read back {63 if side == 'left' else 64} = 1 only while {84 if side == 'left' else 82} was held, and the ROM's ACTIVE SWITCH TEST then names {'LEFT' if side == 'left' else 'RIGHT'} END OF STROKE #{63 if side == 'left' else 64}, the manual's {'Lower Left Flipper Cabinet' if side == 'left' else 'Lower & Upper Right Flipper Cabinet'} switch. " + ("The left cabinet button switches the lower left flipper on the solid state flipper board." if side == "left" else "The right cabinet button switches both the lower right and the upper right flipper on the solid state flipper board.") for side in ("left", "right")},
        unused_notes=vpm_staged_flipper_notes(library="DE.VBS"), unused_note_refs=(VPM_DE_LIBRARY_SOURCE,)))
    for item in inputs:
        if item["binding"]["device"] in (82, 84):
            item["normally_closed"] = False
            item["provenance"]["source_refs"].append(MANUAL)
            left = item["binding"]["device"] == 84
            item["physical"]["part_number"] = "180-5122-01" if left else "180-5048-00"
            item["physical"]["notes"] += (
                (" The normally open cabinet switch, part 180-5122-01 (Flipper Switch, Left; PDF 43), closes the solid state flipper board's BLU/GRY input to ground (BLK)."
                 if left else
                 " The normally open cabinet switch, part 180-5048-00 (Flipper Switch, Right (Top/Bottom); PDF 43), closes two inputs of the solid state flipper board to ground (BLK): BLU/VIO for the lower right and GRY/VIO for the upper right flipper.")
                + f" That contact is not in the switch matrix (PDF 74, 94 and 95). The board's transistor {'Q7' if left else 'Q5'} feeds the button state back to the matrix, from drive GRN-GRY (CPU CN8-9) to the return of address {63 if left else 64}, which is where the ROM reads it. The switch list prints another part, 180-5124-00, for that matrix address."
                + ("" if left else " For the upper right flipper the Flipper Solenoids table (PDF 39) prints a further return, WHT-GRY from SSFB CN1-10 to CPU CN10-2; the switch chart puts WHT-GRY on CN10-1 and WHT-VIO on CN10-2, and the board diagram (PDF 95) drives CN1-10 from a third transistor, Q13. The chart, the switch list and the ROM have one matrix address for the right button, 64."))
    inputs.append({"id": "dip.cpu-jumper-j8", "label": "CPU Jumper J8", "kind": "dip_switch",
                   "binding": {"group": "pinmame.input.dip", "device": 0}, "aliases": [], "availability": "used",
                   "physical": {"notes": "s11.c pia2a_r returns core_getDip(0)<<7, PIA 11B PA7, under the comment Jumper W7. This manual's CPU schematic (PDF 82) draws that input pulled up through 4.7K with a dashed jumper J8 to ground. The CPU Jumper Table (PDF 2) lists Maverick as game 25 on CPU version 3 and installs J8 on the boards of games 14-25, so PA7 is grounded on the machine and the public input is 0, PinMAME's default. The bit selects nothing: the CPU ROMs of 1.00, 4.00, 4.04 and German 4.04 set the whole port up as an output, and none of their four reads of it tests this bit. The ROM of 2.00 was not at hand. DE_COMPORTS declares no country setting for it. Leave the bit at 0."},
                   "provenance": prov(CORE, MANUAL, PLAY), "spatial": na("dip_switch", CORE)})

    for n in range(1, 65):
        manual_number = f"{n}L" if n <= 8 else f"{n - 24}R" if 25 <= n <= 32 else f"{n:02d}"
        printed = coils.get(manual_number)
        reading = rom.get(("solenoid", n))
        if n in COILS:
            label, kind = COILS[n]
            identifier = f"{kind}." + slug(label)
            notes = f"Driver table {manual_number}: {clause(printed[1])}; {printed[8]}, {printed[9]}."
            if reading:
                notes += f" The ROM's COIL TEST prints {reading['number']} {reading['name']} with the wires {' '.join(reading[k] for k in (('control_wire', 'power_wire') if n in CONTROL_WIRE_FIRST else ('power_wire', 'control_wire')))} and fires this address alone."
            physical = {"notes": notes}
            if kind == "coil" and re.fullmatch(r"\d{2}-\d{3,4}", printed[9]):
                physical["part_number"] = printed[9]
                physical["quantity"] = 1
            if kind == "flasher":
                physical["quantity"] = 4
                physical["part_number"] = "Bulb #89; Bulb #906" if n in (30, 32) else "Bulb #89"
            physical["notes"] += {
                1: " The trough lock-out releases the ball at 14 toward the release position 15; the diagrams call it 4 BALL LOCK OUT (PDF 40) and 6 BALL LOCK OUT (PDF 76). In the harness the ROM fired 1 after Start and again to serve each multiball ball.",
                2: " Feeds the ball at 15 into the shooter lane; in the harness it fired once 15 closed.",
                3: " Launches the ball at 52 up the skill shot lane; the diagrams call it BALL LAUNCH. In the harness it fired once a ball rested at 52, and in the LASER KICK TEST too. CPU Q44 drives it through the PPB helper transistor Q5 from the 50v bus.",
                4: " Drops the upper bank's center three targets, exposing the captive ball behind them (\"AUTODROP (attached to center 3 targets behind Upper 5-Bank Drops)\"). The table drops all five. In the harness it pulsed at each game start.",
                5: " Raises the upper 5-bank. The driver table prints this row as a 50v PPB circuit (Q4, PPB J 8-4, YEL/VIO), but both coil wiring diagrams draw it from CPU Q42 on the BRN +32VL bus, one marks Q4 not used, and the ROM prints BRN; the wiring here follows them.",
                6: " Raises the center 3-bank; in the harness it fired once all three targets were down and the playfield was idle. The driver table prints this row as a 50v PPB circuit (Q3, PPB J 8-7, YEL/VIO), but both coil wiring diagrams draw it from CPU Q41 on the BRN +32VL bus and give Q3 to the up-kicker, and the ROM prints BRN; the wiring here follows them. The location drawing labels this coil 3L.",
                7: " Raises the right 4-bank. The ROM prints YEL-VIO as its power wire, but the driver table and both coil wiring diagrams print BRN, which this record follows." + only_fired_in(7) + BANK_RESET_NOTE,
                8: " Knocker 32v in the cabinet. Adjustment 44 External Replay Knocker lets the operator use it to drive an external device.",
                9: " The back panel's ramp lift gate (\"BACKPANEL DIVERTER RAMP LIFT GATE\"), which decides where a ball leaving the ramp goes; the diagrams call it RIGHT RAMP DIVERTER. The table drops a wall at the end of the ramp while it is on." + only_fired_in(9) + f" In play it opened for about {GATE[0]['off'] - GATE[0]['on']:.1f} s within {max(g['on'] - g['entrance_44'] for g in GATE):.2f} s of each ramp entrance 44 once multiball had started, and stayed shut for the ramp shots before it.",
                10: " K1 A/B relay on the PPB in the backbox selects the 1L-8L coil loads (off) or the 1R-8R flasher loads (on) on drives 1-8. The COIL TEST selects it before every R entry and has no entry of its own. The driver table prints CPU CN 12-5, row 12's pin, and PS CN 6-7; both coil wiring diagrams draw CPU CN12-2, and PDF 40 draws RED/WHT from PS CN3-5, which this record follows.",
                11: " A relay on the power supply board switches the 6.3 VAC G.I. strings. PDF 40 puts BRN/ORG on PS CN7-1 and +32v on CN7-3, and the board schematic (PDF 85) wires the relay's diode that way; PDF 76 draws the two pins the other way round. The table lights its G.I. while 11 is off. Placements are the 31 positions where the table models a G.I. bulb (one per light cluster, at the bulb mesh or bulb primitive), observed in the table and not surveyed, and the two spotlights at the rear left, which the table's G.I. routine switches and which photographs show lit with the G.I., the inner one on three machines and the outer one on two; an owner can turn them, so their places are the table's. Placement 13 stands in the hole at the rear edge where the location drawing puts a bulb of flasher 4R; which lamp is in it is open. The count is therefore not final and no quantity is given. The manual lists no playfield G.I. sockets; it draws 36 in the backbox, on BRN with WHT/BRN and GRN with WHT/GRN (PDF 38), and two lamps in the coin door on YEL/RED (PDF 74). In the harness coins and scoring flicker the G.I. through this output.",
                12: " Drops the post that holds the balls in the riverboat lock, releasing them for multiball. In the harness the third ball through the wheel fired it.",
                13: " Raises the lower left 5-bank." + only_fired_in(13) + BANK_RESET_NOTE,
                14: " Lifts the ball at 31; in the harness each closure fired it. CPU Q25 drives the PPB helper transistor Q3 from the 50v bus. The driver table, PDF 40 and PDF 76 put the coil on PPB J8-7; the backbox diagram (PDF 75) prints the up-kicker on J8-3 and J8-4. The ROM prints the control wire first and the power wire second.",
                15: " Pulls the paddle wheel ball deflector down. Assembly 500-5886-01 (PDF 67) carries the deflector on a shaft over a spring-return plunger: at rest it stands up in the orbit and turns a ball into the paddle wheel, and energized it drops so the ball runs on round the orbit. The table does the same, and also closes the wheel's mouth with a wall while 15 is on. In the harness the right orbit rollover 60 turned it on and the left orbit rollunder 61 released it. The location legend prints 50v; the driver table and the diagrams print the 32v RED bus, which this record follows.",
                16: " CPU Q23 pulls in a relay board that switches the wheel motor's 25/28 VAC supply. In the harness it turned on when a game started and stayed on. The cabinet sheet's SHAKER MOTOR BD line \"SOLENOID DRIVE 16\" is not in this game's driver table.",
                22: " The Laser Kick, the kick back under the arch at the left outlane: in the harness a closed left outlane 57 fired it in play. The manual (PDF 33) says rolling a ball over the left outlane in the LASER KICK TEST should fire it too, but there the 4.04 ROM left 22 off for a closed 57 with nothing else changed. CPU Q13 drives the PPB helper transistor Q1. The driver table prints power from PS CN 3-6, the 32v pin of the rows above; the coil wiring diagram draws +50VDC from PPB J7-3, which this record follows. The ROM prints the control wire first and the power wire second. The location drawing labels this coil 21.",
            }.get(n, "")
            if n in (17, 18, 19):
                physical["notes"] += " The parts pages give all three bumpers assembly 500-5227-02 (PDF 44), whose coil is 23-700, part 090-5022-02 (PDF 57), as in the driver table; the special coil diagram (PDF 77) prints 23-800."
            if n in J2_PINS or n in J9_PINS:
                pin = f"J2-{J2_PINS[n]}" if n in J2_PINS else f"J9-{J9_PINS[n]}"
                printed_pin = printed[5].replace("PPB J ", "J")
                physical["notes"] += (f" The keyed harness diagrams ({'PDF 74, 75 and 76' if n == 8 else 'PDF 75 and 76'}) put this line on PPB {pin}, which this record follows; "
                                      f"the driver table prints {printed_pin}" + (f" and PDF 40 J2-{n}." if n <= 8 else f" and PDF 40 J9-{n - 24}."))
            if n in SPECIAL_NAMES:
                physical["notes"] += f" The special coil diagram (PDF 77) names it {SPECIAL_NAMES[n]}."
            if kind == "flasher":
                physical["notes"] += (" Four sockets on this branch; the driver table's P/F and Insert counts split them between the playfield and the backbox insert, whose sockets are not in playfield space. PDF 75 prints the same split."
                                      if n > 26 else " Four sockets on this branch, all on the playfield per the driver table.") + (" The coil wiring diagram (PDF 76) prints three No. 89 bulbs and one No. 906." if n in (30, 32) else "")
                physical["notes"] += {27: " The location drawing ends the two 3R arrows on open circles between the bumpers, the first two placements here, and draws a third such circle without an arrow (PDF 37 and 38), the third placement.",
                                      28: " The 4.04 ROM counts PW X2 BP X1 INS X1 and release 1.00 counts PW X3 BP X1 INS X1; the driver table, PDF 40, 75 and 76 print three on the playfield and one in the insert, which agrees with 4.04, so four is the working count. The location drawing (PDF 38) gives 4R four arrow ends at the playfield's upper left corner, besides a 4R socket in the backbox view. The fourth, at (0.093, 0.040), ends on a spotlight that photographs show to be a G.I. lamp: on three machines it is lit while the 4R dome is dark, and on one of them its wires are yellow and white, not orange. The three others are the dome on the back panel, placement 1; the round insert left of the up-kicker, placement 3; and the small hole at the rear edge, placement 2, where the table also has a G.I. bulb, so that one stays open.",
                                      29: " PDF 76 labels the branch \"(2) LOWER LEFT (2) INSERT\" over four drawn No. 89 bulbs, as the driver table does.",
                                      30: " PDF 76 prints \"(1) RIGHT DROP TARGET (3) INSERT\"; the driver table, PDF 40, the location drawing and the ROM all put two on the playfield, one at the 4-bank and one at the right slingshot.",
                                      31: " PDF 76 prints \"(3) 3 BANK DROP TARGET\"; the driver table, PDF 40, the location drawing and the ROM put one on the playfield and three in the insert.",
                                      32: " The ROM's LO and LS are the left orbit and the left slingshot."}.get(n, "")
            item = {"id": identifier, "label": label, "kind": kind, "binding": {"group": "pinmame.output.solenoid", "device": n},
                    "aliases": aliases("solenoid", n, manual_number) + ([{"namespace": "manual.address", "value": SPECIAL_NAMES[n]}] if n in SPECIAL_NAMES else []),
                    "availability": "used", "physical": physical,
                    "provenance": prov(MANUAL, CORE, RUNTIME, *([] if n == 10 or 17 <= n <= 21 else [SCRIPT]),
                                       *([PLAY] if n in (5, 6, 7, 9, 13) else []), *([PHOTOS] if n in (11, 28) else []))}
            item["wiring"] = {"board": printed[3], "driver_transistor": printed[2],
                              "control_wire": printed[4], "control_connection": printed[5],
                              "power_wire": printed[6], "power_connection": printed[7]}
            item["wiring"].update(DIAGRAM_WIRING.get(n, {}))
            if item["wiring"]["power_wire"] == "BRN":
                physical["notes"] += " PDF 40 prints the BRN +32VL bus on PPB J6-2 and J6-3; the driver table and PDF 76 print J6-1 and J6-2, which this record follows."
            if n in J2_PINS:
                item["wiring"]["control_connection"] = f"PPB J 2-{J2_PINS[n]}"
            elif n in J9_PINS:
                item["wiring"]["control_connection"] = f"PPB J 9-{J9_PINS[n]}"
            if n in (8, 10):
                item["spatial"] = na("cabinet_or_service", MANUAL)
            elif (s := spatial(f"solenoid.{n}", identifier, "emitter" if kind in ("gi", "flasher") else "effect", places)):
                item["spatial"] = s
            add_measurements(item, f"solenoid.{n}", "emitter" if kind == "flasher" else "effect")
        else:
            is_aux, is_flip = 37 <= n <= 44, 45 <= n <= 48
            label = (f"CN3 Printer Data Bit {n - 37}" if is_aux else
                     f"Synthetic Lower {'Right' if n <= 46 else 'Left'} Flipper {'Power' if n % 2 else 'Hold'}" if is_flip else
                     f"Unused Solenoid Address {n}")
            identifier = f"virtual.{slug(label)}"
            note = ("S11_PRINTERLINE publishes PIA2:B bit " + str(n - 37) + " here. "
                    + f"The CPU schematic (PDF 82) takes PB{n - 37} of PIA 11B to CN3 pin {CN3_PINS[n]}" + (" and the pinned pia2b_w comment agrees. " if n in (37, 38, 39, 44) else "; the pinned pia2b_w comment elides this bit. ")
                    + "The cabinet wiring diagram connects CPU CN3 pins 1-9 to a PRINTER BOARD as DATA LINES, and Adjustment 59 Printer Interface prints on Start, so these are an optional printer's data lines. "
                      "No printer belongs to the game. The CPU ROMs of 1.00, 4.00, 4.04 and German 4.04 write the port in three places only: twice while the board is set up, and in the printer routine, which sends a character only after the printer's ready signal has come in on CA2. PinMAME gives PIA 2 no CA2 input, so the line stays 0: no run moved it, neither Start pressed twice at Adjustment 59 nor coins at all three chutes on mav_100, mav_400, mav_401, mav_402 and mav_404g. The ROM of 2.00 was not at hand to check."
                    if is_aux else
                    "core_updateSw fabricates the paired power/hold states together from cabinet button " + str(82 if n <= 46 else 84) + " while 23 enables flippers; they are not independently wired CPU coils. The table's sLRFlipper callback (46) moves the lower right flipper and sLLFlipper (48) the lower left; its sURFlipper callback moves the upper right flipper. The VPM library's constant for that callback is 34, which PinMAME does not drive here, so the library's own flipper handling calls it from the right key; the manual enables both right flippers from the same button."
                    if is_flip else
                    "No Maverick load or producer is present at this address: 24 has no Data East state producer, 33-36 have no core_getSol path, 49 is a simulator slot with no Maverick simulator, 50 is reserved, and 51-64 would need a custom solenoid count or getSol, which INITGAMES11 does not declare.")
            item = {"id": identifier, "label": label, "kind": "virtual", "binding": {"group": "pinmame.output.solenoid", "device": n},
                    "aliases": aliases("solenoid", n), "availability": "used" if is_flip or n == 23 else "unused",
                    "provenance": prov(CORE, *([RUNTIME, SCRIPT] if is_flip else [RUNTIME, PLAY, MANUAL] if is_aux else [])),
                    "physical": {"notes": note}, "spatial": na("virtual" if is_aux or is_flip or n == 23 else "unused", CORE)}
            if n == 23:
                item["id"] = "virtual.game-on-enable"
                item["label"] = "Game On / Switched Solenoid Enable"
                item["physical"]["notes"] = "S11_GAMEONSOL = 23 is the PIA0 CB2 switched-solenoid enable and gates the synthetic flipper states; the ROM raises it during play and its coil tests. No physical coil is fitted at this public address."
                item["provenance"]["source_refs"].append(RUNTIME)
        outputs.append(item)

    for n in range(1, 65):
        label = LAMP_LABELS[n - 1]
        identifier = "lamp." + slug(label)
        col, row = (n - 1) // 8, (n - 1) % 8
        reading = rom.get(("lamp", n))
        unused = n in UNUSED_LAMPS
        note = f"Lamp matrix chart: {clause(lamp_chart[n])}. Location list: {clause(lamp_list[n])}."
        if reading:
            note += f" The ROM's SINGLE LAMP TEST prints {reading['name']}, {reading['drive_wire']} {reading['return_wire']} {reading['number']} and lights this address alone."
        physical = {"notes": note}
        if unused:
            physical["notes"] += " The chart and the location list print it Not Used and the ROM prints NOT USED; the lamp test's walk of every address explains its published state."
        else:
            physical["quantity"] = 2 if n in (37, 46, 55) else 1
            if n in (25, 26, 27):
                physical["part_number"] = "Bulb #555, 165-5002-00"
            physical["notes"] += {
                9: " The table draws it only as a Flasher sprite.",
                12: " One of two lamps on the right ramp entrance signs; 52 is the left one.",
                17: " The '21' lamp at the left outlane arms the Laser Kick.",
                25: " The lamp in the left turbo bumper cap, one #555 bulb 165-5002-00 (PDF 51).", 26: " The lamp in the center turbo bumper cap, one #555 bulb 165-5002-00 (PDF 51).", 27: " The lamp in the right turbo bumper cap, one #555 bulb 165-5002-00 (PDF 51).",
                33: " The table draws it only as a primitive.", 34: " The table draws it only as a primitive.", 35: " The table draws it only as a primitive.",
                37: " Two inserts, 37A the ten of clubs and 37B the ten of diamonds.",
                46: " Two inserts, 46A the ten of spades and 46B the ten of hearts.",
                55: " Two inserts, 55A the six of clubs and 55B the six of diamonds.",
                63: " The cabinet diagram (PDF 74) wires the Buy A Ball lamp to LAMP DRIVE 4 (YEL/BLK, CN7-4) and LAMP RETURN 3 (RED/ORG, CN6-3), other pins than the lamp chart and the ROM give this address, which the record follows.",
                64: " The cabinet diagram (PDF 74) wires the Credit Button lamp to LAMP DRIVE 2 (YEL/RED, CN7-2) and LAMP RETURN 9 (RED/GRY, CN6-9); the lamp chart and the ROM put it on drive 8, which the record follows.",
            }.get(n, "")
        item = {"id": identifier, "label": label, "kind": "lamp", "binding": {"group": "pinmame.output.lamp", "device": n},
                "aliases": aliases("lamp", n, f"{n:02d}"), "availability": "unused" if unused else "used", "physical": physical,
                "provenance": prov(MANUAL, CORE, RUNTIME, *([] if unused or n in CABINET_LAMPS else [SCRIPT]))}
        if not unused:
            item["wiring"] = {"board": "CPU", "driver_transistor": lamp_drive[col][0], "drive_wire": lamp_drive[col][1],
                              "drive_connection": lamp_drive[col][2], "return_wire": lamp_return[row][1],
                              "return_connection": lamp_return[row][2], "return_component": lamp_return[row][0]}
        if unused:
            item["spatial"] = na("unused", MANUAL, RUNTIME)
        elif n in CABINET_LAMPS:
            item["spatial"] = na("cabinet_or_service", MANUAL)
        elif (s := spatial(f"lamp.{n}", identifier, "emitter", places)):
            item["spatial"] = s
        add_measurements(item, f"lamp.{n}", "emitter")
        outputs.append(item)

    sw = {x["binding"]["device"]: x["id"] for x in inputs if x["binding"]["group"] == "pinmame.input.switch"}
    sol = {x["binding"]["device"]: x["id"] for x in outputs if x["binding"]["group"] == "pinmame.output.solenoid"}
    mechanisms = []

    def mech(key, label, kind, act, sensors, behavior, refs=(MANUAL, SCRIPT, CORE, RUNTIME)):
        mechanisms.append({"id": "mech." + key, "label": label, "kind": kind, "actuators": [sol[n] for n in act],
                           "sensors": [sw[n] for n in sensors], "behavior": behavior, "provenance": prov(*refs)})

    mech("trough", "Trough and ball release", "kicker", [1, 2], [11, 12, 13, 14, 15],
         "Four balls rest on 11 (left) to 14 (right) in the trough under the metal arch. Output 1, the lock-out, releases the ball at 14 to the release position 15 (the ROM's 6-BALL TROUGH #5 (VUK)); output 2 feeds it into the shooter lane 16. In the harness the ROM fired 1 after Start, then 2 once 15 closed, and repeated both for each multiball ball. The table models it as a cvpmBallStack (InitSw 0,14,13,12,11) and a separate BallRelease saucer at 15.")
    mech("skill-launch", "Skill shot launcher", "kicker", [3], [16, 52, 53, 54, 55],
         "The ball in the shooter lane passes 16 and comes to rest at 52 in front of the launch coil (the list's Right Ramp Kick Big Bottom), and output 3 fires it up the skill shot lane past 53, 54 and 55 (the manual's skill shots 1-3). Shots 1-3 score an award; the instruction card's shot 4 is the \"flipper skill shot\", made by hitting the captive ball with the upper flipper. In the harness the ROM fired 3 about once a ball rested at 52, in play and in the LASER KICK TEST.")
    mech("vuk", "Vertical up-kicker", "kicker", [14], [31],
         "A ball in the saucer at the upper left closes 31 and output 14 lifts it out (observed in the harness gameplay run and the LASER KICK TEST). The table drops it back onto the playfield from above.")
    mech("paddle-wheel", "Riverboat paddle wheel and ball lock", "motorized", [16, 15, 12], [60, 61, 56, 45, 46],
         "A relay on output 16 runs the paddle wheel motor; in the harness it turned on when a game started and stayed on. The spring-return ball deflector (PDF 67) stands up in the orbit at rest and turns a ball into the wheel; output 15 pulls it down so the ball runs on round the orbit. In the harness the right orbit rollover 60 turned 15 on and the left orbit rollunder 61 released it. A ball entering the wheel breaks opto 56, rides the turning wheel and drops into the riverboat's lock lane, where the post of output 12 holds up to two balls on optos 45 and 46. The instruction card says three jokers light the wheel for a lock, and Adjustment 54 sets the number of ramps; in the harness the first ramp shot already set lock lamp 28 flashing. In the harness three ramps, 56 and then a ball resting on 46, and later one on 45, each made the ROM serve another ball, and the third trip through 56 fired 12 to release them.")
    mech("ramp-diverter", "Back panel ramp diverter", "diverter", [9], [44, 32],
         "The ramp has an entrance gate 44 and an exit gate 32. Output 9 moves the lift gate at the back panel that decides where the ball leaving the ramp goes. The table drops its diverter wall while 9 is on, which lets the ball run on to the left instead of falling into the top lanes. The 4.04 ROM decides at both gates 44 and 32. It leaves the gate shut while a lock lamp (28, 19 or 10) is lit. Otherwise it opens it for about 1.6 s when a multiball is running, when all lock qualifications are used up, or when the next ramp shot will not complete a lock qualification. In the harness each ramp entrance in multiball fired 9 at once, and none before it did.", (MANUAL, SCRIPT, CORE, RUNTIME, PLAY))
    mech("upper-bank", "Upper 5-bank with autodrop and captive ball", "other", [4, 5], [25, 26, 27, 28, 29, 30],
         "Five drop targets stand in front of the riverboat, with the captive ball and its stand-up target 30 behind the center three. Output 5 raises the bank and output 4, the autodrop, drops the center three to expose the captive ball. In the harness 4 pulsed at each game start and both appeared in the ball search. Output 5 follows the rule of the other banks. The table's autodrop drops all five, against the manual.", (MANUAL, SCRIPT, CORE, RUNTIME, PLAY))
    mech("center-bank", "Center 3-bank", "other", [6], [22, 23, 24],
         "Three drop targets below the bumpers. In the harness output 6 raised them once all three were down and the playfield had been idle for about three seconds." + BANK_RULE, (MANUAL, SCRIPT, CORE, RUNTIME, PLAY))
    mech("lower-bank", "Lower left 5-bank", "other", [13], [17, 18, 19, 20, 21],
         "Five drop targets on the left side, raised by output 13." + BANK_RULE + " In the harness the completed bank stayed down in play until the center bank was completed as well, about 19 s later; then 13, 6 and 7 fired together. With one target down, 13 fired only before the next ball was served.", (MANUAL, SCRIPT, CORE, RUNTIME, PLAY))
    mech("right-bank", "Right 4-bank", "other", [7], [33, 34, 35, 36],
         "Four drop targets on the right side, raised by output 7." + BANK_RULE + " In the harness it reset together with the lower left bank, both when the center bank was completed and before the next ball.", (MANUAL, SCRIPT, CORE, RUNTIME, PLAY))
    mech("laser-kick", "Left outlane Laser Kick", "kicker", [22], [57],
         "While '21' (lamp 17) is lit, left outlane switch 57 fires output 22, the kick back under the arch, which returns the ball to play (observed in the harness gameplay run). Winning a hand of Blackjack at the up-kicker, dealt while the Kickback is unlit, relights it (PDF 13, \"Winning the hand relights the Kickback\"). The rules page gives ties to the player, but Adjustment 48 Player Wins 21 on Tie decides that and its factory setting is No (PDF 24). Adjustment 46 Laser Kick Criterion sets how it can be reset during play. The LASER KICK TEST does not fire 22 for a closed 57 alone.")
    mech("bumpers", "Three turbo bumpers", "other", [17, 18, 19], [41, 42, 43],
         "Left, center and right switches 41-43 fire special-solenoid outputs 17-19 within milliseconds in the harness.")
    mech("slings", "Left and right slingshots", "other", [20, 21], [59, 51],
         "Left 59 and right 51 fire outputs 20 and 21 within milliseconds in the harness.")
    mech("player-flippers", "Cabinet-controlled flippers", "other", [45, 46, 47, 48], [82, 84],
         "Three flippers on the solid state flipper board, all 23-900: lower left, lower right and upper right. The left cabinet button enables the lower left flipper; the right button enables both right flippers. Only the lower flippers have E.O.S. switches; the upper flipper's is printed Not Used. PinMAME copies 82/84 to matrix 64/63 and fabricates 45/46 and 47/48 in pairs, so use one state per side. No CPU driver reaches the flipper board.")
    mech("knocker", "Cabinet knocker", "other", [8], [], "Output 8 pulses the knocker in the cabinet; it has no playfield sensor or placement.")
    mech("lighting-control", "PPB bank selection and G.I. control", "other", [10, 11], [],
         "Relay 10 on the PPB switches drives 1-8 between the coil loads 1L-8L and the flasher loads 1R-8R (25-32). Relay 11 on the power supply board switches the G.I. supply; the table's G.I. is lit while 11 is off.")
    relationships = flipper_column_relationships(flip_swno=(63, 64), matrix_ids={63: sw[63], 64: sw[64]}, refs=(CORE, RUNTIME))
    for n in range(25, 33):
        relationships.append({"id": f"relationship.mux-{n}", "kind": "relay_gated", "source": sol[10], "destination": sol[n], "provenance": prov(MANUAL, CORE, RUNTIME)})
    for s, o in ((41, 17), (42, 18), (43, 19), (59, 20), (51, 21)):
        relationships.append({"id": f"relationship.switch-{s}-coil-{o}", "kind": "pulse", "source": sw[s], "destination": sol[o], "provenance": prov(MANUAL, CORE, RUNTIME)})
    conflicts = []
    definition = {
        "format": "pinmame-machine-definition", "schema_version": 2,
        "machine": {"id": KEY, "name": "Maverick", "manufacturer": "Data East", "year": 1994, "kind": "physical_pinball",
                    "model_number": "500-5531-01", "ipdb_id": 1561, "opdb_id": "GrN9V-ML8nw",
                    "playfield": {"width": 952, "height": 2162, "units": "vpx", "provenance": prov(TABLE, status="observed")}},
        "controller": {"platform": "pinmame.dataeast", "hardware_generation": "0x8000", "inversion_applied_by_emulator": True},
        "coverage": {"status": "partial", "missing": MISSING + (["unresolved_conflicts"] if unresolved_conflicts({"conflicts": conflicts}) else []),
                     "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated",
                                    "physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated",
                                    "recreation_knowledge": "validated", "runtime_observation": "observed", "causal_exercise": "observed",
                                    "spatial_placement": "observed"}},
        "drivers": [{"id": n, "description": label, "year": "1994", "manufacturer": maker, "flags": 0,
                     **({"clone_of": "mav_402"} if n != "mav_402" else {}), "physical_compatibility": "identical",
                     "variant_notes": VARIANT_NOTE + note}
                    for n, label, maker, note in DRIVER_ROWS],
        "inputs": inputs, "outputs": outputs,
        "displays": [{"id": "display.main-dmd", "label": "Backbox 192 x 64 DMD", "kind": "dmd", "controller_index": 0, "width": 192, "height": 64,
                      "physical_location": "cabinet_or_service", "spatial": na("cabinet_or_service", CORE, MANUAL), "provenance": prov(CORE, MANUAL, RUNTIME)}],
        "mechanisms": mechanisms, "relationships": relationships, "sources": build_sources(),
        "conflicts": conflicts, "knowledge": {"path": KNOWLEDGE_PATH.relative_to(ROOT).as_posix(), "status": "complete"},
    }
    # Factory location-drawing callouts promote the placements they confirm.
    drawing_callouts.apply_to_definition(definition, CALLOUT_DATA, CALLOUTS)
    return definition


def callout_check(definition):
    """The drawing callout check's report record, recomputed from the committed seed."""
    decisions = drawing_callouts.evaluate(CALLOUT_DATA, drawing_callouts.placements_of(definition))
    return drawing_callouts.summary(CALLOUT_DATA, decisions, CALLOUT_SEED.relative_to(ROOT).as_posix(), sha(CALLOUT_SEED))


def build_sources():
    places = load_json(PLACES_PATH)
    return [
        {"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/blob/{REV}/src/wpc/degames.c", "revision": REV,
         "locator": "degames.c 77-89 INITGAMES11/des11/FLIP6364 and Maverick block 1338-1398; s11.c pia2a_r 372, pia2b_w 392-412, setSSSol 537, updsol 558, pia0cb2_w 611 and the DataEast/Sega 3b PWM branch 1259-1265; s11.h DE_COMPORTS 30-44 and S11_GAMEONSOL 89; core.c core_updateSw 1793 and core_getSol 2456-2499; gen.h GEN_DEDMD64.",
         "license": "BSD-3-Clause for marked degames.c, s11.c and s11.h; PinMAME old MAME license for unmarked core.c and gen.h, per pinned LICENSE", "attribution": "PinMAME contributors", "excerpts": [checked_excerpt("controller.md", "pinned sources, exact symbols and public arithmetic")]},
        {"id": "pinmame.maverick.catalog", "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV,
         "locator": "PinmameGetGames and degames.c mav_402 root plus clones mav_401, mav_404g, mav_400, mav_200 and mav_100", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
        {"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1561/{MANUAL_NAME}", "original_filename": MANUAL_NAME, "source_id": "IPDB 1561",
         "sha256": MANUALS[MANUAL_NAME], "acquired_at": ACQUIRED,
         "locator": "Verified IPDB machine https://www.ipdb.org/machine.cgi?id=1561 (Data East 'Maverick The Movie', model 500-5531-01, September 25, 1994), fetched from the Wayback Machine capture 20251126173249. External manuals/by-machine/" + KEY + ". PDF 2 CPU jumper table, PDF 10 playfield overview and instruction card (printed 6), PDF 13 Kickback rule (printed 9), PDF 24 game adjustment table (printed 20), PDF 30 game adjustments (printed 26), PDF 33 laser kick test (printed 29), PDF 34-40 switch, lamp and coil tables, drawings and coil wiring (printed 30-36), PDF 43 cabinet parts (printed 39), PDF 44 major assemblies (printed 40), PDF 50-51 lamp and socket parts (printed 46-47), PDF 53 trough assembly (printed 49), PDF 57 turbo bumper assembly (printed 53), PDF 67 ball lock and deflector assemblies (printed 63), PDF 74-79 cabinet, backbox, coil, switch and lamp wiring (printed 70-75), PDF 82 CPU logic diagram (printed 78), PDF 85 power supply schematic (printed 81), PDF 94-95 solid state flipper board (printed 90-91), PDF 98 opto schematic (printed 94).",
         "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Data East Pinball, Inc.; hosted by IPDB", "excerpts": [
             checked_excerpt("switches.md", "PDF 34-35, printed 30-31, switch matrix chart, complete switch list and location drawing; PDF 98, printed 94, opto theory of operation"),
             checked_excerpt("lamps.md", "PDF 36-37, printed 32-33, lamp matrix chart, location list and location drawing; PDF 50-51, printed 46-47, lamp and socket parts"),
             checked_excerpt("coils.md", "PDF 38-39, printed 34-35, location legend, driver and flipper tables; PDF 40, 74-77, 82 and 85 coil and connector wiring; PDF 43, 94 and 95 cabinet flipper switches; PDF 44 and 57 turbo bumper parts"),
             checked_excerpt("mechanisms.md", "PDF 10, printed 6, playfield overview callouts and instruction card; PDF 13, printed 9, Kickback rule; PDF 24, printed 20, complete game adjustment table; PDF 67, printed 63, ball lock and deflector assemblies; PDF 30, printed 26, game adjustments; PDF 33, printed 29, laser kick test")]},
        {"id": TABLE, "kind": "vpx_table", "uri": "external:vpx-sources/data-east/maverick-1994/Maverick%20%28Data%20East%201994%29%20VPW%20v1.3.vpx",
         "sha256": places["table_sha256"], "known_working": True,
         "locator": "Maverick (Data East 1994) VPW v1.3; 952 x 2162 VPX units; cGameName mav_402; retained from the authorized local table library",
         "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPin Workshop and the table's credited authors"},
        {"id": SCRIPT, "kind": "vpx_script", "uri": "external:vpx-sources/data-east/maverick-1994/extracted-vpxtool/script.vbs",
         "sha256": places["script_sha256"], "known_working": True,
         "locator": "lines 107-139 solenoid callbacks; 145-205 controller, trough and lock; 283-309 flippers; 365-440 paddle wheel; 460-510 switches; 515-680 lock, up-kicker, diverter, deflector, kickback and skill shot; 770-905 drop targets; 1125-1330 flashers and G.I.; 1397-1532 lamps",
         "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "VPin Workshop and the table's credited authors",
         "excerpts": [checked_excerpt("script-bindings.md", "machine-specific I/O bindings, mechanisms and table defects, summarized factually")]},
        {"id": EXTRACTION, "kind": "vpx_table", "uri": "external:vpx-sources/data-east/maverick-1994/extracted-vpxtool/manifest.json",
         "sha256": places["manifest_sha256"],
         "locator": "vpxtool git:v0.33.3; 1436 payload files / 129,838,238 bytes; tools/build_external_evidence_manifest.py --game mav_402 sorts relative POSIX paths, records size/SHA256, canonical JSON plus LF; manifest files excluded from their own payload",
         "license": "NOASSERTION", "attribution": "VPin Workshop and the table's credited authors; extraction by project contributors"},
        {"id": GEOMETRY, "kind": "human_review", "uri": "internal:tools/maverick_places.json", "sha256": sha(PLACES_PATH),
         "locator": "build_maverick_places.py: script-linked object selection, stored centres and wall drag-point means; one recreation lineage; rejected helpers and omitted devices are listed.",
         "license": "NOASSERTION", "attribution": "Primary curator; table geometry by the retained table's authors"},
        {"id": CALLOUTS, "kind": "human_review", "uri": "internal:" + CALLOUT_SEED.relative_to(ROOT).as_posix(), "sha256": sha(CALLOUT_SEED),
         "locator": "Callouts of the manual's location drawings on PDF 35, 37 and 38, transcribed independently of the table, with the page fits and the 0.07 tolerance of tools/drawing_callouts.py",
         "license": "NOASSERTION", "attribution": "Primary curator; drawings by Data East Pinball, Inc."},
        {"id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_DE_LIBRARY_URI, "sha256": VPM_DE_SHA256,
         "locator": "de.vbs lines 20-36 and vpmKeyDown/vpmKeyUp 66-114; retained machine-neutral library loaded by LoadVPM",
         "license": "NOASSERTION", "attribution": "VPinMAME script-library maintainers", "excerpts": [checked_excerpt("controller.md", "de.vbs constants and key handlers")]},
        {"id": RUNTIME, "kind": "runtime_scenario", "uri": "internal:" + RUNTIME_PATH.relative_to(ROOT).as_posix(), "sha256": sha(RUNTIME_PATH), "revision": REV,
         "locator": "Fresh-state mav_402 (CPU 4.04, display 4.02) ACTIVE SWITCH, SINGLE LAMP, COIL, CYCLING and LASER KICK tests, gameplay, multiball, ball search, drop bank and printer runs, and a mav_100 COIL TEST; visually read DMD frames pinned to pixel digests in " + READINGS_PATH.relative_to(ROOT).as_posix() + "; raw runs, frames and NVRAM external under review-artifacts/" + KEY + "/final.",
         "license": "NOASSERTION", "attribution": "Primary curator; user-authorized existing ROMs"},
        {"id": PLAY, "kind": "runtime_scenario", "uri": f"external:pinmame-review-artifacts/{KEY}/{play_runs.DIRECTORY}/manifest.json", "sha256": play_runs.MANIFEST_SHA, "revision": REV,
         "locator": "Fresh-state runs on 2026-12-29: coins and a start on mav_100, mav_400, mav_401, mav_402 and mav_404g, and the drop bank resets and the ramp gate in play on mav_402; the CPU ROMs' accesses to the printer port, read from the same ROM sets. Facts and run digests in " + play_runs.SEED.relative_to(ROOT).as_posix() + ".",
         "license": "NOASSERTION", "attribution": "Primary curator; user-authorized existing ROMs",
         "excerpts": [checked_excerpt("play-runs.md", "run times, digests, port accesses and what the program does there",
                                      "Curator; times and port accesses computed from the retained run traces and the CPU ROMs, the program read in their disassembly")]},
        {"id": PHOTOS, "kind": "human_review", "uri": f"external:pinmame-review-artifacts/{KEY}/{PHOTOS_DIRECTORY}/manifest.json", "sha256": PHOTOS_SHA,
         "locator": "Owners' photographs from three Pinside advertisements and one forum post, fetched in a browser on 2026-12-29; sources.json in the folder gives every picture's page, address, time and digest",
         "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Pinside members; sources.json names the advertisement or post of each picture",
         "excerpts": [checked_excerpt("photographs.md", "the rear left corner on four machines: spotlights, 4R dome, insert and wiring",
                                      "Curator, read from the retained photographs")]},
    ]


def verify_external():
    if manual_root := os.environ.get("PINMAME_MANUALS_ROOT"):
        for filename, digest in MANUALS.items():
            path = Path(manual_root) / "by-machine" / KEY / filename
            if not path.is_file() or sha(path) != digest:
                raise ValueError(f"Maverick retained manual missing or changed: {path}")
    vpx_root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
    if review_root := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
        from build_maverick_runtime import build as build_runtime

        if build_runtime(Path(review_root)) != load_json(RUNTIME_PATH):
            raise ValueError("Maverick runtime evidence differs from the retained runs")
        if play_runs.build(Path(review_root)) != {k: v for k, v in PLAY_FACTS.items() if k != "cpu_roms"}:
            raise ValueError("Maverick's play run facts differ from the retained runs")
        if check_manifest(Path(review_root) / KEY / PHOTOS_DIRECTORY, KEY) != PHOTOS_SHA:
            raise ValueError("Maverick's retained photographs changed")
    if (EXCERPTS / "play-runs.md").read_bytes().replace(b"\r\n", b"\n") != play_runs.excerpt(PLAY_FACTS):
        raise ValueError("Maverick's play run excerpt differs from its seed")
    if rom_root := os.environ.get("PINMAME_ROM_LIBRARY_ROOT"):
        play_runs.rom_facts(Path(rom_root), PLAY_FACTS)
    if vpx_root:
        from build_maverick_places import build as build_places

        # This builder verifies the VPX/script identities and extraction manifest itself.
        if build_places(Path(vpx_root)) != load_json(PLACES_PATH):
            raise ValueError("Maverick placements differ from the retained extraction")
    # The drawing renders and the retained callout reads must still match the seed's digests.
    drawing_callouts.verify_retained(CALLOUT_DATA, ROOT, Path(manual_root) if manual_root else None, Path(review_root) if review_root else None)


def artifacts():
    definition = build()
    places = load_json(PLACES_PATH)
    count = sum(len(d.get("spatial", {}).get("placements", [])) for group in ("inputs", "outputs") for d in definition[group])
    absent = [d["id"] for group in ("inputs", "outputs") for d in definition[group] if d.get("availability") in ("used", "unknown") and "spatial" not in d]
    report = {
        "format": "pinmame-spatial-blockers", "version": 1, "machine_id": KEY, "status": "partial",
        "coordinate_convention": "x=0 left, x=1 right; y=0 rear, y=1 apron; x=raw_x/952, y=raw_y/2162. Six decimal places preserve deterministic table precision, not survey accuracy.",
        "placement_count": count,
        "source": {"table_sha256": places["table_sha256"], "extraction_manifest_sha256": places["manifest_sha256"]},
        "placements": places["placements"],
        "measured_placements": {name: {k: item[k] for k in ("device", "page", "label", "point", "normalized", "note", "inside_control_hull", "second_reading") if k in item} for name, item in sorted(CALLOUT_DATA["measurements"].items())},
        "omitted_spatial_key_devices": absent,
        "drawing_callout_check": callout_check(definition),
        "blockers": [
            {"id": "missing-object-geometry", "severity": "minor", "detail": places["omitted"] + " The manual's location drawings supply positions, at three decimals, for the lock-out, the four lamps, the missing 2R, 3R and 6R sockets and the 7R socket; they are listed under measured_placements, each with its second reading. The lock-out alone has none and lies in front of the drawing's lowest controls, so it is extrapolated. The trough switches 11-14 stay unplaced: the switch drawing covers them with leaderless balloons, and the trough assembly drawing (PDF 53) shows them only in side elevation."},
            {"id": "gi-socket-survey", "severity": "major", "detail": "The table models 31 G.I. bulbs and two spotlights under output 11, but the manual gives no list of the playfield's G.I. sockets or their strings, so the playfield count stays open. It draws 36 backbox G.I. sockets on two wire pairs (PDF 38) and two coin-door lamps (PDF 74)."},
            {"id": "flasher-insert-sockets", "severity": "minor", "detail": "Flasher placements are playfield sockets; the driver table's backbox insert sockets have no playfield position."},
            {"id": "rear-edge-hole", "severity": "minor", "detail": "A 4R arrow of the location drawing ends on the small hole at the rear edge, near (0.16, 0.01), where the table has a G.I. bulb as well as a 4R light. On one photographed machine a socket near it has a violet and a yellow wire and no orange one. A look at the lamp in that hole while the COIL TEST fires 4R settles whether 4R placement 2 or G.I. placement 13 is right."},
            {"id": "spotlights", "severity": "minor", "detail": "The two G.I. spotlights are on brackets that an owner can turn. Their places are the table's; no machine was measured."},
        ],
        "projection_notes": {
            "switch.15": "The table's ball release kicker, which its script reads as 15, not the microswitch.",
            "solenoid.1": "Where the 1L arrow of the coil location drawing meets the trough assembly, not the coil's own centre.",
            "solenoid.4": "Mean of the bank's center three target walls, the targets the autodrop acts on, not the coil under the bank.",
            "solenoid.5": "Mean of the bank's five target walls, not the coil under the bank.",
            "solenoid.6": "Mean of the bank's three target walls, not the coil under the bank.",
            "solenoid.7": "Mean of the bank's four target walls, not the coil under the bank.",
            "solenoid.13": "Mean of the bank's five target walls, not the coil under the bank.",
            "solenoid.9": "Mean of the wall the diverter opens at the back panel, not the coil.",
            "solenoid.12": "The table's first-out lock position 45, which the post holds, not the coil.",
            "solenoid.15": "Mean of the deflector wall the coil moves, not the coil.",
            "solenoid.16": "The table's kicker at the wheel, which stands for the wheel the motor turns, not the motor.",
        },
        "rejected": places["rejected"],
        "mechanical_anchors": places["mechanical_anchors"],
    }
    knowledge = (ROOT / "tools/maverick_knowledge.md").read_bytes()
    return [(DEFINITION_PATH, canonical_bytes(definition)), (SEED_PATH, canonical_bytes(definition)),
            (KNOWLEDGE_PATH, knowledge), (SPATIAL_REPORT_PATH, canonical_bytes(report))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--regenerate", action="store_true")
    parser.add_argument("--repository-root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.repository_root.resolve()
    verify_external()
    existing = root / f"machines/author-ready/data-east/{SLUG}.json"
    if existing.exists():
        raise ValueError(f"refusing to overwrite an existing author-ready Maverick artifact: {existing}")
    for path, payload in artifacts():
        target = root / path.relative_to(ROOT)
        if args.check:
            if not target.is_file() or target.read_bytes().replace(b"\r\n", b"\n") != payload.replace(b"\r\n", b"\n"):
                raise ValueError(f"Maverick artifact missing or drifted: {target}")
        else:
            write_bytes(target, payload)
    print("Maverick definition, seed, knowledge and spatial report match the curator." if args.check else "Regenerated Maverick definition, seed, knowledge and spatial report.")


if __name__ == "__main__":
    main()

"""Deterministically curate Stern World Poker Tour (2006).

The retained seed is a transcription of factory address tables. Spatial points
are exact VPX object centres that the factory location drawings confirm, and
places measured on bare boards, the manual's drawings and photographs
(``world_poker_tour_register.py``).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path, PureWindowsPath

from pinmame_game_defs.jsonio import canonical_bytes, write_bytes

import drawing_callouts
import world_poker_tour_register as register

ROOT = Path(__file__).resolve().parents[1]
STEM = "world-poker-tour-2006"
MACHINE = "stern.world-poker-tour.2006"
SEED_PATH = ROOT / f"tools/seeds/stern/{STEM}.json"
SPATIAL_PATH = ROOT / f"tools/seeds/stern/{STEM}-spatial.json"
CALLOUT_PATH = ROOT / f"tools/seeds/stern/{STEM}-callouts.json"
MANUAL_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-manual-tables.md"
MECH_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-mechanisms.md"
SOURCE_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-script-and-core.md"
DIAG_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-coil-diagnostic.md"
MINI_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-mini-displays.md"
SERVICE_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-service-bulletins.md"
ERRATA_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-manual-errata.md"
PARTS_EXCERPT = ROOT / f"evidence/excerpts/stern/{STEM}-switch-parts-and-opto-wiring.md"
SWEEP_PATH = ROOT / f"tools/seeds/stern/{STEM}-switch-sweep.json"
DEST = ROOT / f"machines/author-ready/stern/{STEM}.json"
KNOWLEDGE = ROOT / f"knowledge/stern/{STEM}.md"
AUDIT = ROOT / f"reports/spatial/stern/{STEM}.json"

MANUAL = "manual.stern-wpt-2006"
MANUAL_ASSEMBLY = "manual.stern-wpt-2006-assembly"
RIPLEY_MANUAL = "manual.stern-ripley-2004-reference"
BATMAN_MANUAL = "manual.stern-batman-2008-reference"
REFERENCE_MANUALS = {
    RIPLEY_MANUAL: {
        "relative": "by-machine/stern.ripley-s-believe-it-or-not.2004/official-stern/Ripleys_Manual.pdf",
        "uri": "https://wp.sternpinball.com/wp-content/uploads/2018/11/Ripleys_Manual.pdf",
        "sha256": "94a94aef7437fa5f78cadddd66801e96224cfe6a5b8ff643c4c6b09d979fad9e",
        "locator": "PDF p.6 / DR.4: cabinet plumb-bob tilt SW56 and its hanger/contact-wire note",
    },
    BATMAN_MANUAL: {
        "relative": "by-machine/stern.batman-the-dark-knight.2008/official-stern/Batman_TDK_Manual.pdf",
        "uri": "https://www.sternpinball.com/wp-content/uploads/2018/11/Batman_TDK_Manual.pdf",
        "sha256": "c09621893c439a966d2c48436b482fdf6326bc99ed5acd45a5634d5ae39c3219",
        "locator": "PDF p.7 / DR.5: dedicated D17 hanger/contact-wire tilt note",
    },
}
CORE = "pinmame.core.8371478a7640"
CATALOG = "pinmame.catalog.8371478a7640"
SCRIPT = "vpx.script.wpt-known-working"
TABLE = "vpx.table.wpt-062018a"
TABLE_OLD = "vpx.table.wpt-archive"
RUNTIME = "runtime.wpt-140a-switch-test"
RUNTIME_COIL = "runtime.wpt-140a-coil-test"
RUNTIME_SWEEP = "runtime.wpt-140a-switch-sweep"
SB = "bulletin.stern-wpt-165"
SB163 = "bulletin.stern-wpt-163"
SB164 = "bulletin.stern-wpt-164"
CALLOUTS = "review.wpt-drawing-callouts-2026-10-01"
PINNED_LIBRARY_SHA256 = "ddee814f9dd321d03f7e6978f93096fe830e029e61d0399846e7e44428b7ce4e"
PINNED_SWITCH_TRACE_SHA256 = "b556e88286de5212d1cde8ae326f1436717251486103215fbbff4b82bd57f28f"
PINNED_COIL_TRACE_SHA256 = "1b31464a14146bdb93f0afa7999cd42e61a3ee725f8a72d260e1ca458489800a"

MATRIX_RETURNS = [
    ("WHT-BRN", "J6-P9"), ("WHT-RED", "J6-P8"), ("WHT-ORG", "J6-P7"), ("WHT-YEL", "J6-P6"),
    ("WHT-GRN", "J6-P5"), ("WHT-BLU", "J6-P3"), ("WHT-VIO", "J6-P2"), ("WHT-GRY", "J6-P1"),
    ("TAN-BLK", "J12-P9"), ("TAN-RED", "J12-P8"), ("TAN-ORG", "J12-P7"), ("TAN-YEL", "J12-P6"),
    ("TAN-GRN", "J12-P4"), ("TAN-BLU", "J12-P3"), ("TAN-VIO", "J12-P2"), ("TAN-WHT", "J12-P1"),
]
MATRIX_DRIVES = [("GRN-BRN", "J1-P1"), ("GRN-RED", "J1-P3"), ("GRN-ORG", "J1-P4"), ("GRN-YEL", "J1-P5")]
DEDICATED_DEVICES = [65, 66, 67, 68, 69, 70, 71, 72, 84, 83, 82, 81, 88, 87, 86, 85, -7, -6, -5, -4, -3, -2, -1, 0]
DEDICATED_WIRES = [
    ("PNK-BRN", "J2-P2"), ("PNK-RED", "J2-P3"), ("PNK-ORG", "J2-P4"), ("PNK-YEL", "J2-P6"),
    ("PNK-GRN", "J2-P7"), ("PNK-BLU", "J2-P8"), ("PNK-VIO", "J2-P9"), ("PNK-GRY", "J2-P10"),
    ("GRY-BRN", "J3-P1"), ("GRY-RED", "J3-P2"), ("GRY-ORG", "J3-P4"), ("GRY-YEL", "J3-P5"),
    ("GRY-GRN", "J3-P6"), ("GRY-BLU", "J3-P7"), ("GRY-VIO", "J3-P8"), ("GRY-BLK", "J3-P9"),
    ("LGN-BRN", "J13-P1"), ("LGN-RED", "J13-P3"), ("LGN-ORG", "J13-P4"), ("LGN-YEL", "J13-P5"),
    ("LGN-BLK", "J13-P6"), ("LGN-BLU", "J13-P7"), ("LGN-VIO", "J13-P8"), ("LGN-GRY", "J13-P9"),
]
COIL_CONTROL_WIRE = [
    "BRN-BLK", "BRN-RED", "BRN-ORG", "BRN-YEL", "BRN-GRN", "BRN-BLU", "BRN-VIO", "BRN-GRY",
    "BLU-BRN", "BLU-RED", "BLU-ORG", "BLU-YEL", "BLU-GRN", "BLU-BLK", "ORG-GRY", "ORG-VIO",
    "VIO-BRN", "VIO-RED", "VIO-ORG", "VIO-YEL", "VIO-GRN", "VIO-BLU", "VIO-BLK", "VIO-GRY",
    "BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO", "BLK-GRY",
]
COIL_CONTROL_PIN = [
    "J8-P1", "J8-P3", "J8-P4", "J8-P5", "J8-P6", "J8-P7", "J8-P8", "J8-P9",
    "J9-P1", "J9-P2", "J9-P4", "J9-P5", "J9-P6", "J9-P7", "J9-P8", "J9-P9",
    "J7-P2", "J7-P3", "J7-P4", "J7-P6", "J7-P7", "J7-P8", "J7-P9", "J7-P10",
    "J6-P1", "J6-P2", "J6-P3", "J6-P4", "J6-P5", "J6-P6", "J6-P7", "J6-P8",
]
LAMP_COLUMN_WIRES = ["RED-BRN", "RED-BLK", "RED-ORG", "RED-YEL", "RED-GRN", "RED-BLU", "RED-VIO", "RED-GRY", "RED-WHT", "RED"]
LAMP_COLUMN_PINS = ["J12-P1", "J12-P2", "J12-P3", "J12-P4", "J12-P5", "J12-P6", "J12-P7", "J12-P9", "J12-P10", "J12-P11"]
LAMP_RETURN_WIRES = ["YEL-BRN", "YEL-RED", "YEL-ORG", "YEL-BLK", "YEL-GRN", "YEL-BLU", "YEL-VIO", "YEL-GRY"]
LAMP_RETURN_PINS = ["J13-P9", "J13-P8", "J13-P7", "J13-P6", "J13-P5", "J13-P4", "J13-P3", "J13-P1"]
# Table objects the embedded script binds to an address but that are not named
# swN/lN. Each was confirmed beside its own factory DR.5/DR.9 number box
# (spatial seed drawing_reconciliation). SW43/SW8 bind through their Spinner
# objects; the same-numbered sw43 trigger has no handler.
SWITCH_OBJECTS = {3: "LaneKicker", 8: "sw8s", 26: "LeftSlingShot", 27: "RightSlingShot",
                  30: "Bumper1b", 31: "Bumper2b", 32: "Bumper3b", 43: "sw43s"}
# Coil effect anchors are the mechanism object, never a winding centre. Most
# are the object the coil's own callback drives; the embedded script comments
# out the Q9-Q11/Q17/Q18 callbacks, so those use the bumper/sling objects whose
# hit events report the matching switch, and Q2 (PlungerIM, no object) shares
# the SW23 shooter-lane point (COIL_ANCHOR_NOTES). Flashers use the bulb-size
# (smallest-falloff) script light at the factory flasher position, not its
# glow/halo helpers or Flasher sprite.
COIL_OBJECTS = {1: "BallRelease", 2: "sw23", 3: "LaneKicker", 9: "Bumper1b", 10: "Bumper2b",
                11: "Bumper3b", 13: "UpLeftFlipper", 14: "UpRightFlipper", 15: "LeftFlipper",
                16: "RightFlipper", 17: "LeftSlingShot", 18: "RightSlingShot", 20: "LeftPost",
                21: "sw49", 22: "f22b", 23: "f23b", 25: "F25a", 31: "f31b"}
# Each drop-target reset coil lifts one whole bank; its anchor is the mean of
# that bank's four target faces (the factory DR.9 box sits at the bank middle).
DROP_BANKS = {5: (33, 34, 35, 36), 6: (37, 38, 39, 40), 7: (10, 11, 12, 13), 8: (4, 5, 6, 7)}
COIL_ANCHOR_NOTES = {
    **{n: f"Spatial anchor is the {obj} bumper object whose hit event reports SW{sw}; the embedded script comments out SolCallback({n}), so the table binds no object to this coil. Checked beside the factory DR.9 box {n}."
       for n, obj, sw in ((9, "Bumper1b", 30), (10, "Bumper2b", 31), (11, "Bumper3b", 32))},
    **{n: f"Spatial anchor is the {obj} wall whose slingshot event reports SW{sw}; the embedded script comments out SolCallback({n}), so the table binds no object to this coil. Checked beside the factory DR.9 box {n}."
       for n, obj, sw in ((17, "LeftSlingShot", 26), (18, "RightSlingShot", 27))},
    2: "Spatial anchor shares the SW23 shooter-lane trigger point: the embedded script fires PlungerIM.AutoFire, which has no table object. Checked beside the factory DR.9 box 2.",
}
EMBEDDED_SCRIPT_SHA256 = "1b5b833d6dd2657a52eeed69ad556a7bfa066171cabf2526f1e1aa33daa77f0c"


# Roles of the parts outside the playfield, by public address.
SWITCH_ROLES = {
    15: ["cabinet.tournament-start"], 16: ["cabinet.start"], **{n: ["ball.position"] for n in (18, 19, 20, 21, 22, 23)},
    65: ["cabinet.coin.left"], 66: ["cabinet.coin.center"], 67: ["cabinet.coin.right"], 68: ["cabinet.coin.fourth"], 69: ["cabinet.coin.fifth"],
    71: ["cabinet.post-button"], 72: ["cabinet.post-button"],
    84: ["flipper.lower.left.button"], 82: ["flipper.lower.right.button"], 88: ["flipper.upper.left.button"], 86: ["flipper.upper.right.button"],
    83: ["flipper.lower.left.eos", "internal.flipper-eos"], 81: ["flipper.lower.right.eos", "internal.flipper-eos"],
    87: ["flipper.upper.left.eos", "internal.flipper-eos"], 85: ["flipper.upper.right.eos", "internal.flipper-eos"],
    -7: ["cabinet.tilt"], -6: ["cabinet.slam-tilt"], -5: ["cabinet.ticket-notch"],
    -3: ["service.back"], -2: ["service.down"], -1: ["service.up"], 0: ["service.enter"],
}
OUTPUT_ROLES = {("solenoid", 24): ["cabinet.coin-meter"], ("lamp", 1): ["cabinet.start"], ("lamp", 2): ["cabinet.tournament-start"]}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prov(*refs: str, status: str = "validated") -> dict:
    return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def slug(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-") or "unused"


def alias(group: str, value: int | str) -> list[dict]:
    return [{"namespace": group, "value": str(value)}]


def na(reason: str, *refs: str) -> dict:
    return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def placed(name: str, role: str, objects: dict, *refs: str, ident: str | None = None) -> dict | None:
    object_data = objects.get(name)
    if object_data is None:
        return None
    return {
        "status": "observed",
        "placements": [{
            "id": ident or f"placement.{slug(name)}", "role": role, "space": "playfield",
            "x": object_data[0], "y": object_data[1],
            "provenance": prov(TABLE, *refs, status="observed"),
        }],
    }


def bank_midpoint(n: int, objects: dict) -> dict:
    targets = [objects[f"sw{t}"] for t in DROP_BANKS[n]]
    return {
        "status": "observed",
        "placements": [{
            "id": f"placement.coil-{n}.bank-midpoint", "role": "effect", "space": "playfield",
            "x": round(sum(t[0] for t in targets) / len(targets), 6),
            "y": round(sum(t[1] for t in targets) / len(targets), 6),
            "provenance": prov(TABLE, MANUAL, MANUAL_ASSEMBLY, status="observed"),
        }],
    }


def parse_manual_rows(text: str, heading: str, count: int) -> list[list[str]]:
    section = text.split(heading, 1)[1].split("\n## ", 1)[0]
    rows = {}
    for line in section.splitlines():
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if cells and cells[0].isdigit():
            n = int(cells[0])
            if 1 <= n <= count and n not in rows:
                rows[n] = cells
    if set(rows) != set(range(1, count + 1)):
        raise ValueError(f"{heading}: incomplete address table {sorted(set(range(1,count+1))-set(rows))}")
    return [rows[i] for i in range(1, count + 1)]


# Switch types that a page of the manual names or draws; PARTS_EXCERPT quotes it.
LEAF_SWITCHES = {14, 26, 27, 30, 31, 32, 41, 42, 45, 46, 47, 48, 60, 61, 62}
MICRO_SWITCHES = {3, 8, 9, 18, 19, 20, 23, 43, 44, 49, 50, 51, 53, 55}
# The chart prints TRANSFER TUBE; the published device ID keeps the older name.
LABELS = {59: "Transfer tube"}
SWITCH_NOTES = {
    15: "Factory switch-location drawing on PDF page 7 requires the optional Tournament Kit for this button. The retained scripts pulse this address with every served ball; the ROM names it TOURNAMENT START, so do not copy that.",
    54: "The ball breaks the beam between the two boards on the left ramp's hood. The transfer trough's assembly page (PDF p.119) prints SW. 54 as well: a misprint for SW. 59, as the wiring of the opto amplifier boards (PDF p.164), the switch parts page (PDF p.74) and the ROM's switch test show. In the retained tables ScoopTrigger on the left ramp sets this address; it stands 0.05 away.",
    56: "Factory p.116-117 identifies the SW56 optical beam on the backpanel VUK tube. The p.7 cabinet hanger/contact-wire footnote is stale plumb-bob template text: Ripley's p.6 assigns that note to its tilt SW56, and Batman p.7 correctly assigns it to dedicated D17.",
    57: "Pulses when a ball strikes the closed bars from the front.",
    58: "The working script holds this switch at 1 while a ball rests behind the closed bars and lets go of it for a moment when another ball strikes them.",
    59: "The ball breaks this beam inside the transfer trough behind the back panel. The assembly page of the trough (PDF p.119) prints SW. 54 beside the boards: a misprint, see switch 54. The harness of this pair carries the printed label SW.59 on a photographed machine.",
    63: "Reads 1 while the bars are up.",
}


def switch_id(n: int, seed: dict) -> str:
    return f"switch.{n}-{slug(seed['switch_labels'][n-1])}"


def coil_id(n: int, seed: dict) -> str:
    return f"coil.{n}-{slug(seed['coil_labels'][n-1])}"


def input_records(seed: dict, spatial: dict, switch_rows: list[list[str]]) -> list[dict]:
    records = []
    for n, label in enumerate(seed["switch_labels"], 1):
        row = switch_rows[n - 1]
        used = n in seed["used_matrix_switches"]
        opto = n in seed["opto_matrix_switches"]
        cabinet = n in seed["cabinet_matrix_switches"]
        leaf, micro = n in LEAF_SWITCHES, n in MICRO_SWITCHES
        physical = {"switch_type": "opto" if opto else "button" if cabinet else "leaf" if leaf else "microswitch" if micro else "unknown", "quantity": 2 if n in {26, 27} else 1}
        if not used:
            physical = {"switch_type": "unknown", "notes": "Factory address table prints NOT USED; placeholder part numbers are not fitted hardware."}
        if used and row[3] != "— (printed blank)":
            physical["part_number"] = row[3]
        if used and row[4] != "— (printed blank)":
            physical["location"] = row[4]
        if used and physical["switch_type"] == "unknown":
            physical["notes"] = "The manual names this assembly Roll-Over Lite Force and does not say how its contact is built."
        if n in SWITCH_NOTES:
            physical["notes"] = SWITCH_NOTES[n]
        drive = MATRIX_DRIVES[(n - 1) // 16]
        ret = MATRIX_RETURNS[(n - 1) % 16]
        item = {
            "id": switch_id(n, seed), "label": LABELS.get(n, label), "kind": "switch",
            "binding": {"group": "pinmame.input.switch", "device": n},
            "aliases": alias("manual.switch", f"SW{n}"),
            "availability": "optional" if n == 15 else "used" if used else "unused", "physical": physical,
            "wiring": {"board": "SAM CPU/Sound switch matrix", "drive_wire": drive[0], "drive_connection": drive[1], "return_wire": ret[0], "return_connection": ret[1]},
            "provenance": prov(MANUAL, CORE, *([MANUAL_ASSEMBLY] if leaf or micro or n in {54, 56, 57, 58, 59} else []), *([RIPLEY_MANUAL, BATMAN_MANUAL] if n == 56 else []), *([RUNTIME] if n in {3, 21, 63} else []), *([RUNTIME_SWEEP] if used else []), *([SCRIPT] if n in {54, 57, 58, 59, 63} else [])),
        }
        if used:
            # The ROM's switch test takes public 1 as the closed contact of every
            # switch in use, so each matrix contact rests open.
            item["normally_closed"] = False
            item["pulse"] = n in {8, 14, 26, 27, 30, 31, 32, 41, 42, 43, 45, 46, 47, 48, 57, 59, 60, 61, 62}
        if not used:
            item["spatial"] = na("unused", MANUAL, CORE)
        elif cabinet:
            item["spatial"] = na("cabinet_or_service", MANUAL)
        elif not any((category, address) == ("switch", n) for category, address in register.PLAN):
            name = SWITCH_OBJECTS.get(n, f"sw{n}")
            candidate = placed(name, "sensor", spatial, MANUAL)
            if candidate:
                item["spatial"] = candidate
        records.append(item)
    for d, (device, label, wire) in enumerate(zip(DEDICATED_DEVICES, seed["dedicated_labels"], DEDICATED_WIRES), 1):
        availability = "unused" if d in {6, 20} else "optional" if d in {5, 7, 8, 18, 19} else "used"
        kind = "tilt" if d in {17, 18} else "microswitch" if d == 19 else "leaf" if d in {10, 12, 14, 16} else "unknown" if d in {1, 2, 3, 4, 5, 6} else "button"
        # Repeat the printed merged cell; do not infer a per-header split.
        ground = ("BLK", "J2-P1/11 and J3-P10") if d <= 16 else ("BLK", "J13-P10")
        dedicated = {
            "id": f"switch.d{d}-{slug(label)}", "label": label, "kind": "switch",
            "binding": {"group": "pinmame.input.switch", "device": device},
            "aliases": alias("manual.switch", f"D{d}"),
            "availability": availability,
            "physical": {"switch_type": "unknown", "notes": "Factory dedicated chart prints NOT USED."} if availability == "unused" else {"switch_type": kind, "location": "flipper assembly" if d in {10, 12, 14, 16} else "cabinet" if d in {9, 11, 13, 15} else "cabinet or backbox", "quantity": 1},
            "wiring": {"board": "SAM CPU/Sound dedicated input", "drive_wire": wire[0], "drive_connection": wire[1], "return_wire": ground[0], "return_connection": ground[1]},
            "spatial": na("unused" if availability == "unused" else "cabinet_or_service", MANUAL),
            "provenance": prov(MANUAL, CORE),
        }
        if d in {10, 12, 14, 16}:
            dedicated["spatial"] = na("internal_nonvisual", MANUAL)
            dedicated["physical"]["notes"] = "Factory p.6 identifies a flipper-assembly EOS contact under the playfield. Like other curated EOS contacts it is classified internal_nonvisual; its flipper's coil anchor is the flipper pivot."
        elif kind == "unknown" and availability != "unused":
            dedicated["physical"]["notes"] = "Factory dedicated chart names a coin sensing circuit; it does not establish its contact construction as a cabinet pushbutton."
        elif d in {9, 11, 13, 15}:
            peer = d + 4 if d in {9, 11} else d - 4
            dedicated["physical"]["notes"] = f"One contact of the same double-stacked cabinet button as D{peer}; quantity counts this contact, not a separate button body."
        elif d in {7, 8}:
            dedicated["physical"]["notes"] = "For the outlane posts of United Kingdom machines only. The chart prints the part of the flipper buttons' contacts, 180-5160-01, Cabinet Side."
        elif d == 19:
            dedicated["physical"]["notes"] = "The chart prints 180-5119-02, Below P/F, IF USED. That part is the roller micro switch of the trough; no drawing of this manual shows a ticket switch on the playfield."
        if availability != "unused":
            dedicated["normally_closed"] = d in {10, 12, 14, 16}
        records.append(dedicated)
    for n in range(1, 9):
        records.append({
            "id": f"dip.{n}", "label": f"CPU/Sound DIP switch {n}", "kind": "dip_switch",
            "binding": {"group": "pinmame.input.dip", "device": n},
            "aliases": alias("manual.dip", f"SW1-{n}"), "availability": "used",
            "physical": {"switch_type": "dip", "location": "CPU/Sound board between J3 and J13"},
            "spatial": na("dip_switch", MANUAL), "provenance": prov(MANUAL, CORE),
        })
    return records


COIL_EFFECTS = {
    12: "Raises the bars; they stay up on their latch.",
    19: "Releases the latch, and the bars fall closed.",
    20: "Raises the post into the left wire ramp while it is driven and drops it when the drive ends.",
}


def coil_wiring(n: int) -> dict:
    value = {"board": "SAM I/O Power Driver", "driver_transistor": f"Q{n}", "control_wire": COIL_CONTROL_WIRE[n-1], "control_connection": COIL_CONTROL_PIN[n-1]}
    if n <= 12 or n == 21:
        value.update(power_wire="YEL-VIO", power_connection="J10-P9/10", nominal_voltage_v=50, voltage_type="dc")
    elif n <= 16:
        value.update(power_wire="GRY-YEL via flipper feed" if n % 2 else "BLU-YEL via flipper feed", power_connection="J10-P6/7", nominal_voltage_v=50, voltage_type="dc")
    elif n in {17, 18, 19, 20}:
        value.update(power_wire="BRN", power_connection="J7-P1", nominal_voltage_v=20, voltage_type="dc")
    elif n == 24:
        value.update(power_wire="RED", power_connection="J16-P4-8", nominal_voltage_v=5, voltage_type="dc")
    else:
        value.update(power_wire="ORG", power_connection="J6-P10", nominal_voltage_v=20, voltage_type="dc")
    return value


def output_records(seed: dict, spatial: dict, coil_rows: list[list[str]], lamp_rows: list[list[str]]) -> list[dict]:
    result = []
    for n, label in enumerate(seed["coil_labels"], 1):
        flash = n in seed["flasher_coils"]
        optional = n in seed["optional_coils"]
        on_backpanel = n in set(seed["backpanel_flashers"]) | {4, 12, 19, 32}
        physical = {"location": "backpanel" if on_backpanel else "playfield", "quantity": 1}
        if optional:
            physical = {"notes": "The factory chart calls Q24 an optional 5 V coil. Other S.A.M. manuals name the same channel a coin meter; no playfield device of this machine uses it, and the ROM's coil test skips it."}
        if coil_rows[n-1][-1] != "— (printed blank)":
            physical["part_number"] = coil_rows[n-1][-1]
        if n == 21:
            physical["notes"] = "Q21 uses the separate 50 V step-up board 520-5254-00; the standard low-side control connector remains J7-P7."
        if n == 32:
            physical["notes"] = "Assembly sheet p.118 names a 25-1240 coil / 090-5034-ND, but the coil chart p.10 and board diagram p.123 print 26-1200 / 090-5044-ND, the part number kept here. Either coil moves the same post from the same output. Board p.123 and ROM diagnostic independently show orange 20 V feed; p.10's brown feed is a chart error."
        if n in COIL_EFFECTS:
            physical["notes"] = COIL_EFFECTS[n]
        item = {
            "id": coil_id(n, seed), "label": label, "kind": "flasher" if flash else "coil",
            "binding": {"group": "pinmame.output.solenoid", "device": n},
            "aliases": alias("manual.coil", f"Q{n}"), "availability": "optional" if optional else "used",
            "physical": physical, "wiring": coil_wiring(n), "provenance": prov(MANUAL, CORE, *([RUNTIME_COIL] if n != 24 else []), *([MANUAL_ASSEMBLY] if n in {12, 19, 32} else []), *([SCRIPT] if n in COIL_EFFECTS else [])),
        }
        if optional:
            item["spatial"] = na("cabinet_or_service", MANUAL, RUNTIME_COIL)
        elif n in COIL_OBJECTS:
            item["spatial"] = placed(COIL_OBJECTS[n], "emitter" if flash else "effect", spatial, MANUAL,
                                     ident=f"placement.coil-{n}.{slug(COIL_OBJECTS[n])}")
            if n in COIL_ANCHOR_NOTES:
                item["physical"]["notes"] = (item["physical"].get("notes", "") + " " + COIL_ANCHOR_NOTES[n]).strip()
        elif n in DROP_BANKS:
            item["spatial"] = bank_midpoint(n, spatial)
        result.append(item)
    for n in range(33, 67):
        availability = "used" if n == 33 else "unused"
        result.append({
            "id": f"signal.solenoid-{n}", "label": "Synthetic game-on signal" if n == 33 else f"Unused SAM solenoid capacity {n}",
            "kind": "virtual",
            "binding": {"group": "pinmame.output.solenoid", "device": n},
            "aliases": alias("pinmame.solenoid", n), "availability": availability,
            "spatial": na("virtual", CORE), "provenance": prov(CORE),
        })
    for n, label in enumerate(seed["lamp_labels"], 1):
        row = lamp_rows[n-1]
        col = (n - 1) // 8
        ret = (n - 1) % 8
        used = n not in seed["unused_lamps"]
        kind = "cabinet_or_service" if n in seed["cabinet_lamps"] else None
        item = {
            "id": f"lamp.{n}-{slug(label)}", "label": label, "kind": "lamp",
            "binding": {"group": "pinmame.output.lamp", "device": n},
            "aliases": alias("manual.lamp", n), "availability": "used" if used else "unused",
            "physical": {"part_number": row[-1], "quantity": 1} if used else {"notes": "Factory table prints NOT USED."},
            "wiring": {"board": "SAM I/O Power Driver lamp matrix", "driver_transistor": f"Q{33+col}", "drive_wire": LAMP_COLUMN_WIRES[col], "drive_connection": LAMP_COLUMN_PINS[col], "return_wire": LAMP_RETURN_WIRES[ret], "return_connection": LAMP_RETURN_PINS[ret], "nominal_voltage_v": 18, "voltage_type": "dc"},
            "provenance": prov(MANUAL, CORE),
        }
        if not used or kind:
            item["spatial"] = na("unused" if not used else kind, MANUAL)
        elif ("lamp", n) not in register.PLAN:
            candidate = placed(f"l{n}", "emitter", spatial, MANUAL)
            if candidate:
                item["spatial"] = candidate
        result.append(item)
    # The public controller profile reserves 1..339; this game selects only
    # the 80-column SAM lamp extension. Preserve the rest as explicit capacity.
    for n in range(81, 340):
        result.append({
            "id": f"lamp.capacity-{n}", "label": f"Unused SAM lamp capacity {n}", "kind": "virtual",
            "binding": {"group": "pinmame.output.lamp", "device": n},
            "aliases": alias("pinmame.lamp", n), "availability": "unused",
            "spatial": na("virtual", CORE), "provenance": prov(CORE),
        })
    result.append({
        "id": "gi.aggregate", "label": "Aggregate general illumination", "kind": "gi",
        "binding": {"group": "pinmame.output.gi", "device": 0}, "aliases": alias("pinmame.gi", 0),
        "availability": "used",
        "physical": {"quantity": 31, "part_number": "#44", "notes": "One public address stands for all four circuits of the manual (PDF p.125): J15-P6 to P1, upper playfield, emitters 1-6; J15-P7 to P2, left edge and lower right flipper, emitters 7-18; J15-P9 to P4, lower right playfield, emitters 19-24; J15-P8 to P3, back panel, emitters 25-31 from left to right. The last circuit also feeds two bulbs in a United States coin door (three in a European one), which are not placed. The manual says that the quantities may change during production."},
        "provenance": prov(MANUAL, CORE),
    })
    return result


def mechanism_records(seed: dict) -> list[dict]:
    groups = [
        ("four-ball-trough", "Four-ball trough and stacking opto", "other", [1], [18,19,20,21,22,23], "The trough under the apron slopes down to the right. Drained balls enter at the left and roll past SW18, SW19 and SW20 to the up-kicker, where the last ball rests between the optos of SW21. Each switch reads 1 while its seat is occupied, so four balls at rest hold SW18-SW21. Q1 lifts the ball at SW21 into the shooter lane (SW23) and the others roll one seat on. SW22 is a second beam above SW21: it sees a ball stacked on the one at the up-kicker, a jam. Start with four balls in the trough."),
        ("shooter-and-vuk", "Shooter, auto-launch and shooter VUK", "kicker", [2,3], [3,23,51], "SW23 holds the served ball in the shooter lane; the plunger or Q2 launches it. A ball that drops into the vertical up-kicker holds SW3; Q3 kicks it up into the shooter tube, and it passes the gate SW51 on the shooter wire ramp and lands on the upper playfield. SW3 still at 1 after Q3 is a jam."),
        ("left-vuk-transfer", "Left VUK and transfer trough", "kicker", [4], [55,56,59], "A ball that enters the left up-kicker behind the back panel holds SW55. Q4 kicks it up through the tube, where it breaks the beam SW56, onto the upper playfield. The transfer trough is a separate way out: a ball that leaves the upper playfield through the back panel enters the trough behind it at the top, breaks the beam SW59, and the trough's curved floor guides it out at the bottom onto the lower playfield. No coil moves it there."),
        ("left-eight-bank", "Eight-bank left drops", "drop_target_bank", [5,6], list(range(33,41)), "Eight latched targets, SW33 at the bottom to SW40 at the top, each interrupt a slotted opto. A struck target stays down and holds its switch at 1. Two reset mechanisms of four targets each lift them again: Q5 the lower half SW33-SW36, Q6 the upper half SW37-SW40, independently of each other."),
        ("middle-four-bank", "Four-bank middle drops", "drop_target_bank", [7], list(range(10,14)), "Four latched targets, SW10 to SW13 from left to right, each interrupt a slotted opto. A struck target stays down and holds its switch at 1 until Q7 lifts the whole bank through one bracket."),
        ("right-four-bank", "Four-bank right drops", "drop_target_bank", [8], list(range(4,8)), "Four latched targets, SW4 at the bottom to SW7 at the top, each interrupt a slotted opto. A struck target stays down and holds its switch at 1 until Q8 lifts the whole bank through one bracket."),
        ("three-pops", "Three pop bumpers", "other", [9,10,11], [30,31,32], "Each skirt closes its own blade switch, and the ROM fires that bumper's coil: SW30 and Q9 left, SW31 and Q10 right, SW32 and Q11 bottom. The cap lamps are separate matrix outputs."),
        ("jail-bars", "Ace-in-the-Hole jail bars and latch", "toy", [12,19], [57,58,63], "Two bars hang in front of the hole in the middle of the back panel. Q12 raises them; a latch keeps them up and SW63 reads 1. Q19 releases the latch, the bars fall closed and SW63 returns to 0. A ball that strikes the closed bars from the front pulses SW57. With the bars up a ball can enter the hole; once they fall it is locked behind them and holds SW58 at 1, and a hit on the bars lets go of SW58 for a moment. Raising the bars frees the ball."),
        ("left-ramp", "Reverse-O-Matic left ramp and up post", "diverter", [20], [54], "A ball shot up the left ramp passes the beam SW54 on the ramp's hood, turns round and returns on the left wire ramp. While Q20 is driven its post stands in the wire ramp and stops the ball there; when the drive ends the post drops and the ball rolls on."),
        ("right-ramp", "Right ramp down post", "gate", [32], [9,52,53], "A ball enters the right steel ramp through the gate SW9, breaks the beam SW52 and reaches the upper playfield. While Q32 is driven its post, which hangs from the back panel, stands in the ramp and holds the ball before the upper playfield; when the drive ends the post lifts and the ball rolls on. A ball that leaves the upper playfield by the right wire ramp passes the gate SW53."),
        ("playfield-flippers", "Four independently driven flippers", "other", [13,14,15,16], [], "Upper left/right Q13/Q14 and lower left/right Q15/Q16 are distinct factory coil/EOS assemblies. The left and right cabinet buttons are double-stacked: half travel closes the lower N.O. button D9/D11, full press also closes the corresponding upper N.O. button D13/D15. D10/D12/D14/D16 are N.C. EOS contacts that open about 1/16 inch into the stroke. The factory CPU applies an initial 40 ms kick and then 1 ms pulses every 12 ms while held; a forced rebound closing EOS requests another kick. The older table deliberately comments Q13/Q14 callbacks for SAM fastflips and rotates upper flippers from its lower callbacks; the 2018 and pinned scripts use separate upper callbacks. Both implementations model four physical flippers."),
        ("slings-and-eject", "Slingshots and eject popper", "kicker", [17,18,21], [26,27,49], "Each slingshot has two blade switches on one matrix address, SW26 left and SW27 right, and the ROM fires Q17 or Q18. The eject hole at the bumpers is separate: a ball in it holds SW49, and Q21, fed with 50 V through a step-up board, kicks it out."),
    ]
    result = []
    for ident, label, kind, qs, sws, behavior in groups:
        result.append({
            "id": f"mechanism.{ident}", "label": label, "kind": kind,
            "actuators": [coil_id(n, seed) for n in qs],
            "sensors": [switch_id(n, seed) for n in sws],
            "behavior": behavior, "provenance": prov(MANUAL, MANUAL_ASSEMBLY, SCRIPT, *([RUNTIME_SWEEP] if sws else [])),
        })
    return result


def sources(seed: dict, spatial: dict) -> list[dict]:
    sweep, retained = load(SWEEP_PATH), load(ROOT / register.REGISTER_SEED)["retained_artifacts"]
    def excerpt(ident: str, path: Path, locator: str) -> dict:
        by = "curator" if path in {ERRATA_EXCERPT, PARTS_EXCERPT, SOURCE_EXCERPT, DIAG_EXCERPT, MINI_EXCERPT, SERVICE_EXCERPT} else "candidate pass; curator correction"
        reviewed = path in {PARTS_EXCERPT, SOURCE_EXCERPT, DIAG_EXCERPT, MINI_EXCERPT, SERVICE_EXCERPT, ERRATA_EXCERPT}  # full manual tables/assemblies remain candidate
        return {"id": ident, "locator": locator, "path": path.relative_to(ROOT).as_posix(), "sha256": sha(path), "method": "mixed", "transcribed_by": by, "reviewed": reviewed}
    records = [
        {"id": MANUAL, "kind": "manual", "uri": "https://sternpinball.com/wp-content/uploads/2018/11/World_Poker_Tour_Manual.pdf", "sha256": seed["manual_sha256"], "locator": "PDF pp. 6-11, 113, 123, 125-126, 129, 164, 166-167 and 179; printed DR.4-9 and Sec.5 Ch.1-4", "license": "NOASSERTION", "attribution": "Stern Pinball", "excerpts": [excerpt("wpt-address-tables", MANUAL_EXCERPT, "PDF pp.6-7,8,10,125-126"), excerpt("wpt-wiring-reconciliation", DIAG_EXCERPT, "PDF pp.10,118,123,129,179"), excerpt("wpt-card-display-board", MINI_EXCERPT, "PDF pp.7,166-167")]},
        {"id": MANUAL_ASSEMBLY, "kind": "manual", "uri": "https://sternpinball.com/wp-content/uploads/2018/11/World_Poker_Tour_Manual.pdf", "sha256": seed["manual_sha256"], "locator": "PDF pp.74 and 90-119, printed Sec.4 Ch.1 p.50 and Ch.2 pp.66-93", "license": "NOASSERTION", "attribution": "Stern Pinball", "excerpts": [excerpt("wpt-mechanisms", MECH_EXCERPT, "PDF pp.98-119"), excerpt("wpt-switch-parts-and-opto-wiring", PARTS_EXCERPT, "PDF pp.74, 90-91, 104-105, 113-119 and 164")]},
        {"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": seed["pinmame_revision"], "locator": "src/wpc/sam.c WPT INITGAME, LED board and SAM I/O; src/wpc/core.c", "excerpts": [excerpt("wpt-core-topology", SOURCE_EXCERPT, "sam.c 923-1009, 1373-1398, 2361-2378, 2448; core.c 2117-2163"), excerpt("wpt-card-display-routing", MINI_EXCERPT, "sam.c 923-1009 and 2361-2378")]},
        {"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": seed["pinmame_revision"], "locator": "46 wpt_ drivers pinned native catalog"},
        {"id": SCRIPT, "kind": "vpx_script", "uri": "external:source-checkouts/vpxtable_scripts/World Poker Tour (Stern 2006) v.2.3.1.vbs", "revision": "0c036bb61b4b4e8c778c37559f6795df8cd1521e", "sha256": "d44738c5fa4693a8b096f226399f3ea2f81c985a1e780c33d012acf7d2bc390a", "locator": "controller switch, solenoid and ball-routing callbacks", "known_working": True, "license": "NOASSERTION", "attribution": "VPX table script authors", "excerpts": [excerpt("wpt-script-routing", SOURCE_EXCERPT, "v2.3.1 lines 304-307, 539-574, 735-767, 910-911, 1094, 2649-2664")]},
        {"id": TABLE, "kind": "vpx_table", "uri": "external:vpx-sources/stern/world-poker-tour-2006/wpt-062018a/wpt 062018a.vpx", "sha256": spatial["table_sha256"], "locator": "vpxtool v0.33.3 extraction; 952x2250 VPU; object centres and extraction manifest " + spatial["table_manifest_sha256"], "license": "NOASSERTION", "attribution": "VPX table author", "excerpts": [{"id": "wpt-table-object-centres", "locator": "vpxtool gameitems named lN/swN/ScoopTrigger and Dn, plus the script-bound spinners, bumpers, slings, flippers, kickers, post and flasher bulb lights; drawing_reconciliation records the factory DR.5/7/9 check", "path": SPATIAL_PATH.relative_to(ROOT).as_posix(), "sha256": sha(SPATIAL_PATH), "method": "mixed", "transcribed_by": "candidate pass; curator review", "reviewed": False}, excerpt("wpt-card-display-centres", MINI_EXCERPT, "script.vbs lines 1318-1389; Light.D18 through Light.D473 centres")]},
        {"id": TABLE_OLD, "kind": "vpx_table", "uri": "external:vpx-sources/stern/world-poker-tour-2006/world-poker-tour-stern-2006/World Poker Tour (Stern 2006).vpx", "sha256": "92a9720af51c825c9603d9dc78acc2423b7f86c907e1c4a6e92393156a22d9b8", "locator": "Alternate 952x2250 VPX, wpt_140a, extraction manifest 368e8262d51e6db70f8f05a8919f008d8d0a92340d29b1527ff8e9c700ada9e6; embedded script ad1b9829 comments Q13/Q14 for SAM fastflips but its lower callbacks rotate the upper flippers", "license": "NOASSERTION", "attribution": "VPX table author", "excerpts": [excerpt("wpt-alternate-table", SOURCE_EXCERPT, "alternate table/script comparison")]},
        {"id": RUNTIME, "kind": "service_diagnostic", "uri": "external:review-artifacts/stern.world-poker-tour.2006/session-20260930/wpt-switch-test-pinned-frames-run.json", "revision": seed["pinmame_revision"], "sha256": PINNED_SWITCH_TRACE_SHA256, "locator": "Verified pinned native DLL SHA-256 " + PINNED_LIBRARY_SHA256 + "; fresh wpt_140a ROM Switch Test: SW3/21/63 public level 1 reports SHOOTER LANE VUK, TROUGH #1 (R), JAIL BARS UP; committed scenario SHA-256 84ebcccc31bb7942bbefac737d3b88fa0bc1f786ae6c3e501ec861954961ec5a"},
        {"id": RUNTIME_COIL, "kind": "service_diagnostic", "uri": "external:review-artifacts/stern.world-poker-tour.2006/session-20260930/wpt-coil-diagnostic-pinned-frames-run.json", "revision": seed["pinmame_revision"], "sha256": PINNED_COIL_TRACE_SHA256, "locator": "Verified pinned native DLL SHA-256 " + PINNED_LIBRARY_SHA256 + "; fresh wpt_140a Single Coil Test DMD sweep: displayed Q1-23 and Q25-32 labels, Q24 skipped; actions after Q24 are offset from host labels; Q32 ORG/BLK-GRY; next AUX1 selector is diagnostic #33, distinct from public synthetic game-on 33", "excerpts": [excerpt("wpt-coil-diagnostic", DIAG_EXCERPT, "V14.0 Single Coil Test DMD sweep")]},
        {"id": RUNTIME_SWEEP, "kind": "service_diagnostic", "uri": "external:review-artifacts/" + sweep["run"], "revision": seed["pinmame_revision"], "sha256": sweep["run_sha256"], "locator": f"Fresh wpt_140a ROM Switch Test on the pinned native DLL SHA-256 {sweep['library_sha256']}: each of the {len(sweep['switches'])} matrix switches in use held at public level 1 while the DMD prints its name, number and wires; committed scenario SHA-256 {sweep['scenario_sha256']}", "excerpts": [{"id": "wpt-switch-sweep-readings", "locator": "the reading and the digest of each cited frame", "path": SWEEP_PATH.relative_to(ROOT).as_posix(), "sha256": sha(SWEEP_PATH), "method": "manual", "transcribed_by": "curator", "reviewed": True}]},
        {"id": register.PHOTO_SOURCE, "kind": "human_review", "uri": "external:review-artifacts/" + retained["directory"], "sha256": retained["manifest_sha256"], "locator": "Four photographs of one machine from above with its glass off (Pinside post 2148929), a stripped board (post 4346443) and a back panel from behind (post 7445566), each with its URL, time and digest in pictures/index.json; the crops and both blind readings of every part are retained beside them.", "license": "NOASSERTION", "attribution": "Pinside forum members, the photographs' owners"},
        {"id": register.REGISTER_SOURCE, "kind": "human_review", "uri": "internal:" + register.REGISTER_SEED, "sha256": sha(ROOT / register.REGISTER_SEED), "locator": f"Playfield register of the archived table's board picture, the manual's drawings (PDF pp.7, 9, 11, 125) and the photographs (tools/world_poker_tour_register.py; camera seed {register.CAMERA_SEED}, SHA-256 {sha(ROOT / register.CAMERA_SEED)})", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors"},
        {"id": SB163, "kind": "service_bulletin", "uri": "external:manuals/by-machine/stern.world-poker-tour.2006/sb163.pdf", "sha256": "da0f791a94e0c02cac1ad7288d41dcbc4da916232be42c8e756e3e70b350ae49", "locator": "Stern Service Bulletin 163, July 24 2006, p.1: unstable CPU/Sound PCB flash can cause resets or endless multiball; replacement 520-5246-00", "license": "NOASSERTION", "attribution": "Stern Pinball", "excerpts": [excerpt("wpt-sb163", SERVICE_EXCERPT, "Bulletin 163 p.1")]},
        {"id": SB164, "kind": "service_bulletin", "uri": "external:manuals/by-machine/stern.world-poker-tour.2006/sb164.pdf", "sha256": "b7d0f5274dd0477f727a8f4fa0d7388821f826f112b2267a3d7b2bfc3c5ecb28", "locator": "Stern Service Bulletin 164, August 22 2006, p.1-2: SAM game-code update and backup procedure with CPU/Sound DIP #8", "license": "NOASSERTION", "attribution": "Stern Pinball", "excerpts": [excerpt("wpt-sb164", SERVICE_EXCERPT, "Bulletin 164 pp.1-2")]},
        {"id": CALLOUTS, "kind": "human_review", "uri": "internal:" + CALLOUT_PATH.relative_to(ROOT).as_posix(), "sha256": sha(CALLOUT_PATH), "locator": "2026-10-01 factory location-drawing callout check of DR.5/DR.7/DR.9 (PDF pp.7, 9, 11): every numbered box transcribed independently on the retained 200 dpi renders, verifier corrections recorded with their reasons, per-page control and callout fits; a table placement whose own box lands within 0.07 normalized under both fits is validated (tools/drawing_callouts.py). Reads, overlays and generator are retained under review-artifacts with a pinned manifest.", "license": "NOASSERTION", "attribution": "PinMAME game definitions contributors"},
        {"id": SB, "kind": "service_bulletin", "uri": "external:manuals/by-machine/stern.world-poker-tour.2006/sb165.pdf", "sha256": "40cf83f3109c7adcdfffebebaa16022f18597da12ebcbcfcee3b7f601fbe042c", "locator": "Stern Service Bulletin 165, dated September 19 2006: pre-v1.11 drop-target serve auto-launch behavior vs v1.11+", "license": "NOASSERTION", "attribution": "Stern Pinball", "excerpts": [excerpt("wpt-sb165", SERVICE_EXCERPT, "Bulletin 165 p.1")]},
    ]
    records[0]["excerpts"].append(excerpt("wpt-sw56-erratum", ERRATA_EXCERPT, "PDF pp.6-7,116-117; cross-manual tilt-note reconciliation"))
    for ident, reference in REFERENCE_MANUALS.items():
        records.append({
            "id": ident, "kind": "manual", "uri": reference["uri"],
            "sha256": reference["sha256"], "locator": reference["locator"],
            "license": "NOASSERTION", "attribution": "Stern Pinball, Inc.",
            "excerpts": [excerpt(f"{ident}-tilt-note", ERRATA_EXCERPT, reference["locator"])],
        })
    return records


def check_sweep(definition: dict) -> None:
    """The ROM's switch test names every matrix switch in use, with the wires of the record."""
    readings = {int(number): item for number, item in load(SWEEP_PATH)["switches"].items()}
    used = {item["binding"]["device"]: item for item in definition["inputs"]
            if item["binding"]["group"] == "pinmame.input.switch" and 1 <= item["binding"]["device"] <= 64 and item["availability"] != "unused"}
    if set(readings) != set(used):
        raise ValueError(f"switch test and record differ: {sorted(set(readings) ^ set(used))}")
    for number, item in used.items():
        if readings[number]["wires"] != f"{item['wiring']['drive_wire']} / {item['wiring']['return_wire']}":
            raise ValueError(f"switch {number}: the ROM prints {readings[number]['wires']}")


def build(seed: dict, spatial: dict, measured: dict) -> dict:
    manual_text = MANUAL_EXCERPT.read_text(encoding="utf-8")
    switch_rows = parse_manual_rows(manual_text, "| # | Literal switch name", 64)
    lamp_rows = parse_manual_rows(manual_text, "| # | Printed bulb type", 80)
    coil_rows = parse_manual_rows(manual_text, "| # | Literal coil / flash lamp", 32)
    # No transcribed address may silently lose its manual identity.
    assert len(seed["switch_labels"]) == 64 and len(seed["dedicated_labels"]) == 24
    assert len(seed["lamp_labels"]) == 80 and len(seed["coil_labels"]) == 32
    assert all(spatial["bounds"][k] == v for k, v in {"left":0,"top":0,"right":952,"bottom":2250}.items())
    mapped = set(SWITCH_OBJECTS.values()) | set(COIL_OBJECTS.values()) | {f"sw{t}" for bank in DROP_BANKS.values() for t in bank}
    assert mapped <= set(spatial["objects"]), sorted(mapped - set(spatial["objects"]))
    assert "sw43" not in spatial["objects"], "the unbound sw43 trigger must not stand for the SW43 spinner"
    catalog_drivers = [d for d in json.loads((ROOT/"catalog/pinmame.json").read_text(encoding="utf-8"))["drivers"] if d["id"].startswith("wpt_")]
    assert len(catalog_drivers) == 46 and all(d["root_driver"] == "wpt_140a" for d in catalog_drivers)
    drivers = []
    for entry in catalog_drivers:
        driver = {k: entry[k] for k in ("id", "description", "year", "manufacturer", "flags")}
        if entry["id"] != "wpt_140a":
            driver["clone_of"] = "wpt_140a"
        driver["physical_compatibility"] = "identical"
        version_prefix = re.match(r"wpt_(\d{3})", entry["id"])
        assert version_prefix is not None
        serve_rule = ("Before v1.11: Bulletin 165 says three down drops during serve can trigger an immediate auto-launch."
                      if int(version_prefix.group(1)) < 111 else
                      "V1.11 or later: Bulletin 165 says three down drops during serve are spotted without auto-launch.")
        driver["variant_notes"] = "Same 2006 factory WPT hardware; description identifies firmware and language. " + serve_rule
        drivers.append(driver)
    assert [item["controller_index"] for item in spatial["mini_displays"]] == list(range(1, 15))
    displays = [{
        "id": "display.main-dmd", "label": "Backbox 128x32 dot-matrix display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
        "spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(MANUAL, CORE, RUNTIME),
    }]
    for n in range(1, 15):
        center = spatial["mini_displays"][n - 1]
        assert center["center_pixel"] == f"D{18+35*(n-1)}"
        displays.append({
            "id": f"display.card-{n}", "label": f"Playfield poker-card mini dot matrix block {n}", "kind": "dmd",
            "controller_index": n, "width": 5, "height": 7, "physical_location": "playfield",
            "spatial": {"status": "observed", "placements": [{
                "id": f"placement.card-{n}-display", "role": "display", "space": "playfield",
                "x": center["x"], "y": center["y"], "provenance": prov(MANUAL, CORE, TABLE, status="observed"),
            }]},
            "provenance": prov(MANUAL, CORE, TABLE, RUNTIME),
        })
    definition = {
        "format": "pinmame-machine-definition", "schema_version": 2,
        "machine": {"id": MACHINE, "name": "World Poker Tour", "manufacturer": "Stern", "year": 2006, "kind": "physical_pinball", "ipdb_id": 5134, "opdb_id": "G5poe-MQrb5", "playfield": {"width": 952, "height": 2250, "units": "vpx", "provenance": prov(TABLE)}},
        "coverage": {"status": "author_ready", "missing": [], "dimensions": {
            "catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated",
            "mechanisms": "validated", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "validated",
        }},
        "controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
        "drivers": drivers,
        "inputs": input_records(seed, spatial["objects"], switch_rows),
        "outputs": output_records(seed, spatial["objects"], coil_rows, lamp_rows),
        "displays": displays, "mechanisms": mechanism_records(seed), "relationships": [],
        "sources": sources(seed, spatial), "knowledge": {"path": KNOWLEDGE.relative_to(ROOT).as_posix(), "status": "complete"},
        "conflicts": [
            {"id": "conflict.q32-coil", "path": "outputs.coil.32", "status": "ignored", "description": "Factory coil chart p.10 and board diagram p.123 print Q32 26-1200 / 090-5044-ND while the specific down-post assembly sheet p.118 prints 25-1240 / 090-5034-ND. The p.10 brown feed is separately resolved as a chart error by p.123 and the ROM's orange board feed. Resolution path: read the installed Q32 coil's sleeve marking or a revision-controlled Stern bill of materials for the down-post assembly.", "rationale": "Only the winding of one coil is open. Every source names the same output, supply, post and place, so either coil gives the same recreation.", "source_refs": [MANUAL, MANUAL_ASSEMBLY, RUNTIME_COIL]},
        ],
    }
    # Factory location-drawing callouts promote the table placements they confirm.
    drawing_callouts.apply_to_definition(definition, load(CALLOUT_PATH), CALLOUTS)
    register.apply(definition, measured)
    for item in definition["inputs"] + definition["outputs"]:
        category, address = item["binding"]["group"].rsplit(".", 1)[1], item["binding"]["device"]
        if item["availability"] != "unused" and (roles := SWITCH_ROLES.get(address) if category == "switch" else OUTPUT_ROLES.get((category, address))):
            item["roles"] = roles
    check_sweep(definition)
    return definition


CALLOUT_PAGE_KINDS = {"pdf-7": "switch", "pdf-9": "lamp", "pdf-11": "coil"}


def callout_check(definition: dict) -> dict:
    """The drawing callout check's report record, recomputed from the committed seed."""
    seed = json.loads(CALLOUT_PATH.read_text(encoding="utf-8"))
    decisions = drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition))
    return drawing_callouts.summary(seed, decisions, CALLOUT_PATH.relative_to(ROOT).as_posix(), sha(CALLOUT_PATH)) | {"excluded": seed["excluded_checks"]}


def callout_sentence(check: dict) -> str:
    return (f"The factory location drawings confirm {check['validated']} of the {check['checked']} table placements they can check: every numbered box on "
            "DR.5/DR.7/DR.9 was transcribed independently, each page was fitted against its jet-bumper and flipper-pivot controls and against its other "
            "boxes, and a placement validates when its own box lands within 0.07 normalized under both fits "
            f"(`{check['seed']}`). {len(check['excluded'])} placements are left out of that check because their box stands away from the part; the register below confirms them.")


def knowledge(seed: dict, check: dict, measured: dict) -> str:
    figures = measured["figures"]
    panel, raised, trough = figures["panel"], figures["raised"], figures["trough"]
    widest = max(panel, key=lambda name: panel[name]["apart_worst"])
    return f"""# World Poker Tour (Stern, 2006)

Coverage: **author-ready**. Every used switch, output, display and mechanism has its name, wiring, rest state, place and behaviour. One recorded disagreement, the part number of coil Q32, does not reach a recreation.

## Identity and source order

All 46 pinned `wpt_*` drivers are firmware or language versions of the same 2006 S.A.M. game. The factory manual is authoritative for parts, wiring and mechanisms; the pinned known-working VPX v2.3.1 script explains ball routes and controller causality; PinMAME defines the public addresses. Bulletin 165 describes a rule change: before v1.11, three targets dropped during the serve launched the ball automatically; v1.11 and later spot the targets and do not launch. That is the ROM's work, not hardware.

Stern Service Bulletin 163 (July 24 2006) replaces CPU/Sound boards whose unstable flash causes resets or endless multiball with board 520-5246-00. Bulletin 164 (August 22 2006) describes the code update through CPU/Sound DIP #8 and the USB port. Neither changes the playfield.

## Switches

The ROM's Switch Test was run with each of the 60 matrix switches in use held at public level 1. It prints every switch's name and wire colours, and all of them match the chart. Public 1 is the closed contact for each of them, so all matrix contacts rest open, the optos' outputs included; drive them with 1 when a ball or target actuates them. The four end-of-stroke contacts (D10, D12, D14, D16) are the only ones that rest closed.

**SW54 is the left ramp, SW59 the transfer trough.** The assembly page of the trough (PDF p.119) prints `SW. 54` beside its two opto boards. That is a misprint: the wiring of the opto amplifier boards (PDF p.164) takes the trough's pair to TAN-ORG, SW59, and the left ramp's pair to WHT-BLU, SW54; the parts page (PDF p.74) lists 52, 54, 56 and 59 as four pairs; the ROM names both; and the harness of a photographed machine carries the label SW.59. In the retained tables `ScoopTrigger` sets 54; it stands on the left ramp. The `sw54` handler has no object there.

SW56 is the beam in the left VUK's tube. Its cabinet footnote on PDF p.7 is left-over plumb-bob text, as the Ripley's and Batman manuals show. SW26 and SW27 have two blade switches each. The four return and out lanes use the assembly 500-6227-04, whose contact the manual does not describe. SW15 needs the optional Tournament Kit; the retained scripts pulse it with every serve, which a recreation should not copy.

## Ball transport and banked targets

Four balls rest in the trough under the apron at SW18, SW19, SW20 and SW21, from left to right. SW22 sees a ball stacked above SW21. Q1 lifts the ball at SW21 into the shooter lane, SW23, where the plunger or Q2 launches it. A ball in the shooter-lane VUK holds SW3; Q3 kicks it up the tube, past gate SW51 and over the shooter wire ramp to the upper playfield. The eject hole at the bumpers is SW49 with Q21, which has its own 50 V step-up board.

A ball in the left VUK behind the back panel holds SW55; Q4 kicks it up through the tube and the beam SW56 to the upper playfield. A ball leaves the upper playfield by the right wire ramp (gate SW53) or through the back panel into the transfer trough, a curved chute behind the panel: it enters at the top, breaks the beam SW59 and comes out at the bottom onto the lower playfield.

The right and middle four-banks have their own reset coils Q8 and Q7 and slotted optos SW4-7 and SW10-13. The left eight-bank has SW33-40 and two reset coils, Q5 for the lower four and Q6 for the upper four. A struck target stays down and holds its switch at 1 until its reset lifts it.

## Moving assemblies and routes

The Ace-in-the-Hole assembly hangs two bars in front of the hole in the middle of the back panel. Q12 raises them onto a latch, and SW63 reads 1; Q19 releases the latch, they fall closed and SW63 reads 0. A ball that strikes the closed bars pulses SW57. A ball locked behind them holds SW58 at 1, and a hit on the bars lets go of SW58 for a moment.

The left ramp passes the beam SW54, turns the ball round and returns it on the left wire ramp; Q20 raises a post there that holds the ball while it is driven. The right steel ramp starts at gate SW9 and passes the beam SW52; Q32 lowers a post from the back panel that holds the ball before the upper playfield while it is driven.

Four independent flippers use Q13-Q16 and the dedicated contacts D9-D16. The two side buttons are double-stacked: half travel closes the lower flipper's contact D9/D11, full travel also the upper one's D13/D15. The end-of-stroke contacts open about 1/16 inch into the travel. PDF p.129 specifies a 40 ms kick, then 1 ms pulses every 12 ms, and a new kick when a ball forces the flipper back. The older table turns its upper flippers from the lower callbacks; the 2018 and pinned scripts use the upper callbacks Q13/Q14.

## Lighting and display

Q22, Q23 and Q25-Q31 are nine flashers; Q26-Q30 are five domes along the back panel. Of the lamp matrix, 77 is unused, 1 and 2 are cabinet buttons, 3 is the Deal Again insert before the flippers, and 67, 68, 75 and 76 are blue bulbs on the back panel under the upper playfield's targets.

General illumination has four circuits on J15 but one public address, 0, which switches them together: six bulbs on the upper playfield (emitters 1-6), twelve along the left edge and at the lower right flipper (7-18), six at the lower right (19-24) and seven on the back panel (25-31). The back panel's circuit also feeds the coin door's bulbs. The manual says that the quantities may change during production.

The backbox has a 128x32 dot-matrix display. The 14-block LED board 520-5250-14 shows fourteen 5x7 poker cards through the playfield, two rows of seven. PinMAME publishes them as displays 1-7 (upper row, left to right) and 8-14 (lower row). Do not flatten their pixels into matrix lamps.

## Where the places come from

{callout_sentence(check)} Switch and lamp places are the table's own objects: the spinners `sw8s`/`sw43s` (the trigger `sw43` has no handler), bumpers `Bumper1b`-`Bumper3b`, the sling walls and the kicker `LaneKicker`. A coil's place is the part that it moves: flipper pivots, `BallRelease`, `LaneKicker`, eject hole `sw49`, `LeftPost`, bumpers and slings; Q2 shares SW23's point, and Q5-Q8 use the mean of their bank's targets. Flashers Q22/Q23/Q25/Q31 use the bulb-size lights `f22b`/`f23b`/`F25a`/`f31b`.

The register (`{register.REGISTER_SEED}`, `tools/world_poker_tour_register.py`) measures the rest and checks each result on a second, independent page:

- The 24 G.I. sockets of the playfield, the Deal Again insert, and the openings of SW14 and SW41 are holes in the archived table's picture of the drilled board. The drawing of the underside (PDF p.125) and a photograph of a stripped board show them within {max(check['offset'] for item in figures['positions'].values() for check in item['checks']):.3f}.
- The fourteen card displays and the bumper, spinner and flippers that the callout check leaves out are the table's objects; the stripped board or a drawing that shows the part itself confirms each.
- The trough levers SW18-SW20 are read on the stripped board, {trough['depth']} table units below the surface, the depth that puts SW20 on the drawing of the underside. The other two then lie within {max(item['offset'] for item in trough['levers'].values()):.3f} of the drawing. SW18 lies just outside that drawing's controls, but inside the photograph's. SW21 and SW22 share Q1's place.
- Everything on the back panel stands at y {next(iter(panel.values()))['y']}, the panel's face on the plan (PDF p.11). Its x comes from four photographs of one machine, and the factory drawings of the panel put each part within {max(item['apart'] for item in panel.values()):.3f} of it. With every read and the lens at their worst, the two stay within {panel[widest]['apart_worst']:.3f} (`{widest}`). The photographs show one machine from above; they were taken with one phone and share one lens. The transfer trough stands behind the panel; its place marks the right-hand opto board. The drawn post of Q32 stands in front of it, at y {panel['down-post']['seen_y']}.
- SW54 is the middle between its two boards on the ramp's hood, from the same photographs. With every read and the lens at their worst it moves {raised['left-ramp-opto']['worst']:.3f}. The gate SW44 is the table's object; the photographs put it {raised['left-orbit-gate']['offset']:.3f} away and the plan {raised['left-orbit-gate']['drawn_offset']:.3f}.

No position rests on one drawing alone. The report lists every figure, and names the parts that would pass their limit if the lens were 5 % off, more than the photographs' controls allow.

## What is not settled

Two pages give Q32 coil 26-1200, its assembly sheet 25-1240. Either moves the same post, so nothing waits for the answer; the sleeve of an installed coil would give it.

## Evidence

- Factory PDF SHA-256 `{seed['manual_sha256']}`; hashed excerpts are in `evidence/excerpts/stern/`.
- Pinned known-working script SHA-256 `d44738c5fa4693a8b096f226399f3ea2f81c985a1e780c33d012acf7d2bc390a`; retained 2018 VPX SHA-256 `baa4e6e2ec618ed667afc397dea2ee6cdc5c444f811395b42dd537cfec98c443`.
- Pinned native DLL SHA-256 `{PINNED_LIBRARY_SHA256}`; wpt_140a traces: switch sweep SHA-256 `{load(SWEEP_PATH)['run_sha256']}`, first Switch Test `{PINNED_SWITCH_TRACE_SHA256}`, Single Coil Test `{PINNED_COIL_TRACE_SHA256}`. ROM archive SHA-256 `b4f98abae8cecb80a603285357c39688182b90ef376c46c80de5facb4e302463`.
- Photographs, crops and readings: `review-artifacts/{load(ROOT / register.REGISTER_SEED)['retained_artifacts']['directory']}`.
- Stern service bulletins 163, 164 and 165 SHA-256 `da0f791a94e0c02cac1ad7288d41dcbc4da916232be42c8e756e3e70b350ae49`, `b7d0f5274dd0477f727a8f4fa0d7388821f826f112b2267a3d7b2bfc3c5ecb28` and `40cf83f3109c7adcdfffebebaa16022f18597da12ebcbcfcee3b7f601fbe042c`.
"""


def audit(definition: dict, spatial: dict, measured: dict) -> dict:
    devices = [item for group in ("inputs", "outputs", "displays") for item in definition[group]]
    placed_devices = [item for item in devices if item["spatial"].get("placements")]
    figures, views = measured["figures"], load(ROOT / register.CAMERA_SEED)
    lens = [f"{name} {item['apart'] + item['worst_with_changed_lens']:.3f}" for name, item in figures["panel"].items() if item["apart"] + item["worst_with_changed_lens"] > 0.02]
    lens += [f"{name} {item['worst_with_changed_lens']:.3f}" for name, item in figures["raised"].items() if item["worst_with_changed_lens"] > views["limit"]]
    return {
        "format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE, "promotion_decision": "author_ready: every used or optional device has a validated place or a controlled reason for having none.",
        "table_sha256": spatial["table_sha256"], "extraction_manifest_sha256": spatial["table_manifest_sha256"],
        "coordinates": "x=(raw_x-0)/952, y=(raw_y-0)/2250; six-decimal repository helper values; player view, y rear to apron",
        "source_seed_sha256": sha(SPATIAL_PATH), "manual_sha256": definition["sources"][0]["sha256"],
        "placed_device_count": len(placed_devices), "placement_count": sum(len(item["spatial"]["placements"]) for item in placed_devices),
        "not_applicable_device_count": len(devices) - len(placed_devices),
        "ignored_conflict_ids": [item["id"] for item in definition["conflicts"]],
        "projection_classes": {
            "exact_named_vpx_object_center": "lN/swN objects, plus the embedded-script-bound Spinner (SW8, SW43), Bumper (SW30-32), sling Wall drag-point centroid (SW26/27) and shooter-VUK LaneKicker (SW3) objects",
            "coil_mechanism_anchor": "effect anchor on the mechanism object: the object the coil callback drives (flipper pivots, BallRelease, LaneKicker, sw49, LeftPost), or for Q9-Q11/Q17/Q18, whose callbacks the embedded script comments out, the bumper/sling object whose hit event reports the matching switch; Q2 shares the SW23 shooter-lane trigger because PlungerIM has no object; not a winding or coil-body centre",
            "flasher_bulb_light": "emitter on the bulb-size script light f22b/f23b/F25a/f31b at the factory DR.9 flasher; larger-falloff glow lights and Flasher sprites are excluded",
            "drop_bank_midpoint_projection": "Q5-Q8 effect anchor at the mean of the bank's four target faces; the reset coil body is not modelled",
            "shared_assembly_place": "Q4, SW55 and SW56 at the left VUK's opening; Q12, Q19, SW57, SW58 and SW63 at the middle of the jail bars; SW21 and SW22 at Q1's place, where the served ball rests between their boards",
            "back_panel": "at the panel's face on the plan, y 0.057, whatever stands behind it (the left VUK, the transfer trough) or in front of it (domes, bars, the tip of Q32's post)"},
        "disclosures": [
            "The switch, lamp and coil location drawings, the drawing of the underside and the panel's front view are pages of one manual and count as one drawing.",
            f"The worst cases use the lenses that the photographs' controls allow. With the lens 5 % off, which the controls do not allow, these parts would pass their limit (0.02 along the panel, {views['limit']} elsewhere): {', '.join(lens)}. The other parts stay within it with either lens. The coil location plan also draws the gate of switch 44, {figures['raised']['left-orbit-gate']['drawn_offset']:.3f} from the table's object.",
            "Switch 18 lies 0.01 outside the controls of the drawing of the underside. The stripped board's controls enclose it, and there it is read.",
            "Switch 59's place is the right one of its two boards. The other stands about 0.08 to the left, and the retained tables put their trigger between them, at x 0.646.",
            "Switch 54's place comes from the photographs alone, four views of one machine. The retained tables' ScoopTrigger, the only object that sets 54, stands 0.05 away on the same ramp.",
            "The table's RightPost, which Q32 moves in the script, stands 0.03 in front of the measured tip of the post.",
            "The switch and coil location boxes of six placements stand away from the part they name; drawing_callout_check lists them as excluded with the page or photograph that confirms each.",
            "The two coin-door bulbs of the third illumination circuit are counted in the manual and not placed.",
        ],
        "embedded_script_sha256": EMBEDDED_SCRIPT_SHA256,
        "drawing_reconciliation": spatial["drawing_reconciliation"],
        "drawing_callout_check": callout_check(definition),
        "register": register.report(measured),
    }


def verify_runtime_content(trace: dict, scenario: Path, snapshots: int) -> None:
    """Reject a trace whose raw run fields do not prove the pinned replay."""
    if (trace.get("failure") is not None or trace.get("library_sha256") != PINNED_LIBRARY_SHA256
            or trace.get("game") != "wpt_140a" or trace.get("scenario", {}).get("sha256") != sha(scenario)
            or len(trace.get("snapshots", [])) != snapshots):
        raise ValueError("untrusted pinned native/scenario runtime provenance")


def verify_sweep(root: Path) -> None:
    """Check the switch sweep's run and every cited frame against the committed readings."""
    sweep = load(SWEEP_PATH)
    path = root / sweep["run"]
    if not path.is_file() or sha(path) != sweep["run_sha256"]:
        raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: missing or wrong retained artifact {path}")
    trace, scenario = load(path), ROOT / sweep["scenario"]
    if sweep["scenario_sha256"] != sha(scenario):
        raise ValueError("the switch sweep's scenario changed")
    verify_runtime_content(trace, scenario, sweep["snapshots"])
    held = {item["label"]: item for item in trace["snapshots"]}
    for number, reading in sweep["switches"].items():
        snapshot = held[f"switch {number} held at public level one (held)"]
        [display] = snapshot["displays"]
        frame = path.parent / PureWindowsPath(trace["dmd_dir"]).name / reading["frame"]
        pixels = frame.read_bytes()[-display["layout"]["width"] * display["layout"]["height"]:]
        if (PureWindowsPath(display["artifact"]).name != reading["frame"] or display["pixel_sha256"] != reading["pixel_sha256"]
                or hashlib.sha256(pixels).hexdigest() != reading["pixel_sha256"]
                or [item["number"] for item in snapshot["watched_switches"] if item["state"]] != [int(number)]):
            raise ValueError(f"the switch sweep's frame of switch {number} changed")


def verify_external(seed: dict, spatial: dict) -> None:
    roots = {
        "PINMAME_MANUALS_ROOT": ("by-machine/stern.world-poker-tour.2006/World_Poker_Tour_Manual.pdf", seed["manual_sha256"]),
        "PINMAME_VPX_SOURCES_ROOT": ("stern/world-poker-tour-2006/wpt-062018a/wpt 062018a.vpx", spatial["table_sha256"]),
        "PINMAME_REVIEW_ARTIFACTS_ROOT": ("stern.world-poker-tour.2006/session-20260930/wpt-switch-test-pinned-frames-run.json", PINNED_SWITCH_TRACE_SHA256),
    }
    for env, (relative, expected) in roots.items():
        if value := os.environ.get(env):
            target = Path(value) / relative
            if not target.is_file() or sha(target) != expected:
                raise ValueError(f"{env}: missing or wrong retained artifact {target}")
    if value := os.environ.get("PINMAME_MANUALS_ROOT"):
        for reference in REFERENCE_MANUALS.values():
            target = Path(value) / reference["relative"]
            if not target.is_file() or sha(target) != reference["sha256"]:
                raise ValueError(f"PINMAME_MANUALS_ROOT: missing or wrong retained reference manual {target}")
    if value := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
        alternate = Path(value) / "stern/world-poker-tour-2006/world-poker-tour-stern-2006/World Poker Tour (Stern 2006).vpx"
        if not alternate.is_file() or sha(alternate) != "92a9720af51c825c9603d9dc78acc2423b7f86c907e1c4a6e92393156a22d9b8":
            raise ValueError(f"PINMAME_VPX_SOURCES_ROOT: missing or wrong retained artifact {alternate}")
    if value := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
        session = Path(value) / "stern.world-poker-tour.2006/session-20260930"
        for filename, expected, scenario_name, snapshots in (
            ("wpt-switch-test-pinned-frames-run.json", PINNED_SWITCH_TRACE_SHA256, f"{STEM}-switch-test.json", 14),
            ("wpt-coil-diagnostic-pinned-frames-run.json", PINNED_COIL_TRACE_SHA256, f"{STEM}-coil-sweep.json", 40),
        ):
            target = session / filename
            if not target.is_file() or sha(target) != expected:
                raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: missing or wrong retained artifact {target}")
            trace = json.loads(target.read_text(encoding="utf-8"))
            scenario = ROOT / "tools/harness-scenarios/stern" / scenario_name
            try:
                verify_runtime_content(trace, scenario, snapshots)
                # Raw traces retain the original machine's absolute path.
                # Evidence roots can move; resolve the retained folder locally.
                frames = session / PureWindowsPath(trace["dmd_dir"]).name
                if len(list(frames.glob("*.pgm"))) != snapshots:
                    raise ValueError("missing retained DMD frames")
            except ValueError as exc:
                raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: {target}: {exc}") from exc
        retained = spatial["drawing_reconciliation"]["retained_artifacts"]
        drawing_dir = Path(value) / retained["directory"].split("review-artifacts/", 1)[1]
        manifest = drawing_dir / "manifest.json"
        if not manifest.is_file() or sha(manifest) != retained["manifest_sha256"]:
            raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: missing or wrong drawing reconciliation manifest {manifest}")
        for entry in json.loads(manifest.read_text(encoding="utf-8"))["files"]:
            if sha(drawing_dir / entry["path"]) != entry["sha256"]:
                raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: wrong drawing reconciliation file {entry['path']}")
        for render in spatial["drawing_reconciliation"]["renders"].values():
            if isinstance(render, dict):
                name = {"PDF p.7": "wpt200_sw-007.png", "PDF p.9": "wpt200_lamp-009.png", "PDF p.11": "wpt200_coil-011.png"}[render["locator"].split(" /")[0]]
                if sha(drawing_dir / name) != render["sha256"]:
                    raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: wrong retained render {name}")
        native = Path(value).resolve().parent / "builds/pinmame-8371478/Release/pinmame64.dll"
        if not native.is_file() or sha(native) != PINNED_LIBRARY_SHA256:
            raise ValueError(f"PINMAME_REVIEW_ARTIFACTS_ROOT: missing or wrong verified pinned native library {native}")
    manuals, reviews = os.environ.get("PINMAME_MANUALS_ROOT"), os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
    drawing_callouts.verify_retained(json.loads(CALLOUT_PATH.read_text(encoding="utf-8")), ROOT,
                                     Path(manuals) if manuals else None, Path(reviews) if reviews else None)
    register.verify_external()
    if reviews:
        verify_sweep(Path(reviews))
    if value := os.environ.get("PINMAME_SOURCE_ROOT"):
        checkout = Path(value)
        actual = subprocess.run(["git", "rev-parse", "HEAD"], cwd=checkout, capture_output=True, text=True, check=True).stdout.strip()
        if actual != seed["pinmame_revision"]:
            raise ValueError(f"PINMAME_SOURCE_ROOT: expected {seed['pinmame_revision']}, got {actual}")
    if value := os.environ.get("PINMAME_SCRIPTS_ROOT"):
        target = Path(value) / "World Poker Tour (Stern 2006) v.2.3.1.vbs"
        if not target.is_file() or sha(target) != "d44738c5fa4693a8b096f226399f3ea2f81c985a1e780c33d012acf7d2bc390a":
            raise ValueError(f"PINMAME_SCRIPTS_ROOT: missing or wrong retained artifact {target}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    seed = json.loads(SEED_PATH.read_text(encoding="utf-8"))
    spatial = json.loads(SPATIAL_PATH.read_text(encoding="utf-8"))
    verify_external(seed, spatial)
    measured = register.measure()
    definition = build(seed, spatial, measured)
    artifacts = {
        DEST: canonical_bytes(definition),
        KNOWLEDGE: knowledge(seed, callout_check(definition), measured).encode("utf-8"),
        AUDIT: canonical_bytes(audit(definition, spatial, measured)),
    }
    for path, wanted in artifacts.items():
        if args.check:
            if not path.exists() or path.read_bytes() != wanted:
                raise SystemExit(f"drift or missing artifact: {path}")
        else:
            write_bytes(path, wanted)
    print(f"{MACHINE}: {'checked' if args.check else 'wrote'} author-ready definition and audit")


if __name__ == "__main__":
    main()

"""Embryon's reviewed main lamp mapping and source-literal auxiliary mapping."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import embryon_wiring

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "tools/seeds/bally/embryon-1981-lamps.json"
SEED_SHA256 = "badc09fe0d8f83f150c03dcb512b4467b08eb693d0f02392fe20cffd6e854816"
A5 = "schematic.embryon.a5"
A9 = "schematic.embryon.a9"
WIRING = "schematic.embryon.w1255"


CORE = "pinmame.embryon"
MODERN = "vpx.embryon.modern"
SHEETS = ("schematic.embryon.switch", "schematic.embryon.backbox")
AUX_SCAN = "rom-static.embryon.auxiliary-lamp-loop"
GAME_RUNS = ("runtime.embryon.gameplay.embryon-run-1", "runtime.embryon.gameplay.embryon-run-2")
# Outputs that have no lamp but change in play -> what the ROM switches together with them.
UNFITTED = {
    52: "It changes only together with public lamps 49-51, 53-58, 60 and 113-117, a whole row that the ROM blinks at start-up and at the start and end of a ball; in three of the six game runs a frame of the light show before the start of a game also lights it for less than 0.05 s, in the same instant as lamps 35, 43 and 51.",
    63: "It changes only together with the back box letters (14, 15, 30, 31, 46, 47 and 62), which the ROM blinks as one group.",
    117: "It changes only together with public lamps 49-58, 60 and 113-116, a whole row that the ROM blinks at start-up and at the start and end of a ball.",
}
# Values that the playfield prints beside the insert, where the wiring sheets name the lamp by an older one.
PLAYFIELD_VALUES = {10: ("10,000 ARROW (TOP LANES)", "25K"), 26: ("20,000 ARROW (TOP LANES)", "50K"), 66: ("10,000 LEFT DROP TARGETS", "25K"),
                    82: ("20,000 LEFT DROP TARGETS", "50K"), 65: ("10,000 SINGLE DROP TARGET", "20K"), 81: ("20,000 SINGLE DROP TARGET", "30K")}
LAMP_NOTES = {
    6: "The bulb stands loose and sideways beside the button, which it lights from below.", 22: "The bulb stands loose and sideways beside the button, which it lights from below.",
    38: "The bulb stands loose and sideways beside the button, which it lights from below.",
    56: "One output, five bulbs. The A5 board sheet marks A5J3-2 N/U, but the playfield sheet runs it as wire 95 to pin 3 of the lamp flasher driver A10. That board flashes four #921 bulbs in series on +43 V (one open bulb stops all four) in four round openings: two beside the inside targets of the center group and two in the picture of the brain in front of them. The fifth bulb is the #44 in the driver's own circuit: it hangs in a loose socket under the board beside A10 and lights nothing a player sees.",
    59: "Credit indicator in the apron.",
    70: "One bulb, on the right side of the center captive balls, in the slot of the rear right outside target. The A9 sheet prints (2) here and (1) at lamp 86, the harness sheet W-1255 the reverse. The harness sheet is right: it runs wire 45, green with a white trace, from A9J2-6 to this lamp, and on the undersides that wire ends at one socket, on the player's right.",
    86: "Two bulbs for the center captive balls: one on the left side, in the slot of the rear left outside target, and one behind the balls, in the round opening of the two inside targets. The A9 sheet prints (1) here and (2) at lamp 70, the harness sheet W-1255 the reverse. The harness sheet is right: it runs wire 40, plain green, from A9J2-13 to this lamp, and on the undersides that wire joins two sockets, on the player's left and in the center opening.",
    87: "The two blue shields between the top lanes.",
    103: "Two bulbs side by side under the apron, which tell the player that the right flipper button releases the locked ball.",
    119: "Two bulbs, although the harness sheet prints no count: wire 96, gray with a brown trace, runs from A9J3-13 to the insert before the right outlane and on to a second socket inside the Flipsave mechanism, under the flipper-shaped insert below its red bat.",
}


def build_lamps(item, na, provenance) -> list[dict]:
    payload = SEED.read_bytes()
    if hashlib.sha256(payload).hexdigest() != SEED_SHA256:
        raise ValueError("Embryon lamp seed changed")
    data = json.loads(payload)
    main = data["main"]
    expected = {n for base in (1, 17, 33, 49) for n in range(base, base + 15)}
    if {int(n) for n in main["labels"]} != expected or set(main["unused"]) != {52, 63}:
        raise ValueError("Embryon main-lamp table is incomplete")
    aux = {row["public_lamp"]: row for row in data["aux"]}
    result = []
    for base in (1, 17, 33, 49, 65, 81, 97, 113):
        for n in range(base, base + 15):
            row = aux.get(n)
            if n > 64 and row is None:
                twin = n - 8
                d = item("lamp", n, f"Unused Mirror of Lamp {twin}", "lamp", "unused", (A9, CORE, AUX_SCAN))
                d["physical"] = {"notes": f"No output of its own. The A9 board gets three selector bits (AD0-AD2), so on the board selector {(n - 1) % 16} is selector {(twin - 1) % 16}, public lamp {twin}. PinMAME keeps the fourth bit and would report the lamp here if a program strobed the selector. The loop that writes this board counts the selectors from 0 to 7 in the five ROM sets that could be read."}
                d["spatial"] = na("unused", A9)
            elif n in UNFITTED:
                aux_board = n > 64
                d = item("lamp", n, f"Unused Lamp Output {n}", "lamp", "unused", (A9 if aux_board else A5, *(SHEETS[:1] if not aux_board else (WIRING,)), CORE, *GAME_RUNS))
                where = "Its SCR Q26 ends on A9J3-17, which the A9 sheet prints N/U and the harness sheet lists without a wire." if aux_board else f"Its SCR {data['main_scr'][str(n)]} ends on pins that every sheet prints N/U."
                d["physical"] = {"notes": f"No lamp is fitted. {where} {UNFITTED[n]}"}
                d["wiring"] = {"board": "A9" if aux_board else "A5", "driver_transistor": row["scr"] if aux_board else data["main_scr"][str(n)]}
                d["spatial"] = na("unused", A9 if aux_board else A5)
            elif n > 64 and row["literal_load"] == "N/U":
                d = item("lamp", n, f"Unused Auxiliary Output {n}", "lamp", "unused", (A9, CORE, *GAME_RUNS))
                d["physical"] = {"notes": "No lamp is fitted. It is output 7 of an auxiliary decoder, which has no SCR and no pin. The ROM's lamp loop passes over the selector and PinMAME, which leaves out selector 15 only, publishes what is on the data lines at that moment."}
                d["spatial"] = na("unused", A9)
            elif n < 65:
                d = item("lamp", n, main["labels"][str(n)], "flasher" if n == 56 else "lamp", "used", (A5, SHEETS[1] if n in main["backbox_only"] else SHEETS[0], CORE, MODERN))
                d["wiring"] = {"board": "A5", "driver_transistor": data["main_scr"][str(n)], **embryon_wiring.lamp_wiring(n)}
                if n in main["backbox_only"]:
                    d["spatial"] = na("cabinet_or_service", A5)
                    d["roles"] = ["cabinet.insert-panel"]
                    d["physical"] = {"location": "Back box insert A1"}
                if n == 56:
                    d["provenance"]["source_refs"].append("manual.embryon.color")
            else:
                label = row["literal_load"]
                if n in (70, 86):
                    label = label.rsplit(" (", 1)[0]
                d = item("lamp", n, label, "lamp", "used", (A9, WIRING, CORE))
                d["wiring"] = {"board": "A9", "driver_transistor": row["scr"], "drive_connection": f"{row['connector']}-{row['pin']}", **embryon_wiring.lamp_wiring(n)}
                if n in (70, 86):
                    d["provenance"]["source_refs"].extend(["schematic.embryon.backbox", "photo.embryon.underside-middle", "photo.embryon.underside-rear"])
                if n == 119:
                    d["provenance"]["source_refs"].extend(["photo.embryon.underside-front", "photo.embryon.underside-middle"])
            if n in LAMP_NOTES:
                d.setdefault("physical", {})["notes"] = LAMP_NOTES[n]
            if n in PLAYFIELD_VALUES:
                literal = d["label"]
                d["label"], value = PLAYFIELD_VALUES[n]
                if not literal.startswith(value):
                    raise ValueError(f"lamp {n}: the sheet's label changed")
                d.setdefault("physical", {})["notes"] = f"The scan of an original playfield prints {d['label'].split()[0]} at this insert, as the manual's rules do. The wiring sheets call the lamp \"{literal}\"."
                d["provenance"]["source_refs"].extend(["scan.embryon.library", "manual.embryon"])
            d["provenance"]["status"] = "validated"
            result.append(d)
    return result

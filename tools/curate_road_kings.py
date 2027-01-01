"""Reproduce the Road Kings (Williams 1986) definition from reviewed evidence.

The tables, excerpts, photo register and runtime extract are repository inputs. The external roots are
optional for --check and --regenerate and mandatory for --verify-evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
from typing import Any

import road_kings_data as data
import road_kings_spatial as spatial
from pinmame_flipper_column import (
	VPM_CORE_SHA256, VPM_LIBRARY_SOURCE, VPM_LIBRARY_URI, VPM_S11_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes,
)
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = spatial.MACHINE_ID
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = Path("machines/partial/williams/road-kings-1986.json")
AUTHOR_READY = Path("machines/author-ready/williams/road-kings-1986.json")
SEED = Path("tools/seeds/williams/road-kings-1986.json")
KNOWLEDGE = Path("knowledge/williams/road-kings-1986.md")
REPORT = Path("reports/spatial/williams/road-kings-1986.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/williams/road-kings-l4-service-and-gameplay.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.road-kings"
PROFILE = "controller-profile.pinmame-system-11"
MANUAL, TABLE, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS
SCRIPT = "vpx-script.road-kings.build-01"
RUN = "runtime.road-kings.l4-service-and-gameplay"
MANUAL_FILE = "Williams_1986_Road_Kings_Manual.pdf"
MANUAL_SHA256 = "1a5392c5a9a3e12fdeb1332306c8955f95d0cf64cb71d2a457e5b0026753d4b5"
MANUAL_ACQUIRED = "2027-01-01T12:19:28.547368+00:00"
TABLE_ACQUIRED = "2027-01-01T12:18:34.522309+00:00"
TABLE_CREDIT = "Sliderpoint"
GI_CROP = (0.0, 0.47, 0.89, 0.83)
GI_DERIVATION = f"{MANUAL_FILE} page 57, crop box 0,0.47,0.89,0.83, scanned page rendered at its native resolution (embedded image xref 280, 2550px across 8.50in), rendered at 126 dpi, capped to 950px wide, grayscale, 950x498 WebP quality 80"
# Byte identities of the reviewed transcriptions; regeneration never refreshes them.
EXCERPT_DIGESTS: dict[str, str] = {
	"general-illumination.md": "dd0146c02495e014945e69f3e9d0c083b2866f0ed17742d0f5dd2ae8da46cd9c",
	"general-illumination.webp": "e3d08e70e9822bc0ded843d83de261a4c575bbfbec8246a13074b37b9009c518",
	"lamp-matrix.md": "792b6c005e74c779ee2d1f8b57bf83d138c40490e90cad2d5c6e279514822ee6",
	"location-lists.md": "9ebaed1e3477cce5781e8d5b5d104495d5a5f3cefd3ba2de1b10f5c0ab079586",
	"operation-and-mechanisms.md": "281f8689d6edc7affe44af08f1196c55250056725bbd5203e60b59a72f641768",
	"owner-photographs.md": "708e8e5c864888027e0d9208ce3db9d5c93015fb2e0d08246e425b2cb6a589d9",
	"pinmame-contract.md": "b95273849ef22242a776d3bea0a49fc27508f9819c5d23e8e13f05932de8368b",
	"script-contract.md": "59adb3d5bafdf4786f0a9229527747ff9b6d1d4ad021cb4c95a41440ae96bb88",
	"script-library.md": "50fbaa4855af491f74e80f28bbbcd803f2dc38ccee0168d1f69833f0de2f4505",
	"solenoid-table.md": "7126e04c021747b8607ab50cf192367671cc015144ddfee721780f32842e43ac",
	"spatial-method.md": "cfd34aeff0c2c97bbdcbfa0ee06a96606396374db91ef54a29461532a82eab51",
	"switch-matrix.md": "a6aba96225a015fe991cc453632882a4b3de0c6872a27e9156ae247e8e60c197",
}

MICROSWITCHES = {n for n, part in enumerate(data.SWITCH_PARTS, 1) if part and part.startswith(("17-", "5647-"))}
CABINET_ROLES = {1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.credit-button", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "cabinet.service"}
# PinMAME's ssSw table: the matrix switch that fires each special solenoid while 23 is on.
SPECIAL = {43: 17, 44: 18, 24: 19, 25: 20, 26: 21, 27: 22}
LANE_NOTE = (
	"The manual contradicts itself about lanes 3 and 4: the older tables and the switch drawing exchange them, and the playfield was printed both ways. The ROM calls 20 LANE 3 and 21 LANE 4. "
	"On the machine the wires of 20 reach the right return lane and those of 21 the left one, as the manual's lamp drawing has it. The retained table has the two exchanged."
)
SWITCH_NOTES = {
	1: "The third closure of the plumb bob ends the ball.",
	2: "A closure ends the ball.",
	20: LANE_NOTE, 21: LANE_NOTE,
	22: "On the stretch of the right (inverted J) ramp that crosses the rear, toward the right. A ball that climbs the ramp passes it first. The older matrix prints Right Ramp - Enter.",
	23: "The contact is closed while the front end of the ramp is down and open while it is raised, although the manual calls it Ramp Raise EOS. With it open at power-on the ROM pulses Ramp Down (27) until it closes, and after Ramp Up (26) it waits for it to open. The switch sits beside the coil of the lifting mechanism.",
	31: "The wire across the loop shot moves a rod that reaches this microswitch below the playfield.",
	32: "On the gate at the right end of the Y ramp. The left end has no switch.",
	33: "A leaf switch behind a rubber on the right side. The switch drawing has no callout for it. The retained table writes it for an object that it does not contain.",
	34: "A ball that comes down the right ramp rests here. The switch drawing prints this number twice; the callout in the rear left corner is the left rollunder, 36.",
	35: "A ball that runs round the rear under the raised ramp from the right passes 35 first and 36 second; the rules ask for this order.",
	36: "See 35. The switch drawing labels this gate 34 by mistake.",
	40: "Closed by the drained ball at the lower left end of the trough.",
	43: "This is the scoring contact. The list names a separate contact (SW-1A-114 on B-8734) that fires the coil.",
	44: "This is the scoring contact. The list names a separate contact (SW-1A-114 on B-8734) that fires the coil.",
	45: "A leaf switch behind a rubber near the middle. The switch drawing has no callout for it. The retained table writes it for an object that it does not contain.",
	46: "A long leaf with a weight at its end, below the playfield. A closure ends the ball. The switch drawing has no callout for it and the retained table does not write it.",
	54: "On the stretch of the right (inverted J) ramp that crosses the rear, near the middle. A ball that makes the ramp passes it after 22. The older matrix prints Not Used here.",
}
FLIPPER_NOTE = (
	"The matrix table calls this contact {side} Flipper (EOS), but the flipper assembly names the part {part} the Lane Change Switch and has its own end-of-stroke contact, 03-7811, in the coil circuit. "
	"PinMAME copies cabinet button {button} here on every update, so drive {button}, not {address}."
)
SOLENOID_NOTES = {
	1: "Kicks the drained ball from the outhole into the trough.",
	2: "Lifts the ball at the upper right end of the trough into the shooter lane. The ROM calls it BALL RELEASE.",
	5: "Flash bulbs behind the city skyline plastic at the rear edge of the playfield. The manual gives no count.",
	6: "The kickback in the left outlane. It fires once when 28 closes while lamp 28 (Power Kick) is lit.",
	7: "Four flash bulbs, two sockets side by side at each end of the bolt's long insert, wired in parallel.",
	8: "Four flash bulbs, two sockets side by side at each end of the bolt's long insert, wired in parallel.",
	9: "Opens the ball gate on the left of the top lanes while energized.",
	10: "Opens the ball gate on the right of the top lanes while energized.",
	11: "Reversed: energized means dark. The relay sits on the Power Supply Board and interrupts the supply of all general illumination, on the playfield, on the insert board and at the coin door. The power diagram that shows it is marked as representative, but owners' repairs agree that one relay carries the whole lighting. The manual gives no count of the bulbs and only those on the playfield have placements.",
	12: "Chooses which load the drivers of 5, 13, 14 and 15 pulse: released the A load, energized the C load, which PinMAME publishes at 25-28. It is a relay on a board below the playfield and has no visible part.",
	13: "The knocker assembly B-10686 hangs in the backbox.",
	14: "Flash bulbs on the insert board behind the backglass. The ROM calls them CHARIOT FLASH. The insert board has four flash bulbs for 14 and 15 together; which belongs to which is not known.",
	15: "Flash bulbs on the insert board behind the backglass. The insert board has four flash bulbs for 14 and 15 together; which belongs to which is not known.",
	16: "Two lockout coils, one on each of the two coin mechanisms. Energized lets coins in; the ROM releases it while the credits are at their maximum.",
	25: "Throws the ball from the lane at the left edge toward the rear. The solenoid list marks it \"with Relay Snubber\".",
	26: "Raises the front end of the right ramp, so that a ball can pass under it.",
	27: "Lowers the front end of the right ramp again.",
	28: "Raises the single drop target in front of the center ramp.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def device(identifier: str, label: str, kind: str, channel: str, address: int, availability: str, refs: tuple[str, ...], *, printed: str | None = None, **extra: Any) -> dict[str, Any]:
	values = [str(address)]
	if address > 0:
		values += [f"{address:02}", f"{address:03}"]
	names = [{"namespace": f"pinmame.{channel}", "value": value} for value in dict.fromkeys(values)]
	if printed is not None:
		names.append({"namespace": "manual.address", "value": printed})
	group = f"pinmame.{'input' if channel == 'switch' else 'output'}.{channel}"
	return {"id": identifier, "label": label, "kind": kind, "availability": availability, "binding": {"group": group, "device": address}, "provenance": prov(*refs), "aliases": names, **extra}


def build_inputs() -> list[dict[str, Any]]:
	items = [device(f"switch.diagnostic-{abs(n)}", label, "switch", "switch", n, "used", (MANUAL, CORE, PROFILE), normally_closed=False, roles=["cabinet.service"],
		physical={"switch_type": "button", "location": "coin door or CPU board"}, spatial=na("cabinet_or_service", MANUAL, CORE))
		for n, label in ((-7, "Advance"), (-6, "Auto-Up / Manual-Down"), (-5, "CPU Diagnostic"), (-4, "Sound Diagnostic"))]
	for n, label in enumerate(data.SWITCH_LABELS, 1):
		column, row = divmod(n - 1, 8)
		drive_wire, drive_pin, transistor = data.SWITCH_COLUMNS[column]
		return_wire, return_pin = data.SWITCH_ROWS[row]
		part = data.SWITCH_PARTS[n - 1]
		notes = [f"Switch matrix column {column + 1}, row {row + 1}."]
		physical: dict[str, Any] = {}
		extra: dict[str, Any] = {"wiring": {"board": "System 11 CPU board", "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": transistor}}
		refs = [MANUAL, CORE, RUN] if n != 1 else [MANUAL, CORE]
		if part is None:
			extra["spatial"] = na("unused", MANUAL, CORE)
			notes.append("The tables print Not Used.")
		else:
			physical["part_number"] = part
			physical["switch_type"] = "microswitch" if n in MICROSWITCHES else "button" if n in (3, 8) else "tilt" if n in (1, 2, 7, 46) else "leaf"
			extra["normally_closed"] = False
			if n not in (1, 2, 3, 4, 5, 6, 7, 8, 33, 45, 46):
				refs.append(SCRIPT)
			if n in (20, 21):
				refs.append(PHOTOS)
			if n in CABINET_ROLES:
				extra["spatial"] = na("cabinet_or_service", MANUAL, CORE)
				extra["roles"] = [CABINET_ROLES[n]]
			if n in (47, 48):
				notes.append(FLIPPER_NOTE.format(side="Left" if n == 47 else "Right", part=part, button=84 if n == 47 else 82, address=n))
			if n in SWITCH_NOTES:
				notes.append(SWITCH_NOTES[n])
			if n in SPECIAL:
				notes.append(f"While 23 is on PinMAME fires solenoid {SPECIAL[n]} from it.")
		physical["notes"] = " ".join(notes)
		items.append(device(f"switch.matrix-{n}", label, "switch", "switch", n, "used" if part else "unused", tuple(refs), printed=str(n), physical=physical, **extra))
	button = "The retained script passes the key to S11.VBS, which writes {0}. The button's contact is open at rest."
	items += flipper_column_inputs(flip_swno=(47, 48), flip_swno_text="FLIP_SWNO(47,48)", core_refs=(CORE, PROFILE), button_refs=(SCRIPT, VPM_LIBRARY_SOURCE, MANUAL, RUN),
		button_notes={"right": button.format(82) + " It moves the lit lanes one to the right.", "left": button.format(84) + " It does not move the lit lanes."},
		unused_notes=vpm_staged_flipper_notes(), unused_note_refs=(VPM_LIBRARY_SOURCE,), button_normally_closed=False)
	items.append({"id": "switch.country-jumper", "label": "Country Jumper (USA/Germany)", "kind": "dip_switch", "availability": "used", "binding": {"group": "pinmame.input.dip", "device": 0},
		"aliases": [{"namespace": "pinmame.dip", "value": "0"}], "physical": {"switch_type": "dip", "location": "CPU board", "notes": "A single jumper that PinMAME reads as DIP bank 0. It is not a bank of eight operator switches."},
		"spatial": na("dip_switch", CORE, PROFILE), "provenance": prov(CORE, PROFILE)})
	return items


def _unused_solenoid(n: int) -> str:
	if n == 24:
		return "A gap in PinMAME's numbering between the enable state and the loads of the select relay."
	if 29 <= n <= 32:
		return "PinMAME's select-relay branch for this game fills only 25-28."
	return "PinMAME has no source for this address on this game."


def build_outputs() -> list[dict[str, Any]]:
	sides = {a: (a, c, terminal, wire, "A") for a, (c, terminal, wire) in data.SWITCHED_PAIRS.items()}
	sides |= {c: (a, c, terminal, wire, "C") for a, (c, terminal, wire) in data.SWITCHED_PAIRS.items()}
	cabinet = {13: "cabinet.knocker", 14: "cabinet.backbox-flasher", 15: "cabinet.backbox-flasher", 16: "cabinet.coin-lockout"}
	items = []
	for n, printed, label, kind, wire, cpu, plug, transistor, part, rom_name in data.SOLENOIDS:
		notes = []
		wiring = {"board": "System 11 CPU board", "control_connection": cpu, "drive_wire": wire, "driver_transistor": transistor, "power_connection": plug}
		if n in sides:
			a, c, terminal, shared_wire, side = sides[n]
			wiring["control_wire"] = shared_wire
			wiring["power_connection"] = f"{plug} (to {terminal} on Diode Sw. Bd.)"
			if side == "C":
				wiring["control_connection"] = f"{cpu} (C side, through the Solenoid Select relay)"
			notes.append(f"Shares driver {transistor} with its {'C' if side == 'A' else 'A'} load: with the select relay 12 released the driver works the A load at {a}, with it energized the C load at {c}.")
		if n in SOLENOID_NOTES:
			notes.append(SOLENOID_NOTES[n])
		special = next((sw for sw, sol in SPECIAL.items() if sol == n), None)
		if special is not None:
			notes.append(f"A special solenoid: on the machine a contact of its own fires the coil. PinMAME fires it from switch {special} while 23 is on.")
		physical: dict[str, Any] = {"part_number": part}
		quantity = 4 if n in (7, 8) else 2 if n == 16 else None if n in (5, 11, 14, 15) else 1
		if quantity:
			physical["quantity"] = quantity
		if notes:
			physical["notes"] = " ".join(notes)
		refs = [MANUAL, CORE, RUN]
		if n not in (12, 15, 16):
			refs.append(SCRIPT)
		if n in (5, 7, 8, 11, 12, 14, 15, 16):
			refs.append(PHOTOS)
		extra: dict[str, Any] = {"physical": physical, "wiring": wiring}
		if n in cabinet:
			extra["roles"] = [cabinet[n]]
			extra["spatial"] = na("cabinet_or_service", MANUAL, PHOTOS) if n != 13 else na("cabinet_or_service", MANUAL)
		elif n == 12:
			extra["roles"] = ["internal.ac-select"]
			extra["spatial"] = na("internal_nonvisual", MANUAL, CORE)
		elif n == 11:
			extra["roles"] = ["gi.general-illumination"]
		items.append(device(f"solenoid.{n}", label, kind, "solenoid", n, "used", tuple(refs), printed=printed, **extra))
	fitted = {row[0] for row in data.SOLENOIDS}
	for n in range(1, 65):
		if n in fitted:
			continue
		if n == 23:
			label, role, used, note = "Flipper and Special-Solenoid Enable", "internal.game-on-enable", True, "PinMAME's game-on state from PIA0 CB2. It gates the special solenoids 17-22 and the synthetic flipper outputs. It has no solenoid number and no load of its own."
		elif 45 <= n <= 48:
			side, button = ("Right", 82) if n <= 46 else ("Left", 84)
			label, role, used, note = f"Synthetic {side} Flipper {'Power' if n % 2 else 'Hold'} State", "internal.synthetic-flipper", True, f"PinMAME makes it from cabinet button {button} while 23 is on. The flipper coil hangs on the button's own circuit and has no CPU driver."
		else:
			label, role, used, note = f"Unused Solenoid Address {n}", "internal.unused-platform-slot", False, _unused_solenoid(n)
		refs = (CORE, PROFILE, RUN) if used else (CORE, PROFILE)
		items.append(device(f"solenoid.{n}", label, "virtual", "solenoid", n, "used" if used else "unused", refs, roles=[role], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	items.sort(key=lambda item: item["binding"]["device"])
	for n, label in enumerate(data.LAMP_LABELS, 1):
		column, row = divmod(n - 1, 8)
		drive_wire, drive_pin, column_transistor = data.LAMP_COLUMNS[column]
		return_wire, return_pin, row_transistor = data.LAMP_ROWS[row]
		used = n <= 55
		notes = [f"Lamp matrix column {column + 1}, row {row + 1}."]
		refs = [MANUAL, CORE, RUN] if n != 64 else [MANUAL, CORE]
		extra = {"wiring": {"board": "System 11 CPU board", "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": f"column {column_transistor}, row {row_transistor}"}}
		physical = {"quantity": 1} if used else {}
		if not used:
			notes.append("The tables print Not Used.")
			extra["spatial"] = na("unused", MANUAL, CORE)
		elif n <= 4:
			physical["location"] = "backglass"
			notes.append("On the insert board behind the backglass.")
			extra["roles"] = ["cabinet.backglass-indicator"]
			extra["spatial"] = na("cabinet_or_service", MANUAL, PHOTOS)
			refs.append(PHOTOS)
		else:
			refs.append(SCRIPT)
			if n in (20, 21):
				notes.append(LANE_NOTE)
				refs.append(PHOTOS)
		physical["notes"] = " ".join(notes)
		items.append(device(f"lamp.matrix-{n}", label, "lamp", "lamp", n, "used" if used else "unused", tuple(refs), printed=str(n), physical=physical, **extra))
	return items


def build_displays() -> list[dict[str, Any]]:
	rows = [(f"display.player-{n + 1}", f"Player {n + 1} {'16-Segment' if n < 2 else '7-Segment'} Display", start, 7) for n, start in enumerate((1, 9, 21, 29))]
	rows += [("display.ball-match-left", "Ball In Play / Match Left Digit", 0, 1), ("display.ball-match-right", "Ball In Play / Match Right Digit", 8, 1),
		("display.credits-left", "Credits Left Digit", 20, 1), ("display.credits-right", "Credits Right Digit", 28, 1)]
	return [{"id": identifier, "label": label, "kind": "segment", "controller_index": index, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", CORE, MANUAL), "provenance": prov(CORE, MANUAL, RUN)} for index, (identifier, label, start, width) in enumerate(rows)]


MECHANISMS = (
	("trough", "Outhole, Two-Ball Trough and Ball Feeder", "kicker", "C-9638", (1, 2), (40, 41, 42, 39),
		"Two balls. A drained ball closes 40 at the lower left end of the sloping trough. Solenoid 1 kicks it up to the right end, where the two balls rest on 41 and 42. Solenoid 2 turns an eject cam that lifts one ball into the shooter lane, where it closes 39. The plunger is a manual one. The retained table starts with 41 and 42 closed."),
	("ramp-lift", "Right (Inverted J) Ramp with Lifting Front End", "motorized", "C-11144", (26, 27), (23, 22, 54),
		"The ramp starts on the right side, climbs to the right rear corner, crosses the rear of the playfield and comes down the left edge to the upper left kicker. Its metal front end turns on a hinge. Solenoid 26 raises it and 27 lowers it, one pulse each; it stays where it was put. 23 is closed while it is down. The ROM repeats a pulse about every half second until 23 agrees, so a recreation has to open 23 after 26 and close it after 27. Down, a ball climbs the ramp, closes 22 and then 54 on the rear stretch, comes down the left edge and comes to rest on 34. Raised, a ball passes under the front end, runs round the rear and closes 35, then 36; this is the Mega Score shot. The retained table does not lower the ramp on a ball that is under it."),
	("upper-left-kicker", "Upper Left Kicker (Right Ramp Lock)", "kicker", "", (25,), (34,),
		"A narrow lane at the left edge, below the end of the right ramp. The ball rests on the wire of microswitch 34, over a slot. Solenoid 25, which fires only with the select relay 12 energized, drives an arm along the slot and throws the ball toward the rear. It is the lock for the ramp shot: with the right Lock lamp 32 flashing the ROM keeps the ball there. The direction and strength in the retained script are the table author's."),
	("left-eject", "Left Eject Hole", "kicker", "", (3,), (37,),
		"A hole at the rear left. A ball closes 37. The ROM adds to the eject hole bonus and kicks the ball out with solenoid 3, or keeps it when the left Lock lamp 7 flashes."),
	("center-eject", "Center Eject Hole", "kicker", "", (4,), (38,),
		"A hole to the right of the center ramp. A ball closes 38. The ROM kicks it out with solenoid 4, or keeps it when the center Lock lamp 8 flashes."),
	("detour", "Detour Drop Target, Loop Shot and Y Ramp", "diverter", "C-11135", (28,), (30, 31, 32),
		"A single drop target stands in front of the center ramp. Hit, it falls below the playfield, closes 30 and opens the ramp. Solenoid 28 raises it again, with the select relay 12 energized. A ball shot up the ramp is turned over by the metal loop, moves the wire of 31 in it and comes back toward the player on top of the clear Y ramp. At the fork a three-armed star on a spring-loaded post sends it to one side, and the ball turns the star for the next one, so the balls go left and right in turn. No coil moves the star. The right branch ends at the gate of 32, over the right return lane. The left branch ends at the left edge and has no switch."),
	("top-gates", "Left and Right Ball Gates", "gate", "B-10732", (9, 10), (35, 36),
		"Two gates on the left and right of the top lanes, each turned by a coil on a rod through the playfield. Solenoid 9 opens the left one and 10 the right one. Released, they stop a ball that runs round the rear, so that it drops into the top lanes. The rollunders 35 on the right and 36 on the left see a ball that passes."),
	("kickback", "Left Outlane Kickback (Power Kicker)", "kicker", "A-11041", (6,), (28,),
		"A plunger at the foot of the left outlane. With lamp 28 (Power Kick) lit, a ball on 28 makes the ROM fire solenoid 6 once. The lamp then blinks and goes out, and the next ball is lost."),
	("slingshots", "Left and Right Slingshots", "other", "", (17, 18), (43, 44),
		"The ball bends the rubber of the slingshot and closes two contacts: one fires the coil, the other scores. PinMAME has only the scoring contacts 43 and 44 and fires 17 and 18 from them while 23 is on."),
	("jet-bumpers", "Four Jet Bumpers", "other", "B-9414", (19, 20, 21, 22), (24, 25, 26, 27),
		"Top, left, right and bottom. The skirt closes the leaf switch below the playfield, and the coil pulls the ring down. Each has a bulb in its cap, which is part of the general illumination."),
	("flippers", "Two Flippers", "other", "C-9952", (45, 46, 47, 48), (82, 84, 47, 48),
		"One flipper on each side. The cabinet button closes the coil circuit itself; the relay on the CPU board only enables it. An end-of-stroke contact on the assembly cuts the power winding, and a second contact, in the matrix at 47 and 48, tells the ROM that the button is pressed. Only the right one moves the lit lanes, by one lane to the right."),
)


def build_mechanisms() -> list[dict[str, Any]]:
	items = []
	for key, label, kind, assembly, coils, switches, behavior in MECHANISMS:
		item = {"id": f"mech.{key}", "label": label, "kind": kind, "actuators": [f"solenoid.{n}" for n in coils],
			"sensors": [f"switch.flipper-column-{n}" if n > 64 else f"switch.matrix-{n}" for n in switches], "behavior": behavior, "provenance": prov(MANUAL, SCRIPT, CORE, RUN, PHOTOS)}
		if assembly:
			item["assembly_part_number"] = assembly
		items.append(item)
	return items


def build_relationships() -> list[dict[str, Any]]:
	items = flipper_column_relationships(flip_swno=(47, 48), matrix_ids={47: "switch.matrix-47", 48: "switch.matrix-48"}, refs=(CORE, PROFILE))
	return items + [{"id": f"relationship.special-{sol}-from-{sw}", "kind": "direct", "source": f"switch.matrix-{sw}", "destination": f"solenoid.{sol}", "provenance": prov(CORE, RUN)} for sw, sol in SPECIAL.items()]


def excerpt(root: Path, filename: str, locator: str, **extra: Any) -> dict[str, Any]:
	path = EXCERPTS / filename
	return {"id": filename.removesuffix(".md"), "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, from native renders and the pinned source", "reviewed": True, **extra}


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	table = spatial.GAME.table
	folder = f"external:pinmame-vpx-sources/{table.folder.as_posix()}"
	credit = {"license": "NOASSERTION", "attribution": TABLE_CREDIT}
	image = EXCERPTS / "general-illumination.webp"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "PinmameGetGames rdkng_l4, rdkng_l3, rdkng_l2, rdkng_l1", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "src/wpc/s11games.c 232-268; s11.c updsol, setSSSol, pia4a_r and the rdkng_ output types; s11.h S11_RKMUX; core.c flipper synthesis", "license": "NOASSERTION",
			"rights": "src/wpc/s11games.c, s11.c and s11.h carry BSD-3-Clause markers; src/wpc/core.c and core.h are unmarked and keep the old MAME terms.", "attribution": "PinMAME contributors",
			"excerpts": [excerpt(root, "pinmame-contract.md", "Game data, select-relay branch, driver table and displays")]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/system-11.json", "revision": "repository", "locator": "System 11 address ranges, diagnostic inputs, country jumper and flipper column", "license": "MIT", "attribution": "Project contributors"},
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1970/{MANUAL_FILE}", "source_id": "ipdb:1970", "original_filename": MANUAL_FILE, "sha256": MANUAL_SHA256, "acquired_at": MANUAL_ACQUIRED,
			"locator": f"IPDB 1970 https://www.ipdb.org/machine.cgi?id=1970; Road Kings instruction manual 16-542-101, July 8, 1986, 77 PDF pages; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION",
			"attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; the PDF is not redistributed",
			"excerpts": [excerpt(root, "switch-matrix.md", "PDF 76 and PDF 35 (printed 26): both switch-matrix tables"), excerpt(root, "lamp-matrix.md", "PDF 76 and PDF 33 (printed 24): both lamp-matrix tables"),
				excerpt(root, "solenoid-table.md", "PDF 2 and PDF 34 (printed 25): solenoid table; PDF 33: the select relay"), excerpt(root, "location-lists.md", "PDF 47-49 (printed 38-40): switch, lamp and solenoid lists and their drawings"),
				excerpt(root, "operation-and-mechanisms.md", "PDF 13-14, 45-46 and 50-53: rules, operation and assemblies"),
				excerpt(root, "general-illumination.md", "PDF 57 (printed 47): general-illumination part of the power wiring diagram", image=image.as_posix(), image_sha256=sha256(root / image), image_derivation=GI_DERIVATION)]},
		{"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "sha256": VPM_S11_SHA256, "locator": f"S11.VBS key constants and handlers; core.vbs SHA256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors",
			"excerpts": [excerpt(root, "script-library.md", "S11.VBS lower flipper input and callback constants")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename}", "sha256": table.sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"Retained table, {table.size} bytes, bounds 0,0,1024,2150; the frame of the photo register and the source of its further checks", **credit,
			"excerpts": [excerpt(root, "spatial-method.md", "Retained table, its playfield picture and the measuring method")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/{table.extracted}/script.vbs", "sha256": table.script_sha256, "acquired_at": TABLE_ACQUIRED, "known_working": False,
			"locator": "Embedded script, 1211 lines: holes and trough 60-90, bumpers, targets and slingshots 175-280, solenoid callbacks 283-322, switch handlers 352-420, ramp 507-570. Not played for this record; its bindings agree with the manual and the ROM runs, apart from the exchanged return lanes", **credit,
			"excerpts": [excerpt(root, "script-contract.md", "What the script binds")]},
		{"id": "vpx-extraction.road-kings.build-01", "kind": "human_review", "uri": f"{folder}/{table.extracted}/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool git:v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes", **credit},
		{"id": RUN, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME.as_posix()}", "sha256": sha256(root / RUNTIME), "revision": REV, "locator": "rdkng_l4 coil, lamp and switch tests and two games by direct switch writes; the raw runs are retained at external:pinmame-review-artifacts/road-kings-1986/harness", "license": "MIT", "attribution": "Project harness and curator"},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/road-kings", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T14:40:00Z",
			"locator": f"Photographs of Road Kings from Pinside posts and advertisements, a restorer's and an auction site's galleries and three films, with the text of the cited posts. Retained at external:pinmame-review-artifacts/{spatial.PHOTO_FOLDER.as_posix()}; index.json gives each picture's page, address, time and digest, and this record's digest is the folder's manifest. The pixel reads are in {spatial.GAME.register.as_posix()}",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained for local research, not redistributed", "attribution": "The owners, sellers and film makers named in index.json", "excerpts": [excerpt(root, "owner-photographs.md", "What the photographs, posts and films show")]},
	]


DRIVER_NOTES = {
	"l1": "First of the four revisions PinMAME has, U26 L-1 and U27 L-1.",
	"l2": "U26 L-1 as in L-1 and U27 L-2.",
	"l3": "U26 L-3 and U27 L-3.",
	"l4": "U26 L-4 and U27 L-4. The service and game runs use it.",
}


def build_drivers() -> list[dict[str, Any]]:
	return [{"id": f"rdkng_{key}", "description": f"Road Kings (L-{key[1]})", "year": "1986", "manufacturer": "Williams", "flags": 0, "physical_compatibility": "identical",
		"variant_notes": f"Williams production firmware. {note} All four revisions share PinMAME's game data and the sound ROMs, and name lanes 20 and 21 alike.", **({} if key == "l4" else {"clone_of": "rdkng_l4"})} for key, note in DRIVER_NOTES.items()]


def build(root: Path = ROOT) -> dict[str, Any]:
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization")
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Road Kings", "manufacturer": "Williams", "year": 1986, "model_number": "542", "ipdb_id": 1970, "opdb_id": "G4NKJ-Mo1Xj", "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x100", "inversion_applied_by_emulator": True},
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {**dict.fromkeys(dimensions, "validated"), "spatial_placement": "observed"}},
		"drivers": build_drivers(), "inputs": build_inputs(), "outputs": build_outputs(), "displays": build_displays(), "mechanisms": build_mechanisms(), "relationships": build_relationships(),
		"sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
	spatial.apply(definition, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Road Kings validation failed:\n" + "\n".join(errors))
	return definition


def knowledge() -> str:
	return """# Road Kings (Williams, 1986)

Williams model 542, July 1986, System 11, IPDB 1970. Two balls, two flippers, four players. The four ROM
revisions L-1 to L-4 run on the same machine. Every address is named and every mechanism described. The record
stays partial because a few positions are open; see the end.

## Solenoids behind the select relay

Solenoid 12 is the select relay. The drivers of 5, 13, 14 and 15 each have two loads, and the relay chooses one.
PinMAME gives the second load an address of its own, only for this game in this order:

| Driver | Relay released | Relay energized |
| --- | --- | --- |
| 5 | 5 rear flashers | 25 upper left kicker |
| 13 | 13 knocker | 26 ramp up |
| 14 | 14 mid-insert flashers | 27 ramp down |
| 15 | 15 bikes flashers | 28 drop target |

Other System 11 games move 1-8 to 25-32 instead; that rule does not fit here. A consumer that uses 25-28 needs nothing
from 12.

## How the ball moves

- **Trough.** A drained ball closes 40. Solenoid 1 kicks it to the right end, where two balls rest on 41 and 42.
  Solenoid 2 lifts one into the shooter lane, 39. The plunger is manual.
- **Right ramp.** It starts on the right, crosses the rear past 22 and then 54, and comes down the left edge to 34,
  where the ball comes to rest. Solenoid 25 throws the ball from there toward the rear.
- **Ramp lift.** 26 raises the front end of this ramp and 27 lowers it. **23 is closed while the ramp is down.** The
  ROM repeats the pulse until 23 agrees. At power-on with 23 open it lowers the ramp over and over.
- **Mega Score.** With the ramp raised, a ball goes under it and round the rear: 35 first, then 36. The ROM wants this
  order.
- **Detour.** A drop target (30, raised by 28) stands in front of the center ramp. Behind it a metal loop turns the
  ball over, past the wire of 31, onto the clear Y ramp. A loose star at the fork sends balls left and right in
  turn. No coil moves it. The right branch ends at 32; the left one has no switch.
- **Eject holes.** 37 and solenoid 3 at the rear left, 38 and solenoid 4 in the middle.
- **Gates.** 9 and 10 open the gates on either side of the top lanes. Closed, they drop a ball from the orbit
  into the lanes.
- **Kickback.** In the left outlane, 28 fires solenoid 6 once while lamp 28 is lit.

## Rules a recreation meets

- R-O-A-D (9-12) or K-I-N-G-S (13-17) lights one lock, the Power Kick and one Collect Detour lamp.
- Three places lock a ball: the left eject hole (lamp 7), the center one (8) and the end of the right ramp (32). Two
  locked balls start multiball.
- In multiball the red Timelock lamps 26, 27 and 31 flash. Locking both balls again is the time lock. The ramp then goes
  up for the extra ball (33) and Mega Score (34).
- The lanes 1 and 2 are at the top, 3 and 4 are the return lanes. Together they raise the bonus multiplier. The
  right flipper button moves the lit lanes; the left one does not.
- The third closure of the plumb bob, or one of 2 or 46, tilts.

## Lanes 3 and 4

20 is lane 3, the **right** return lane, and 21 is lane 4, the left one. The manual has it both ways: the later tables
and the lamp drawing agree with this, the older tables and the switch drawing do not. The ROM's own tests name
20 LANE 3. The wires of column 3, row 4 end at the right lane on the machine. Playfields were printed in two versions,
and one owner had the wires exchanged to match the print. The retained table has 20 and 21, switches and lamps, on the
wrong sides.

## Flipper contacts

The matrix table calls 47 and 48 end-of-stroke switches. They are the lane-change contacts on the flipper
assemblies; the real end-of-stroke contacts are in the coil circuit. PinMAME overwrites both from the
cabinet buttons, so drive 84 (left) and 82 (right).

## Lighting

Solenoid 11 turns **all** general illumination off while it is energized: playfield, insert board and coin door. The
playfield has nineteen lamp holes for it, and each jet bumper has a bulb in its cap. More bulbs light
the city skyline plastic at the rear edge.

| Solenoid | Flash bulbs |
| --- | --- |
| 5 | behind the skyline plastic, one lit area near each end; the number is not known |
| 7, 8 | four below each of the two long lightning bolts |
| 14, 15 | on the insert board, four for both together: two in the middle, one at each side |

The manual names #63 bulbs for all of them. PinMAME's brightness model assumes #89.

## What is open

- **Solenoid 5 and the skyline lamps** have no position. They stand behind the skyline plastic. Films show the light
  but not the sockets. The manual's drawings, the Pinside posts and galleries, two restorer and auction
  sites and about twenty films were searched. A photograph of the rear panel with the plastic taken off would settle it.
- **Three bulbs of the left bolt and one of the right** have positions that one underside shows but no second page confirms.
- **Switches 22, 23 and 54** are placed from one view each. 22 and 54 come from the manual's drawing, 23 from an
  underside photograph.

The spatial report gives the numbers and the way to close each of them.
"""


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: knowledge().encode("utf-8"), REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def verify_excerpts(root: Path = ROOT) -> None:
	present = {path.name for path in (root / EXCERPTS).iterdir()}
	if present != set(EXCERPT_DIGESTS):
		raise RuntimeError(f"Road Kings excerpts do not match their pins: {sorted(present ^ set(EXCERPT_DIGESTS))}")
	for name, digest in EXCERPT_DIGESTS.items():
		if sha256(root / EXCERPTS / name) != digest:
			raise RuntimeError(f"Road Kings reviewed excerpt drifted: {name}")


def check(root: Path = ROOT) -> None:
	if (root / AUTHOR_READY).exists():
		raise RuntimeError(f"Road Kings already has an author-ready record: {AUTHOR_READY}")
	for path, expected in products(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise RuntimeError(f"Road Kings deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
	if (root / AUTHOR_READY).exists():
		raise RuntimeError(f"Road Kings already has an author-ready record: {AUTHOR_READY}")
	for path, payload in products(root).items():
		write_bytes(root / path, payload)


def verify_evidence(root: Path = ROOT) -> None:
	import road_kings_runtime_evidence as runtime
	from tempfile import TemporaryDirectory
	from render_excerpt_image import DEFAULT_MIN_GLYPH_PIXELS, render
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(name) for name in names):
		raise RuntimeError("the manuals, review-artifacts and VPX evidence roots must all be configured")
	manuals, review = Path(os.environ[names[0]]), Path(os.environ[names[1]])
	verify_excerpts(root)
	pdf = manuals / "by-machine" / MACHINE_ID / MANUAL_FILE
	if sha256(pdf) != MANUAL_SHA256:
		raise RuntimeError("Road Kings retained manual drifted")
	record = next((item for item in load_json(manuals / "manifest.json")["documents"] if item["id"] == MANUAL), {})
	if (record.get("sha256"), record.get("acquired_at")) != (MANUAL_SHA256, MANUAL_ACQUIRED):
		raise RuntimeError("Road Kings manual is not in the manual cache's manifest, or its record drifted")
	with TemporaryDirectory() as temporary:
		rendered = render(pdf, 57, Path(temporary) / "crop.webp", GI_CROP, DEFAULT_MIN_GLYPH_PIXELS, 950, 80, rotate=0, color=False)
	if rendered != (GI_DERIVATION, EXCERPT_DIGESTS["general-illumination.webp"]):
		raise RuntimeError("Road Kings general-illumination crop drifted from the manual's pixels")
	if sha256(review / "vpm-script-libs/s11.vbs") != VPM_S11_SHA256 or sha256(review / "vpm-script-libs/core.vbs") != VPM_CORE_SHA256:
		raise RuntimeError("Road Kings retained script library drifted")
	spatial.verify_external(root, lambda name: Path(os.environ[name]))
	if canonical_bytes(runtime.build(review)) != (root / RUNTIME).read_bytes():
		raise RuntimeError("Road Kings compact runtime evidence drifted from the raw runs")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--verify-evidence", action="store_true")
	args = parser.parse_args()
	(check if args.check else verify_evidence if args.verify_evidence else generate)()


if __name__ == "__main__":
	main()

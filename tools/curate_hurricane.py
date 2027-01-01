"""Reproduce the Hurricane (Williams 1991) definition from reviewed evidence.

The tables, excerpts, photo register, cameras and runtime extract are repository inputs. The external roots are
optional for --check and --regenerate and mandatory for --verify-evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
from pathlib import Path
from typing import Any

import hurricane_data as data
import hurricane_spatial as spatial
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = spatial.MACHINE_ID
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = Path("machines/author-ready/williams/hurricane-1991.json")
PARTIAL = Path("machines/partial/williams/hurricane-1991.json")
SEED = Path("tools/seeds/williams/hurricane-1991.json")
KNOWLEDGE = Path("knowledge/williams/hurricane-1991.md")
REPORT = Path("reports/spatial/williams/hurricane-1991.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/williams/hurricane-l2-service-and-gameplay.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.hurricane"
PROFILE = "controller-profile.pinmame-wpc-fliptronic"
MANUAL, TABLE, PHOTOS, IPDB_PHOTO = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS, spatial.IPDB_PHOTO
SCRIPT = "vpx-script.hurricane.herweh-1.0.1"
RUN = "runtime.hurricane.l2-service-and-gameplay"
MANUAL_FILE = "Williams_1991_Hurricane_Manual.pdf"
MANUAL_SHA256 = "0eee6f8ef875dab4f6637e9719061da81bf3ab6f5a9507b19c91b8a7408e6c37"
MANUAL_ACQUIRED = "2027-01-01T17:46:12.925143+00:00"
TABLE_ACQUIRED = "2027-01-01T17:45:18.429542+00:00"
TABLE_CREDIT = "Herweh; artwork by OldSkoolGamer and Cosmic80, as the script credits them"
GI_PAGE, GI_CROP = 104, (0.10, 0.09, 0.89, 0.32)
GI_DERIVATION = f"{MANUAL_FILE} page 104, crop box 0.1,0.09,0.89,0.32, scanned page rendered at its native resolution (embedded image xref 831, 2544px across 8.26in), rendered at 146 dpi, capped to 950px wide, grayscale, 951x392 WebP quality 80"
# Byte identities of the reviewed transcriptions; regeneration never refreshes them.
EXCERPT_DIGESTS: dict[str, str] = {
	"general-illumination.md": "53303bd15a09957c51940a23a8d5ab7768d6a8136a42515694c328a1482eeeda",
	"general-illumination.webp": "801355f36cccfa45c223b37ee5615c1806e91520aad38a9a3acb715ef2745913",
	"lamp-matrix.md": "a17423c64b31bcfb61e9b6ef59ed281dadf80b98c6e6b7db9c19bbcb51cc1e38",
	"location-lists.md": "bc15ecff9282e1f06b768c29234cb413d90a8577e852d8a8cada96975f9d9837",
	"operation-and-mechanisms.md": "d625b70c2508fa4ffff44fd43ef6bd7349e7b4b4efbf8b7597a9e6c470e0420a",
	"owner-photographs.md": "902604414340c21d4772899374919b73177324626705818947e9dce159f4ad50",
	"pinmame-contract.md": "bff7e7ac9d858c23ca8c8e2f8f8c11e4d5fa5dfc9bc3226fb01b3a8fa23060fb",
	"script-contract.md": "35731cd578953a16f1ed83e7a6beb65b6b4faf1a193eb2d1d49a817a1053a777",
	"solenoid-table.md": "8e0d2ab8e9ca4dfa13d9ffc9ba2903c9c72a189a0154408ee43a76032de3a0e4",
	"spatial-method.md": "270e8c5361ac96f1250d3da34674fe7ba4b26c12a762e95f8805203cd4a5d641",
	"switch-matrix.md": "5d33c62bfae581419654910ae9d647314a4da166d629a94233a6e486d0f913be",
}
CPU_BOARD = "WPC CPU Board A-12742-50012"
DRIVER_BOARD = "WPC Power Driver Board A-12697-1"

CABINET_SWITCHES = {11: "flipper.lower.right.button", 12: "flipper.lower.left.button", 13: "cabinet.start", 14: "cabinet.tilt", 21: "cabinet.slam-tilt", 22: "cabinet.coin-door", 23: "cabinet.ticket-dispenser", 24: None}
LOCATIONS = {11: "cabinet, right flipper button", 12: "cabinet, left flipper button", 13: "cabinet front", 14: "cabinet interior", 21: "coin door interior", 22: "coin door frame", 23: "optional ticket dispenser", 24: "coin door interface board"}
FLIPPER_NOTE = ("An optocoupler on the Power Driver Board reads the {side} cabinet button and closes this matrix position. "
	"PinMAME copies public {button} into it on every update, so drive {button}, not {address}.")
STANDUP_NOTE = "One of four standup targets in a row on the right side, numbered from the rear."
DROP_NOTE = ("Opto board C-13205 behind the bank reads the target: public 1 is a target that is down, public 0 one that stands. PinMAME does not invert it.")
SWITCH_NOTES = {
	11: FLIPPER_NOTE.format(side="right", button=112, address=11),
	12: FLIPPER_NOTE.format(side="left", button=114, address=12),
	13: "The ROM calls it CREDIT BUTTON.",
	14: "The third closure ends the ball.",
	15: "Closed by a drained ball at the lower left end of the trough.",
	16: "The right end of the trough, next to the ball release. Closed at rest with three balls in the trough.",
	17: "The middle of the trough. Closed at rest. The switch list prints 5647-09557-00; the trough drawing prints the number given here.",
	18: "The left end of the trough. Closed at rest. The switch list prints 5647-09557-00; the trough drawing prints the number given here.",
	22: "Closed (public 1) in normal play. With the door open the service buttons work.",
	23: "Only for a ticket dispenser. The matrix prints Ticket Dispenser, the switch list (optional) and Ticket Opto.",
	24: "A contact that is always closed, for the switch test. Hold it at 1.",
	25: "Two leaf switches behind the slingshot's rubber, wired to one address. The ROM fires solenoid 12 from it.",
	28: "A ball that waits at the plunger closes it. The plunger is a manual one.",
	31: "A light barrier (transmitter A-14724 on the left, detector A-14725 on the right, board A-13901-3) across the lane to the Ferris wheels. The clear beam keeps the matrix contact closed. PinMAME inverts the address: public 0 is the clear beam, public 1 a ball in it.",
	33: DROP_NOTE, 34: DROP_NOTE, 35: DROP_NOTE,
	36: "Two leaf switches behind the slingshot's rubber, wired to one address. The ROM fires solenoid 11 from it.",
	42: STANDUP_NOTE, 43: STANDUP_NOTE, 44: STANDUP_NOTE, 45: STANDUP_NOTE,
	51: "The ROM fires solenoid 13 from it.", 52: "The ROM fires solenoid 14 from it.", 53: "The ROM fires solenoid 15 from it.",
	55: "A single standup target in the middle, behind the printed dunk tank.",
	56: "The ball lies in the left hole of the juggler box. Solenoid 4 throws it to the right hole.",
	57: "The ball lies in the right hole of the juggler box. Solenoid 5 kicks it out.",
	61: "A wire gate over the ramp's entrance. A ball that rolls back down passes it again.",
	62: "The top of the ramp, behind the Ferris wheels at the rear left. The plunger's shot joins the ramp above 61, so it closes 62 alone.",
	63: "A wire gate over the ramp's entrance.",
	64: "A lever in the floor at the end of the ramp, before the wire ramp to the right return lane.",
}
SOLENOID_NOTES = {
	1: "Turns the printed disc in the backbox. The driver grounds the motor, which runs on +12 V. In the game run the ROM turned it for a few seconds when a ball reached the right juggler hole.",
	2: "Raises all three targets. The ROM repeats it until 33, 34 and 35 are open.",
	4: "A popper below the left hole of the juggler box. It throws the ball in an arc to the right hole.",
	5: "An eject cam at the right hole. It sends the ball out toward the jet bumpers.",
	6: "Works relay board A-14423-1, which switches 50 V AC to the motor. One motor turns both Ferris wheels over a belt. The ROM keeps it on from the first serve until the game ends.",
	7: "In the cabinet or backbox. The manual does not say which.",
	9: "Kicks the drained ball from 15 into the trough.",
	10: "Lifts the ball at 16 into the shooter lane. The amendment gives coil and bracket A-14375-1; the older list gives B-9362-R-3.",
	11: "The solenoid table prints AE-25-1500; the location list and the assembly page print AE-26-1500.",
	17: "Two playfield bulbs at the right edge beside the shooter lane and one in the backbox.",
	18: "Two playfield bulbs under domes at the right rear corner and one in the backbox.",
	19: "One playfield bulb under the All Scores X5 insert and one in the backbox.",
	20: "One playfield bulb under the Comet Million insert and one in the backbox.",
	21: "One playfield bulb under the jackpot arrow and one in the backbox.",
	22: "One playfield bulb under the Ferris Wheel insert and one in the backbox.",
	23: "Two playfield bulbs under domes at the Ferris wheels and one in the backbox.",
	24: "One playfield bulb (#89) in a hole beside the left return lane and one (#906) in the hood.",
	25: "One playfield bulb (#89) in a hole beside the right return lane and one (#906) in the hood.",
	26: "One playfield bulb under the red insert between the jet bumpers and one in the backbox.",
	27: "One playfield bulb (#89) at the Dunk the Dummy target and one (#906) in the backbox.",
	28: "The solenoid table gives the playfield one bulb (#89), but the undersides of the machines show two flash sockets at the left edge. One bulb (#906) is in the backbox.",
}
FLASHER_SUPPLY_NOTE = " The ROM's flasher test names Red-White as the supply of every flasher; the manual splits them between Red and Red-White."
LAMP_NOTES = {
	48: "The matrix prints 3 Million. The location list, the ROM's lamp test and the sign on the machine say 5 Million.",
	54: "The jackpot arrow beside it is the flasher 21.",
	63: "The location list leaves it out; the bulb is taken from the other three lamps of the same board.",
	64: "The location list prints Comet 500K.",
	73: "The flasher 19 lights the same insert.", 57: "The flasher 22 lights the same insert.", 58: "The flasher 20 lights the same insert.",
	85: "Two bulbs, one at each flipper lane. The manual's drawing prints the number at the larger flasher holes outside them; the wires on two machines lead here.",
	86: "In the start button, over cabinet pins J136-3 and J135-7.",
	87: "The upper of two sockets behind the slingshot, by its wires on two machines. The lower one belongs to the general illumination.",
	88: "The upper of two sockets behind the slingshot, by its wires on two machines. The lower one belongs to the general illumination.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def slug(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.lower().replace("'", "")).strip("-")


def device(identifier: str, label: str, kind: str, channel: str, address: int, availability: str, refs: tuple[str, ...], *, printed: str | None = None, legacy: str | None = None, **extra: Any) -> dict[str, Any]:
	names = [{"namespace": f"pinmame.{channel}", "value": value} for value in dict.fromkeys((str(address), f"{address:02}", f"{address:03}"))]
	if printed is not None:
		names.append({"namespace": "manual.address", "value": printed})
	if legacy is not None:
		names.append({"namespace": "legacy.vpe", "value": legacy})
	group = f"pinmame.{'input' if channel in ('switch', 'dip') else 'output'}.{channel}"
	return {"id": identifier, "label": label, "kind": kind, "availability": availability, "binding": {"group": group, "device": address}, "provenance": prov(*refs), "aliases": names, **extra}


def _matrix_wiring(address: int) -> dict[str, Any]:
	column, row = divmod(address, 10)
	(drive_wire, drive_pin, drive_chip), (return_wire, return_pin, return_chip) = data.SWITCH_COLUMNS[column], data.SWITCH_ROWS[row]
	if address in CABINET_SWITCHES:
		drive_pin, return_pin = data.SWITCH_CABINET_COLUMNS[column], data.SWITCH_CABINET_ROWS[row]
	return {"board": CPU_BOARD, "drive_wire": drive_wire, "drive_connection": drive_pin, "driver_transistor": drive_chip, "return_wire": return_wire, "return_connection": return_pin, "return_component": return_chip}


def build_inputs() -> list[dict[str, Any]]:
	items = []
	for n, (label, wire, pin, chip, legacy) in data.DEDICATED.items():
		coin = n <= 4
		items.append(device(f"switch.{slug(label)}", label, "switch", "switch", n, "used", (MANUAL, PROFILE), printed=f"D{n}", legacy=legacy, normally_closed=False,
			roles=["cabinet.coin" if coin else "cabinet.service"], physical={"switch_type": "microswitch" if coin else "button", "location": "coin door"}, spatial=na("cabinet_or_service", MANUAL, PROFILE),
			wiring={"board": CPU_BOARD, "drive_wire": wire, "drive_connection": pin, "return_component": chip}))
	for address in (10 * column + row for column in range(1, 9) for row in range(1, 9)):
		where = f"Switch matrix column {address // 10}, row {address % 10}."
		if address not in data.SWITCHES:
			items.append(device(f"switch.unused-{address}", f"Unused Switch {address}", "switch", "switch", address, "unused", (MANUAL, CORE), printed=str(address), wiring=_matrix_wiring(address),
				physical={"switch_type": "unknown", "notes": f"{where} The matrix prints Not Used."}, spatial=na("unused", MANUAL, CORE)))
			continue
		label, kind, part, assembly = data.SWITCHES[address]
		physical: dict[str, Any] = {"switch_type": kind, "notes": " ".join(filter(None, (where, SWITCH_NOTES.get(address))))}
		if part:
			physical["part_number"] = part
		if assembly:
			physical["assembly_part_number"] = assembly
		extra: dict[str, Any] = {"physical": physical, "wiring": _matrix_wiring(address), "normally_closed": address in (24, 31)}
		refs = [MANUAL, CORE, RUN]
		if address not in CABINET_SWITCHES:
			refs.append(SCRIPT)
			physical["quantity"] = 2 if address in (25, 36) else 1
		else:
			physical["location"] = LOCATIONS[address]
			extra["spatial"] = na("constant" if address == 24 else "cabinet_or_service", MANUAL)
			if CABINET_SWITCHES[address]:
				extra["roles"] = [CABINET_SWITCHES[address]]
		if address in (16, 17, 18, 22, 24):
			extra["initial_active"] = True
		if address == 24:
			extra["constant_active"] = True
		items.append(device(f"switch.{slug(label)}", label, "constant" if address == 24 else "switch", "switch", address, "optional" if address == 23 else "used", tuple(refs), printed=str(address), **extra))
	flippers = {112: ("Right Flipper Button", "flipper.lower.right.button", "11 and into the states 45 and 46"), 114: ("Left Flipper Button", "flipper.lower.left.button", "12 and into the states 47 and 48")}
	for n in range(111, 119):
		if n in flippers:
			label, role, copied = flippers[n]
			items.append(device(f"switch.fliptronic-{n}", label, "switch", "switch", n, "used", (CORE, PROFILE, RUN, MANUAL), normally_closed=False, roles=[role], spatial=na("cabinet_or_service", MANUAL, PROFILE),
				physical={"switch_type": "button", "location": "cabinet side", "part_number": "SW-10A-48", "assembly_part_number": "A-9990-1",
					"notes": f"The address that a host writes for the button: public 1 is pressed. PinMAME copies it into {copied}. The machine has no Fliptronic board; its button switches the coil itself."}))
		else:
			side = {111: "Lower Right Flipper EOS", 113: "Lower Left Flipper EOS", 115: "Upper Right Flipper EOS", 116: "Upper Right Flipper Button", 117: "Upper Left Flipper EOS", 118: "Upper Left Flipper Button"}[n]
			items.append(device(f"switch.fliptronic-{n}", f"Unused {side}", "switch", "switch", n, "unused", (CORE, PROFILE, MANUAL), spatial=na("unused", CORE, PROFILE),
				physical={"switch_type": "unknown", "notes": "The machine has no Fliptronic board and two flippers. Their end-of-stroke contacts are in the coil circuits."}))
	for n in range(1, 9):
		items.append(device(f"dip.wpc-{n}", f"CPU Jumper / Country DIP {n}", "dip_switch", "dip", n, "used", (MANUAL, PROFILE), spatial=na("dip_switch", MANUAL, PROFILE),
			physical={"switch_type": "dip", "location": f"{CPU_BOARD} (W14-W18 country jumpers)"}))
	return items


def _flasher_wiring(playfield: str, other: str) -> str:
	return ", ".join(filter(None, (playfield, other)))


def build_outputs() -> list[dict[str, Any]]:
	items = []
	for n, (label, kind, wire, playfield, other, transistor, part, assembly, (supply_wire, supply_pin, volts)) in data.SOLENOIDS.items():
		physical: dict[str, Any] = {"part_number": part, "assembly_part_number": assembly, "quantity": sum(data.FLASHER_BULBS.get(n, (1, 0))), "notes": SOLENOID_NOTES.get(n, "The ROM fires it from the bumper's or slingshot's switch.")}
		if kind == "flasher":
			physical["notes"] += FLASHER_SUPPLY_NOTE
		extra: dict[str, Any] = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "control_wire": wire, "control_connection": _flasher_wiring(playfield, other), "driver_transistor": transistor,
			"power_wire": supply_wire, "power_connection": supply_pin, "nominal_voltage_v": volts, "voltage_type": "dc"}}
		refs = [MANUAL, CORE, RUN] + ([SCRIPT] if n != 1 else []) + ([PHOTOS] if kind == "flasher" or n in (1, 6) else [])
		if n in (1, 7):
			extra["spatial"] = na("cabinet_or_service", MANUAL)
			extra["roles"] = ["cabinet.backbox-mechanism" if n == 1 else "cabinet.knocker"]
			physical["location"] = "backbox" if n == 1 else "cabinet or backbox"
		items.append(device(f"solenoid.{slug(label)}", label, kind, "solenoid", n, "used", tuple(refs), printed=f"{n:02}", **extra))
	for n, (wire, transistor) in data.UNUSED_SOLENOIDS.items():
		supply = data.HIGH if n < 9 else data.LOW
		items.append(device(f"solenoid.unused-{n}", f"Unused Solenoid {n}", "coil", "solenoid", n, "unused", (MANUAL, CORE, RUN), printed=f"{n:02}", spatial=na("unused", MANUAL),
			physical={"notes": "The solenoid table prints Not Used with a driver but no connector pin; the ROM's test calls it UNUSED."},
			wiring={"board": DRIVER_BOARD, "control_wire": wire, "driver_transistor": transistor, "power_wire": supply[0], "nominal_voltage_v": supply[2], "voltage_type": "dc"}))
	states = {29: ("J111 GPIO Bit 5", "PinMAME mirrors bit 5 of WPC_GILAMPS here. Nothing on this machine uses it."), 30: ("J111 GPIO Bit 6", "PinMAME mirrors bit 6 of WPC_GILAMPS here. Nothing on this machine uses it.")}
	for n, (label, note) in states.items():
		items.append(device(f"solenoid.state-{n}", label, "virtual", "solenoid", n, "used", (CORE, PROFILE), roles=["internal.wpc-state"], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	items.append(device("solenoid.state-31", "Flipper Enable Relay", "relay", "solenoid", 31, "used", (CORE, PROFILE, RUN, MANUAL, SCRIPT), roles=["internal.wpc-state", "cabinet.game-on-relay"], spatial=na("cabinet_or_service", CORE, PROFILE),
		physical={"location": DRIVER_BOARD, "notes": "The game-on state, bit 7 of WPC_GILAMPS. On while a game runs, off in attract mode and after a tilt. It enables the circuits of both flippers, so a flipper works while this is on and its button is pressed."}))
	items.append(device("solenoid.state-32", "Unused WPC State Output 32", "virtual", "solenoid", 32, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": "Always zero on this generation."}, spatial=na("virtual", CORE, PROFILE)))
	for n in range(33, 37):
		name = f"Upper {'Right' if n < 35 else 'Left'} Flipper {'Power' if n % 2 else 'Hold'}"
		items.append(device(f"solenoid.fliptronic-{n}", f"Unused {name}", "coil", "solenoid", n, "unused", (MANUAL, CORE, PROFILE), physical={"notes": "The machine has two lower flippers and no Fliptronic board."}, spatial=na("unused", MANUAL, CORE)))
	for n in range(37, 45):
		items.append(device(f"solenoid.unused-{n}", f"Unused WPC Output {n}", "virtual", "solenoid", n, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": "This generation has no outputs at 37 to 44."}, spatial=na("virtual", CORE, PROFILE)))
	for n in range(45, 49):
		side, button = ("Right", 112) if n < 47 else ("Left", 114)
		items.append(device(f"solenoid.synthetic-{n}", f"Synthetic {side} Flipper {'Power' if n % 2 else 'Hold'} State", "virtual", "solenoid", n, "used", (CORE, PROFILE, RUN), roles=["internal.synthetic-flipper"], spatial=na("virtual", CORE, PROFILE),
			physical={"notes": f"PinMAME makes it from button {button} at all times, also in attract mode and after a tilt. Combine the button with solenoid 31 instead. The coil (FL-11630) has no driver of its own."}))
	for n, label, note in ((49, "Unused Simulator Shooter Channel 49", "PinMAME's simulator uses it for the plunger."), (50, "Unused Reserved WPC Output 50", "A gap before PinMAME's custom outputs, of which this game has none.")):
		items.append(device(f"solenoid.unused-{n}", label, "virtual", "solenoid", n, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	items.sort(key=lambda item: item["binding"]["device"])
	for address in (10 * column + row for column in range(1, 9) for row in range(1, 9)):
		column, row = divmod(address, 10)
		(drive_wire, drive_pin, column_driver), (return_wire, return_pin, row_driver) = data.LAMP_COLUMNS[column], data.LAMP_ROWS[row]
		if address == 86:
			drive_pin, return_pin = "J136-3", "J135-7"
		wiring = {"board": DRIVER_BOARD, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": f"{column_driver} / {row_driver}", "nominal_voltage_v": 18, "voltage_type": "dc"}
		where = f"Lamp matrix column {column}, row {row}."
		if address in data.UNUSED_LAMPS:
			name = data.UNUSED_LAMPS[address]
			items.append(device(f"lamp.unused-{address}", f"Unused {name} Lamp", "lamp", "lamp", address, "unused", (MANUAL, CORE, RUN, PHOTOS), printed=str(address), wiring=wiring, spatial=na("unused", MANUAL, PHOTOS),
				physical={"notes": f"{where} The matrix prints {name}, and the manual's amendment says that 65 to 67 are not used. The ROM's test calls the address UNUSED and no lamp wire leads to the bumpers. The ROM still blinks it in play."}))
			continue
		label = data.LAMPS[address]
		physical = {"quantity": 2 if address == 85 else 1, "part_number": "24-6549 (#44)" if address in data.BAYONET_LAMPS else "24-8768 (#555)", "notes": " ".join(filter(None, (where, LAMP_NOTES.get(address))))}
		extra = {"physical": physical, "wiring": wiring}
		refs = [MANUAL, CORE, RUN] + ([SCRIPT] if address != 86 else []) + ([PHOTOS] if address in (46, 47, 48, 68, 81, 82, 83, 84, 85, 87, 88) else [])
		if address == 86:
			extra["roles"], extra["spatial"] = ["cabinet.start-lamp"], na("cabinet_or_service", MANUAL)
			physical["location"] = "cabinet front"
		items.append(device(f"lamp.{slug(label)}", label, "lamp", "lamp", address, "used", tuple(refs), printed=str(address), **extra))
	for n, (label, feed, feed_pin, back, back_pin, triac, fuse, rom_fuse, bulb) in data.STRINGS.items():
		playfield = n in spatial.ILLUMINATION
		note = f"Manual string 0{n + 1}. The wiring page prints fuse {fuse}, the ROM's information screen {rom_fuse}."
		physical = {"part_number": bulb}
		extra = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "drive_wire": feed, "drive_connection": feed_pin, "return_wire": back, "return_connection": back_pin, "driver_transistor": triac, "nominal_voltage_v": 6.3, "voltage_type": "ac"}}
		refs = [MANUAL, CORE, RUN]
		if playfield:
			physical["quantity"] = len(spatial.ILLUMINATION[n])
			physical["location"] = "playfield" if n == 2 else "playfield and coin door"
			physical["assembly_part_number"] = "A-11905"
			note += " The sockets hang on plain yellow jumpers; the thick feed pairs on the undersides of two machines tell the two playfield strings apart. The retained table splits them into a lower and an upper half instead."
			note += " It also feeds the lamps of the coin door, which are not counted here." if n == 4 else ""
			refs += [SCRIPT, PHOTOS]
		else:
			physical["location"] = "backbox insert panel"
			note += " The manual gives no count of its bulbs."
			extra["roles"], extra["spatial"] = ["cabinet.insert-panel"], na("cabinet_or_service", MANUAL)
		physical["notes"] = note
		items.append(device(f"gi.{slug(label)}", label, "gi", "gi", n, "used", tuple(refs), printed=f"0{n + 1}", **extra))
	return items


def build_displays() -> list[dict[str, Any]]:
	return [{"id": "display.dmd", "label": "128x32 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(MANUAL, CORE, RUN)}]


MECHANISMS: tuple[tuple[str, str, str, str, tuple[int, ...], tuple[int, ...], str], ...] = (
	("trough", "Outhole, Three-Ball Trough and Ball Release", "kicker", "C-9638 / A-8039-3", (9, 10), (15, 16, 17, 18, 28),
		"Three balls. A drained ball closes 15 at the lower left end of a sloping slot. Solenoid 9 kicks it up into the trough, where the balls rest on 16 at the right end, 17 and 18. Solenoid 10 turns an eject cam that lifts the ball at 16 into the shooter lane, where it closes 28. The plunger is a manual one. At power-on 16, 17 and 18 are closed."),
	("drop-targets", "Left Three-Bank Drop Targets", "drop_target_bank", "A-13595-3", (2,), (33, 34, 35),
		"Three targets in one slot at the left side, 33 in front and 35 at the rear. A hit target falls and its address goes to 1. Solenoid 2 raises all three together and the addresses go back to 0. The ROM raises the bank at the start of a ball and when all three are down, and repeats the pulse while one of them still reads 1. PinMAME clears the three addresses itself when mechanism bit 0x01 is set."),
	("ferris-wheels", "Two Ferris Wheels", "motorized", "A-14741", (6,), (31,),
		"Two upright wheels stand in openings at the rear left. One motor below the playfield turns both over a belt and runs from the first serve to the end of the game. A ball shot past the jet bumpers crosses the light barrier 31 in the lane beside the juggler box and rolls into the first wheel. A slot of the wheel lifts it over the top, a short ramp takes it to the second wheel, and that one drops it on the ramp that ends at the left return lane. In the retained table each wheel has four slots, so a ball may have to wait for one, and the blue wheel comes first. Several balls can ride at once. No switch sees the wheels' position, and nothing tells the ROM that a ball has left them until 37 closes."),
	("juggler", "Juggler Box with Two Holes", "kicker", "A-14787", (4, 5), (56, 57),
		"A box on its own small board at the rear. A ball that enters it lies in the left hole and closes 56. Solenoid 4, a popper, throws it in an arc to the right hole, where it closes 57. Solenoid 5 kicks it out toward the jet bumpers. For multiball the ROM keeps the first ball on 57 and the second on 56. When the third ball closes its first playfield switch, 5 throws out the first ball, 4 passes the second one across and 5 throws that out too."),
	("hurricane-ramp", "Hurricane Ramp", "other", "", (), (61, 62, 37),
		"It starts on the right side under the HURRICANE sign, climbs to the right rear corner and crosses the rear to the left. A ball moves the gate of 61 at the entrance and then 62 at the top, rear left. From there the ramp runs down the left side, crosses over the flippers to the right side, turns back up there, and a wire ramp takes the ball across to the left return lane, 37. The plunger's lane joins it above 61: a full plunge closes 62, a weak one lets the ball roll back down through 61. The end of the Ferris wheels joins it after 62."),
	("comet-ramp", "Comet Ramp", "other", "", (), (63, 64, 26),
		"It starts in the middle. A ball moves the gate of 63 at the entrance, climbs over the jet bumpers to the right and presses the lever of 64. A wire ramp takes it to the right return lane, 26."),
	("slingshots", "Left and Right Slingshots", "other", "B-12665", (11, 12), (36, 25),
		"Each rubber has two leaf switches behind it, wired to one address. The ROM answers 36 with solenoid 11 and 25 with solenoid 12."),
	("jet-bumpers", "Three Jet Bumpers", "other", "A-15545-1", (13, 14, 15), (51, 52, 53),
		"Left, right and bottom. The skirt closes the leaf switch below the playfield, and the ROM answers with the coil that pulls the ring down. Balls from the juggler box land here. The bumpers have no controlled lamps."),
	("backbox-disc", "Turning Disc in the Backbox", "rotary", "A-14750", (1,), (),
		"A printed disc behind the backglass on the shaft of a gear motor. It turns while solenoid 1 is on and has no position switch. In the game run the ROM turned it for a few seconds when a ball reached the right juggler hole."),
	("flippers", "Two Flippers", "other", "A-15318-L / A-15318-R", (31,), (114, 112, 12, 11),
		"One flipper on each side. The cabinet button closes the coil circuit itself, and the relay that solenoid 31 works enables it. An end-of-stroke contact on the assembly cuts the power winding. The ROM only sees the button, at 12 and 11, which PinMAME copies from 114 and 112."),
)


def build_mechanisms(by_address: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	items = []
	for key, label, kind, assembly, coils, switches, behavior in MECHANISMS:
		item = {"id": f"mech.{key}", "label": label, "kind": kind, "actuators": [by_address["solenoid", n] for n in coils], "sensors": [by_address["switch", n] for n in switches], "behavior": behavior,
			"provenance": prov(MANUAL, CORE, RUN, PHOTOS, *(() if key == "backbox-disc" else (SCRIPT,)))}
		if assembly:
			item["assembly_part_number"] = assembly
		items.append(item)
	return items


PULSES = {"left-jet": (51, 13), "right-jet": (52, 14), "bottom-jet": (53, 15), "left-slingshot": (36, 11), "right-slingshot": (25, 12), "outhole": (15, 9)}


def build_relationships(by_address: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	items = [{"id": f"rel.{key}", "kind": "pulse", "source": by_address["switch", switch], "destination": by_address["solenoid", coil], "provenance": prov(RUN, MANUAL)} for key, (switch, coil) in PULSES.items()]
	return items + [{"id": f"rel.flipper-copy-{side}", "kind": "direct", "source": by_address["switch", button], "destination": by_address["switch", address], "provenance": prov(CORE, RUN)}
		for side, button, address in (("right", 112, 11), ("left", 114, 12))]


def excerpt(root: Path, filename: str, locator: str, **extra: Any) -> dict[str, Any]:
	path = EXCERPTS / filename
	return {"id": filename.removesuffix(".md"), "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, from native renders and the pinned source", "reviewed": True, **extra}


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	table = spatial.GAME.table
	folder = f"external:pinmame-vpx-sources/{table.folder.as_posix()}"
	credit = {"license": "NOASSERTION", "attribution": TABLE_CREDIT}
	review = f"external:pinmame-review-artifacts/{spatial.REVIEW.as_posix()}"
	kept = "NOASSERTION; retained for local research, not redistributed"
	image = EXCERPTS / "general-illumination.webp"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "PinmameGetGames hurr_l2, hurr_d2, hurr_d2bs", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "src/wpc/sims/wpc/full/hurr.c; src/wpc/core.c core_updateSw; src/wpc/wpc.c lines 505-525 and 609", "license": "NOASSERTION",
			"rights": "src/wpc/sims/wpc/full/hurr.c carries a BSD-3-Clause marker; src/wpc/core.c and wpc.c are unmarked and keep the old MAME terms.", "attribution": "PinMAME contributors",
			"excerpts": [excerpt(root, "pinmame-contract.md", "Game data, inversion mask, flipper copies, drivers and ball states")]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/wpc-fliptronic.json", "revision": "repository", "locator": "WPC Fliptronic address ranges, state outputs, dedicated switches and flipper column", "license": "MIT", "attribution": "Project contributors"},
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1257/{MANUAL_FILE}", "source_id": "ipdb:1257", "original_filename": MANUAL_FILE, "sha256": MANUAL_SHA256, "acquired_at": MANUAL_ACQUIRED,
			"locator": f"IPDB 1257 https://www.ipdb.org/machine.cgi?id=1257; Hurricane operations manual 16-50012 with two amendment pages, 114 PDF pages; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION",
			"attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; the PDF is not redistributed",
			"excerpts": [excerpt(root, "switch-matrix.md", "PDF 94, 102, 108 and 110: switch matrix, interboard wiring and opto boards"), excerpt(root, "lamp-matrix.md", "PDF 96, 102 and 113: lamp matrix and its amendment"),
				excerpt(root, "solenoid-table.md", "PDF 98, 101, 103 and 109: solenoid table, supplies, flippers and motor relay"), excerpt(root, "location-lists.md", "PDF 88-90 and 114: lamp, switch and solenoid lists"),
				excerpt(root, "operation-and-mechanisms.md", "PDF 7-16, 60, 68-79, 84, 85, 113 and 114: rules and assemblies"),
				excerpt(root, "general-illumination.md", "PDF 104 (printed 3-12): general-illumination circuits", image=image.as_posix(), image_sha256=sha256(root / image), image_derivation=GI_DERIVATION)]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename}", "sha256": table.sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"Retained table, {table.size} bytes, bounds 0,0,952,2100; the frame of the photo register and the source of its further checks", **credit,
			"excerpts": [excerpt(root, "spatial-method.md", "Retained table, its playfield picture and the measuring method")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/{table.extracted}/script.vbs", "sha256": table.script_sha256, "acquired_at": TABLE_ACQUIRED, "known_working": False,
			"locator": "Embedded script, 1710 lines: trough and targets 196-204, solenoid callbacks 343-362, switch handlers 422-519, juggler 526-610, Ferris wheels 612 on. Not played for this record; its bindings agree with the manual and the ROM runs", **credit,
			"excerpts": [excerpt(root, "script-contract.md", "What the script binds")]},
		{"id": "vpx-extraction.hurricane.herweh-1.0.1", "kind": "human_review", "uri": f"{folder}/{table.extracted}/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool git:v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes", **credit},
		{"id": RUN, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME.as_posix()}", "sha256": sha256(root / RUNTIME), "revision": REV, "locator": f"hurr_l2 switch, solenoid, flasher, illumination and lamp tests and three games by direct switch writes; the raw runs are retained at {review}/harness", "license": "MIT", "attribution": "Project harness and curator"},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/hurricane", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T18:16:00Z",
			"locator": f"91 photographs of Hurricane machines from Pinside advertisements and two topics, retained at {review}/photographs; index.json gives each picture's page, address, time and digest, and this record's digest is the folder's manifest. The pixel reads are in {spatial.GAME.register.as_posix()} and {spatial.CAMERAS.as_posix()}",
			"license": "NOASSERTION", "rights": kept, "attribution": "The owners and sellers of the advertisements and topics named in index.json", "excerpts": [excerpt(root, "owner-photographs.md", "What the photographs show")]},
		{"id": IPDB_PHOTO, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1257", "source_id": "ipdb:1257", "sha256": spatial.IPDB_MANIFEST, "acquired_at": "2027-01-01T17:46:05Z",
			"locator": f"27 pictures of IPDB 1257, retained at {review}/ipdb; this record's digest is the folder's manifest. Image 23 is the unused playfield from above", "license": "NOASSERTION", "rights": kept, "attribution": "Contributors of the Internet Pinball Machine Database"},
	]


def build_drivers() -> list[dict[str, Any]]:
	shared = "It shares PinMAME's game data and the sound ROMs with the other two."
	return [
		{"id": "hurr_l2", "description": "Hurricane (L-2)", "year": "1991", "manufacturer": "Williams", "flags": 0, "physical_compatibility": "identical", "variant_notes": f"Williams production firmware, August 1991. The service and game runs use it. {shared}"},
		{"id": "hurr_d2", "description": "Hurricane (D-2 LED Ghost Fix)", "year": "1991", "manufacturer": "Williams", "flags": 0, "clone_of": "hurr_l2", "physical_compatibility": "identical", "variant_notes": f"L-2 with a changed lamp routine that keeps LED bulbs from glowing faintly. {shared}"},
		{"id": "hurr_d2bs", "description": "Hurricane (D-2 LED Ghost Fix + Ball Saver MOD)", "year": "2026", "manufacturer": "Williams / whaslbeck", "flags": 0, "clone_of": "hurr_l2", "physical_compatibility": "compatible",
			"variant_notes": f"An unofficial patch of L-2 for the same machine. It adds a ball saver as the last entry of A.2 Feature Adjustments, off by default, and the LED fix. {shared}"},
	]


def build(root: Path = ROOT) -> dict[str, Any]:
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization", "spatial_placement")
	inputs, outputs = build_inputs(), build_outputs()
	by_address = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d["id"] for d in inputs + outputs}
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Hurricane", "manufacturer": "Williams", "year": 1991, "model_number": "50012", "ipdb_id": 1257, "opdb_id": "GrX09-M85bb", "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.wpc-fliptronic", "hardware_generation": "0x8", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": dict.fromkeys(dimensions, "validated")},
		"drivers": build_drivers(), "inputs": inputs, "outputs": outputs, "displays": build_displays(), "mechanisms": build_mechanisms(by_address), "relationships": build_relationships(by_address),
		"sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
	spatial.apply(definition, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Hurricane validation failed:\n" + "\n".join(errors))
	return definition


def knowledge() -> str:
	return """# Hurricane (Williams, 1991)

Williams model 50012, August 1991, WPC with a dot matrix display, IPDB 1257. Three balls, two flippers, four players. Three
firmware versions run on the same machine: L-2, the LED version D-2 and an unofficial L-2 patch with a ball saver. Every address
is named, every mechanism described and every playfield device placed.

## PinMAME's hardware name

PinMAME lists the game as WPC Fliptronic. The machine has **no Fliptronic board**. The cabinet buttons switch the flipper
coils themselves, over a relay on the driver board. For a recreation:

- Write the buttons to 112 (right) and 114 (left). PinMAME copies them into the matrix at 11 and 12.
- A flipper works while **solenoid 31 is on and its button is pressed**. The states 45 to 48 follow the buttons at all times,
  also in attract mode and after a tilt, so do not drive flippers from them alone.

## Polarity

Only switch 31, the light barrier before the Ferris wheels, is inverted. Publicly 0 is the clear beam and 1 a ball. The drop
targets 33 to 35 are optos too, but PinMAME does not invert them: 1 is a target that is down.

At power-on 16, 17, 18 (balls in the trough), 22 (coin door closed) and 24 (always closed) are 1.

## How the ball moves

- **Trough.** A drained ball closes 15. Solenoid 9 kicks it into the trough, where three balls rest on 16, 17 and 18. Solenoid 10
  lifts the ball at 16 into the shooter lane, 28. The plunger is manual.
- **Hurricane ramp.** From the right side, 61 at the entrance, up to the right rear corner, across the rear to 62 at the left. Then
  down the left side, over the flippers to the right side, back up there, and across on a wire ramp to the left return lane, 37.
- **Plunge.** The shooter lane joins this ramp above 61. A full plunge closes 62 alone. A weak one rolls back down through 61.
- **Comet ramp.** From the middle, 63 at the entrance, over the jet bumpers to 64, then a wire ramp to the
  right return lane, 26.
- **Ferris wheels.** A ball crosses 31 and rolls into the first wheel. Its slot lifts the ball over the top, a short ramp takes it to
  the second wheel, and that one drops it on the Hurricane ramp after 62. Solenoid 6 runs one motor for both wheels, from the
  first serve to the end of the game. There is no position switch.
- **Juggler.** A ball lies in the left hole on 56. Solenoid 4 throws it in an arc into the right hole, 57. Solenoid 5 kicks it
  out to the jet bumpers.
- **Backbox.** Solenoid 1 turns a printed disc. It has no position switch.

## Multiball, in the ROM's order

1. The three drop targets light the lock lamps 51 and 52.
2. The first ball on 56 is passed to 57 by solenoid 4 and stays there. Solenoid 10 serves the second ball.
3. With the bank down again, the second ball stays on 56. Solenoid 10 serves the third.
4. The first playfield switch that the third ball closes lets them go: 5 throws out the first ball, 4 passes the second one
   across, and 5 throws that out too.

Solenoid 2 raises the drop targets. The ROM repeats it until 33, 34 and 35 are back at 0.

## Rules a recreation meets

- Shots to the clown's parts: left cheek, the left 3-bank; right cheek, the four right targets; left eye, the Ferris wheels;
  right eye, the Hurricane ramp when lit; nose, Dunk the Dummy; mouth, the 300K Comet shot. All six light the Hurricane ramp for
  Clown Time.
- PALACE lights the juggler for the jackpot. The four right targets light it for a mystery award.
- In multiball the Hurricane ramp scores 1, 2 and 5 Million, with the digits on the sign, and two or three balls on the
  Ferris wheels score 1 and 2 Million.
- The jet bumpers raise the Ferris wheel bonus.
- The third closure of the plumb bob tilts. All general illumination goes dark.

## Lamps and flashers

- **65 to 67 are not fitted.** The matrix prints the three jet bumpers; an amendment to the manual and the ROM's own test say
  not used, and no wire leads to the bumpers. The ROM still blinks the addresses in play. Ignore them.
- **48 is 5 Million**, not 3 Million as the matrix prints.
- **46 to 48** are the lit digits 1, 2 and 5 on the front of the HURRICANE sign.
- **81 to 84** are red lamps in the rear wall of the juggler box, from left to right.
- **85** is two bulbs at the flipper lanes. The manual's drawing prints the number at the flasher holes beside them.
- The flash circuits 17 to 23 and 26 to 28 also have a bulb in the backbox, 24 and 25 one in the hood.
- **28** has two playfield sockets on the machines, although the table prints one bulb.

## General illumination

Five strings. 0, 1 and 3 light the backbox. Public 2 (yellow) lights the left side and the center of the playfield with 18
bulbs, public 4 (violet) the right side and the rear with 19, and the coin door. All jumpers between the sockets are plain
yellow; the thick feed wires on two machines tell the two strings apart. The retained table splits them into a lower and an
upper half, which is a simplification.

The manual and the ROM's T.6 screens agree on the wires, pins and triacs of every string but not on the fuses.

## The retained table

The Hurricane table by Herweh, version 1.0.1, binds the addresses as the manual and the ROM have them. Four things differ
from the machine: it lights the jet bumpers from 65 to 67, it puts the switches 62 and 64 elsewhere on their ramps, it
uses the flasher holes for lamp 85, and it splits the illumination as described above. It has no backbox disc.

## Positions

The spatial report lists them. The holes, slots and inserts were read on two boards. The parts above the playfield come from
photographs of five machines and the manual's drawings. Two reads of trough wires on one underside were doubtful and are not used;
another underside and the drawing confirm the trough.
"""


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: knowledge().encode("utf-8"), REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def verify_excerpts(root: Path = ROOT) -> None:
	present = {path.name for path in (root / EXCERPTS).iterdir()}
	if present != set(EXCERPT_DIGESTS):
		raise RuntimeError(f"Hurricane excerpts do not match their pins: {sorted(present ^ set(EXCERPT_DIGESTS))}")
	for name, digest in EXCERPT_DIGESTS.items():
		if sha256(root / EXCERPTS / name) != digest:
			raise RuntimeError(f"Hurricane reviewed excerpt drifted: {name}")


def check(root: Path = ROOT) -> None:
	if (root / PARTIAL).exists():
		raise RuntimeError(f"Hurricane still has a partial record beside the author-ready one: {PARTIAL}")
	for path, expected in products(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise RuntimeError(f"Hurricane deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
	if (root / PARTIAL).exists():
		raise RuntimeError(f"Hurricane still has a partial record beside the author-ready one: {PARTIAL}")
	for path, payload in products(root).items():
		write_bytes(root / path, payload)


def verify_evidence(root: Path = ROOT) -> None:
	import hurricane_runtime_evidence as runtime
	from tempfile import TemporaryDirectory
	from render_excerpt_image import DEFAULT_MIN_GLYPH_PIXELS, render
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(name) for name in names):
		raise RuntimeError("the manuals, review-artifacts and VPX evidence roots must all be configured")
	manuals, review = Path(os.environ[names[0]]), Path(os.environ[names[1]])
	verify_excerpts(root)
	pdf = manuals / "by-machine" / MACHINE_ID / MANUAL_FILE
	if sha256(pdf) != MANUAL_SHA256:
		raise RuntimeError("Hurricane retained manual drifted")
	record = next((item for item in load_json(manuals / "manifest.json")["documents"] if item["id"] == MANUAL), {})
	if (record.get("sha256"), record.get("acquired_at")) != (MANUAL_SHA256, MANUAL_ACQUIRED):
		raise RuntimeError("Hurricane manual is not in the manual cache's manifest, or its record drifted")
	with TemporaryDirectory() as temporary:
		rendered = render(pdf, GI_PAGE, Path(temporary) / "crop.webp", GI_CROP, DEFAULT_MIN_GLYPH_PIXELS, 950, 80, rotate=0, color=False)
	if rendered != (GI_DERIVATION, EXCERPT_DIGESTS["general-illumination.webp"]):
		raise RuntimeError("Hurricane general-illumination crop drifted from the manual's pixels")
	spatial.verify_external(root, lambda name: Path(os.environ[name]))
	if canonical_bytes(runtime.build(review)) != (root / RUNTIME).read_bytes():
		raise RuntimeError("Hurricane compact runtime evidence drifted from the raw runs")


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

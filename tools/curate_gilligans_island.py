"""Reproduce the Gilligan's Island (Bally 1991) definition from reviewed evidence.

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

import gilligans_island_data as data
import gilligans_island_spatial as spatial
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = spatial.MACHINE_ID
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = Path("machines/author-ready/bally/gilligan-s-island-1991.json")
PARTIAL = Path("machines/partial/bally/gilligan-s-island-1991.json")
SEED = Path("tools/seeds/bally/gilligan-s-island-1991.json")
KNOWLEDGE = Path("knowledge/bally/gilligan-s-island-1991.md")
REPORT = Path("reports/spatial/bally/gilligan-s-island-1991.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/bally/gilligan-s-island-l9-service-and-gameplay.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.gilligan-s-island"
PROFILE = "controller-profile.pinmame-wpc-alpha"
MANUAL, TABLE, PHOTOS, IPDB_PHOTO = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS, spatial.IPDB_PHOTO
PARTS = "parts.bally.gilligan-s-island.1991"
SCRIPT = "vpx-script.gilligan-s-island.modulated-flashers-1.1"
RUN = "runtime.gilligan-s-island.l9-service-and-gameplay"
MANUAL_FILE, PARTS_FILE = "Bally_1991_Gilligan_s_Island_Manual.pdf", "Bally_1991_Gilligan_s_Island_Parts_List.txt"
MANUAL_SHA256 = "6291e1bf54ee1fced09fe0a097476cbccc41580ed6cef352f29056bdf21c517f"
MANUAL_ACQUIRED = "2027-01-01T19:58:10.447469+00:00"
PARTS_SHA256 = "8689816cde4eeda333f5bdfbc92507ffe1b8395a3242eb8f9f8d1612c60c45c4"
PARTS_ACQUIRED = "2027-01-01T19:58:12.294300+00:00"
TABLE_ACQUIRED = "2027-01-01T21:49:22.819462+00:00"
TABLE_CREDIT = "ICPJuggla, Dark, mfuegemann, Ben Logan, John90803, epthegeek, fren and LoadedWeapon, as the table's information names them"
GI_PAGE, GI_CROP = 109, (0.07, 0.05, 0.87, 0.30)
GI_DERIVATION = f"{MANUAL_FILE} page 109, crop box 0.07,0.05,0.87,0.3, scanned page rendered at its native resolution (embedded image xref 575, 2544px across 8.48in), rendered at 140 dpi, capped to 950px wide, grayscale, 951x378 WebP quality 80"
# Byte identities of the reviewed transcriptions; regeneration never refreshes them.
EXCERPT_DIGESTS: dict[str, str] = {
	"general-illumination.md": "e96b937d236bf65324412b854b5347091f0a480c1186b21d014eb6beecd77b5f",
	"general-illumination.webp": "1198f5832f369c7298b3869cd18b809d2a08fed063aea4e4089bc8e67608efb4",
	"lamp-matrix.md": "4bfb3e948ed11f5ef2de0b37d74b41dc7ef0ac3f87a67dec67beb9dc3221c3b6",
	"operation-and-mechanisms.md": "7821456b432a070397bb6d37ddf56647f681a7d4b6188485a32211d3c12f0722",
	"owner-photographs.md": "a349a1659ce3c0c7a6eede74331a6e748e8a5a4c11fadd6df080d0f56ba697ce",
	"pinmame-contract.md": "844c6aaeca347d5c03422bea73d19621cc68f35329c9faadd2116d8eae4f7206",
	"script-contract.md": "7cde7793214418e692df8ab8fcb704dd8609a1986d2688d94e54e8e43620f6d2",
	"solenoid-table.md": "3cd0ada64cb085fb3b98d4b53a736d2da0773b6a5ebe90db75b7676b1f0f44f8",
	"spatial-method.md": "4ec0b4975f0e742a9bea94c4ae74ae66506b258e1206b135a6922f06c26d576d",
	"switch-locations.md": "19183588aabba66faee4691d457ea901edd18041da059f6788a47ffe61dc9823",
	"switch-matrix.md": "0284439b88efd50294a3fca20d706a25bdd321cf39d463294a1552959c51cde1",
}
CPU_BOARD = "WPC CPU Board A-12742-20003"
DRIVER_BOARD = "WPC Power Driver Board A-12697-1"

CABINET_SWITCHES = {11: "flipper.lower.right.button", 12: "flipper.lower.left.button", 13: "cabinet.start", 14: "cabinet.tilt", 21: "cabinet.slam-tilt", 22: "cabinet.coin-door", 23: "cabinet.ticket-dispenser", 24: None}
LOCATIONS = {11: "cabinet, right flipper button", 12: "cabinet, left flipper button", 13: "cabinet front", 14: "cabinet interior", 21: "coin door interior", 22: "coin door frame", 23: "optional ticket dispenser", 24: "coin door interface board"}
FLIPPER_NOTE = ("The {side} cabinet button closes this matrix position. "
	"PinMAME copies public {button} into it on every update, so drive {button}, not {address}.")
TROUGH_PART_NOTE = " The switch list gives A-11680 to the left position and B-11348 to the right one, the trough drawing the other way round; the wire of the plate's switch ends at 16 on the machines."
LEFT_BANK_NOTE = "One of three standup targets on the left side, 36 in front and 38 at the rear. All three together give the pineapples."
RIGHT_BANK_NOTE = "One of three standup targets on the right side, 46 at the rear and 48 in front. All three together give the coconuts."
LAGOON_NOTE = "One of the six standup targets L-A-G-O-O-N in a row beside the jungle run, 56 (L) at the rear and 51 (N) in front."
SWITCH_NOTES = {
	11: FLIPPER_NOTE.format(side="right", button=112, address=11),
	12: FLIPPER_NOTE.format(side="left", button=114, address=12),
	14: "The third closure ends the ball.",
	16: "The second ball in the trough lies on it. Closed at rest." + TROUGH_PART_NOTE,
	17: "The ball next to the ball release lies on it. Closed at rest." + TROUGH_PART_NOTE,
	18: "Closed by a drained ball at the lower left end of the trough. The ROM fires solenoid 3 from it.",
	22: "Closed (public 1) in normal play. With the door open the service buttons work.",
	23: "Only for a ticket dispenser. The matrix prints Ticket Opto; the switch list has no part for it.",
	24: "A contact that is always closed, for the switch test. Hold it at 1.",
	25: "At the kickback. The ROM fires solenoid 8 from it while the kickback is lit.",
	31: "In the lane at the left edge, between the island's middle left exit and the left lock. It is one of the island's five exits. Balls for and from the left lock pass it too.",
	32: "Behind the rubber at the right side.",
	33: "A ball in the left lock closes it. Solenoid 1 kicks the ball back up.",
	35: "A single standup target on the left. It gives the shrunken head.",
	36: LEFT_BANK_NOTE, 37: LEFT_BANK_NOTE, 38: LEFT_BANK_NOTE,
	41: "The ROM fires solenoid 13 from it.", 42: "The ROM fires solenoid 14 from it.", 43: "The ROM fires solenoid 15 from it. The bumper pages print SW-1A-187 for all three.",
	44: "Two leaf switches behind the slingshot's rubber, wired to one address. The ROM fires solenoid 6 from it.",
	45: "Two leaf switches behind the slingshot's rubber, wired to one address. The ROM fires solenoid 5 from it.",
	46: RIGHT_BANK_NOTE, 47: RIGHT_BANK_NOTE, 48: RIGHT_BANK_NOTE,
	**dict.fromkeys(range(51, 57), LAGOON_NOTE),
	57: "A standup target below the jungle run ramp. The ball reaches it only while the ramp is up. It gives the bananas.",
	58: "Behind the rubber near the jet bumpers.",
	61: "Two rollovers in the lane from the ramp to the island, wired to one address.",
	62: "Closed (public 1) while the ramp is down, open (0) while it is up. The ROM lowers the ramp with solenoid 24 at power-on, so the address starts at 1 once the ramp has moved.",
	63: "The left loop: upward a shot to the turtle eggs, downward the end of the right loop.",
	64: "The right loop. Followed by 84, 83 and 63 it gives the rope.",
	65: "In the S-shaped lane at the rear. It advances the bonus multiplier.",
	66: "A ball in the popper. It comes from the hole at the left rear corner or from the playfield.",
	67: "A ball in the eject hole at the rear, the target of the plunger's skill shot.",
	68: "The lane at the right edge, on the way from the shooter lane to the rear.",
	71: "The island's exit to Kona at the left rear corner. The ball falls through the hole and rolls below the playfield to 66.",
	72: "The island's rear exit, behind a one-way gate.",
	73: "The island's right front exit, before the wire ramp to the right return lane.",
	74: "The island's left front exit, before the wire ramp to the left return lane.",
	75: "The lagoon shot. The lane runs around the rear of the island to the left lock, and a ball that solenoid 1 kicks up comes back through it. It also gives the shell.",
	76: "On the island's lock. The pin stands up in the island's ring at rest and the contact is open. The coil pulls the pin down and closes it. PinMAME inverts the address: public 1 is the locked island, public 0 the pulled pin. The ROM starts motor 9 only after it reads 0. PinMAME's built-in simulation makes 76 follow 77 instead, so with it 76 reads 0 at every stop; an own simulation should follow solenoids 2 and 11.",
	77: "A light barrier (A-14534-1) at the notched rim of the hub below the island. A notch at each of the five stops lets the beam through, and one notch is wider and marks the home position. The clear beam keeps the matrix contact closed. PinMAME inverts the address: public 0 is a stop, public 1 is between two stops.",
	78: "A ball that waits at the plunger closes it. The plunger is a manual one.",
	83: "The rear of the loop around the island, on the left. Left loop shots cross it after 63, right loop shots before.",
	84: "The loop on the right side, behind 64.",
}
SOLENOID_NOTES = {
	1: "Kicks the ball in the left lock up its lane, past 31, around the rear of the island and out through 75.",
	2: "The strong winding of the island lock's coil. It pulls the locking pin down. 11 holds it.",
	3: "Kicks the drained ball from 18 into the trough. The assembly page prints AE-27-1200.",
	4: "Throws the ball from the hole onto the wire ramp to the right return lane. The assembly page prints AE-23-800.",
	5: "The ROM fires it from 45.", 6: "The ROM fires it from 44.",
	7: "In the cabinet or backbox. The manual does not say which.",
	8: "Shoots the ball back up from the left outlane. The ROM fires it from 25 while the kickback is lit.",
	9: "Works a relay board that switches 50 V AC to the motor below the island. The relay's coil runs on +12 V; the solenoid wiring page lists it with the Violet-Orange coils. The island turns in one direction.",
	10: "Lifts the ball at 17 into the shooter lane. The location list prints Ball Shooter.",
	11: "The holding winding of the island lock's coil. The ROM keeps it on while the island has to turn and drops it during the move, so that the pin falls into the next slot.",
	12: "A #906 bulb in a hole of its own at the island. It is fed with the 50 V coils, and the ROM blinks it throughout the game.",
	13: "The ROM fires it from 41.", 14: "The ROM fires it from 42.", 15: "The ROM fires it from 43.",
	16: "Kicks the ball out of the eject hole.",
	17: "The bulb under the red dome at the left rear corner and one in the backbox.",
	18: "One playfield bulb (#89) in front of the island and one (#906) in the backbox.",
	19: "One playfield bulb (#89) at the left targets and one (#906) in the backbox.",
	20: "One playfield bulb (#89) above the left flipper and one (#906) in the backbox.",
	21: "One playfield bulb (#89) above the right flipper and one (#906) in the backbox.",
	22: "The bulb behind Kona's face and one in the backbox.",
	23: "Lifts the jungle run ramp. A lock holds it up. Service bulletin 29 replaces the coil by SM1-29-1000-DC if the ramp does not stay up.",
	24: "Releases the lock, and the ramp falls.",
	25: "One playfield bulb (#89) at the right targets and one (#906) in the backbox.",
	26: "One bulb under the Treasure insert and one in the backbox. The ROM calls it FLS JACKPOT -2-.",
	27: "Two bulbs in the backbox, at the title.",
	28: "One bulb in the backbox, at the Professor.",
}
TABLE_PIN_NOTE = " The solenoid table prints {pins}; the two wiring pages agree on the pins given here."
KONA_NOTE = "The matrix calls it Jungle Run. The ROM, the insert's print (SHOOT FOR KONA) and the game run say Kona. It is lit when the Lava Seltzer is mixed."
RUN_NOTE = "The matrix calls it Kona. The ROM and the insert's print say Jungle Run. It is lit until the Lava Seltzer is mixed."
LAMP_NOTES = {
	**{n: f"The matrix prints Item {n - 40}. The picture on the insert and the game run say what it is." for n in range(41, 48)},
	65: KONA_NOTE, 66: KONA_NOTE, 67: RUN_NOTE, 68: RUN_NOTE,
	16: "The location drawing does not show the number.", 56: "The flasher 26 lights the same insert.",
	37: "The arrow LAVA-SELTZER BREWING, which points to the popper.", 38: "The arrow LAVA-SELTZER BREWING, which points to the popper.",
	88: "In the start button, over cabinet pins J136-3 and J135-9.",
}
GI_NOTES = {
	1: "Six sockets at the flippers and slingshots. Orange feed wires end there on the undersides of two machines. The wiring page also gives this string a backbox connector, J121; what hangs there is not counted here.",
	2: "18 sockets around the middle of the playfield. Yellow feed wires end there on the undersides of two machines. The retained table lights six of them with string 0 and five with string 3.",
	4: "Eight sockets at the rear and the bulbs of the three jet bumpers. The manual's name and the retained table put them on this string; no feed wire could be followed on the photographs. The wiring page also sends the string to the cabinet, J119; what hangs there is not counted here.",
}
LAMPS_ON_PHOTOS = {*range(41, 48), 37, 38, *range(65, 69)}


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
		extra: dict[str, Any] = {"physical": physical, "wiring": _matrix_wiring(address), "normally_closed": address in (24, 77)}
		refs = [MANUAL, CORE, RUN]
		if address not in CABINET_SWITCHES:
			refs.append(SCRIPT)
			physical["quantity"] = 2 if address in (44, 45, 61) else 1
		else:
			physical["location"] = LOCATIONS[address]
			extra["spatial"] = na("constant" if address == 24 else "cabinet_or_service", MANUAL)
			if CABINET_SWITCHES[address]:
				extra["roles"] = [CABINET_SWITCHES[address]]
		if address in (16, 17, 22, 24, 62, 76):
			extra["initial_active"] = True
		if address == 24:
			extra["constant_active"] = True
		items.append(device(f"switch.{slug(label)}", label, "constant" if address == 24 else "switch", "switch", address, "optional" if address == 23 else "used", tuple(refs), printed=str(address), **extra))
	flippers = {112: ("Lower Right Flipper Button", "flipper.lower.right.button", 11, "45 and 46"), 114: ("Lower Left Flipper Button", "flipper.lower.left.button", 12, "47 and 48")}
	for n in range(111, 119):
		if n in flippers:
			label, role, copied, states = flippers[n]
			items.append(device(f"switch.generic-{n}", label, "switch", "switch", n, "used", (CORE, PROFILE, RUN, MANUAL), normally_closed=False, roles=[role], spatial=na("cabinet_or_service", MANUAL, PROFILE),
				physical={"switch_type": "button", "location": "cabinet side", "part_number": "SW-10A-48", "assembly_part_number": "A-9990-1",
					"notes": f"The address that a host writes for the button: public 1 is pressed. PinMAME copies it into {copied}, and into the states {states} while solenoid 31 is on. On the machine the button switches the coil itself."}))
		else:
			items.append(device(f"switch.generic-{n}", f"Unused Generic Flipper Input {n}", "switch", "switch", n, "unused", (CORE, PROFILE, MANUAL), roles=["internal.unused.flipper"], spatial=na("unused", CORE, PROFILE),
				physical={"switch_type": "unknown", "location": "internal public address space", "notes": "The machine has two flippers, wired through the cabinet. Their end-of-stroke contacts are in the coil circuits and no address reads them."}))
	for n in range(1, 9):
		items.append(device(f"switch.dip-{n}", f"CPU/Sound Board DIP {n}", "dip_switch", "dip", n, "used", (MANUAL, PROFILE), spatial=na("dip_switch", MANUAL, PROFILE),
			physical={"switch_type": "dip", "location": "CPU/Sound board"}))
	return items


def build_outputs() -> list[dict[str, Any]]:
	items = []
	for n, (label, kind, wire, pins, transistor, part, assembly, (supply_wire, supply_pin, volts)) in data.SOLENOIDS.items():
		physical: dict[str, Any] = {"part_number": part, "quantity": sum(data.FLASHER_BULBS.get(n, (1, 0))), "notes": SOLENOID_NOTES[n]}
		if assembly:
			physical["assembly_part_number"] = assembly
		if n in data.TABLE_PINS:
			physical["notes"] += TABLE_PIN_NOTE.format(pins=data.TABLE_PINS[n])
		extra: dict[str, Any] = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "control_wire": wire, "control_connection": pins, "driver_transistor": transistor,
			"power_wire": supply_wire, "power_connection": supply_pin, "nominal_voltage_v": volts, "voltage_type": "dc"}}
		refs = [MANUAL, CORE, RUN] + ([SCRIPT] if n not in (2, 26, 27, 28) else []) + ([PHOTOS] if n in (2, 9, 11, 17) else [])
		if n in (7, 27, 28):
			extra["spatial"] = na("cabinet_or_service", MANUAL)
			extra["roles"] = ["cabinet.knocker" if n == 7 else "cabinet.insert-panel"]
			physical["location"] = "cabinet or backbox" if n == 7 else "backbox insert panel"
		items.append(device(f"solenoid.{slug(label)}", label, kind, "solenoid", n, "used", tuple(refs), printed=f"{n:02}", **extra))
	for n in (29, 30):
		items.append(device(f"solenoid.state-{n}", f"WPC State Channel {n}", "virtual", "solenoid", n, "used", (CORE, PROFILE), roles=["internal.wpc-state"], spatial=na("virtual", CORE, PROFILE),
			physical={"notes": f"PinMAME mirrors bit {n - 24} of WPC_GILAMPS here, an output at connector J111. Nothing on this machine uses it."}))
	items.append(device("solenoid.state-31", "Game-On Solenoid Relay", "relay", "solenoid", 31, "used", (CORE, PROFILE, RUN, MANUAL, SCRIPT), roles=["internal.wpc-state", "cabinet.game-on-relay"], spatial=na("cabinet_or_service", CORE, PROFILE),
		physical={"location": DRIVER_BOARD, "notes": "The game-on state, bit 7 of WPC_GILAMPS. On while a game runs, off in attract mode and after a tilt. It enables the circuits of both flippers."}))
	items.append(device("solenoid.state-32", "Unused WPC State Output 32", "virtual", "solenoid", 32, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": "Always zero on this generation."}, spatial=na("virtual", CORE, PROFILE)))
	for n in range(33, 45):
		items.append(device(f"solenoid.unused-{n}", f"Unused WPC Output {n}", "virtual", "solenoid", n, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], spatial=na("virtual", CORE, PROFILE),
			physical={"notes": "The machine has two lower flippers only and no board with these outputs."}))
	for n in range(45, 49):
		side, button = ("Right", 112) if n < 47 else ("Left", 114)
		items.append(device(f"solenoid.synthetic-{n}", f"Synthetic Lower {side} Flipper {'Power' if n % 2 else 'Hold'} State", "virtual", "solenoid", n, "used", (CORE, PROFILE, RUN),
			roles=["internal.synthetic-flipper"] + ([] if n % 2 else [f"flipper.lower.{side.lower()}"]), spatial=na("virtual", CORE, PROFILE),
			physical={"notes": f"PinMAME makes it from button {button} while solenoid 31 is on. The coil (FL-11630) has no driver of its own; the button switches it over the relay."}))
	for n, label, note in ((49, "Unused Simulator Shooter Channel 49", "PinMAME's simulator uses it for the plunger."), (50, "Unused Reserved WPC Output 50", "A gap before PinMAME's custom outputs, of which this game has none.")):
		items.append(device(f"solenoid.unused-{n}", label, "virtual", "solenoid", n, "unused", (CORE, PROFILE), roles=["internal.unused.wpc-output"], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	items.sort(key=lambda item: item["binding"]["device"])
	for address in (10 * column + row for column in range(1, 9) for row in range(1, 9)):
		column, row = divmod(address, 10)
		(drive_wire, drive_pin, column_driver), (return_wire, return_pin, row_driver) = data.LAMP_COLUMNS[column], data.LAMP_ROWS[row]
		if address == 88:
			drive_pin, return_pin = "J136-3", "J135-9"
		wiring = {"board": DRIVER_BOARD, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": f"{column_driver} / {row_driver}", "nominal_voltage_v": 18, "voltage_type": "dc"}
		where = f"Lamp matrix column {column}, row {row}."
		if address not in data.LAMPS:
			items.append(device(f"lamp.unused-{address}", f"Unused Lamp {address}", "lamp", "lamp", address, "unused", (MANUAL, CORE, RUN), printed=str(address), wiring=wiring, spatial=na("unused", MANUAL),
				physical={"notes": f"{where} The matrix prints Not Used and the ROM's test calls it NU."}))
			continue
		label = data.LAMPS[address]
		physical = {"quantity": 1, "part_number": "24-6549 (#44)" if address in data.BAYONET_LAMPS else "24-8768 (#555)", "notes": " ".join(filter(None, (where, LAMP_NOTES.get(address))))}
		extra = {"physical": physical, "wiring": wiring}
		refs = [MANUAL, CORE, RUN] + ([SCRIPT] if address != 88 else []) + ([PHOTOS] if address in LAMPS_ON_PHOTOS else [])
		if address == 88:
			extra["roles"], extra["spatial"] = ["cabinet.start-lamp"], na("cabinet_or_service", MANUAL)
			physical["location"] = "cabinet front"
		items.append(device(f"lamp.{slug(label)}", label, "lamp", "lamp", address, "used", tuple(refs), printed=str(address), **extra))
	for n, (label, feed, feed_pin, back, back_pin, triac, fuse, rom_fuse) in data.STRINGS.items():
		physical = {"part_number": "24-8768 (#555)"}
		note = f"The wiring page calls its fuse {fuse}, the ROM's information screen {rom_fuse}."
		if n in (1, 3, 4):
			note += f" The wiring page prints another triac; the solenoid table and the ROM agree on {triac}."
		extra = {"physical": physical, "wiring": {"board": DRIVER_BOARD, "drive_wire": feed, "drive_connection": feed_pin, "return_wire": back, "return_connection": back_pin, "driver_transistor": triac, "nominal_voltage_v": 6.3, "voltage_type": "ac"}}
		refs = [MANUAL, CORE, RUN, SCRIPT]
		if n in spatial.ILLUMINATION:
			physical["quantity"] = len(spatial.ILLUMINATION[n])
			physical["location"] = {1: "playfield and backbox connector", 2: "playfield", 4: "playfield and cabinet"}[n]
			note += " " + GI_NOTES[n]
			refs.append(PHOTOS)
		else:
			physical["location"] = "backbox insert panel"
			note += f" The manual gives no count of its bulbs. The solenoid table calls the string {'left' if n == 0 else 'right'}, the ROM {'INSERT RIGHT 4' if n == 0 else 'INSERT LEFT 1'}; the retained table follows the manual."
			extra["roles"], extra["spatial"] = ["cabinet.insert-panel"], na("cabinet_or_service", MANUAL)
		physical["notes"] = note
		items.append(device(f"gi.{slug(label)}", label, "gi", "gi", n, "used", tuple(refs), printed=f"0{n + 1}", **extra))
	return items


def build_displays() -> list[dict[str, Any]]:
	return [{"id": "display.dmd", "label": "128x32 Dot Matrix Display", "kind": "dmd", "controller_index": 0, "width": 128, "height": 32, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(MANUAL, CORE, RUN)}]


MECHANISMS: tuple[tuple[str, str, str, str, tuple[int, ...], tuple[int, ...], str], ...] = (
	("trough", "Outhole, Two-Ball Trough and Ball Release", "kicker", "C-9638 / A-8039-3", (3, 10), (18, 16, 17, 78),
		"Two balls. A drained ball closes 18 at the lower left end of a sloping slot. Solenoid 3 kicks it up into the trough, where the balls rest on 17 at the right end and on 16. Solenoid 10 lifts the ball at 17 into the shooter lane, where it closes 78. The plunger is a manual one. At power-on 16 and 17 are closed."),
	("island", "Turning Island with Five Channels", "rotary", "A-14595", (9,), (61, 77, 71, 72, 73, 74, 31),
		"A turntable at the left rear, under the plastic mountain. Its five channels have different curves, so the stop at which it stands decides where a ball from the ramp leaves. The ball comes over the ramp, crosses the two rollovers of 61 and leaves by one of five exits: 71 to Kona at the left rear corner, 72 at the rear, 73 at the right front, 74 at the left front or 31 at the middle left. "
		"Motor 9 turns it in one direction. The rim of its hub runs through the light barrier 77: five notches mark the five stops, and the wide one marks home. To move it, the ROM pulls the locking pin with 2 and 11, waits for 76 to read 0, runs 9, drops 11 on the way and stops 9 at a notch. At power-on it searches the wide notch in the same way. If 76 stays at 1, the motor never starts."),
	("island-lock", "Island Lock", "other", "A-14651", (2, 11), (76,),
		"A pin below the island's front edge. Its spring pushes it up into one of five slots of the ring below the island. One coil with two windings pulls it down: 2 is strong and pulsed, 11 weak and held. When the pin is down it closes the microswitch and public 76 goes to 0."),
	("jungle-run-ramp", "Jungle Run Ramp", "other", "B-11304-3", (23, 24), (62, 57),
		"A metal flap in the middle that leads up to the island. Solenoid 23 lifts it over a crank, and a lock holds it up. Solenoid 24 pulls the lock away and the ramp falls. 62 is 1 while it is down. While it is up, a ball can go under it and hit the standup target 57. In the game run the ROM raises it at the serve and whenever a ball crosses 61. It lowers it again when the ball leaves by 71, 72, 73 or 74, rests on 33, or rests on 67 with the ramp's arrow lit."),
	("popper", "Kona's Hole and Ball Popper", "kicker", "A-14586", (4,), (71, 66),
		"A ball that leaves the island at 71 falls through the big hole at the left rear corner and rolls down a covered trough below the playfield to the popper. Balls also enter the popper's hole from above. The ball lies on 66 until solenoid 4 throws it onto the wire ramp to the right return lane, 27."),
	("left-lock", "Left Lock and Lagoon Lane", "kicker", "B-13959", (1,), (75, 31, 33),
		"The lagoon shot crosses 75, runs around the rear of the island and down the lane at the left edge over 31 to 33. The island's middle left exit drops its ball into the same lane. Solenoid 1 kicks the ball back up, around the rear and out through 75. It holds one ball at a time and is no multiball lock."),
	("top-eject", "Top Eject Hole", "kicker", "B-9361-R-5", (16,), (67,),
		"A saucer at the rear behind four lit arrows, which the plunger aims at. The ball comes up the right lane, 68, and lies on 67 until solenoid 16 kicks it out toward the jet bumpers. Meanwhile the ROM turns the island and lowers the ramp if the arrow says so."),
	("kickback", "Kickback", "kicker", "B-11873", (8,), (25,),
		"A kicker at the lower end of the left outlane. The ball crosses 25, and solenoid 8 shoots it back up while the kickback is lit."),
	("slingshots", "Left and Right Slingshots", "other", "B-12665", (6, 5), (44, 45),
		"Each rubber has two leaf switches behind it, wired to one address. The ROM answers 44 with solenoid 6 and 45 with solenoid 5."),
	("jet-bumpers", "Three Jet Bumpers", "other", "", (13, 14, 15), (41, 42, 43),
		"Left, right and bottom. The skirt closes the leaf switch below the playfield, and the ROM answers with the coil that pulls the ring down. Their bulbs belong to the top illumination string."),
	("flippers", "Two Flippers", "other", "C-13174-L / C-13174-R", (31,), (114, 112, 12, 11),
		"One flipper on each side. The cabinet button closes the coil circuit itself, and the relay that solenoid 31 works enables it. An end-of-stroke contact on the assembly cuts the power winding. The ROM only sees the button, at 12 and 11, which PinMAME copies from 114 and 112."),
)


def build_mechanisms(by_address: dict[tuple[str, int], str]) -> list[dict[str, Any]]:
	items = []
	for key, label, kind, assembly, coils, switches, behavior in MECHANISMS:
		item = {"id": f"mech.{key}", "label": label, "kind": kind, "actuators": [by_address["solenoid", n] for n in coils], "sensors": [by_address["switch", n] for n in switches], "behavior": behavior,
			"provenance": prov(MANUAL, CORE, RUN, PHOTOS, SCRIPT)}
		if assembly:
			item["assembly_part_number"] = assembly
		items.append(item)
	return items


PULSES = {"left-jet": (41, 13), "right-jet": (42, 14), "bottom-jet": (43, 15), "left-slingshot": (44, 6), "right-slingshot": (45, 5), "outhole": (18, 3)}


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
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "PinmameGetGames gi_l9 and its eight clones", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "src/wpc/sims/wpc/full/gi.c; src/wpc/core.c core_updateSw; src/wpc/wpc.c WPC_GILAMPS", "license": "NOASSERTION",
			"rights": "src/wpc/sims/wpc/full/gi.c carries a BSD-3-Clause marker; src/wpc/core.c and wpc.c are unmarked and keep the old MAME terms.", "attribution": "PinMAME contributors",
			"excerpts": [excerpt(root, "pinmame-contract.md", "Game data, inversion mask, island simulation, flipper copies and drivers")]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/wpc-alpha.json", "revision": "repository", "locator": "WPC address ranges, state outputs, dedicated switches and flipper column", "license": "MIT", "attribution": "Project contributors"},
		{"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1004/{MANUAL_FILE}", "source_id": "ipdb:1004", "original_filename": MANUAL_FILE, "sha256": MANUAL_SHA256, "acquired_at": MANUAL_ACQUIRED,
			"locator": f"IPDB 1004 https://www.ipdb.org/machine.cgi?id=1004; Gilligan's Island operations manual 16-20003-101, April 1991, 111 PDF pages; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION",
			"attribution": "Midway Manufacturing Company (Bally); scan hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; the PDF is not redistributed",
			"excerpts": [excerpt(root, "switch-matrix.md", "PDF 95, 105 and 107: switch matrix, interboard wiring and opto board"), excerpt(root, "switch-locations.md", "PDF 96 and 79: switch list and ball trough"),
				excerpt(root, "lamp-matrix.md", "PDF 93, 94 and 107: lamp matrix, bulbs and wiring"),
				excerpt(root, "solenoid-table.md", "PDF 43, 98, 104, 106 and 108: solenoid table, supplies, interboard wiring and motor relay"),
				excerpt(root, "operation-and-mechanisms.md", "PDF 6-13, 47, 55 and 71-100: rules and assemblies"),
				excerpt(root, "general-illumination.md", "PDF 109 (printed 3-9): general-illumination circuits", image=image.as_posix(), image_sha256=sha256(root / image), image_derivation=GI_DERIVATION)]},
		{"id": PARTS, "kind": "manual", "uri": f"https://www.ipdb.org/files/1004/{PARTS_FILE}", "source_id": "ipdb:1004", "original_filename": PARTS_FILE, "sha256": PARTS_SHA256, "acquired_at": PARTS_ACQUIRED,
			"locator": f"The factory's parts list as text; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION", "attribution": "Midway Manufacturing Company (Bally); hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; not redistributed"},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename}", "sha256": table.sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"Retained table, {table.size} bytes, bounds 0,0,964,2162; the frame of the photo register and the source of its further checks", **credit,
			"excerpts": [excerpt(root, "spatial-method.md", "Retained table, its playfield picture and the measuring method")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/{table.extracted}/script.vbs", "sha256": table.script_sha256, "acquired_at": TABLE_ACQUIRED, "known_working": False,
			"locator": "Embedded script, 1647 lines: solenoid callbacks 54-85, illumination 122-231, trough 389-395, island 410-430 and 715-721, switch handlers 519-612. Not played for this record; its bindings agree with the manual and the ROM runs", **credit,
			"excerpts": [excerpt(root, "script-contract.md", "What the script binds")]},
		{"id": "vpx-extraction.gilligan-s-island.modulated-flashers-1.1", "kind": "human_review", "uri": f"{folder}/{table.extracted}/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool git:v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes", **credit},
		{"id": RUN, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME.as_posix()}", "sha256": sha256(root / RUNTIME), "revision": REV, "locator": f"gi_l9 switch, solenoid, flasher, illumination, lamp and motor tests, the island's power-on search and games by direct switch writes; the raw runs are retained at {review}/harness", "license": "MIT", "attribution": "Project harness and curator"},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/gilligans-island", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T20:11:54Z",
			"locator": f"109 photographs of Gilligan's Island machines from Pinside advertisements and topics, retained at {review}/photographs; index.json gives each picture's page, address, time and digest, and this record's digest is the folder's manifest. The pixel reads are in {spatial.GAME.register.as_posix()} and {spatial.CAMERAS.as_posix()}",
			"license": "NOASSERTION", "rights": kept, "attribution": "The owners and sellers of the advertisements and topics named in index.json", "excerpts": [excerpt(root, "owner-photographs.md", "What the photographs show")]},
		{"id": IPDB_PHOTO, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1004", "source_id": "ipdb:1004", "sha256": spatial.IPDB_MANIFEST, "acquired_at": "2027-01-01T19:59:22Z",
			"locator": f"27 pictures of IPDB 1004, retained at {review}/ipdb; this record's digest is the folder's manifest. Image 21 is the unused playfield from above", "license": "NOASSERTION", "rights": kept, "attribution": "Contributors of the Internet Pinball Machine Database"},
	]


def build_drivers() -> list[dict[str, Any]]:
	shared = "All nine share PinMAME's game data and the sound ROMs."
	rows = [("gi_l9", "L-9", "1992", "Production firmware and the last of the line. The service and game runs use it."), ("gi_d9", "D-9 LED Ghost Fix", "1992", ""), ("gi_l8", "L-8", "1992", "Production firmware."), ("gi_l6", "L-6", "1991", "Production firmware."),
		("gi_d6", "D-6 LED Ghost Fix", "1991", ""), ("gi_l4", "L-4", "1991", "Production firmware."), ("gi_d4", "D-4 LED Ghost Fix", "1991", ""), ("gi_l3", "L-3", "1991", "Production firmware, the oldest that PinMAME has."), ("gi_d3", "D-3 LED Ghost Fix", "1991", "")]
	return [{"id": name, "description": f"Gilligan's Island ({version})", "year": year, "manufacturer": "Bally", "flags": 0, **({} if name == "gi_l9" else {"clone_of": "gi_l9"}), "physical_compatibility": "identical",
		"variant_notes": f"{note or f'L-{name[-1]} with a changed lamp routine that keeps LED bulbs from glowing faintly.'} {shared}"} for name, version, year, note in rows]


def build(root: Path = ROOT) -> dict[str, Any]:
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization", "spatial_placement")
	inputs, outputs = build_inputs(), build_outputs()
	by_address = {(d["binding"]["group"].rsplit(".", 1)[1], d["binding"]["device"]): d["id"] for d in inputs + outputs}
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Gilligan's Island", "manufacturer": "Bally", "year": 1991, "model_number": "20003", "ipdb_id": 1004, "opdb_id": "GRBxQ-MnKX7", "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.wpc-alpha", "hardware_generation": "0x4", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": dict.fromkeys(dimensions, "validated")},
		"drivers": build_drivers(), "inputs": inputs, "outputs": outputs, "displays": build_displays(), "mechanisms": build_mechanisms(by_address), "relationships": build_relationships(by_address),
		"sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
	spatial.apply(definition, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Gilligan's Island validation failed:\n" + "\n".join(errors))
	return definition


def knowledge() -> str:
	return """# Gilligan's Island (Bally, 1991)

Bally model 20003, May 1991, built by Midway, WPC with a dot matrix display, IPDB 1004. Two balls, two flippers, four players.
PinMAME has nine firmware versions, L-3, L-4, L-6, L-8 and L-9 and four LED versions, and all run on the same machine. Every
address is named, every mechanism described and every playfield device placed.

## The island

The island at the left rear is a turntable with five channels of different curves. A ball from the jungle run ramp crosses 61
and leaves where the present channel leads:

| Switch | Exit | Then |
| --- | --- | --- |
| 71 | left rear, Kona | falls through the hole, rolls below the playfield to the popper 66 |
| 72 | rear | through a one-way gate |
| 73 | right front | wire ramp to the right return lane, 27 |
| 74 | left front | wire ramp to the left return lane, 26 |
| 31 | middle left | down to the left lock, 33 |

To build it:

- **Lock.** A pin stands in a slot of the island's ring. Public **76 is 1 while the pin is up and 0 while it is pulled**. Solenoid 2
  pulls it with a strong pulse, 11 holds it. Without the change of 76 to 0 the ROM never starts the motor.
- **Motor.** Solenoid 9 turns the island in one direction only.
- **Stops.** Public **77 is 0 at each of the five stops and 1 between them**. One notch is wider than the others: that is home.
- **A move** in the ROM's motor test: 11 on, 2 pulsed, 9 on for less than a second, 9 off at the stop, 11 off.
- **Power-on.** The ROM pulls the pin and turns the island until it has passed the wide notch.
- PinMAME's built-in simulation moves a counter while 9 is on and 2 is off, and makes 76 equal to 77. The ROM accepts that,
  but on the machine 76 belongs to the pin. Switch the simulation off when the recreation moves the island itself.

## Polarity

PinMAME inverts 76 and 77, with the meanings above. All other switches are 1 when closed. At power-on 16, 17 (balls in the trough),
22 (coin door closed), 24 (always closed) and 76 (pin up) are 1. The ROM lowers the ramp at power-on, which makes 62 1.

## How the ball moves

- **Trough.** A drained ball closes 18. Solenoid 3 kicks it into the trough, where two balls rest on 17 and 16. Solenoid 10 lifts the
  ball at 17 into the shooter lane, 78. The plunger is manual.
- **Skill shot.** The ball goes up the right edge over 68 to the eject hole, 67, behind four arrows. Solenoid 16 kicks it out to the jet
  bumpers.
- **Jungle run ramp.** Solenoid 23 raises it, 24 lets it fall, and 62 is 1 while it is down. Raised, it uncovers the standup target 57.
- **Loop around the island.** The left loop goes over 63 and 83. The right loop goes over 64, 84, 83 and 63.
- **Lagoon.** The shot between the targets and the jet bumpers crosses 75, runs around the rear of the island and down the left edge, over 31
  to 33. Solenoid 1 kicks the ball back the same way.
- **Popper.** Solenoid 4 throws the ball at 66 onto the wire ramp to the right return lane.
- **S turn.** A ball over 65 crosses the rear to the right lane, 68.
- **Kickback.** Solenoid 8 shoots the ball back up from the left outlane, 25, while it is lit.

## Rules a recreation meets

- **Kona's Treasure.** Collect seven ingredients: pineapples, 36 to 38; coconuts, 46 to 48; shrunken head, 35; rope, the right loop;
  bananas, 57; shell, 75; turtle eggs, three left loops. Then the popper mixes the Lava Seltzer, and a run over the island to
  Kona, 71, before it evaporates scores 50 Million. The ROM turns the island after
  every run. In the game run the sixth run to Kona fired the knocker and the flashers.
- **Jungle run.** 500K to 5 Million, or 1 to 10 Million, until the time is over and the ramp comes up.
- **L-A-G-O-O-N.** All six targets light the lagoon shot for a random award: points, multiball, bonus ball or special. That award is the
  only way to two-ball play.
- **Kickback values.** 100K, 500K, Gift of Gods (1 Million to every other player), 2 Million and Bonus Ball. The lit return lane changes them.
- The bonus ball is played at the end of the game.
- The third closure of the plumb bob tilts. All general illumination goes dark.

## Flippers

Write the buttons to 112 (right) and 114 (left). PinMAME copies them into the matrix at 11 and 12. On the machine each button
switches its coil itself, over a relay that solenoid 31 works. The states 45 to 48 follow the buttons only while 31 is on.

## Lamps and flashers

- **The manual swaps two pairs.** It calls 65 and 66 Jungle Run and 67 and 68 Kona. The ROM, the printed inserts and a game run say the
  opposite: 65 and 66 are Kona, 67 and 68 Jungle Run.
- **The formula** is 44 pineapples, 45 shell, 47 rope, 46 turtle eggs, 43 shrunken head, 42 bananas and 41 coconuts, in the ROM's order of items 1
  to 7. The manual numbers 41 to 47 as Item 1 to 7.
- **12** is a flash bulb at the island on the supply of the coils. It blinks all through the game.
- **17 and 22** belong to Kona at the left rear corner: 17 is the red dome, 22 the bulb behind the face.
- **26** lights the same Treasure insert as lamp 56.
- 17 to 22, 25 and 26 also have a bulb in the backbox. 27 and 28 are in the backbox only.

## General illumination

Five strings. 0 and 3 light the backbox. Public 1 has six sockets at the flippers and slingshots, public 2 has 18 around the middle, public 4 has eight
at the rear and the three jet bumpers. Orange and yellow feed wires on two machines confirm the first two. The third has the manual's name, top string,
and the retained table to support it, but its own feed wire was not found on a photograph.

The wiring page misprints three triacs. The solenoid table and the ROM's T.6 screens agree: Q18, Q10, Q14, Q16 and Q12 for the strings 0 to 4. The
ROM's names for the two backbox strings are swapped against the manual.

## The retained table

Version 1.1 with modulated flashers binds the addresses as the manual and the ROM have them. Three things differ from the machine: the flashers 26 to
28 are not bound, the light of 12 stands a little beside its hole, and eleven sockets of the middle illumination string follow the two
backbox strings.

## Positions

The spatial report lists them. Holes, slots and inserts were read on two pictures each. The parts above the playfield come from photographs of four
machines and the switch drawing. The unused playfield on IPDB differs at the lanes 68 and 75, so those are checked on the drawing. Only the bulb behind Kona's
face is in no photograph; it has the table's place, which the drawing confirms.
"""


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: knowledge().encode("utf-8"), REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def verify_excerpts(root: Path = ROOT) -> None:
	present = {path.name for path in (root / EXCERPTS).iterdir()}
	if present != set(EXCERPT_DIGESTS):
		raise RuntimeError(f"Gilligan's Island excerpts do not match their pins: {sorted(present ^ set(EXCERPT_DIGESTS))}")
	for name, digest in EXCERPT_DIGESTS.items():
		if sha256(root / EXCERPTS / name) != digest:
			raise RuntimeError(f"Gilligan's Island reviewed excerpt drifted: {name}")


def check(root: Path = ROOT) -> None:
	if (root / PARTIAL).exists():
		raise RuntimeError(f"Gilligan's Island still has a partial record beside the author-ready one: {PARTIAL}")
	for path, expected in products(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise RuntimeError(f"Gilligan's Island deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
	if (root / PARTIAL).exists():
		raise RuntimeError(f"Gilligan's Island still has a partial record beside the author-ready one: {PARTIAL}")
	for path, payload in products(root).items():
		write_bytes(root / path, payload)


def verify_evidence(root: Path = ROOT) -> None:
	import gilligans_island_runtime_evidence as runtime
	from tempfile import TemporaryDirectory
	from render_excerpt_image import DEFAULT_MIN_GLYPH_PIXELS, render
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(name) for name in names):
		raise RuntimeError("the manuals, review-artifacts and VPX evidence roots must all be configured")
	manuals, review = Path(os.environ[names[0]]), Path(os.environ[names[1]])
	verify_excerpts(root)
	pdf = manuals / "by-machine" / MACHINE_ID / MANUAL_FILE
	if sha256(pdf) != MANUAL_SHA256:
		raise RuntimeError("Gilligan's Island retained manual drifted")
	if sha256(pdf.with_name(PARTS_FILE)) != PARTS_SHA256:
		raise RuntimeError("Gilligan's Island retained parts list drifted")
	record = next((item for item in load_json(manuals / "manifest.json")["documents"] if item["id"] == MANUAL), {})
	if (record.get("sha256"), record.get("acquired_at")) != (MANUAL_SHA256, MANUAL_ACQUIRED):
		raise RuntimeError("Gilligan's Island manual is not in the manual cache's manifest, or its record drifted")
	with TemporaryDirectory() as temporary:
		rendered = render(pdf, GI_PAGE, Path(temporary) / "crop.webp", GI_CROP, DEFAULT_MIN_GLYPH_PIXELS, 950, 80, rotate=0, color=False)
	if rendered != (GI_DERIVATION, EXCERPT_DIGESTS["general-illumination.webp"]):
		raise RuntimeError("Gilligan's Island general-illumination crop drifted from the manual's pixels")
	spatial.verify_external(root, lambda name: Path(os.environ[name]))
	if canonical_bytes(runtime.build(review)) != (root / RUNTIME).read_bytes():
		raise RuntimeError("Gilligan's Island compact runtime evidence drifted from the raw runs")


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

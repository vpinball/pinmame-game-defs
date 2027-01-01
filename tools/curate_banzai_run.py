"""Reproduce the Banzai Run (Williams 1988) definition from reviewed evidence.

The tables, excerpts, photo registers and runtime extract are repository inputs. The external roots are
optional for --check and --regenerate and mandatory for --verify-evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
from typing import Any

import banzai_run_data as data
import banzai_run_spatial as spatial
from pinmame_flipper_column import (
	VPM_CORE_SHA256, VPM_LIBRARY_SOURCE, VPM_LIBRARY_URI, VPM_S11_SHA256, flipper_column_inputs, flipper_column_relationships, vpm_staged_flipper_notes,
)
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_bytes
from pinmame_game_defs.validation import validate_machine

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = spatial.MACHINE_ID
REV = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
DEFINITION = Path("machines/author-ready/williams/banzai-run-1988.json")
PARTIAL = Path("machines/partial/williams/banzai-run-1988.json")
SEED = Path("tools/seeds/williams/banzai-run-1988.json")
KNOWLEDGE = Path("knowledge/williams/banzai-run-1988.md")
REPORT = Path("reports/spatial/williams/banzai-run-1988.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/williams/banzai-run-l3-service-and-gameplay.json")
EXCERPTS = Path("evidence/excerpts") / MACHINE_ID
CATALOG = "pinmame.catalog.46e1a01a0f73"
CORE = "pinmame.core.banzai-run"
PROFILE = "controller-profile.pinmame-system-11"
MANUAL, TABLE, PHOTOS = spatial.MANUAL, spatial.TABLE, spatial.PHOTOS
CARD = "instruction-card.banzai-run"
BULLETIN = "service-bulletin.williams.ss53"
SCRIPT = "vpx-script.banzai-run.build-01"
CORPUS_SCRIPT = "vpx-script.banzai-run.jpsalas-600"
RUN = "runtime.banzai-run.l3-service-and-gameplay"
# Retained document -> digest, acquisition time.
DOCUMENTS = {
	"Williams_1988_Banzai_Run_Manual.pdf": ("8b4073d247ace130daf03a1369e0099ff108b42fbddab7f6731074a09ba69d25", "2027-01-01T15:24:47.725135+00:00"),
	"Williams_1988_Banzai_Run_Service_Bulletin_Book_1989_includes_Banzai_Run_SS53.pdf": ("c12614faa3efee725c0c6ff0e586087987eead49fa024fe1107e61654ea1599c", "2027-01-01T15:24:58.600746+00:00"),
	"Williams_Banzai_Run_instruction_cards.pdf": ("68f57f2c58fba46bcc3c08dc9dfbfea286917845894205bf1b7d842c5f8b8af7", "2027-01-01T17:25:07+00:00"),
}
MANUAL_FILE, BULLETIN_FILE, CARD_FILE = DOCUMENTS
TABLE_ACQUIRED = "2027-01-01T15:22:12.043515+00:00"
TABLE_CREDIT = "arconovum"
CORPUS_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
CORPUS_SHA256 = "ec2d1eb8e08db3accfad65107a522f79b4fdda085a4cb045f5bdebeec345954c"
GI_CROP = (0.27, 0.6, 0.475, 0.97)
GI_DERIVATION = f"{MANUAL_FILE} page 77, crop box 0.27,0.6,0.475,0.97, scanned page rendered at its native resolution (embedded image xref 380, 2544px across 8.48in), rendered at 300 dpi, grayscale, rotated 90 degrees counter-clockwise, 1215x523 WebP quality 80"
# Byte identities of the reviewed transcriptions; regeneration never refreshes them.
EXCERPT_DIGESTS: dict[str, str] = {
	"general-illumination.md": "d7636c4f487394ca0eef6fa4670bba185c8c6b3ef1955ee8b41246d307284ba3",
	"general-illumination.webp": "efaa37c5787a13654793ec6adee784cdf1bbb647d01b3645a338e6bdb16f2f4d",
	"instruction-card.md": "2025fad1def1d53a49800f953419a1af25dea2dcd027bec0d8cbf18ef7fb6646",
	"lamp-matrix.md": "cd70e8825e5124a8e9525c03e8d2aafa2e62c0f2e51dfd09bfa815711c0d3787",
	"location-lists.md": "1d0be621c198c587834ee174ff5d712438a8807203974e98a178f7a8dac9073a",
	"operation-and-mechanisms.md": "e8716ebd87784db7a0d28e6c4e2d6c819e5f7cdadc83b23edf51f50b2e021e16",
	"photographs.md": "a802ee3d9242044a9d5c3b89ea233de3a244f31e8f5c9d992ca606ecf79df0b8",
	"pinmame-contract.md": "4b55b1bf5fa940c19dde9559520bf6898ae258830bd11dc7cb65ba52ae06b406",
	"script-contract.md": "ff28c564a472447b9a73ff87b3405eff46b47baf8383a971b999a64cfb5b82e0",
	"script-library.md": "50fbaa4855af491f74e80f28bbbcd803f2dc38ccee0168d1f69833f0de2f4505",
	"service-bulletin.md": "96e27f1709c776282c37baaf55e2348a7b41d6d03e9280254833c70282ea6420",
	"solenoid-table.md": "1f7deacec89f47f73a547abeea501f9d49eb7ccbc1f15cbe0fb394d190ebba99",
	"spatial-method.md": "eeb7e75bddb254fc3a844afdf847c281d327c335ecec81192b75d5b1b5af7a8e",
	"switch-matrix.md": "9c3299b64cce9ab2cac54c44ebae02aca8ab3f9e1591b9aa1a1e119d9a8f4f00",
}

CABINET_ROLES = {1: "cabinet.tilt", 3: "cabinet.credit-button", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "cabinet.service"}
FLIPPER_BUTTONS = {25: ("left", 84), 34: ("right", 82)}
UPPER_SWITCHES = (42, *range(49, 65))
SWITCH_NOTES = {
	1: "The third closure of the plumb bob ends the ball. The ROM's switch test shows no name for it.",
	2: "A closure ends the ball.",
	5: "The parts list prints Not Used (USA) for the center chute; the matrix tables and the ROM's switch test name it.",
	9: "The ball rests here until solenoid 1 kicks it to the trough.",
	10: "The lowest place of the trough, beside the feeder of solenoid 2. The ROM calls it LOWER TROUGH and 12 UPPER TROUGH.",
	13: "At the rear edge, in front of the foot of the ball lifter. With a rider challenged, or a lock due, the ROM leaves the ball here for the magnet; otherwise solenoid 16 kicks it out.",
	18: "The combined table and the parts list agree that the middle red target is 18. The table for the lower playfield also prints it at 42, which is not on that board.",
	26: "On the ramp's way down along the left side. A ball passes it before 35.",
	33: "At the gate over the ramp's entrance on the right. A lap is 33, then 26 and 35.",
	35: "On the ramp's way down along the left side, below 26.",
	36: "The ball rests in the pocket of the ball cannon until solenoid 4 fires it.",
	37: "A ball that stays captive in a short lane is driven against this target.",
	50: "Closed while the post is down and open while it stands up. The ROM pulses 5 until 50 agrees with the position it wants.",
	51: "The carrier closes it twice in each turn of the lifter: on its way down to the eject hole and on its way back up.",
	52: "The ball falls through the tunnel's entrance into the cliff jump chute behind the upper playfield and comes out at the mouse hole. It scores the defeat of Red Hot.",
	53: "A swinging gate that the ball pushes on its way under it. It scores the defeat of Yellow Belly.",
	54: "A swinging gate that the ball pushes on its way under it. It scores the defeat of Blue Beard.",
	55: "A ball that stays captive at the top of the upper playfield is driven against this target. In multiball it decides the race for Rank 1.",
	56: "It scores the defeat of Green Machine.",
	59: "In the chute behind the mouse hole. The ROM calls it DRAIN CHANNEL. The retained table does not write it.",
	63: "The carrier closes it twice in each turn of the lifter: on its way up to the top, where the magnet lets the ball go, and on its way back down.",
	64: "The ball rests in the popper until solenoid 3 throws it up. With lock due the ROM keeps it here.",
}
SOLENOID_NOTES = {
	1: "Kicks the drained ball from the outhole into the trough.",
	2: "Turns a cam that lifts one ball from the trough into the shooter lane.",
	3: "Behind the upper playfield. Throws the ball that rests on 64 up the board.",
	4: "Throws the ball from a pocket near the left return lane at the captive ball in front of 37.",
	5: "Behind the upper playfield. The post works like the push button of a pen: one pulse puts it up between the two lower flippers, the next one lets it back down.",
	6: "Behind the upper playfield. Throws the small ball that stays in the Freestyle area at the eight Freestyle targets.",
	7: "In the cabinet or backbox. The solenoid list adds (Ticket Dispenser).",
	8: "The solenoid table prints AE-26-1200; the parts list and the page of the assembly agree on AE-26-1500 for the center hole.",
	9: "On the Backbox Interconnect Board. Released, the cabinet buttons work the three flippers of the lower playfield, energized the three of the upper one.",
	10: "Reversed: energized means dark. Two circuits of the lower playfield pass the relay on the Backbox Interconnect Board: thirty-four sockets and the #555 bulb in each of the three jet bumpers. The lighting of the marquee and of the coin door passes no relay.",
	11: "Reversed: energized means dark. One circuit with the eighteen sockets of the production upper playfield. A prototype has no bulb at two of them and one more near the upper left corner.",
	12: "Chooses which load the drivers of 1-8 pulse: released the A load, energized the C load, which PinMAME publishes at 25-32. It is a relay on the Aux Power Driver Board in the backbox and has no visible part.",
	13: "The magnet hangs at the lower end of the carrier tube and travels with it. It pulls in shortly after the motor starts, takes the ball out of the left eject hole, and lets go after 63.",
	14: "The kickback at the foot of the left outlane. The ROM fires it from 32 while lamp 5 (Kickback) is lit.",
	15: "Energized the motor turns a reversing screw that runs the carrier down and up. There is no second direction; the two limit switches 51 and 63 tell the ROM where the carrier is.",
	16: "Kicks the ball out of the left eject hole when no trip to the upper playfield is due.",
	17: "PinMAME does not pulse it from 27 on this game; on the machine the bumper's own contact fires the coil.",
	18: "The ROM fires it after 30.",
	19: "PinMAME does not pulse it from 28 on this game; on the machine the bumper's own contact fires the coil.",
	20: "The ROM fires it after 31.",
	21: "PinMAME does not pulse it from 29 on this game; on the machine the bumper's own contact fires the coil.",
	22: "On the Backbox Interconnect Board. It switches the wire of lamp column 3: energized to the lower playfield, where it lights 17-24, released to the upper one, where the same addresses light the lamps printed 65-72. PinMAME does not split the column, so a consumer has to gate 17-24 with 22.",
}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def prov(*refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def device(identifier: str, label: str, kind: str, channel: str, address: int, availability: str, refs: tuple[str, ...], *, printed: tuple[str, ...] = (), **extra: Any) -> dict[str, Any]:
	values = [str(address)]
	if address > 0:
		values += [f"{address:02}", f"{address:03}"]
	names = [{"namespace": f"pinmame.{channel}", "value": value} for value in dict.fromkeys(values)]
	names += [{"namespace": "manual.address", "value": value} for value in printed]
	group = f"pinmame.{'input' if channel == 'switch' else 'output'}.{channel}"
	return {"id": identifier, "label": label, "kind": kind, "availability": availability, "binding": {"group": group, "device": address}, "provenance": prov(*refs), "aliases": names, **extra}


def build_inputs() -> list[dict[str, Any]]:
	items = [device(f"switch.diagnostic-{abs(n)}", label, "switch", "switch", n, "used", (MANUAL, CORE, PROFILE), normally_closed=False, roles=["cabinet.service"],
		physical={"switch_type": "button", "location": "coin door or CPU board"}, spatial=na("cabinet_or_service", MANUAL, CORE))
		for n, label in ((-7, "Advance"), (-6, "Auto-Up / Manual-Down"), (-5, "CPU Diagnostic"), (-4, "Sound Diagnostic"))]
	for n, (label, part) in data.SWITCHES.items():
		column, row = divmod(n - 1, 8)
		drive_wire, drive_pin, transistor = data.SWITCH_COLUMNS[column]
		return_wire, return_pin = data.SWITCH_ROWS[row]
		notes = [f"Switch matrix column {column + 1}, row {row + 1}."]
		physical: dict[str, Any] = {}
		if part:
			physical["part_number"] = part
		# The switches of spinners, lanes, ramp, trough, lifter and holes are microswitches; targets and bumpers have leaf switches.
		physical["switch_type"] = "button" if n in (3, 8) else "tilt" if n in (1, 2, 7) else "microswitch" if part and part.startswith(("17-", "5647-", "27-")) else "leaf" if part else "unknown"
		if n in data.TWO_BOARD_SWITCHES:
			physical["quantity"] = 2
			notes.append("Two targets share this address, one on each playfield; the ROM tells them apart by the board in play.")
		refs = [MANUAL, CORE] if n in (1, *FLIPPER_BUTTONS) else [MANUAL, CORE, RUN]
		extra: dict[str, Any] = {"wiring": {"board": "System 11 CPU board", "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": transistor}}
		if n not in (*CABINET_ROLES, *FLIPPER_BUTTONS, 2, 59):
			refs.append(SCRIPT)
		if n in (52, 59):
			refs += [CORPUS_SCRIPT, BULLETIN]
		if n in CABINET_ROLES:
			extra.update(roles=[CABINET_ROLES[n]], spatial=na("cabinet_or_service", MANUAL, CORE))
		if n in FLIPPER_BUTTONS:
			side, button = FLIPPER_BUTTONS[n]
			extra.update(roles=["cabinet.flipper-button"], spatial=na("cabinet_or_service", MANUAL, CORE))
			notes.append(f"The lane-change contact on the {side} cabinet button. The combined table calls it {side.capitalize()} Flipper EOS, but the end-of-stroke contacts sit on the flipper assemblies, in the coil circuit. "
				f"PinMAME copies cabinet button {button} here on every update, so drive {button}, not {n}.")
		if n in UPPER_SWITCHES:
			notes.append("On the upper playfield.")
		if n in SWITCH_NOTES:
			notes.append(SWITCH_NOTES[n])
		physical["notes"] = " ".join(notes)
		items.append(device(f"switch.matrix-{n}", label, "switch", "switch", n, "used", tuple(refs), printed=(str(n),), physical=physical, normally_closed=False, **extra))
	button = "The retained script passes the key to S11.VBS, which writes {0}. The button's contact is open at rest. It works the flippers of the playfield that relay 9 selects."
	items += flipper_column_inputs(flip_swno=(25, 34), flip_swno_text="FLIP_SWNO(25,34)", core_refs=(CORE, PROFILE), button_refs=(SCRIPT, VPM_LIBRARY_SOURCE, MANUAL, RUN),
		button_notes={"right": button.format(82), "left": button.format(84)}, unused_notes=vpm_staged_flipper_notes(), unused_note_refs=(VPM_LIBRARY_SOURCE,), button_normally_closed=False)
	items.append({"id": "switch.country-jumper", "label": "Country Jumper (USA/Germany)", "kind": "dip_switch", "availability": "used", "binding": {"group": "pinmame.input.dip", "device": 0},
		"aliases": [{"namespace": "pinmame.dip", "value": "0"}], "physical": {"switch_type": "dip", "location": "CPU board", "notes": "A single jumper that PinMAME reads as DIP bank 0. It is not a bank of eight operator switches."},
		"spatial": na("dip_switch", CORE, PROFILE), "provenance": prov(CORE, PROFILE)})
	return items


def _solenoids() -> list[dict[str, Any]]:
	items = []
	for n, printed, label, kind, wire, cpu, plug, transistor, part in data.SOLENOIDS:
		notes, physical, extra = [], {"part_number": part}, {}
		wiring = {"board": "System 11 CPU board", "control_connection": cpu, "drive_wire": wire, "driver_transistor": transistor, "power_connection": plug}
		pair = n if n <= 8 else n - 24 if n >= 25 else None
		if pair is not None:
			wiring["control_wire"] = data.CPU_WIRES[pair - 1]
			if n >= 25:
				wiring["control_connection"] = f"{cpu} (C side, through the Solenoid Select relay)"
			other = pair + 24 if n <= 8 else pair
			notes.append(f"Shares driver {transistor} with {other}: with the select relay 12 released the driver works {pair}, with it energized {pair + 24}.")
		if n in data.FLASH_BULBS:
			marquee, lower, upper = data.FLASH_BULBS[n]
			physical["quantity"] = marquee + lower + upper
			if marquee:
				notes.append(f"One of the bulbs is the {('first', 'second', 'third', 'fourth', 'fifth', 'sixth')[n - 27]} of six on the marquee above the upper playfield; it has no placement.")
		elif n == 10:
			physical["quantity"] = len(spatial.SOCKETS) + len(spatial.JETS)
		elif n == 11:
			physical["quantity"] = len(spatial.UPPER_SOCKETS)
		else:
			physical["quantity"] = 1
		if n in SOLENOID_NOTES:
			notes.append(SOLENOID_NOTES[n])
		if n in (3, 5, 6, 11, 13, 15):
			physical["location"] = "upper playfield"
		physical["notes"] = " ".join(notes)
		refs = [MANUAL, CORE, RUN]
		if n not in (9, 12, 17, 19, 21, 22):
			refs.append(SCRIPT)
		if n in (10, 11, *data.FLASH_BULBS):
			refs.append(PHOTOS)
		if n == 7:
			extra.update(roles=["cabinet.knocker"], spatial=na("cabinet_or_service", MANUAL))
		elif n in (9, 12, 22):
			extra.update(roles=[{9: "internal.flipper-select", 12: "internal.ac-select", 22: "internal.lamp-column-select"}[n]], spatial=na("internal_nonvisual", MANUAL, CORE))
		elif n in (10, 11):
			extra["roles"] = ["gi.lower-playfield" if n == 10 else "gi.upper-playfield"]
		items.append(device(f"solenoid.{n}", label, kind, "solenoid", n, "used", tuple(refs), printed=(printed,), physical=physical, wiring=wiring, **extra))
	fitted = {row[0] for row in data.SOLENOIDS}
	for n in range(1, 65):
		if n in fitted:
			continue
		if n == 23:
			label, role, used, note = "Flipper and Special-Solenoid Enable", "internal.game-on-enable", True, "PinMAME's game-on state from PIA0 CB2. It gates the special solenoids 17-22 and the synthetic flipper outputs. It has no solenoid number and no load of its own."
		elif 45 <= n <= 48:
			side, button = ("Right", 82) if n <= 46 else ("Left", 84)
			label, role, used = f"Synthetic {side} Flipper {'Power' if n % 2 else 'Hold'} State", "internal.synthetic-flipper", True
			note = f"PinMAME makes it from cabinet button {button} while 23 is on, whichever playfield is in play. The flipper coils hang on the button's own circuit and have no CPU driver; relay 9 decides which playfield's flippers move."
		else:
			label, role, used = f"Unused Solenoid Address {n}", "internal.unused-platform-slot", False
			note = "A gap in PinMAME's numbering between the enable state and the loads of the select relay." if n == 24 else "PinMAME has no source for this address on this game."
		refs = (CORE, PROFILE, RUN) if used else (CORE, PROFILE)
		items.append(device(f"solenoid.{n}", label, "virtual", "solenoid", n, "used" if used else "unused", refs, roles=[role], physical={"notes": note}, spatial=na("virtual", CORE, PROFILE)))
	return sorted(items, key=lambda item: item["binding"]["device"])


def _lamps() -> list[dict[str, Any]]:
	items = []
	for n, label in enumerate(data.LAMPS, 1):
		column, row = divmod(n - 1, 8)
		drive_wire, drive_pin, column_transistor = data.LAMP_COLUMNS[column]
		return_wire, return_pin, row_transistor = data.LAMP_ROWS[row]
		notes, refs = [f"Lamp matrix column {column + 1}, row {row + 1}."], [MANUAL, CORE, RUN, SCRIPT]
		lower = 2 if n in (23, 24) else 0 if n in data.UPPER_ONLY else 1
		upper = 1 if n in (*data.BOTH_BOARDS, *data.UPPER_ONLY) else 0
		physical: dict[str, Any] = {"part_number": "#44" if lower == 0 or (n in data.BULBS_44 and upper == 0) else "#555" if upper == 0 else "#44" if n in data.BULBS_44 else "#555 lower, #44 upper", "quantity": lower + upper}
		extra: dict[str, Any] = {"wiring": {"board": "System 11 CPU board", "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "driver_transistor": f"column {column_transistor}, row {row_transistor}"}}
		printed: tuple[str, ...] = (str(n),)
		if n == 4:
			physical["location"] = "marquee"
			notes.append("On the marquee score display board, to the right of the Player 4 display.")
			extra.update(roles=["cabinet.backglass-indicator"], spatial=na("cabinet_or_service", MANUAL))
			refs.remove(SCRIPT)
		elif n in data.UPPER_COLUMN:
			first, second = label.split(" / ")
			printed = (str(n), str(n + 48))
			notes.append(f"Two lamps of different meaning on one address. While relay 22 is energized it lights {first} ({'two bulbs ' if lower == 2 else ''}on the lower playfield), while 22 is released {second} (on the upper one, printed {n + 48}). "
				"The placements follow in this order. Never light both: gate each with the state of 22.")
		elif n in data.BOTH_BOARDS:
			notes.append("One bulb on each playfield; both light together.")
		elif n in data.UPPER_ONLY:
			notes.append("On the upper playfield only.")
		physical["notes"] = " ".join(notes)
		items.append(device(f"lamp.matrix-{n}", label, "lamp", "lamp", n, "used", tuple(refs), printed=printed, physical=physical, **extra))
	return items


def build_displays() -> list[dict[str, Any]]:
	return [{"id": f"display.player-{n + 1}", "label": f"Player {n + 1} {'Alphanumeric' if n < 2 else 'Numeric'} Display", "kind": "segment", "controller_index": n, "segment_start": start, "width": 7, "height": 1, "physical_location": "cabinet_or_service",
		"spatial": na("cabinet_or_service", CORE, MANUAL), "provenance": prov(CORE, MANUAL, RUN)} for n, start in enumerate((1, 9, 21, 29))]


MECHANISMS = (
	("trough", "Outhole, Three-Ball Trough and Shooter Lane Feeder", "kicker", "B-8644", (1, 2), (9, 10, 11, 12, 19),
		"Three balls. A drained ball closes 9. Solenoid 1 kicks it into the trough, where the balls rest on 10, 11 and 12 from the right to the left. Solenoid 2 turns a cam that lifts the ball on 10 into the shooter lane, where it closes 19. The plunger is a manual one. "
		"Two more balls never leave their places, the captive ones at 37 and 55, and a smaller one stays in the Freestyle area."),
	("ball-lifter", "Ball Lifter to the Upper Playfield", "motorized", "B-12154", (13, 15), (13, 51, 63),
		"Behind the left edge of the upright upper playfield a motor turns a reversing screw, which runs a carrier with a hanging magnet down and up along a slot. The motor has one direction. In each turn the carrier passes 51 on its way down, reaches the left eject hole, passes 51 again, then 63, reaches the top, and passes 63 on its way down. "
		"The ROM counts these four closures: 51, 51, 63, 63. A ball on 13 waits. The ROM starts the motor 15, pulls in the magnet 13 a third of a second later, and the magnet takes the ball out of the eject hole, which opens 13. On the way up it pulls in the flipper relay 9 and releases the lamp relay 22. After 63 it drops the magnet and the ball is free near the top of the upper playfield. "
		"The carrier then returns and the motor stops at 51, or at the top when adjustment 43 (Lifter Home) is set to Hi. At power-on the ROM runs the motor and wants the cycle three to five times; at the start of a game it runs the carrier to 51 before the first ball. A recreation has to close 51 and 63 in this order or the ROM reports them as faulty."),
	("flipper-post", "Pop-Up Flipper Post (Upper Playfield)", "other", "C-11661-1", (5,), (50,),
		"A post between the lower flippers of the upper playfield that blocks the drain. The coil works it like the push button of a pen: one pulse puts it up, the next lets it down. 50 is closed while it is down. The ROM puts it up when a ball arrives and lets it down after the post time, 12 seconds in the first race and 7 later; lamp 23 shows Post Out meanwhile. "
		"At power-on with 50 open the ROM pulses 5 until 50 closes."),
	("ball-popper", "Ball Popper (Left Lock, Upper Playfield)", "kicker", "C-12227", (3,), (64,),
		"A pocket on the left of the upper playfield, above the flippers. A ball closes 64 and solenoid 3 throws it up the board, toward the arrow of lamp 56. When all four riders are defeated the lock arrow 37 is lit and a ball that lands here starts multiball."),
	("freestyle", "Freestyle Area (Upper Playfield)", "kicker", "B-11395-1", (6,), (42, 43, 44, 47, 48, 49, 57, 58),
		"A closed area at the upper right of the upper playfield with a smaller ball of its own, two targets of each color, and a kicker at its foot. Solenoid 6 throws the small ball at the targets. The same color on the lower playfield shares the address of four of them: 43, 44, 47 and 48."),
	("cliff-jump", "Cliff Jump and Mouse Hole Chute (Upper Playfield)", "other", "D-12162", (), (52, 59),
		"A ball shot over the cliff at the upper left falls into the tunnel, closes 52 and drops down a chute behind the board to the mouse hole at the lower left. A ball that goes into the mouse hole from the front takes the lower part of the same chute and closes 59. Either way it falls back to the lower playfield."),
	("roll-unders", "Yellow and Blue Roll-Unders (Upper Playfield)", "gate", "", (), (53, 54),
		"Two swinging gates in lanes on the left and on the right. The ball pushes the gate and closes the switch."),
	("upper-captive-ball", "Upper Captive Ball", "other", "", (), (55,),
		"At the top center of the upper playfield a ball stays in a short runway. A hit drives it against the white target 55. In multiball, with a ball locked in the center eject hole, this is the shot that defeats the King of the Hill."),
	("ball-cannon", "Ball Cannon", "kicker", "B-11395-1", (4,), (36,),
		"A ball that rolls into the pocket near the left return lane closes 36. Solenoid 4 shoots it up the left side at the lower captive ball."),
	("lower-captive-ball", "Lower Captive Ball", "other", "", (), (37,),
		"On the left side of the lower playfield a ball stays in a short runway. A hit drives it against the white target 37. The laps raise its value: 25,000, 50,000, extra ball."),
	("laps-ramp", "Laps Ramp", "other", "R-12150", (), (33, 26, 35),
		"The ramp starts at the right of the lower playfield, runs round the rear and comes down the left side. The ball pushes the gate at its entrance and closes 33, then 26 and 35 on its way down, and rolls along the left ball guide to the middle of the right flipper. Six red flash domes stand along it, for solenoids 27-32."),
	("left-eject", "Left Eject Hole", "kicker", "B-9361-R", (16,), (13,),
		"At the rear left, in front of the foot of the lifter. With no rider challenged solenoid 16 kicks the ball out; otherwise it waits for the magnet."),
	("center-eject", "Center Eject Hole", "kicker", "B-9361-R", (8,), (17,),
		"Solenoid 8 kicks the ball out. In multiball, with lamps 9 and 11 lit, the ROM holds a ball here as the time lock. It also lights the kickback and the Freestyle lamps."),
	("kickback", "Left Outlane Kickback", "kicker", "B-11873", (14,), (32,),
		"A plunger at the foot of the left outlane. With lamp 5 lit a ball on 32 makes the ROM fire solenoid 14."),
	("slingshots", "Left and Right Slingshots", "other", "B-9463", (18, 20), (30, 31),
		"The list names a pair of contacts for each slingshot. The ROM sees 30 and 31 and pulses 18 and 20 after them, also in PinMAME."),
	("jet-bumpers", "Three Jet Bumpers", "other", "B-9414", (17, 19, 21), (27, 28, 29),
		"Left, upper right and lower right. The skirt closes the leaf switch and the coil pulls the ring down. The coils are special solenoids, which the machine fires without the ROM. PinMAME names no switch for them on this game and the ROM pulses nothing after 27, 28 or 29, so a recreation has to fire the bumper from the switch itself. "
		"Each has a #555 bulb in its cap, which is part of the lower general illumination."),
	("spinners", "Left and Right Spinners", "other", "", (), (21, 22), "The ball passes under the plate and turns it. Each half turn closes the microswitch at the end of the bracket."),
	("flippers", "Three Flippers on Each Playfield", "other", "C-11626", (9, 45, 46, 47, 48), (82, 84, 25, 34),
		"The lower playfield has a left, a right and an upper right flipper, the upper one a left, a right and an upper left one. Each cabinet button closes the coil circuit of its side, and relay 9 leads that circuit to the lower playfield while released and to the upper one while energized. So only one playfield's flippers work at a time. "
		"PinMAME's synthetic outputs 45-48 do not tell the boards apart; combine them with 9. A second contact on each button, 25 and 34, tells the ROM that it is pressed and moves the lit lanes."),
)


def build_mechanisms() -> list[dict[str, Any]]:
	items = []
	for key, label, kind, assembly, coils, switches, behavior in MECHANISMS:
		item = {"id": f"mech.{key}", "label": label, "kind": kind, "actuators": [f"solenoid.{n}" for n in coils],
			"sensors": [f"switch.flipper-column-{n}" if n > 64 else f"switch.matrix-{n}" for n in switches], "behavior": behavior, "provenance": prov(MANUAL, SCRIPT, CORPUS_SCRIPT, CORE, RUN, PHOTOS)}
		if assembly:
			item["assembly_part_number"] = assembly
		items.append(item)
	return items


def build_relationships() -> list[dict[str, Any]]:
	items = flipper_column_relationships(flip_swno=(25, 34), matrix_ids={25: "switch.matrix-25", 34: "switch.matrix-34"}, refs=(CORE, PROFILE))
	items += [{"id": f"relationship.lamp-relay-gates-{n}", "kind": "relay_gated", "source": "solenoid.22", "destination": f"lamp.matrix-{n}", "provenance": prov(MANUAL, RUN)} for n in data.UPPER_COLUMN]
	return items + [{"id": f"relationship.flipper-relay-gates-{n}", "kind": "relay_gated", "source": "solenoid.9", "destination": f"solenoid.{n}", "provenance": prov(MANUAL, RUN)} for n in range(45, 49)]


def excerpt(root: Path, filename: str, locator: str, **extra: Any) -> dict[str, Any]:
	path = EXCERPTS / filename
	return {"id": filename.removesuffix(".md"), "locator": locator, "path": path.as_posix(), "sha256": sha256(root / path), "method": "manual", "transcribed_by": "curator, from native renders and the pinned source", "reviewed": True, **extra}


def document(identifier: str, kind: str, filename: str, locator: str, excerpts: list[dict[str, Any]], **extra: Any) -> dict[str, Any]:
	digest, acquired = DOCUMENTS[filename]
	return {"id": identifier, "kind": kind, "original_filename": filename, "sha256": digest, "acquired_at": acquired, "locator": f"{locator}; external:pinmame-manuals/by-machine/{MACHINE_ID}", "license": "NOASSERTION", "excerpts": excerpts, **extra}


def sources(root: Path = ROOT) -> list[dict[str, Any]]:
	table = spatial.LOWER.table
	folder = f"external:pinmame-vpx-sources/{table.folder.as_posix()}"
	credit = {"license": "NOASSERTION", "attribution": TABLE_CREDIT}
	williams = {"attribution": "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Machine Database", "rights": "Copyright retained by the rights holders; the PDF is not redistributed", "source_id": "ipdb:175"}
	image = EXCERPTS / "general-illumination.webp"
	return [
		{"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "PinmameGetGames bnzai_l3, bnzai_t3, bnzai_g3, bnzai_l1, bnzai_pa", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": REV, "locator": "src/wpc/s11games.c 532-586; s11.c updsol, setSSSol, pia4a_r and the bnzai_ output types; core.c flipper synthesis", "license": "NOASSERTION",
			"rights": "src/wpc/s11games.c and s11.c carry BSD-3-Clause markers; src/wpc/core.c and core.h are unmarked and keep the old MAME terms.", "attribution": "PinMAME contributors",
			"excerpts": [excerpt(root, "pinmame-contract.md", "Game data, select relay, driver table and displays")]},
		{"id": PROFILE, "kind": "human_review", "uri": "internal:controllers/pinmame/system-11.json", "revision": "repository", "locator": "System 11 address ranges, diagnostic inputs, country jumper and flipper column", "license": "MIT", "attribution": "Project contributors"},
		document(MANUAL, "manual", MANUAL_FILE, "IPDB 175 https://www.ipdb.org/machine.cgi?id=175; Banzai Run operations manual 16-566-101, June 1988, 83 PDF pages",
			[excerpt(root, "switch-matrix.md", "PDF 34, 35 (printed 31, 32) and 82: the switch-matrix tables"), excerpt(root, "lamp-matrix.md", "PDF 31, 32 (printed 28, 29), 71 and 82: the lamp-matrix tables and the relay of column 3"),
				excerpt(root, "solenoid-table.md", "PDF 2: solenoid table"), excerpt(root, "location-lists.md", "PDF 56, 58, 59, 61, 62 (printed 53-59): switch, lamp and solenoid lists and their drawings"),
				excerpt(root, "operation-and-mechanisms.md", "PDF 10-11, 21-22, 36-37 and 50-55: assembly, operation, adjustments, ball lifter test and assemblies"),
				excerpt(root, "general-illumination.md", "PDF 77 (printed 74) and 71 (printed 68): power wiring and the Backbox Interconnect Board", image=image.as_posix(), image_sha256=sha256(root / image), image_derivation=GI_DERIVATION)],
			uri=f"https://www.ipdb.org/files/175/{MANUAL_FILE}", **williams),
		document(BULLETIN, "service_bulletin", BULLETIN_FILE, "Williams Service Bulletin Book 1989, PDF 14 (printed 12), bulletin SS53", [excerpt(root, "service-bulletin.md", "PDF 14: the cliff jump chute")], uri=f"https://www.ipdb.org/files/175/{BULLETIN_FILE}", **williams),
		document(CARD, "manual", CARD_FILE, "Instruction card 16-566-1, redrawn by an enthusiast after the Williams card and marked confirmed; used for the rules only", [excerpt(root, "instruction-card.md", "Cards 16-566-1 and 16-566-1-Fr")],
			uri="https://www.inkochnito.nl", attribution="Inkochnito, after Williams Electronics Games, Inc.", rights="NOASSERTION; not redistributed"),
		{"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "sha256": VPM_S11_SHA256, "locator": f"S11.VBS key constants and handlers; core.vbs SHA256 {VPM_CORE_SHA256}", "license": "NOASSERTION", "attribution": "VPinMAME script-library contributors",
			"excerpts": [excerpt(root, "script-library.md", "S11.VBS lower flipper input and callback constants")]},
		{"id": TABLE, "kind": "vpx_table", "uri": f"{folder}/{table.filename}", "sha256": table.sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"Retained table, {table.size} bytes, bounds 0,0,1024,2260; its playfield pictures are the frames of the photo registers and its objects are further checks", **credit,
			"excerpts": [excerpt(root, "spatial-method.md", "Retained table, its playfield pictures and the measuring method")]},
		{"id": SCRIPT, "kind": "vpx_script", "uri": f"{folder}/{table.extracted}/script.vbs", "sha256": table.script_sha256, "acquired_at": TABLE_ACQUIRED, "known_working": False,
			"locator": "Embedded script, 3877 lines: solenoid callbacks 741-780, post 856-880, magnet and lifter 1055-1125, trough and holes 1370-1400, switch handlers 1595-1935. Not played for this record; its bindings agree with the manual and the ROM runs", **credit,
			"excerpts": [excerpt(root, "script-contract.md", "What the two scripts bind")]},
		{"id": CORPUS_SCRIPT, "kind": "vpx_script", "uri": "https://github.com/sverrewl/vpxtable_scripts", "revision": CORPUS_REVISION, "sha256": CORPUS_SHA256, "locator": "Banzai Run (Williams 1988) v600.vbs: callbacks 513-541, post 580-592, magnet and lifter 630-720, tunnel and mouse hole 399-420", "license": "NOASSERTION", "attribution": "jpsalas; vpxtable_scripts contributors",
			"known_working": True},
		{"id": "vpx-extraction.banzai-run.build-01", "kind": "human_review", "uri": f"{folder}/{table.extracted}/manifest.json", "sha256": table.manifest_sha256, "acquired_at": TABLE_ACQUIRED, "locator": f"vpxtool git:v0.33.3 extraction, {table.file_count} files, {table.byte_count} bytes", **credit},
		{"id": RUN, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME.as_posix()}", "sha256": sha256(root / RUNTIME), "revision": REV, "locator": "bnzai_l3 coil, lamp, switch and ball lifter tests and a game on both playfields by direct switch writes; the raw runs are retained at external:pinmame-review-artifacts/banzai-run-1988/harness", "license": "MIT", "attribution": "Project harness and curator"},
		{"id": PHOTOS, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=175", "sha256": spatial.PHOTO_MANIFEST, "acquired_at": "2027-01-01T16:23:48Z",
			"locator": f"Photographs of production machines and of prototype 566X133508 from the machine's IPDB page, and one from a restorer's gallery. Retained at external:pinmame-review-artifacts/{spatial.PHOTO_FOLDER.as_posix()}; index.json gives each picture's page, address, time and digest, and this record's digest is the folder's manifest. The pixel reads are in {spatial.LOWER.register.as_posix()} and the other seeds named in the spatial report",
			"license": "NOASSERTION", "rights": "NOASSERTION; retained for local research, not redistributed", "attribution": "The contributors named in index.json", "excerpts": [excerpt(root, "photographs.md", "What the photographs show")]},
	]


DRIVERS = {
	"l3": ("Banzai Run (L-3)", "1988", "Williams", "identical", "Williams production firmware, U26 L-3 and U27 L-3. The service and game runs use it."),
	"t3": ("Banzai Run (L-3 Target sound fix)", "2011", "Williams / Francis", "identical", "A community change of L-3, U26 only. It changes the sounds of the yellow, green, red and blue targets and runs on the same machine."),
	"g3": ("Banzai Run (G-3 German)", "1988", "Williams", "identical", "German language revision of L-3, U26 only. It reports itself as G-3."),
	"l1": ("Banzai Run (L-1)", "1988", "Williams", "identical", "First production revision that PinMAME has, U26 L-1 and U27 L-1."),
	"pa": ("Banzai Run (P-A Prototype)", "1988", "Williams", "compatible", "Prototype firmware with its own U26, U27 and sound ROM U4. It shares PinMAME's game data with the others. The prototype's playfields have other prints at a few inserts (Ride Again, Bonus X, laps 1, 2, 4, 8, 10, 20, 30); see the knowledge note."),
}


def build_drivers() -> list[dict[str, Any]]:
	return [{"id": f"bnzai_{key}", "description": title, "year": year, "manufacturer": maker, "flags": 0, "physical_compatibility": fit, "variant_notes": note, **({} if key == "l3" else {"clone_of": "bnzai_l3"})}
		for key, (title, year, maker, fit, note) in DRIVERS.items()]


def build(root: Path = ROOT) -> dict[str, Any]:
	dimensions = ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "runtime_observation", "causal_exercise", "emulator_normalization", "spatial_placement")
	definition = {"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Banzai Run", "manufacturer": "Williams", "year": 1988, "model_number": "566", "ipdb_id": 175, "opdb_id": "GR9lZ-MkP2j", "kind": "physical_pinball"},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x100", "inversion_applied_by_emulator": True},
		"coverage": {"status": "author_ready", "missing": [], "dimensions": dict.fromkeys(dimensions, "validated")},
		"drivers": build_drivers(), "inputs": build_inputs(), "outputs": [*_solenoids(), *_lamps()], "displays": build_displays(), "mechanisms": build_mechanisms(), "relationships": build_relationships(),
		"sources": sources(root), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"}, "conflicts": []}
	spatial.apply(definition, root)
	errors = validate_machine(definition, root)
	if errors:
		raise RuntimeError("Banzai Run validation failed:\n" + "\n".join(errors))
	return definition


def knowledge() -> str:
	return """# Banzai Run (Williams, 1988)

Williams model 566, May 1988, System 11B, IPDB 175, 1,751 machines. Three balls, four players. It has two playfields: the usual
one, called the lower playfield here, and a second one that stands upright at its rear edge. A motor-driven magnet carries
the ball up to it.

## Two boards in one coordinate space

A part of the upper playfield keeps its fraction of the width as `x` and has `y` 0, because the board stands over the rear edge of the lower
one. The device's note gives the place on the board itself as two fractions, across and down from its top edge, and the spatial report
lists them all. Both boards are equally wide and stand without an offset.

## Addresses that mean two things

- **Lamps 17-24.** Lamp column 3 has two sets of lamps. Solenoid 22 is the relay that chooses. Energized it lights the lower playfield's
  17-24, released the lamps the manual prints as 65-72 on the upper one. PinMAME publishes only 17-24 and does not know about the relay.
  A consumer has to gate them with 22.
- **Lamps 37 and 47-50.** One bulb on each playfield; both light together.
- **Switches 43, 44, 47 and 48.** One target on each playfield. The ROM knows from the relays which board is in play.
- **Solenoids 1-8 and 25-32.** One set of drivers with two loads each. The select relay 12 chooses, and PinMAME already publishes the second
  load at 25-32. A consumer that uses 25-32 needs nothing from 12.
- **Flippers.** Each cabinet button has one coil circuit for its side. Relay 9 leads it to the lower playfield while released and to the
  upper one while energized. PinMAME's 45-48 do not tell the boards apart; combine them with 9.

## The trip to the upper playfield

1. Three targets of one color on the lower playfield challenge that rider, and lamp 1 invites a shot up the hill into the left eject
   hole, 13. With no rider challenged solenoid 16 kicks the ball out again.
2. The motor, 15, runs the carrier. It has one direction; a reversing screw turns that into down and up. One turn closes the lower switch
   **51** twice, then the upper one **63** twice. The ROM counts this order.
3. The magnet, 13, pulls in about a third of a second after the motor starts and takes the ball out of the hole.
4. On the way up the flipper relay 9 pulls in and the lamp relay 22 drops out, so the upper playfield comes alive.
5. After 63 the magnet lets go and the ball falls on to the upper playfield. The post between the flippers comes up.
6. The carrier goes back down and the motor stops at 51. Adjustment 43 can make it wait at the top instead.

When the ball drains it falls back to the lower playfield. In the run the lanes 14-16 did not make the ROM switch back. The center eject
hole, 17, did: the ROM energized 22, released 9 and ran a ball search with 1, 3, 4, 5, 8 and 16.

At power-on the ROM runs the motor for three to five turns to find the switches, and before the first ball until 51 closes once. A
recreation that does not close 51 and 63 in order gets an error and no trip upstairs.

## The upper playfield

- **Flipper post.** Solenoid 5 works like the push button of a pen: one pulse puts the post up, the next lets it down. **50 is closed while
  the post is down.** At power-on the ROM pulses 5 until 50 closes. The post stays up for 12 seconds in the first race and 7 later, by
  the factory setting.
- **Ways to defeat a rider.** Yellow Belly: the gate 53. Blue Beard: the gate 54. Green Machine: the target 56. Red Hot: the cliff
  jump, 52.
- **Cliff jump.** The ball falls into a chute behind the board and drops out at the mouse hole at the lower left. A ball shot into the mouse
  hole takes the end of the same chute and closes 59. Service bulletin SS53 adds a bracket below that exit.
- **Ball popper.** 64 and solenoid 3 throw the ball up the left side. It is also the lock that starts multiball.
- **Freestyle.** A closed area with a smaller ball, eight targets in four colors and a kicker, solenoid 6.
- **Captive ball.** At the top center, in front of 55. In multiball it decides the race for Rank 1.

## The lower playfield

- **Trough.** 9 is the outhole. The balls rest on 10, 11 and 12 from the right to the left; 10 is beside the feeder of solenoid 2. The plunger
  is manual.
- **Laps ramp.** In at the right past 33, round the rear, down the left side past 26 and 35, and along the left ball guide to the
  middle of the right flipper.
- **Ball cannon.** 36 and solenoid 4, near the left return lane. It shoots at the captive ball in front of 37.
- **Center eject hole.** 17 and solenoid 8. It is also the time lock of multiball.
- **Kickback.** 32 fires solenoid 14 while lamp 5 is lit.
- **Jet bumpers.** The machine fires 17, 19 and 21 from the bumpers' own contacts. PinMAME names no switch for them on this game, and the ROM pulses nothing
  after 27-29. Fire them from the switch. The slingshots differ: the ROM pulses 18 and 20 after 30 and 31.

Five balls of full size belong in the machine: three to play with and one captive on each playfield. The small Freestyle ball comes on top.

## Rules a recreation meets

- Three targets of a color below challenge a rider, the matching shot above defeats that rider. The skill shot of the plunger through the lanes
  Super, Cycle and Stunt challenges all four.
- With all four defeated a ball in the popper starts multiball. Then one ball is locked in the center eject hole and the other one has to hit
  the upper captive ball. That makes the player number 1.
- Laps of the ramp raise the value of the lower captive ball: 25,000, 50,000, extra ball.
- The center eject hole lights the kickback.
- The plumb bob warns twice and tilts at the third closure. The playfield tilt, 2, ends the ball at once.

## Flipper contacts

The manual's combined switch table calls 25 and 34 end-of-stroke switches. They are the lane-change contacts at the cabinet buttons; the
end-of-stroke contacts sit on the flipper assemblies, in the coil circuit. PinMAME overwrites both from the cabinet buttons, so drive 84
(left) and 82 (right).

## Lighting

| Solenoid | General illumination |
| --- | --- |
| 10 | lower playfield: thirty-four sockets and the bulb in each jet bumper |
| 11 | upper playfield: eighteen sockets |

Both relays are reversed: energized means dark. The marquee and the coin door have circuits without a relay and are always lit.

Six red domes stand along the ramp and six bulbs on the marquee, one of each for 27 to 32, so the flashers run round the machine. The rest
of the bulbs light inserts: 25 and 26 at the spinners, 27 an arrow, 28 the speedometer, 31 the tachometer, 32 the captive ball's lane. 29
and 30 each have one on the upper playfield.

Lamp 4, Ball In Play, is on the marquee beside the display of player 4.

## Firmware and the prototype

L-1, L-3, the German G-3 and a community change of the target sounds run on the production machine. P-A is the prototype's firmware. Prototype
machines carry other words at some inserts: "Ride Again" for Race Again, "BONUS X" for Prior Race, and laps 1, 2, 4, 8, 10, 20, 30 in place of 1, 2, 3, 4, 5, 10,
20. Two illumination holes of their upper playfield have no bulb and another one has. This record describes the production machine.

## The retained table

It was not played for this record. Its script agrees with the manual and the ROM, apart from two gaps: nothing writes the playfield tilt, 2, or
the mouse hole, 59. No position comes from its objects.
"""


def products(root: Path = ROOT) -> dict[Path, bytes]:
	verify_excerpts(root)
	definition = build(root)
	report = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), SEED: canonical_bytes(definition), KNOWLEDGE: knowledge().encode("utf-8"), REPORT: canonical_bytes(report), REPORT_MD: spatial.report_markdown(report).encode("utf-8")}


def verify_excerpts(root: Path = ROOT) -> None:
	present = {path.name for path in (root / EXCERPTS).iterdir()}
	if present != set(EXCERPT_DIGESTS):
		raise RuntimeError(f"Banzai Run excerpts do not match their pins: {sorted(present ^ set(EXCERPT_DIGESTS))}")
	for name, digest in EXCERPT_DIGESTS.items():
		if sha256(root / EXCERPTS / name) != digest:
			raise RuntimeError(f"Banzai Run reviewed excerpt drifted: {name}")


def refuse_partial(root: Path) -> None:
	if (root / PARTIAL).exists():
		raise RuntimeError(f"Banzai Run also has a partial record: {PARTIAL}")


def check(root: Path = ROOT) -> None:
	refuse_partial(root)
	for path, expected in products(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise RuntimeError(f"Banzai Run deterministic artifact missing or drifted: {path}")


def generate(root: Path = ROOT) -> None:
	refuse_partial(root)
	for path, payload in products(root).items():
		(root / path).parent.mkdir(parents=True, exist_ok=True)
		write_bytes(root / path, payload)


def verify_evidence(root: Path = ROOT) -> None:
	import banzai_run_runtime_evidence as runtime
	from tempfile import TemporaryDirectory
	from render_excerpt_image import DEFAULT_MIN_GLYPH_PIXELS, render
	names = ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT", "PINMAME_VPX_SOURCES_ROOT")
	if any(not os.environ.get(name) for name in names):
		raise RuntimeError("the manuals, review-artifacts and VPX evidence roots must all be configured")
	manuals, review = Path(os.environ[names[0]]), Path(os.environ[names[1]])
	verify_excerpts(root)
	cached = {item.get("relative_path"): item for item in load_json(manuals / "manifest.json")["documents"]}
	for filename, pinned in DOCUMENTS.items():
		relative = f"by-machine/{MACHINE_ID}/{filename}"
		if sha256(manuals / relative) != pinned[0]:
			raise RuntimeError(f"Banzai Run retained document drifted: {filename}")
		if tuple(cached.get(relative, {}).get(key) for key in ("sha256", "acquired_at")) != pinned:
			raise RuntimeError(f"not in the manual cache's manifest, or its record drifted: {filename}")
	with TemporaryDirectory() as temporary:
		rendered = render(manuals / "by-machine" / MACHINE_ID / MANUAL_FILE, 77, Path(temporary) / "crop.webp", GI_CROP, DEFAULT_MIN_GLYPH_PIXELS, 950, 80, rotate=90, color=False)
	if rendered != (GI_DERIVATION, EXCERPT_DIGESTS["general-illumination.webp"]):
		raise RuntimeError("Banzai Run general-illumination crop drifted from the manual's pixels")
	if sha256(review / "vpm-script-libs/s11.vbs") != VPM_S11_SHA256 or sha256(review / "vpm-script-libs/core.vbs") != VPM_CORE_SHA256:
		raise RuntimeError("Banzai Run retained script library drifted")
	spatial.verify_external(root, lambda name: Path(os.environ[name]))
	if canonical_bytes(runtime.build(review)) != (root / RUNTIME).read_bytes():
		raise RuntimeError("Banzai Run compact runtime evidence drifted from the raw runs")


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

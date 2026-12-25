"""Inputs and outputs of Stern 24 (2009).

The names come from the ROM's own switch, coil and lamp tests, the coils chart of the service manual and Stern's partial parts
book. The connector pins of the S.A.M. boards are the same in every game with these boards, so they are taken from
``shrek_devices``; the wire colours are the ones this game's ROM prints.
"""

from __future__ import annotations

from typing import Any

from shrek_devices import CONTROL_CONNECTION, CONTROL_WIRE, DEDICATED_GROUNDS, DEDICATED_WIRES, LAMP_COLUMN, LAMP_ROW, MATRIX_DRIVE, MATRIX_RETURN, aliases, provenance, slug

CORE = "pinmame.core.46e1a01a0f73"
CATALOG = "pinmame.catalog.46e1a01a0f73"
MANUAL = "manual.stern-24-parts.2009"
COIL_CHART = "manual.stern-24-service.coil-chart"
SAM_REFERENCE = "manual.stern-sam-io-reference.2014"
SCRIPT = "vpx.stern-24-2.3.1"
EMBEDDED_SCRIPT = "vpx.stern-24-embedded-2.0.1"
TABLE = "vpx-table.stern-24-2009-local"
ROM = "rom.stern-24.twenty4-150"
IPDB = "ipdb.stern-24.5419"
STERN = "human-review.stern-24-product"
RT_SWITCH = "runtime.stern-24.switch-test-sweep"
RT_COIL = "runtime.stern-24.coil-test-sweep"
RT_LAMP = "runtime.stern-24.lamp-test-sweep"
RT_SUITCASE = "runtime.stern-24.suitcase-motor-test"
RT_LATCH = "runtime.stern-24.suitcase-motor-latches"
RT_PLAY = "runtime.stern-24.gameplay-probe"

# --------------------------------------------------------------------------------------------
# Switch matrix
# --------------------------------------------------------------------------------------------

ROLLOVER = "The undersides of two machines show a microswitch with a wire actuator that comes up through the lane's slot."
STAND_UP = "The undersides of two machines show a stand-up target with a stack (blade) switch on a metal bracket below the playfield."
TROUGH_ROLLER = "One of the trough's three Micro Switches (Roller Actuator, Lite-Force) 180-5119-02 (PDF page 19, item 9), each with a 1N4004 diode."
TROUGH_OPTO = "A beam of the trough's dual opto boards, transmitter 515-0173-00 and receiver 515-0174-00 (PDF page 19, items 12 and 13): the page letters the upper beam SW. 22 and the lower one SW. 21."
LOCK = ("One of the three microswitches 180-5119-02 on the switch bracket 535-0116-00 of the suitcase's bottom assembly 511-5090-00 (PDF page 40). The switches lie one behind the other along the ball guide 535-0112-00 in the order bottom, middle, top. "
        "The retained table's trigger names run the other way: its sw43 sits at the top of the lock, and since version 2.3.1 its script publishes 45 for it and 43 for its sw45, so what reaches the ROM agrees with the ROM's names.")
BUMPER = "Stack (blade) switch with a spoon actuator 180-5015-04 below the bumper (PDF page 22, item 17). The page letters the bumpers TOP, RIGHT and LEFT for SW. 30, 31 and 32, which does not agree with the ROM's LEFT, RIGHT and BOTTOM; the bumpers' places agree with the ROM: 30 is the left one, 31 the right one and 32 the front one."
SLING = "Two stack (blade) switches 180-5054-00 per slingshot (PDF page 23, item 7, \"{side} SW. {n} (Qty. 2)\"), one on each side of the kicker arm. They share this address, and only one of them carries a diode."
DROP = "Slotted opto on the PCB 520-5252-01 of the 1-bank drop target assembly 500-7029-01 (PDF pages 24-25, item 6; the drawing's \"SW. 9\" belongs to another game). The target interrupts the beam while it is down."
HOUSE_DROP = "One of the two slotted optos on the PCB 520-5252-03-A7 of the drop target assembly 500-7029-03 (PDF page 26), a three-target frame with two targets fitted. The target interrupts the beam while it is down."
WIRE_GATE = "Microswitch of the wire gate assembly {part} ({page})."

# number: (label, pulse, roles, switch type, part number, location, ROM switch-test name, note)
SWITCHES: dict[int, tuple[str, bool, tuple[str, ...], str, str, str, str, str]] = {
	1: ("House standup left", True, (), "leaf", "", "In front of the Safe House, left", "HOUSE STANDUP (L.)", STAND_UP),
	2: ("House standup right", True, (), "leaf", "", "In front of the Safe House, right", "HOUSE STANDUP (R.)", STAND_UP),
	3: ("Safe House eject", False, ("ball.position",), "unknown", "", "Eject hole below the Safe House", "SAFE HOUSE EJECT", "The parts book draws neither the eject hole nor its switch."),
	4: ("Cell Phone target", True, (), "leaf", "", "Left side, below playfield", "CELL PHONE TARGET", STAND_UP),
	5: ("CHLOE C target", True, (), "leaf", "", "Left side target row, front end", "(C)HLOE", STAND_UP),
	6: ("CHLOE H target", True, (), "leaf", "", "Left side target row", "C(H)LOE", STAND_UP),
	7: ("CHLOE L target", True, (), "leaf", "", "Left side target row", "CH(L)OE", STAND_UP),
	8: ("CHLOE O target", True, (), "leaf", "", "Left side target row", "CHL(O)E", STAND_UP),
	9: ("CHLOE E target", True, (), "leaf", "", "Left side target row, rear end", "CHLO(E)", STAND_UP),
	10: ("Left-loop spinner", True, (), "unknown", "515-7649-00", "Left loop, above playfield", "L. LOOP SPINNER", "Spinner assembly 515-7649-00 (PDF page 6, item 13); the parts book does not name the type of its switch."),
	11: ("House drop target left", False, ("position.down",), "opto", "520-5252-03-A7", "Drop target bank in front of the Safe House", "HOUSE DROP TARG. (L.)", HOUSE_DROP),
	13: ("House drop target right", False, ("position.down",), "opto", "520-5252-03-A7", "Drop target bank in front of the Safe House", "HOUSE DROP TARG. (R.)", HOUSE_DROP),
	14: ("Left ramp made", False, (), "microswitch", "515-6490-04-A7", "Left ramp, above playfield", "LEFT RAMP MADE", WIRE_GATE.format(part="515-6490-04-A7", page="PDF page 48, item 5 \"GATE ASSEMBLY W/ CABLE, 24\" of the left ramp assembly 500-7100-00; PDF page 6, item 6, prints 535-6490-04-A") + " A ball that has climbed the left ramp swings the gate; no control gate is involved."),
	15: ("Tournament Start", False, ("cabinet.tournament-start",), "button", "180-5174-00", "Cabinet front, yellow square tournament button 500-6587-06-TL", "TOURNAMENT START", "Microswitch of the tournament button (PDF page 4, item 4T), lit by lamp 2. The retained table's script pulses this address when the trough releases a ball; that is a shortcut of the script, and no trough switch belongs to it."),
	16: ("Start button", False, ("cabinet.start",), "button", "180-5174-00", "Cabinet front, green round start button 500-6388-44-TL", "START BUTTON", "Microswitch of the start button (PDF page 4, item 3S), lit by lamp 1."),
	18: ("Trough 4 left", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough assembly 500-6318-24-ND, below playfield", "TROUGH #4 (L)", TROUGH_ROLLER),
	19: ("Trough 3", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough assembly 500-6318-24-ND, below playfield", "TROUGH #3", TROUGH_ROLLER),
	20: ("Trough 2", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough assembly 500-6318-24-ND, below playfield", "TROUGH #2", TROUGH_ROLLER),
	21: ("Trough 1 right", False, ("ball.position",), "opto", "515-0173-00 / 515-0174-00", "4-ball trough assembly 500-6318-24-ND, at the up-kicker", "TROUGH #1 (R)", TROUGH_OPTO + " A ball resting on the up-kicker interrupts the lower beam."),
	22: ("Trough jam", False, ("ball.position",), "opto", "515-0173-00 / 515-0174-00", "4-ball trough assembly 500-6318-24-ND, above the up-kicker", "TROUGH JAM", TROUGH_OPTO + " A second ball lying on top of the one at the up-kicker interrupts the upper beam."),
	23: ("Shooter lane", False, ("ball.position",), "microswitch", "180-5157-00", "Shooter lane switch assembly 500-6096-00", "SHOOTER LANE", "Microswitch with a wire actuator (PDF page 18, item 10, \"SW. 23\")."),
	24: ("Left outlane", False, (), "microswitch", "", "Left outlane, below playfield", "LEFT OUTLANE", ROLLOVER),
	25: ("Left return lane", False, (), "microswitch", "", "Left return lane, below playfield", "LEFT RETURN LANE", ROLLOVER),
	26: ("Left slingshot", True, (), "leaf", "180-5054-00", "Left slingshot assembly 500-5849-00-ND", "LEFT SLINGSHOT", SLING.format(side="LEFT", n=26)),
	27: ("Right slingshot", True, (), "leaf", "180-5054-00", "Right slingshot assembly 500-5849-00-ND", "RIGHT SLINGSHOT", SLING.format(side="RIGHT", n=27)),
	28: ("Right return lane", False, (), "microswitch", "", "Right return lane, below playfield", "RIGHT RETURN LANE", ROLLOVER),
	29: ("Right outlane", False, (), "microswitch", "", "Right outlane, below playfield", "RIGHT OUTLANE", ROLLOVER),
	30: ("Left pop bumper", True, (), "leaf", "180-5015-04", "Left pop bumper, below playfield", "LEFT POP BUMPER", BUMPER),
	31: ("Right pop bumper", True, (), "leaf", "180-5015-04", "Right pop bumper, below playfield", "RIGHT POP BUMPER", BUMPER),
	32: ("Bottom pop bumper", True, (), "leaf", "180-5015-04", "Bottom pop bumper, below playfield", "BOTTOM POP BUMPER", BUMPER),
	33: ("MOLE two-bank left target", True, (), "leaf", "", "Behind the right ramp's entrance, left", "MOLE 2-BANK (L)", STAND_UP),
	34: ("MOLE two-bank right target", True, (), "leaf", "", "Behind the right ramp's entrance, right", "MOLE 2-BANK (R)", STAND_UP),
	39: ("Right three-bank bottom target", True, (), "leaf", "", "Right side, below playfield", "R. 3-BANK (BOT)", STAND_UP),
	40: ("Right three-bank middle target", True, (), "leaf", "", "Right side, below playfield", "R. 3-BANK (MID)", STAND_UP),
	41: ("Right three-bank top target", True, (), "leaf", "", "Right side, below playfield", "R. 3-BANK (TOP)", STAND_UP),
	43: ("Suitcase lock bottom", False, ("ball.position",), "microswitch", "180-5119-02", "Suitcase bottom assembly 511-5090-00", "SUITCASE LOCK (BOT.)", LOCK),
	44: ("Suitcase lock middle", False, ("ball.position",), "microswitch", "180-5119-02", "Suitcase bottom assembly 511-5090-00", "SUITCASE LOCK (MID.)", LOCK),
	45: ("Suitcase lock top", False, ("ball.position",), "microswitch", "180-5119-02", "Suitcase bottom assembly 511-5090-00", "SUITCASE LOCK (TOP)", LOCK),
	46: ("Left orbit", False, (), "microswitch", "", "Left orbit, below playfield", "LEFT ORBIT", ROLLOVER),
	48: ("Suitcase home", False, ("position.home",), "microswitch", "180-5119-02", "Suitcase stepper motor assembly, at the motor's cam", "SUITCASE HOME", "Microswitch worked by the cam on the stepper motor's shaft (PDF page 43). It is closed while the suitcase is closed: the ROM's Suitcase Motor Test prints DEVICE IS CLOSED when it closes at the end of a closing movement."),
	54: ("Right orbit", True, (), "microswitch", "535-6556-03-A", "Right orbit, wire gate above playfield", "RIGHT ORBIT", WIRE_GATE.format(part="535-6556-03-A", page="PDF page 6, item 14")),
	55: ("Left top lane", False, (), "microswitch", "", "Top lanes, left", "LEFT TOP LANE", ROLLOVER),
	56: ("Center top lane", False, (), "microswitch", "", "Top lanes, middle", "CENTER TOP LANE", ROLLOVER + " V1.3 and V1.4 name it MIDDLE TOP LANE."),
	57: ("Right top lane", False, (), "microswitch", "", "Top lanes, right", "RIGHT TOP LANE", ROLLOVER),
	58: ("Right ramp entrance", True, (), "microswitch", "515-6556-01", "Right ramp entrance, above playfield", "R. RAMP ENTRANCE", WIRE_GATE.format(part="515-6556-01", page="PDF page 50, item 2 of the right ramp assembly 500-7101-00; PDF page 6, item 12")),
	60: ("Single drop target left", False, ("position.down",), "opto", "520-5252-01", "Left 1-bank drop target, below playfield", "DROP TARGET (L.)", DROP),
	61: ("Single drop target right", False, ("position.down",), "opto", "520-5252-01", "Right 1-bank drop target, below playfield", "DROP TARGET (R.)", DROP),
	62: ("Sniper target", True, (), "leaf", "", "Behind the Sniper House's door", "SNIPER TARGET", STAND_UP),
}
# The published ids keep the names they were first given.
SWITCH_ID_LABELS = {14: "Left control gate"}
PROBE_SWITCHES = {*SWITCHES} - {15, 22, 24, 25, 28, 29}
SCRIPT_UNBOUND_SWITCHES = {16}
SLINGSHOTS = {26, 27}
INITIAL_ACTIVE = {18, 19, 20, 21, 48}
ROM_UNUSED_SWITCH_NAME = "SWITCH #{n}"


def switch_id(number: int) -> str:
	label = SWITCH_ID_LABELS.get(number) or (SWITCHES[number][0] if number in SWITCHES else f"Unused matrix switch {number}")
	return f"switch.{number}-{slug(label)}"


def matrix_wires(number: int) -> tuple[str, str]:
	drive, column = divmod(number - 1, 16)
	return MATRIX_DRIVE[drive][1], MATRIX_RETURN[column][1]


def matrix_switch(number: int) -> dict[str, Any]:
	spec = SWITCHES.get(number)
	drive, column = divmod(number - 1, 16)
	transistor, drive_wire, drive_pin = MATRIX_DRIVE[drive]
	component, return_wire, return_pin = MATRIX_RETURN[column]
	name = spec[6] if spec else ROM_UNUSED_SWITCH_NAME.format(n=number)
	sources = [RT_SWITCH, CORE, SAM_REFERENCE]
	physical: dict[str, Any] = {"switch_type": spec[3] if spec else "unknown"}
	if spec:
		if any(page in spec[7] or page in spec[4] for page in ("PDF page", "180-")) or number == 3:
			sources.append(MANUAL)
		if "undersides" in spec[7]:
			sources.append("photos.stern-24.2026-12-25")
		if number not in SCRIPT_UNBOUND_SWITCHES:
			sources.append(SCRIPT)
		if number in PROBE_SWITCHES:
			sources.append(RT_PLAY)
		if number == 48:
			sources.extend((RT_SUITCASE, RT_LATCH))
		if spec[4]:
			physical["part_number"] = spec[4]
		physical["location"] = spec[5]
		if number in SLINGSHOTS:
			physical["quantity"] = 2
		physical["notes"] = (f"The ROM's switch test prints \"{name}\" with the wire colours {drive_wire} / {return_wire}. {spec[7]} "
		                     "normally_closed is false: the public bit is active-high (pinned PinMAME's samswitch_r complements the matrix word on its way to the CPU's active-low port, and the ROM reads a held public 1 as the closed switch).")
	else:
		physical["notes"] = f"The ROM's switch test prints only its generic name \"{name}\", and neither the parts book nor the retained script has a switch here."
		sources.append(MANUAL)
	result: dict[str, Any] = {
		"id": switch_id(number), "label": spec[0] if spec else f"Unused matrix switch {number}", "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases("pinmame.switch", number, str(number)),
		"normally_closed": False, "pulse": spec[1] if spec else False, "availability": "used" if spec else "unused", "physical": physical,
		"wiring": {"board": "CPU/Sound board switch matrix", "driver_transistor": transistor, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "return_component": component},
		"provenance": provenance(*sources),
	}
	if spec and spec[2]:
		result["roles"] = list(spec[2])
	if number in INITIAL_ACTIVE:
		result["initial_active"] = True
	return result


# --------------------------------------------------------------------------------------------
# Dedicated switches and DIP switch
# --------------------------------------------------------------------------------------------

BUTTON_BRACKET = "Coin door service-button bracket 535-6860-04"
BRACKET_NOTE = "One of the four push-button switches on the coin door's bracket 535-6860-04 (PDF page 5, item 20: one black 180-5192-00, two red 180-5192-02 and one 180-5192-04). The S.A.M. service menu is worked with these four buttons."
EXTRA_COIN = "The US coin door of the parts book has two coin switches; this input serves doors with more coin slots."
GENERIC = "The ROM prints only a generic name for this bit, and the parts book lists no switch for it."
EOS = "Power (EOS / End-of-Stroke) Switch 180-5149-00 ({page}, item 3, \"DEDICATED SW. {address}\"). normally_closed is true: this Stern part is the flipper's normally closed power contact, which the crank opens at the end of the stroke. PinMAME synthesizes this public bit, so it rests at 0 whatever the contact does."
NO_UPPER = "No upper flipper is fitted: the parts book lists no double-stack flipper switch (PDF page 4, item 6D, quantity 0) and this game's coil chart has two flipper coils."

# D-number: (public address, label, label of the published id, switch type, availability, part number, location, role, note)
DEDICATED: dict[int, tuple[int, str, str, str, str, str, str, str, str]] = {
	1: (65, "Left coin slot", "Left coin chute", "button", "used", "180-5024-01", "Coin door", "cabinet.coin.left", "Coin Door Switch (PDF page 5, item 19, quantity 2)."),
	2: (66, "Center coin slot / bill validator", "Center coin chute", "button", "used", "", "Coin door", "cabinet.coin.center", "The US coin door is a two-slot door with a place for a bill validator (PDF page 5, items 17 and 32)."),
	3: (67, "Right coin slot", "Right coin chute", "button", "used", "180-5024-01", "Coin door", "cabinet.coin.right", "Coin Door Switch (PDF page 5, item 19, quantity 2)."),
	4: (68, "Fourth coin slot", "Unused fourth coin chute", "button", "optional", "", "Coin door (if used)", "cabinet.coin.fourth", EXTRA_COIN),
	5: (69, "Fifth coin slot", "Optional fifth coin chute", "button", "optional", "", "Coin door (if used)", "cabinet.coin.fifth", EXTRA_COIN),
	6: (70, "Unused dedicated switch D6", "", "unknown", "unused", "", "", "", GENERIC),
	7: (71, "Unused dedicated switch D7", "Unused Home switch", "unknown", "unused", "", "", "", GENERIC),
	8: (72, "Unused dedicated switch D8", "Unused Away switch", "unknown", "unused", "", "", "", GENERIC),
	9: (84, "Left flipper button", "", "button", "used", "180-5160-01", "Cabinet side, left", "flipper.lower.left.button", "Flipper Switch Single Assembly 500-6889-01 (PDF page 4, item 6S). The retained gameplay probe shows the ROM firing Q15 while public 84 is held."),
	10: (83, "Left flipper end-of-stroke", "", "leaf", "used", "180-5149-00", "Left flipper assembly 500-6543-15-ND", "flipper.lower.left.eos", EOS.format(page="PDF page 20", address="D-10")),
	11: (82, "Right flipper button", "", "button", "used", "180-5160-01", "Cabinet side, right", "flipper.lower.right.button", "Flipper Switch Single Assembly 500-6889-01 (PDF page 4, item 6S). The retained gameplay probe shows the ROM firing Q16 while public 82 is held."),
	12: (81, "Right flipper end-of-stroke", "", "leaf", "used", "180-5149-00", "Right flipper assembly 500-6543-05-ND", "flipper.lower.right.eos", EOS.format(page="PDF page 21", address="D-12")),
	13: (88, "Unused dedicated switch D13", "", "unknown", "unused", "", "", "", NO_UPPER),
	14: (87, "Unused dedicated switch D14", "", "unknown", "unused", "", "", "", NO_UPPER),
	15: (86, "Unused dedicated switch D15", "", "unknown", "unused", "", "", "", NO_UPPER),
	16: (85, "Unused dedicated switch D16", "", "unknown", "unused", "", "", "", NO_UPPER),
	17: (-7, "Pendulum tilt", "", "tilt", "used", "", "Cabinet, plumb-bob tilt", "cabinet.tilt", "Plumb-bob tilt (PDF page 5, item 25): bracket 535-5221-00, contact wire form 535-7563-01, hanger wire 535-5319-02 and weight 535-5029-00. The contact closes when the bob touches the wire."),
	18: (-6, "Slam tilt", "", "tilt", "optional", "", "Coin door (if fitted)", "cabinet.slam-tilt", "The parts book lists no slam-tilt switch. normally_closed is false: the retained gameplay probe holds public -6 at 0 through a whole game without a slam tilt, so the ROM reads an open contact as rest."),
	19: (-5, "Ticket notch", "Optional ticket notch", "unknown", "optional", "", "Ticket dispenser (if fitted)", "service.ticket", "The parts book lists no ticket dispenser."),
	20: (-4, "Unused dedicated switch D20", "", "unknown", "unused", "", "", "", GENERIC),
	21: (-3, "Coin-door Back button", "", "button", "used", "", BUTTON_BRACKET, "service.back", BRACKET_NOTE),
	22: (-2, "Coin-door Minus button", "", "button", "used", "180-5192-02", BUTTON_BRACKET, "service.down", BRACKET_NOTE + " In the ROM's Suitcase Motor Test it closes the suitcase."),
	23: (-1, "Coin-door Plus button", "", "button", "used", "180-5192-02", BUTTON_BRACKET, "service.up", BRACKET_NOTE + " In the ROM's Suitcase Motor Test it opens the suitcase."),
	24: (0, "Coin-door Select button", "", "button", "used", "", BUTTON_BRACKET, "service.enter", BRACKET_NOTE),
}
# What the ROM's switch test printed while the public address was held: (name, LAST SW line, wire colours).
DEDICATED_ROM_TEXT: dict[int, tuple[str, str, str]] = {
	65: ("LEFT COIN SLOT", "D-1", "PNK-BRN / BLK"), 66: ("CENTER COIN SLOT", "D-2", "PNK-RED / BLK"), 67: ("RIGHT COIN SLOT", "D-3", "PNK-ORG / BLK"), 68: ("FOURTH COIN SLOT", "D-4", "PNK-YEL / BLK"),
	69: ("FIFTH COIN SLOT", "D-5", "PNK-GRN / BLK"), 70: ("DEDICATED SW. #6", "D-6", "PNK-BLU / BLK"), 71: ("DEDICATED SW. #7", "D-7", "PNK-VIO / BLK"), 72: ("DEDICATED SW. #8", "D-8", "PNK-GRY / BLK"),
	81: ("RIGHT FLIPPER E.O.S.", "D-12", "GRY-YEL / BLK"), 82: ("RIGHT FLIPPER E.O.S.", "D-12", "GRY-YEL / BLK"), 83: ("LEFT FLIPPER E.O.S.", "D-10", "GRY-RED / BLK"), 84: ("LEFT FLIPPER E.O.S.", "D-10", "GRY-RED / BLK"),
	85: ("DEDICATED SW. #16", "D-16", "GRY-BLK / BLK"), 86: ("DEDICATED SW. #16", "D-16", "GRY-BLK / BLK"), 87: ("DEDICATED SW. #14", "D-14", "GRY-BLU / BLK"), 88: ("DEDICATED SW. #14", "D-14", "GRY-BLU / BLK"),
	-7: ("TILT PENDULUM", "D-17", "LGN-BRN / BLK"), -6: ("SLAM TILT", "D-18", "LGN-RED / BLK"), -5: ("TICKET NOTCH", "D-19", "LGN-ORG / BLK"), -4: ("DEDICATED SW. #20", "D-20", "LGN-YEL / BLK"),
}
# Button bits whose test frame shows the other bit of their pair (samswitch_r copies the button into the EOS bit).
BUTTON_SHOWS_EOS = {84: 83, 82: 81, 88: 87, 86: 85}
PROBE_DEDICATED = {1, 9, 11, 18}


def dedicated_id(number: int) -> str:
	return f"switch.d{number}-{slug(DEDICATED[number][2] or DEDICATED[number][1])}"


def dedicated_switch(number: int) -> dict[str, Any]:
	device, label, _, kind, availability, part, location, role, note = DEDICATED[number]
	component, wire, pin = DEDICATED_WIRES[number - 1]
	ground, ground_pin = DEDICATED_GROUNDS[number - 1]
	sources = [MANUAL, CORE, SAM_REFERENCE]
	notes = []
	if device in DEDICATED_ROM_TEXT:
		name, last, wires = DEDICATED_ROM_TEXT[device]
		sources.append(RT_SWITCH)
		notes.append(f"The ROM's switch test prints \"{name}\" / LAST SW. {last} with the wire colours {wires} while public {device} is held"
		             + (f": pinned PinMAME's samswitch_r copies this button bit into the bit of public {BUTTON_SHOWS_EOS[device]} as the CPU reads the dedicated word, so the test never names the button itself." if device in BUTTON_SHOWS_EOS else "."))
	if number in PROBE_DEDICATED:
		sources.append(RT_PLAY)
	if number in {22, 23}:
		sources.append(RT_SUITCASE)
	notes.append(note)
	if number == 1:
		notes.append("The retained gameplay probe shows the ROM pulsing public solenoid 24 (the optional coin meter) as coins are counted here.")
	physical: dict[str, Any] = {"switch_type": kind}
	if part:
		physical["part_number"] = part
	if location:
		physical["location"] = location
	physical["notes"] = " ".join(notes)
	result: dict[str, Any] = {
		"id": dedicated_id(number), "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": device}, "aliases": aliases("pinmame.switch", device, f"D-{number}"),
		"normally_closed": number in {10, 12}, "pulse": number in {1, 2, 3, 4, 5, 19}, "availability": availability, "physical": physical,
		"wiring": {"board": "CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": pin, "return_wire": ground, "return_connection": ground_pin, "return_component": component},
		"provenance": provenance(*sources),
	}
	if role:
		result["roles"] = [role]
	return result


def dip_switch(number: int) -> dict[str, Any]:
	return {
		"id": f"switch.dip-{number}", "label": f"CPU/Sound board DIP switch {number}", "kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number}, "aliases": aliases("pinmame.dip", number, f"D-{24 + number}"),
		"availability": "used", "physical": {"switch_type": "dip", "location": "CPU/Sound board", "notes": f"Position {number} of the CPU/Sound board's eight-position DIP switch, which the ROM reads as D-{24 + number}."},
		"provenance": provenance(SAM_REFERENCE, CORE),
	}


def inputs() -> list[dict[str, Any]]:
	return [*(matrix_switch(number) for number in range(1, 65)), *(dedicated_switch(number) for number in range(1, 25)), *(dip_switch(number) for number in range(1, 9))]


# --------------------------------------------------------------------------------------------
# Coils, motor windings and flash lamps
# --------------------------------------------------------------------------------------------

STEPPER = ("Winding {phase} of the suitcase's stepper motor 511-5072-00: the coils chart calls Q21, Q23, Q25 and Q30 STEPPER MOTOR A, B, C and D, and the ROM's coil table names this one STEPPER MOTOR: {colour}. The motor is not in the ROM's Single Coil Test, which skips the four numbers; it has its own Suitcase Motor Test. "
           "The outputs the ROM writes there step the motor two windings at a time, 10 ms a step, in the order Q21+Q30, Q23+Q30, Q23+Q25, Q21+Q25 and round again, always in this direction. "
           "PinMAME's public state of the four outputs is smoothed, so it shows only that the motor runs: all four read on from the start of a movement to its end.")
LAMP_89 = "#89 bulb (165-5000-89)"

# address: (label, kind, availability, ROM name, ROM supply colour, ROM drive colour, part or bulb, quantity, chart name, note)
COILS: dict[int, tuple[str, str, str, str, str, str, str, int, str, str]] = {
	1: ("Trough up-kicker", "coil", "used", "TROUGH UP-KICKER", "YEL-VIO", "BRN-BLK", "26-1200 (090-5044-ND)", 1, "TROUGH UP-KICKER", "Lifts the ball at the up-kicker (switch 21) out of the 4-ball trough 500-6318-24-ND into the shooter lane."),
	2: ("Auto launch", "coil", "used", "AUTO LAUNCH", "YEL-VIO", "BRN-RED", "24-940 (090-5036-ND)", 1, "AUTO LAUNCH", "Autoplunger coil assembly 500-6092-02-ND (PDF page 18) that fires the ball from the shooter lane."),
	3: ("Safe House eject", "coil", "used", "SAFE HOUSE EJECT", "YEL-VIO", "BRN-ORG", "27-1500 (090-5004-ND)", 1, "SAFE HOUSE EJECT", "Kicks the ball out of the eject hole of switch 3. The chart prints the part number as 511-5004-ND; 27-1500 is 090-5004-ND."),
	4: ("Single drop target left reset", "coil", "used", "1-BANK DROP TARGET (L)", "YEL-VIO", "BRN-YEL", "25-1240 (090-5034-ND)", 1, "L. TERRORIST DROP UP", "Raises the left single drop target of switch 60 (assembly 500-7029-01)."),
	5: ("Single drop target right reset", "coil", "used", "1-BANK DROP TARGET (R)", "YEL-VIO", "BRN-GRN", "25-1240 (090-5034-ND)", 1, "R. TERRORIST DROP UP", "Raises the right single drop target of switch 61 (assembly 500-7029-01). The chart prints the part number as 090-5004-ND; the drop target page has 25-1240 090-5034-ND for Q4 and Q5."),
	6: ("Left control gate", "coil", "used", "LEFT CONTROL GATE", "YEL-VIO", "BRN-BLU", "32-1250 (090-5060-01-ND)", 1, "LEFT CONTROL GATE", "Mini-coil of the electric gate 511-5096-00 \"LEFT\", which hangs on the back panel over the left end of the orbit (PDF page 35). The coil's pull opens the hinged gate against its rest position. The retained gameplay probe shows the ROM firing it when the right orbit switch 54 closes."),
	7: ("Right control gate", "coil", "used", "RIGHT CONTROL GATE", "YEL-VIO", "BRN-VIO", "32-1250 (090-5060-01-ND)", 1, "RIGHT CONTROL GATE", "Mini-coil of the electric gate 511-5096-01 \"RIGHT\", which hangs on the back panel over the right end of the orbit (PDF page 35). The retained gameplay probe shows the ROM firing it when the left orbit switch 46 closes."),
	8: ("Optional shaker motor", "motor", "optional", "SHAKER MOTOR (OPTIONAL)", "RED-WHT", "BRN-GRY", "Shaker motor kit 502-5027-00", 1, "SHAKER MOTOR (OPTIONAL)", "Optional kit in the cabinet; firmware V1.44 added the code for it. The retained gameplay probe shows the ROM running it with the big awards, whether a kit is fitted or not. The chart prints 50VDC for it; the same feed RED-WHT at J17-P7 is 16 VAC on the wiring diagram of a later game with this board."),
	9: ("Left pop bumper", "coil", "used", "LEFT POP BUMPER", "YEL-VIO", "BLU-BRN", "26-1200 (090-5044-ND)", 1, "LEFT POP BUMPER", "Fired when switch 30 closes."),
	10: ("Right pop bumper", "coil", "used", "RIGHT POP BUMPER", "YEL-VIO", "BLU-RED", "26-1200 (090-5044-ND)", 1, "RIGHT POP BUMPER", "Fired when switch 31 closes."),
	11: ("Bottom pop bumper", "coil", "used", "BOTTOM POP BUMPER", "YEL-VIO", "BLU-ORG", "26-1200 (090-5044-ND)", 1, "BOTTOM POP BUMPER", "Fired when switch 32 closes."),
	12: ("Safe House mechanism", "coil", "used", "SAFE HOUSE", "YEL-VIO", "BLU-YEL", "27-1400 (090-5073-ND)", 1, "SAFE HOUSE", "Coil of the assembly 511-5099-00 that throws the Safe House open (PDF pages 36 and 39)."),
	13: ("House two-bank reset", "coil", "used", "2-BANK DROP TARGET", "YEL-VIO", "BLU-GRN", "25-1240 (090-5034-ND)", 1, "SAFE HOUSE DROP TARGET BANK", "Raises the two drop targets in front of the Safe House (assembly 500-7029-03)."),
	14: ("Sniper mechanism", "coil", "used", "SNIPER", "YEL-VIO", "BLU-BLK", "27-1400 (090-5073-00)", 1, "SNIPER MECH", "Coil of the Sniper House's door (PDF pages 44-46). The retained gameplay probe shows the ROM switching it on at the first hit of the sniper target 62 and off at the second, which starts Sniper Multiball."),
	15: ("Left flipper", "coil", "used", "LEFT FLIPPER", "GRY-YEL", "ORG-GRY", "23-900 (090-5020-30)", 1, "LEFT FLIPPER (50v RED/YEL)", "Left flipper assembly 500-6543-15-ND (PDF page 20)."),
	16: ("Right flipper", "coil", "used", "RIGHT FLIPPER", "BLU-YEL", "ORG-VIO", "23-900 (090-5020-30)", 1, "RIGHT FLIPPER (50v RED/YEL)", "Right flipper assembly 500-6543-05-ND (PDF page 21)."),
	17: ("Left slingshot", "coil", "used", "LEFT SLINGSHOT", "BRN", "VIO-BRN", "23-800 (090-5001-ND)", 1, "LEFT SLINGSHOT", "Slingshot assembly 500-5849-00-ND (PDF page 23), fired when switch 26 closes."),
	18: ("Right slingshot", "coil", "used", "RIGHT SLINGSHOT", "BRN", "VIO-RED", "23-800 (090-5001-ND)", 1, "RIGHT SLINGSHOT", "Slingshot assembly 500-5849-00-ND (PDF page 23), fired when switch 27 closes."),
	19: ("Safe House flash x3", "flasher", "used", "FLASH: SAFE HOUSE (X3)", "ORG", "VIO-ORG", LAMP_89, 3, "FLASH: SAFE HOUSE (X3)", "Three lamps on the Safe House assembly 500-7113-00 (PDF page 36): two sockets with #89 bulbs behind amber covers 550-5031-03 on its sides and the flasher assembly 511-5098-00 with the clear cover."),
	20: ("Sniper flash x2", "flasher", "used", "FLASH: SNIPER (X2)", "ORG", "VIO-YEL", LAMP_89, 2, "FLASH: GUN MAN (X2)", "Two lamps: one socket in the playfield behind the Sniper House and one flash-lamp socket 519-5101-00-HFA in the back panel (PDF page 52). The ROM prints the drive wire as VIO-YEL and the chart as VIO-WHT; the wiring follows the chart."),
	21: ("Suitcase stepper drive Q21", "motor", "used", "", "", "", "Stepper motor 511-5072-00", 1, "STEPPER MOTOR A", STEPPER.format(phase="A", colour="BLACK")),
	22: ("Left ramp up-post", "coil", "used", "LEFT RAMP UP-POST", "BRN", "VIO-BLU", "24-940 (090-5036-ND)", 1, "LEFT RAMP POST", "Up-post assembly 500-7094-02 (PDF page 27): the energized coil raises the post in front of the left ramp, and a spring returns it."),
	23: ("Suitcase stepper drive Q23", "motor", "used", "", "", "", "Stepper motor 511-5072-00", 1, "STEPPER MOTOR B", STEPPER.format(phase="B", colour="RED")),
	24: ("Optional 5 V controlled device", "coil", "optional", "OPTIONAL COIL", "RED", "VIO-GRY", "Opt. 5 V", 1, "OPTIONAL (e.g. COIN METER)", "Place for an optional coin meter in the cabinet, which the ROM pulses for the coins it counts; the parts book offers a meter as an option (PDF page 5, item 37) and fits none."),
	25: ("Suitcase stepper drive Q25", "motor", "used", "", "", "", "Stepper motor 511-5072-00", 1, "STEPPER MOTOR C", STEPPER.format(phase="C", colour="BLUE")),
	26: ("Pop bumper flash x3", "flasher", "used", "FLASH: POP BUMPER (X3)", "ORG", "BLK-RED", LAMP_89, 3, "FLASH: POP BUMPER (3)", "Three sockets under the playfield: one to the left of the bumpers and two in the long slot between them. The retained gameplay probe shows the ROM flashing them with every bumper hit."),
	27: ("Right-side flash", "flasher", "used", "FLASH: RIGHT SIDE", "ORG", "BLK-ORG", LAMP_89, 1, "FLASH: RIGHT SIDE", "One lamp under the red cover 550-5031-02 on the ball guide 511-5085-00 of the right lane (PDF page 30)."),
	28: ("Suitcase lock and release post", "coil", "used", "SUITCASE LOCKUP", "ORG", "BLK-YEL", "27-950 (090-5046-01-ND)", 1, "SUITECASE LOCKUP", "Mini-coil of the suitcase's bottom assembly 511-5090-00 (PDF page 40), which releases the locked balls. The chart prints BROWN for its supply and the #89 bulb of its neighbours for its coil; the ROM prints ORG. The part follows the assembly page. Pinned PinMAME types the output as a #89 bulb, so its public state fades like a lamp's."),
	29: ("Sniper up-post", "coil", "used", "SNIPER UP-POST", "BRN", "BLK-GRN", "24-940 (090-5036-ND)", 1, "SNIPER UP POST", "Up-post assembly 500-7094-02 (PDF page 27) in front of the Sniper House. The chart prints the #89 bulb of its neighbours for its coil; the part follows the assembly page. Pinned PinMAME types the output as a #89 bulb, so its public state fades like a lamp's."),
	30: ("Suitcase stepper drive Q30", "motor", "used", "", "", "", "Stepper motor 511-5072-00", 1, "STEPPER MOTOR D", STEPPER.format(phase="D", colour="GREEN")),
	31: ("Slingshot flash x2", "flasher", "used", "FLASH: SLINGSHOT (X2)", "ORG", "BLK-VIO", LAMP_89, 2, "FLASH: SLINGSHOT (X2)", "Two lamps under the amber covers 550-5031-03 on the slingshots' plastics (PDF pages 28 and 29)."),
	32: ("Left-spinner flash x3", "flasher", "used", "FLASH: LEFT SPINNER (X3)", "ORG", "BLK-GRY", LAMP_89, 3, "FLASH: LEFT SPINNER (X3)", "Three lamps: two sockets in the playfield beside the left loop and one under the red cover 550-5031-02 on the left ramp (PDF page 48, items 11 and 12)."),
}
OUTPUT_ID_LABELS = {12: "Safe House facade", 14: "Sniper facade"}
STEPPERS = (21, 23, 25, 30)
FLASHERS = frozenset(address for address, spec in COILS.items() if spec[1] == "flasher")
SCRIPT_COILS = {1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15, 16, 19, 20, 22, 26, 27, 28, 29, 31, 32}
PLAY_COILS = {1, 2, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32}
# The numbers the ROM's Single Coil Test steps through before it wraps to #1.
COIL_SEQUENCE = [address for address in COILS if address not in STEPPERS]
SUPPLY = {
	"YEL-VIO": ("J10-P9/10", 50), "VIO-YEL": ("J10-P8", 50), "BROWN": ("J7-P1", 20), "ORG-BLU": ("J6-P10", 20), "GRY-RED": ("J16-P3", 12), "RED": ("J16-P4>8", 5),
}
SUPPLY_WIRE = {3: "VIO-YEL", **dict.fromkeys((17, 18, 22, 28, 29), "BROWN"), **dict.fromkeys(FLASHERS, "ORG-BLU"), **dict.fromkeys(STEPPERS, "GRY-RED"), 24: "RED"}
# Where the chart prints another connector for a supply than for the other loads on the same wire.
SUPPLY_NOTES = {
	3: "The ROM prints YEL-VIO for the supply; the chart gives this coil its own feed, VIO-YEL at J10-P8.",
	6: "The chart prints J7-P1 for the supply, which carries 20 V on the BROWN wire; the other coils on YEL-VIO are fed from J10-P9/10, and so is this one in the wiring.",
	14: "The chart prints J10-P6/7 for the supply, the pins of the flippers' feed, and J10-P9/10 for every other coil on YEL-VIO.",
	22: "The chart prints J6-P10 for the BROWN supply here and J7-P1 for the slingshots; the wiring gives BROWN the one connector J7-P1.",
	25: "The chart prints J6-P3 for the supply, the drive pin of Q27, and J16-P3 for the motor's other windings.",
	26: "The chart prints J7-P1 for the supply, the BROWN wire's connector, and J6-P10 for most flash lamps.",
	28: "The chart prints BROWN at J7-P1.",
	29: "The chart prints J6-P10 for the BROWN supply here and J7-P1 for the slingshots; the wiring gives BROWN the one connector J7-P1.",
	31: "The chart prints J16-P3 for the supply, the stepper motor's connector, and J6-P10 for most flash lamps.",
}


def output_id(address: int) -> str:
	return f"device.{address}-{slug(OUTPUT_ID_LABELS.get(address) or COILS[address][0])}"


def coil_wiring(address: int) -> dict[str, Any]:
	wiring: dict[str, Any] = {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", "control_wire": CONTROL_WIRE[address - 1], "control_connection": CONTROL_CONNECTION[address - 1]}
	if address == 8:
		wiring.update({"power_wire": "RED-WHT", "power_connection": "J17-P7"})
	elif address in {15, 16}:
		colour = "GRY-YEL" if address == 15 else "BLU-YEL"
		wiring.update({"power_wire": f"{colour} via 3 A fuse from RED-YEL", "power_connection": "J10-P6/7", "nominal_voltage_v": 50, "voltage_type": "dc"})
	else:
		wire = SUPPLY_WIRE.get(address, "YEL-VIO")
		pin, volts = SUPPLY[wire]
		wiring.update({"power_wire": wire, "power_connection": pin, "nominal_voltage_v": volts, "voltage_type": "dc"})
	return wiring


OUTPUT_ROLES = {("pinmame.output.solenoid", 24): "cabinet.coin-meter", ("pinmame.output.lamp", 1): "cabinet.start", ("pinmame.output.lamp", 2): "cabinet.tournament"}


def make_output(address: int, label: str, kind: str, availability: str, sources: tuple[str, ...], stable_id: str, group: str = "pinmame.output.solenoid", manual_address: str | None = None, physical: dict[str, Any] | None = None, wiring: dict[str, Any] | None = None) -> dict[str, Any]:
	namespace = {"pinmame.output.lamp": "pinmame.lamp", "pinmame.output.gi": "pinmame.gi"}.get(group, "pinmame.solenoid")
	result: dict[str, Any] = {"id": stable_id, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(namespace, address, manual_address), "availability": availability, "provenance": provenance(*sources)}
	if (group, address) in OUTPUT_ROLES:
		result["roles"] = [OUTPUT_ROLES[group, address]]
	if physical:
		result["physical"] = physical
	if wiring:
		result["wiring"] = wiring
	return result


GAME_ON_NOTE = ("PinMAME's synthetic game-on state, not a transistor of the driver board. sam.c publishes public solenoid 33 while the word at the game's fast-flip address in RAM is 1; it knows that address for twenty4_150 (0x0106ec1e) and for none of the older revisions, so with them public 33 stays 0. "
                "The solenoid callbacks of the retained runs do not report 33. The retained table binds nothing to it and moves its flippers with Q15 and Q16.")
AUX_NOTE = "Public custom-solenoid space of the S.A.M. platform: sam.c declares 51-66 for every S.A.M. game and only the auxiliary-board handlers of other games write there. 24 is declared with SAM_NO_AUX, so nothing writes this address, and no retained run reports a change here."


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, (label, kind, availability, rom_name, supply, drive, part, quantity, chart_name, note) in COILS.items():
		sentences = [f"The coils chart names it \"{chart_name}\"."]
		if rom_name:
			sentences.append(f"The ROM's Single Coil Test shows \"{rom_name}\" / #{address} / {supply} {drive} and " + (f"fires public solenoid {address} when SELECT is pressed." if address != 24 else "changes no public solenoid when SELECT is pressed; the gameplay probe shows public 24 pulsing."))
		sentences.extend(text for text in (note, SUPPLY_NOTES.get(address, "")) if text)
		sources = [COIL_CHART, CORE, ROM if address in STEPPERS else RT_COIL]
		if "PDF page" in note or "assembly" in note or address in STEPPERS:
			sources.append(MANUAL)
		if address in STEPPERS:
			sources += [RT_SUITCASE, RT_LATCH]
		if address in SCRIPT_COILS:
			sources.append(SCRIPT)
		if address in PLAY_COILS:
			sources.append(RT_PLAY)
		if address in {8, 22, 28, 29}:
			sources.append(SAM_REFERENCE)
		physical: dict[str, Any] = {"part_number": part, "quantity": quantity, "notes": " ".join(sentences)}
		if address in STEPPERS:
			physical["assembly_part_number"] = "511-5092-00"
		items.append(make_output(address, label, kind, availability, tuple(sources), output_id(address), manual_address=f"Q{address}", physical=physical, wiring=coil_wiring(address)))
	items.append(make_output(33, "PinMAME S.A.M. game-on state", "virtual", "used", (CORE, RT_PLAY), "virtual.game-on", physical={"notes": GAME_ON_NOTE}))
	items.extend(make_output(address, f"Unused S.A.M. auxiliary compatibility address {address}", "virtual", "unused", (CORE,), f"virtual.aux-{address}", physical={"notes": AUX_NOTE}) for address in range(51, 67))
	return items


# --------------------------------------------------------------------------------------------
# Lamps
# --------------------------------------------------------------------------------------------

# lamp: (label, ROM single-lamp-test name)
LAMPS: dict[int, tuple[str, str]] = {
	1: ("Start button", "START BUTTON"), 2: ("Tournament Start button", "TOURNAMENT START BUTTON"), 3: ("Shoot Again", "SHOOT AGAIN"), 4: ("Save the President", "SAVE THE PRESIDENT"), 5: ("Master Agent", "MASTER AGENT"),
	6: ("Super Jackpot", "SUPER JACKPOT"), 7: ("MOLE X: Right Orbit", "MOLE X: RIGHT ORBIT"), 8: ("Cell Phone", "CELL PHONE"), 9: ("Not used 9", "NOT USED"),
	10: ("CELL C", "(C)ELL"), 11: ("CELL E", "C(E)LL"), 12: ("CELL L left", "CE(L)L"), 13: ("CELL L right", "CEL(L)"), 14: ("Right three-bank top", "R. 3-BANK #1 (TOP)"), 15: ("Right three-bank middle", "R. 3-BANK #2 (MID)"), 16: ("Right three-bank bottom", "R. 3-BANK #3 (BOT)"),
	17: ("Terrorists", "TERRORISTS"), 18: ("Destroy Safe House", "DESTROY SAFE HOUSE"), 19: ("Multiball (Safe House)", "MULTIBALL (SAFE HOUSE)"), 20: ("Jackpot (Safe House)", "JACKPOT (SAFE HOUSE)"), 21: ("Super Jackpot (Safe House)", "SUPER JACKPOT (SAFE HOUSE)"), 22: ("Safe House Jackpot", "SAFE HOUSE JACKPOT"),
	23: ("Lock 1", "LOCK 1"), 24: ("Lock 2", "LOCK 2"), 25: ("Multiball (suitcase)", "MULTIBALL (SUIT CASE)"), 26: ("Jackpot (suitcase)", "JACKPOT (SUIT CASE)"), 27: ("Super Jackpot (suitcase)", "SUPER JACKPOT (SUIT CASE)"), 28: ("Nuke Jackpot", "NUKE JACKPOT"),
	29: ("Fire Fight", "FIRE FIGHT"), 30: ("Hurry Up", "HURRY UP"), 31: ("Multiball (Sniper)", "MULTIBALL (SNIPER)"), 32: ("Jackpot (Sniper)", "JACKPOT (SNIPER)"), 33: ("Super Jackpot (Sniper)", "SUPER JACKPOT (SNIPER)"), 34: ("Sniper Jackpot", "SNIPER JACKPOT"),
	35: ("Scene 1", "1 (SCENES)"), 36: ("Scene 2", "2 (SCENES)"), 37: ("Scene 3", "3 (SCENES)"), 38: ("Scene 4", "4 (SCENES)"), 39: ("Scene 5", "5 (SCENES)"), 40: ("Scene 6", "6 (SCENES)"),
	41: ("CHLOE E", "CHLO(E)"), 42: ("CHLOE O", "CHL(O)E"), 43: ("CHLOE L", "CH(L)OE"), 44: ("CHLOE H", "C(H)LOE"), 45: ("CHLOE C", "(C)HLOE"), 46: ("Left Loop arrow 24", "L. LOOP ARROW (24)"), 47: ("Left Loop arrow red", "L. LOOP ARROW (RED)"),
	48: ("Single drop left 24", "1-BANK DROP TARGET (L-24)"), 49: ("Single drop right 24", "1-BANK DROP TARGET (R-24)"), 50: ("Escape", "ESCAPE"), 51: ("Right Ramp arrow 24", "R. RAMP ARROW (24)"), 52: ("MOLE X: Suitcase", "MOLE X: SUITCASE"), 53: ("Right Ramp arrow red", "R. RAMP ARROW (RED)"),
	54: ("Suitcase right", "SUITCASE (RIGHT)"), 55: ("MOLE X: Dead End", "MOLE X: DEAD END"), 56: ("Dead End arrow 24", "DEAD END ARROW (24)"), 57: ("Dead End arrow red", "DEAD END ARROW (RED)"), 58: ("Extra Ball", "EXTRA BALL"), 59: ("Sniper", "SNIPER"),
	60: ("Left pop bumper", "LEFT POP BUMPER"), 61: ("Right pop bumper", "RIGHT POP BUMPER"), 62: ("Bottom pop bumper", "BOTTOM POP BUMPER"), 63: ("Right Loop arrow 24", "R. LOOP ARROW (24)"), 64: ("Right Loop arrow red", "R. LOOP ARROW (RED)"),
	65: ("Safe House arrow left", "SAFE HOUSE ARROW (LEFT)"), 66: ("Safe House arrow center", "SAFE HOUSE ARROW (CENTER)"), 67: ("Safe House arrow right", "SAFE HOUSE ARROW (RIGHT)"), 68: ("Safe House arrow red", "SAFE HOUSE ARROW (RED)"), 69: ("MOLE X: Safe House", "MOLE X: SAFE HOUSE"),
	70: ("Left Ramp arrow 24", "L. RAMP ARROW (24)"), 71: ("Left Ramp arrow red", "L. RAMP ARROW (RED)"), 72: ("CTU C", "(C)TU"), 73: ("CTU T", "C(T)U"), 74: ("CTU U", "CT(U)"), 75: ("MOLE M", "(M)OLE"), 76: ("MOLE O", "M(O)LE"), 77: ("MOLE L", "MO(L)E"), 78: ("MOLE E", "MOL(E)"),
	79: ("Suitcase left", "SUITCASE (LEFT)"), 80: ("Special", "SPECIAL"),
}
# The published ids keep the names they were first given, some of which name the wrong letter.
LAMP_ID_LABELS = {
	9: "Not used", 19: "Safe Houses Multiball", 20: "Safe Houses Jackpot", 21: "Safe Houses Super Jackpot", 25: "Suitcase Multiball", 26: "Suitcase Jackpot", 27: "Suitcase Super Jackpot", 31: "Snipers Multiball", 32: "Snipers Jackpot", 33: "Snipers Super Jackpot",
	41: "CHLOE C", 42: "CHLOE H", 43: "CHLOE L", 44: "CHLOE O", 45: "CHLOE E", 72: "CTU insert 1", 73: "CTU insert 2", 74: "CTU insert 3", 75: "CTU insert 4", 76: "MOLE insert 1", 77: "MOLE insert 2", 78: "MOLE insert 3",
}
BUMPER_LAMPS = {60: "left", 61: "right", 62: "bottom"}


def lamp_id(address: int) -> str:
	return f"lamp.{address}-{slug(LAMP_ID_LABELS.get(address) or LAMPS[address][0])}"


def lamp_wires(address: int) -> tuple[str, str]:
	row, column = divmod(address - 1, 8)
	return LAMP_COLUMN[column][1], LAMP_ROW[row][1]


def lamp_outputs() -> list[dict[str, Any]]:
	items = []
	for address, (label, rom_name) in LAMPS.items():
		row, column = divmod(address - 1, 8)
		component, drive_wire, drive_pin = LAMP_COLUMN[column]
		transistor, return_wire, return_pin = LAMP_ROW[row]
		used = address != 9
		notes = [f"The ROM's Single Lamp Test prints \"{rom_name}\" / LAMP #{address} with the wire colours {drive_wire} / {return_wire}."]
		sources = [RT_LAMP, CORE, SAM_REFERENCE]
		physical: dict[str, Any] = {}
		if not used:
			notes.append("The retained table has no lamp for it. Outside this test, no retained run publishes any state here.")
			sources += [RT_PLAY, SCRIPT]
		elif address in {1, 2}:
			physical = {"part_number": "165-5002-00", "quantity": 1, "location": "Cabinet front, start button" if address == 1 else "Cabinet front, tournament button"}
			notes.append(f"#555 wedge-base bulb inside the button assembly {'500-6388-44-TL' if address == 1 else '500-6587-06-TL'} (PDF page 4, items 3S and 4T).")
			sources.append(MANUAL)
		elif address in BUMPER_LAMPS:
			physical = {"part_number": "112-5024-08", "quantity": 1, "location": f"In the cap of the {BUMPER_LAMPS[address]} pop bumper"}
			notes.append("White LED module 112-5024-08 in a wedge-base socket (PDF page 22, items 1 and 2). The page letters LAMPS 60 (TOP), 61 (RIGHT) and 62 (LEFT), which does not agree with the ROM's LEFT, RIGHT and BOTTOM.")
			sources += [MANUAL, SCRIPT]
		else:
			physical = {"quantity": 1, "location": "Below the playfield, behind its insert"}
			sources.append(SCRIPT)
			if address in range(41, 46):
				notes.append("The row's letters read C-H-L-O-E from its front end, where lamp 45 lies, to its rear end, where lamp 41 lies, in the order of the targets 5 to 9 beside them; the published id counts the other way.")
			elif address in range(72, 79):
				notes.append("The ROM's names give every letter its lamp: C, T and U of CTU are 72, 73 and 74, and M, O, L and E of MOLE are 75, 76, 77 and 78. The published id counts 75 to CTU.")
		physical["notes"] = " ".join(notes)
		wiring = {"board": "I/O Power Driver board lamp matrix", "driver_transistor": transistor, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "return_component": transistor, "nominal_voltage_v": 18, "voltage_type": "dc"}
		items.append(make_output(address, label, "lamp", "used" if used else "unused", tuple(sources), lamp_id(address), group="pinmame.output.lamp", manual_address=str(address), physical=physical, wiring=wiring))
	return items


GI_NOTE = ("PinMAME publishes one G.I. channel for the whole machine, the state of the relay that switches the supply of all G.I. lamps. The retained runs show the ROM switching it off and on during light shows. "
           "No page that lists this game's G.I. circuits or counts its bulbs has been found: the parts book's bulb and socket pages (PDF pages 14-16) give types only and print \"QUANTITIES PER GAME WILL DIFFER\". The placements below are the sockets that the drilled playfield, the manual's drawings and the undersides of two machines show.")


def gi_outputs() -> list[dict[str, Any]]:
	return [make_output(0, "General illumination master", "gi", "used", (CORE, RT_PLAY, SCRIPT, MANUAL), "gi.master", group="pinmame.output.gi", manual_address="GI-0", physical={"location": "Playfield and back panel", "notes": GI_NOTE})]


def outputs() -> list[dict[str, Any]]:
	return solenoid_outputs() + lamp_outputs() + gi_outputs()

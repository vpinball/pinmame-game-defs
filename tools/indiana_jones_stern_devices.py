"""Device tables for the Stern Indiana Jones (2008) definition.

Every literal below was read from the retained manual excerpts under
``evidence/excerpts/stern.indiana-jones.2008/``, the ROM's own service tests (retained runs
summarised in ``evidence/runtime/sam/``), the known-working table script, or the pinned PinMAME
``sam.c``. The builders turn the tables into schema-shaped inputs and outputs;
``curate_indiana_jones_stern.py`` owns the source records, mechanisms and the artifact writes.
"""

from __future__ import annotations

import re
from typing import Any


MANUAL = "manual.stern-indiana-jones.2008-service"
CORE = "pinmame.core.46e1a01a0f73"
CATALOG = "pinmame.catalog.46e1a01a0f73"
SCRIPT = "vpx.script.indiana-jones-stern-hanibal-2.6"
TABLE = "vpx.table.indiana-jones-stern-hanibal-2.6"
ROM = "rom.stern-indiana-jones.ij4-210"
IPDB = "ipdb.indiana-jones-stern.5306"
RT_SWITCH = "runtime.indiana-jones-stern.ij4-210.switch-test-sweep"
RT_DEDICATED = "runtime.indiana-jones-stern.ij4-210.dedicated-switch-sweep"
RT_COIL = "runtime.indiana-jones-stern.ij4-210.coil-test-sweep"
RT_LAMP = "runtime.indiana-jones-stern.ij4-210.lamp-test-sweep"
RT_BOOT = "runtime.indiana-jones-stern.ij4-210.boot-start"


def slug(value: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-") or "unnamed"


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(source_refs))}


def aliases(namespace: str, value: int | str, manual_value: str | None = None) -> list[dict[str, str]]:
	result = [{"namespace": namespace, "value": str(value)}]
	if manual_value is not None:
		result.append({"namespace": "manual.address", "value": manual_value})
	return result


# --------------------------------------------------------------------------------------------
# Switch matrix
# --------------------------------------------------------------------------------------------

MATRIX_RETURN = [
	("IC-U22A", "WHT-BRN", "J6-P9"), ("IC-U22B", "WHT-RED", "J6-P8"), ("IC-U22C", "WHT-ORG", "J6-P7"), ("IC-U22D", "WHT-YEL", "J6-P6"),
	("IC-U16A", "WHT-GRN", "J6-P5"), ("IC-U16B", "WHT-BLU", "J6-P3"), ("IC-U16C", "WHT-VIO", "J6-P2"), ("IC-U16D", "WHT-GRY", "J6-P1"),
	("IC-U36A", "TAN-BLK", "J12-P9"), ("IC-U36B", "TAN-RED", "J12-P8"), ("IC-U36C", "TAN-ORG", "J12-P7"), ("IC-U36D", "TAN-YEL", "J12-P6"),
	("IC-U40A", "TAN-GRN", "J12-P4"), ("IC-U40B", "TAN-BLU", "J12-P3"), ("IC-U40C", "TAN-VIO", "J12-P2"), ("IC-U40D", "TAN-WHT", "J12-P1"),
]
MATRIX_DRIVE = [("Q1", "GRN-BRN", "J1-P1"), ("Q2", "GRN-RED", "J1-P3"), ("Q3", "GRN-ORG", "J1-P4"), ("Q4", "GRN-YEL", "J1-P5")]

# number: (label, pulse, roles, switch_type, part number, location, manual name, ROM switch-test name, note)
# pulse follows the known-working script's controller-facing behaviour (vpmTimer.PulseSw or a
# timer-cleared write = True; a hit/unhit or ball-stack held state = False).
SWITCHES: dict[int, tuple[str, bool, tuple[str, ...], str, str, str, str, str, str]] = {
	1: ("JONES letter S target", True, (), "leaf", "515-7568-08", "Below playfield", "JONE (S)", "JONE(S)", "Stand-up target assembly 515-7568-08."),
	2: ("JONES letter E target", True, (), "leaf", "515-7568-08", "Below playfield", "JON (E) S", "JON(E)S", "Stand-up target assembly 515-7568-08."),
	3: ("JONES letter N target", True, (), "leaf", "515-7568-08", "Below playfield", "JO (N) ES", "JO(N)ES", "Stand-up target assembly 515-7568-08."),
	4: ("JONES letter O target", True, (), "leaf", "515-7568-08", "Below playfield", "J (O) NES", "J(O)NES", "Stand-up target assembly 515-7568-08."),
	5: ("JONES letter J target", True, (), "leaf", "515-7568-08", "Below playfield", "(J) ONES", "(J)ONES", "Stand-up target assembly 515-7568-08."),
	6: ("Right orbit spinner", True, (), "microswitch", "180-5010-04", "Above playfield", "RIGHT ORBIT SPINNER", "RIGHT ORBIT SPINNER", "Spinner switch; the Ark parts page (PDF page 101) calls this part a micro switch with a 1-1/4 in. actuator."),
	7: ("INDY letter Y target", True, (), "leaf", "515-7568-08", "Below playfield", "IND (Y)", "IND(Y)", "Stand-up target assembly 515-7568-08."),
	8: ("INDY letter D target", True, (), "leaf", "515-7568-08", "Below playfield", "IN (D) Y", "IN(D)Y", "Stand-up target assembly 515-7568-08."),
	9: ("INDY letter N target", True, (), "leaf", "515-7568-08", "Below playfield", "I (N) DY", "I(N)DY", "Stand-up target assembly 515-7568-08."),
	10: ("INDY letter I target", True, (), "leaf", "515-7568-08", "Below playfield", "( I ) NDY", "(I)NDY", "Stand-up target assembly 515-7568-08."),
	11: ("Grail eject (scoop)", False, ("ball.position",), "microswitch", "180-5183-00", "Grail scoop, below playfield", "GRAIL EJECT", "GRAIL EJECT", "Printed D.O.T.S.: the switch's diode is on a playfield terminal strip. The script holds it while a ball sits in the grail scoop (ball stack bsVUK, emptied by the Q4 grail scoop eject)."),
	12: ("Transfer trough", True, ("ball.position",), "microswitch", "180-5183-00", "Below playfield", "TRANS- FER TROUGH", "TRANSFER TROUGH", "Printed D.O.T.S. The script pulses it from its TOD kicker as a ball drops through the Temple of Doom entry and hands the ball to the grail scoop's ball stack, so a consumer sees a momentary closure per ball."),
	13: ("Left orbit bottom rollover", True, (), "leaf", "500-6227-03", "Below playfield", "LEFT ORBIT (BOTTOM)", "LEFT ORBIT (BOTTOM)", "Rollover switch assembly."),
	14: ("Left orbit spinner", True, (), "microswitch", "180-5010-04", "Above playfield", "LEFT ORBIT SPINNER", "LEFT ORBIT SPINNER", "Spinner switch; the Ark parts page (PDF page 101) calls this part a micro switch with a 1-1/4 in. actuator."),
	15: ("Tournament Start", False, ("cabinet.tournament-start",), "button", "180-5174-00", "In cabinet", "TOURNA- MENT START", "TOURNAMENT START", "Cabinet button, lit by lamp 2."),
	16: ("Start button", False, ("cabinet.start",), "button", "180-5174-00", "In cabinet", "START BUTTON", "START BUTTON", "Cabinet start button, lit by lamp 1."),
	17: ("Ark auto load", False, ("ball.position",), "microswitch", "180-5119-02", "Ball trough, below playfield, at the end away from the up-kicker", "ARK AUTO LOAD", "ARK AUTO LOAD", "The manual's set-up page: switch 17 (Ark Auto Load) determines whether more than four pinballs are in the trough, and extra pinballs automatically feed into the Ark. The trough drawing (PDF page 85) puts it uphill of 18, 19 and 20, at the end away from the up-kicker. The script treats it as the fifth position of its eight-ball trough stack (bsTrough.InitSw 0, 21, 20, 19, 18, 17)."),
	18: ("Trough 4 (left)", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough, below playfield", "(4-BALL) TROUGH #4 (L)", "TROUGH #4", "Ball trough microswitch."),
	19: ("Trough 3", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough, below playfield", "(4-BALL) TROUGH #3", "TROUGH #3", "Ball trough microswitch."),
	20: ("Trough 2", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough, below playfield", "(4-BALL) TROUGH #2", "TROUGH #2", "Ball trough microswitch."),
	21: ("Trough 1 (right, up-kicker opto)", False, ("ball.position",), "opto", "TX 515-0173-00 / RX 515-0174-00", "4-ball trough, dual OPTO boards", "(VUK OPTO) TROUGH #1 (R)", "TROUGH #1 (R)", "Dual OPTO transmitter and receiver boards; the receiver output is a closed switch while the beam is blocked."),
	22: ("Trough jam (stack opto)", True, ("ball.position",), "opto", "TX 515-0173-00 / RX 515-0174-00", "4-ball trough, dual OPTO boards", "(STACK OPTO) TROUGH JAM", "TROUGH JAM", "Second beam of the same dual OPTO board pair. The script pulses it each time Q1 serves a ball; a physical stack opto is sustained while a ball stacks above the trough."),
	23: ("Shooter lane", False, ("ball.position",), "microswitch", "180-5157-00", "Shooter lane, below playfield", "SHOOTER LANE", "SHOOTER LANE", "The script binds it to its impulse plunger (plungerIM.Switch 23), held while a ball rests in the shooter lane."),
	24: ("Left outlane", True, (), "leaf", "500-6227-04", "Below playfield", "LEFT OUTLANE", "LEFT OUTLANE", "Rollover switch assembly."),
	25: ("Left return lane", True, (), "leaf", "500-6227-04", "Below playfield", "LEFT RETURN LANE", "LEFT RETURN LANE", "Rollover switch assembly."),
	26: ("Left slingshot", True, (), "leaf", "180-5054-00", "Left slingshot assembly (2 switches per assembly)", "LEFT SLING- SHOT", "LEFT SLINGSHOT", "The assembly carries two blade switches (180-5054-00) wired in parallel on this address, one at each side of the kicker (PDF page 88); only one of them carries the diode."),
	27: ("Right slingshot", True, (), "leaf", "180-5054-00", "Right slingshot assembly (2 switches per assembly)", "RIGHT SLING- SHOT", "RIGHT SLINGSHOT", "The assembly carries two blade switches (180-5054-00) wired in parallel on this address, one at each side of the kicker (PDF page 88); only one of them carries the diode."),
	28: ("Right return lane", True, (), "leaf", "500-6227-04", "Below playfield", "RIGHT RETURN LANE", "RIGHT RETURN LANE", "Rollover switch assembly."),
	29: ("Right outlane", True, (), "leaf", "500-6227-04", "Below playfield", "RIGHT OUTLANE", "RIGHT OUTLANE", "Rollover switch assembly."),
	30: ("Left pop bumper", True, (), "leaf", "180-5015-04", "Left pop bumper, below playfield", "LEFT BUMPER", "LEFT BUMPER", "Pop-bumper spoon switch."),
	31: ("Top pop bumper", True, (), "leaf", "180-5015-04", "Top pop bumper, below playfield", "TOP BUMPER", "TOP BUMPER", "Pop-bumper spoon switch."),
	32: ("Bottom pop bumper", True, (), "leaf", "180-5015-04", "Bottom pop bumper, below playfield", "BOTTOM BUMPER", "BOTTOM BUMPER", "Pop-bumper spoon switch."),
	33: ("Right pop bumper", True, (), "leaf", "180-5015-04", "Right pop bumper, below playfield", "RIGHT BUMPER", "RIGHT BUMPER", "Pop-bumper spoon switch."),
	35: ("MAP letter M target", True, (), "leaf", "515-7568-06", "Below playfield", "( M ) AP", "(M)AP", "Stand-up target assembly 515-7568-06."),
	36: ("MAP letter A target", True, (), "leaf", "515-7568-06", "Below playfield", "M ( A ) P", "M(A)P", "Stand-up target assembly 515-7568-06."),
	37: ("MAP letter P target", True, (), "leaf", "515-7568-06", "Below playfield", "MA ( P )", "MA(P)", "Stand-up target assembly 515-7568-06."),
	38: ("Right orbit top rollover", True, (), "leaf", "500-6227-04", "Below playfield", "RIGHT ORBIT (TOP)", "RIGHT ORBIT (TOP)", "Rollover switch assembly."),
	39: ("Ark enter opto", False, ("ball.position",), "opto", "500-6775-01", "Shooter skill ramp at the Ark entrance, above playfield", "ARK ENTER (OPTO)", "ARK ENTER (OPTO)", "Mini OPTO transceiver pair, screwed to the underside of the plastic shooter ramp (PDF page 103). The switch grid prints \"below playfield\", but DR.5 marks the pair with its \"OPTO Switch Pairs above\" symbol. The script holds it while a ball passes into the Ark and then moves the ball onto the Ark platform."),
	40: ("Hit Ark opto", False, (), "opto", "500-6775-01", "Ark front, above playfield", "HIT ARK (OPTO)", "HIT ARK (OPTO)", "Mini OPTO transceiver pair. The switch grid prints \"below playfield\", but DR.5 marks the pair with its \"OPTO Switch Pairs above\" symbol; no assembly page shows how it is mounted. The script holds it while a ball touches its sw40 trigger at the front of the Ark, and also writes it closed once in Table_Init before any ball moves; the ROM's switch test reads the public bit as active-high like every other matrix switch."),
	41: ("German target 1 (bottom)", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 1 (BOT)", "GERMAN 1 (BOT)", "Stand-up target assembly 515-7568-04; one of the left bank of four."),
	42: ("German target 2", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 2", "GERMAN 2", "Stand-up target assembly 515-7568-04."),
	43: ("German target 3", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 3", "GERMAN 3", "Stand-up target assembly 515-7568-04."),
	44: ("German target 4 (top)", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 4 (TOP)", "GERMAN 4 (TOP)", "Stand-up target assembly 515-7568-04."),
	45: ("Map eject", False, ("ball.position",), "microswitch", "180-5186-01", "Map eject hole, below playfield", "MAP EJECT", "MAP EJECT", "The script holds it while a ball sits in the map eject hole (sw45 hit/unhit), which Q26 kicks out."),
	46: ("Left upper slingshot", True, (), "leaf", "180-5054-00", "Upper left slingshot assembly (2 switches per assembly)", "L. SLING- SHOT (TOP)", "L. SLINGSHOT (TOP)", "The assembly carries two blade switches (180-5054-00) wired in parallel on this address, one at each side of the kicker (PDF page 89); only one of them carries the diode. The script closes it from its sw46 slingshot wall and clears it on a timer a few frames later."),
	47: ("Right upper slingshot", True, (), "leaf", "180-5054-00", "Upper right slingshot assembly (2 switches per assembly)", "R. SLING- SHOT (TOP)", "R. SLINGSHOT (TOP)", "The assembly carries two blade switches (180-5054-00) wired in parallel on this address, one at each side of the kicker (PDF page 89); only one of them carries the diode. The script closes it from its sw47 slingshot wall and clears it on a timer a few frames later."),
	48: ("Right ramp entrance", True, (), "microswitch", "180-5087-00", "Right ramp entrance, above playfield", "R. RAMP EN- TRANCE", "R. RAMP ENTRANCE", "Micro switch 180-5087-00 (named so on PDF page 103) worked by a wire gate."),
	49: ("Skill shot", False, (), "microswitch", "180-5087-00", "Launch ramp, above playfield", "SKILL SHOT", "SKILL SHOT", "Micro switch 180-5087-00 (named so on PDF page 103) worked by a wire gate; the script holds it while a ball crosses its sw49 trigger at the top of the launch lane."),
	50: ("Ark motor up", False, ("position.up",), "microswitch", "180-5010-04", "Ark bottom assembly, below playfield", "ARK MOTOR (UP)", "ARK MOTOR (UP)", "Ark motor position switch; the script closes it when its Ark model reaches the top of travel. The Ark parts page (PDF page 101, item 6, two switches labelled SW. 50 and SW. 51) lists 180-5010-04, a micro switch with a 1-1/4 in. actuator; the switch grid prints 180-5119-02."),
	51: ("Ark motor down", False, ("position.down",), "microswitch", "180-5010-04", "Ark bottom assembly, below playfield", "ARK MOTOR (DN)", "ARK MOTOR (DN)", "Ark motor position switch; the script closes it when its Ark model reaches the bottom of travel. The Ark parts page (PDF page 101, item 6, two switches labelled SW. 50 and SW. 51) lists 180-5010-04, a micro switch with a 1-1/4 in. actuator; the switch grid prints 180-5119-02."),
	52: ("Temple motor up", False, ("position.up",), "microswitch", "180-5119-02", "Temple captive-ball assembly, below playfield", "TEMPLE MOTOR (UP)", "TEMPLE MOTOR (UP)", "Temple motor position switch; the script closes it when its temple model reaches the top of travel."),
	53: ("Temple motor down", False, ("position.down",), "microswitch", "180-5119-02", "Temple captive-ball assembly, below playfield", "TEMPLE MOTOR (DN)", "TEMPLE MOTOR (DN)", "Temple motor position switch; the script closes it when its temple model reaches the bottom of travel."),
	54: ("Right orbit bottom rollover", True, (), "leaf", "500-6227-04", "Below playfield", "R. ORBIT (BOT- TOM)", "R. ORBIT (BOTTOM)", "Rollover switch assembly."),
	55: ("German target 5 (bottom)", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 5 (BOT)", "GERMAN 5 (BOT)", "Stand-up target assembly 515-7568-04; one of the bank of three."),
	56: ("German target 6", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 6", "GERMAN 6", "Stand-up target assembly 515-7568-04."),
	57: ("German target 7 (top)", True, (), "leaf", "515-7568-04", "Below playfield", "GERMAN 7 (TOP)", "GERMAN 7 (TOP)", "Stand-up target assembly 515-7568-04."),
	58: ("Left orbit top rollover", True, (), "leaf", "500-6227-03", "Below playfield", "LEFT ORBIT (TOP)", "LEFT ORBIT (TOP)", "Rollover switch assembly."),
	59: ("Temple stand-up", True, (), "leaf", "515-7581-07", "Temple captive-ball assembly, below playfield", "TEMPLE STANDUP", "TEMPLE STANDUP", "Stand-up target 515-7581-07 behind the temple's captive balls; the script pulses it when the captive balls strike it."),
	60: ("Right ramp exit", True, (), "microswitch", "180-5087-00", "Right ramp exit, above playfield", "R. RAMP EXIT", "R. RAMP EXIT", "Micro switch 180-5087-00 (named so on PDF page 103) worked by a wire gate. The script pulses it from its TriggerSW60 object; its sw60 trigger subs are commented out."),
	61: ("Captive ball top", False, (), "microswitch", "180-5179-00", "Below playfield", "CAPTIVE BALL (TOP)", "CAPTIVE BALL (TOP)", "Microswitch with an offset wire actuator, on one bracket with switch 62 (PDF page 107). The script holds it while a ball touches its sw61 trigger."),
	62: ("Captive ball bottom", False, (), "microswitch", "180-5178-00", "Below playfield", "CAPTIVE BALL (BOT)", "CAPTIVE BALL (BOT)", "Microswitch with an inline wire actuator, on one bracket with switch 61 (PDF page 107). The script holds it while a ball touches its sw62 trigger."),
	63: ("Swordsman back", False, ("position.back",), "microswitch", "180-5119-02", "Swordsman motor bottom assembly, below playfield", "SWORDS- MAN- BACK", "SWORDSMAN-BACK", "Swordsman position switch; the script closes it when its Swordsman model reaches its back (retracted) stop."),
	64: ("Swordsman forward", False, ("position.forward",), "opto", "520-5251-00", "Swordsman motor bottom assembly, below playfield", "SWORDS- MAN- FORWARD", "SWORDSMAN-FORWARD", "Printed part is a PCB (520-5251-00), the Swordsman's opto interrupter board. Its schematic (PDF page 149) prints the return as TAN-VIO at J12-P2 and its layout as TAN-WHT; the wiring here follows the switch grid and the ROM, TAN-WHT at J12-P1. The script closes the switch when its Swordsman model reaches its forward stop."),
}
DOTS_SWITCHES = {11, 12}
UNUSED_SWITCHES = [n for n in range(1, 65) if n not in SWITCHES]


def switch_id(number: int) -> str:
	label = SWITCHES[number][0] if number in SWITCHES else f"Unused matrix switch {number}"
	return f"switch.{number}-{slug(label)}"


def matrix_switch(number: int) -> dict[str, Any]:
	spec = SWITCHES.get(number)
	drive_index, return_index = divmod(number - 1, 16)
	drive_q, drive_wire, drive_pin = MATRIX_DRIVE[drive_index]
	return_ic, return_wire, return_pin = MATRIX_RETURN[return_index]
	label = spec[0] if spec else f"Unused matrix switch {number}"
	sources = [MANUAL, RT_SWITCH, CORE]
	if spec and number not in {15, 16}:
		sources.append(SCRIPT)
	physical: dict[str, Any] = {"switch_type": spec[3] if spec else "unknown"}
	if spec:
		physical["part_number"] = spec[4]
		physical["location"] = spec[5]
		note = f"Manual name \"{spec[6]}\"; the ROM's switch test prints \"{spec[7]}\" with the wire colours {drive_wire} / {return_wire}. {spec[8]}".strip()
		note += " normally_closed is false: the public bit is active-high (pinned PinMAME's samswitch_r complements the matrix word on its way to the CPU's active-low port, and the ROM's switch test reads a held public 1 as the closed switch)."
		physical["notes"] = note
	else:
		physical["notes"] = f"Printed NOT USED in the manual's grid; the ROM's switch test prints its generic name \"SWITCH #{number}\" and no hardware is listed."
	result: dict[str, Any] = {
		"id": switch_id(number), "label": label, "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": number},
		"aliases": aliases("pinmame.switch", number, str(number)),
		"normally_closed": False, "pulse": spec[1] if spec else False,
		"availability": "used" if spec else "unused", "physical": physical,
		"wiring": {"board": "CPU/Sound board switch matrix", "driver_transistor": drive_q, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "return_component": return_ic},
		"provenance": provenance(*sources),
	}
	if spec and spec[2]:
		result["roles"] = list(spec[2])
	return result


# --------------------------------------------------------------------------------------------
# Dedicated switches and DIP switch
# --------------------------------------------------------------------------------------------

DEDICATED_DEVICES = [65, 66, 67, 68, 69, 70, 71, 72, 84, 83, 82, 81, 88, 87, 86, 85, -7, -6, -5, -4, -3, -2, -1, 0]
DEDICATED_LABELS = [
	"Left coin slot", "Center coin slot", "Right coin slot", "Fourth coin slot", "Fifth coin slot (if used)", "Unused dedicated switch D6", "Unused dedicated switch D7", "Unused dedicated switch D8",
	"Left flipper button", "Left flipper end-of-stroke", "Right flipper button", "Right flipper end-of-stroke", "Unused upper left flipper button D13", "Unused upper left flipper EOS D14", "Unused upper right flipper button D15", "Unused upper right flipper EOS D16",
	"Pendulum tilt", "Slam tilt", "Ticket notch", "Unused dedicated switch D20", "Coin-door Back button", "Coin-door Minus button", "Coin-door Plus button", "Coin-door Select button",
]
DEDICATED_MANUAL_NAMES = [
	"LEFT COIN SLOT", "CENTER COIN SLOT", "RIGHT COIN SLOT", "FOURTH COIN SLOT", "FIFTH COIN SLOT", "NOT USED", "NOT USED", "NOT USED",
	"L. (EFT) FLIPPER BUTTON", "LEFT FLIPPER E.O.S.", "R. (IGHT) FLIPPER BUTTON", "RIGHT FLIPPER E.O.S.", "U.L. (EFT) FLIPPER BUTTON", "U.L. (EFT) FLIPPER E.O.S.", "U.R. (IGHT) FLIPPER BUTTON", "U.R. (IGHT) FLIPPER E.O.S.",
	"TILT PENDULUM (PLUMB BOB)", "SLAM TILT", "TICKET NOTCH", "NOT USED", "BACK (GREEN BUTTON)", "MINUS (< / – RED BUTTON)", "PLUS (+ / > RED BUTTON)", "SELECT (BLACK BUTTON)",
]
DEDICATED_TYPES = ["button", "button", "button", "button", "button", "unknown", "unknown", "unknown", "button", "leaf", "button", "leaf", "unknown", "unknown", "unknown", "unknown", "tilt", "tilt", "microswitch", "unknown", "button", "button", "button", "button"]
DEDICATED_AVAILABILITY = ["used", "used", "used", "used", "optional", "unused", "unused", "unused", "used", "used", "used", "used", "unused", "unused", "unused", "unused", "used", "optional", "optional", "unused", "used", "used", "used", "used"]
DEDICATED_PARTS = ["180-5204-00", "180-5204-00", "180-5204-00", "180-5204-00", "", "", "", "", "180-5160-01", "180-5149-00", "180-5160-01", "180-5149-00", "", "", "", "", "", "502-5032-00", "180-5119-02", "", "180-5192-04", "180-5192-02", "180-5192-02", "180-5192-00"]
DEDICATED_LOCATIONS = ["Coin door", "Coin door", "Coin door", "Coin door", "Coin door (if used)", "", "", "", "Cabinet side", "Left flipper assembly", "Cabinet side", "Right flipper assembly", "", "", "", "", "Cabinet, plumb-bob tilt", "Coin door (optional kit)", "Below playfield (if used)", "", "Coin door", "Coin door", "Coin door", "Coin door"]
# What the ROM's switch test printed for each held public address (the dedicated sweep).
DEDICATED_ROM_NAMES = {1: "LEFT COIN SLOT", 2: "CENTER COIN SLOT", 3: "RIGHT COIN SLOT", 4: "FOURTH COIN SLOT", 5: "FIFTH COIN SLOT", 6: "DEDICATED SW. #6", 7: "DEDICATED SW. #7", 8: "DEDICATED SW. #8", 10: "LEFT FLIPPER E.O.S.", 12: "RIGHT FLIPPER E.O.S.", 14: "DEDICATED SW. #14", 16: "DEDICATED SW. #16", 17: "TILT PENDULUM", 18: "SLAM TILT", 19: "TICKET NOTCH", 20: "DEDICATED SW. #20"}
DEDICATED_ROLES = {65: "cabinet.coin.left", 66: "cabinet.coin.center", 67: "cabinet.coin.right", 68: "cabinet.coin.fourth", 69: "cabinet.coin.fifth", 84: "flipper.lower.left.button", 83: "flipper.lower.left.eos", 82: "flipper.lower.right.button", 81: "flipper.lower.right.eos", -7: "cabinet.tilt", -6: "cabinet.slam-tilt", -5: "service.ticket", -3: "service.back", -2: "service.down", -1: "service.up", 0: "service.enter"}
DEDICATED_WIRES = [
	("IC-U2", "PNK-BRN", "J2-P2"), ("IC-U2", "PNK-RED", "J2-P3"), ("IC-U2", "PNK-ORG", "J2-P4"), ("IC-U2", "PNK-YEL", "J2-P6"), ("IC-U2", "PNK-GRN", "J2-P7"), ("IC-U2", "PNK-BLU", "J2-P8"), ("IC-U2", "PNK-VIO", "J2-P9"), ("IC-U2", "PNK-GRY", "J2-P10"),
	("IC-U4", "GRY-BRN", "J3-P1"), ("IC-U4", "GRY-RED", "J3-P2"), ("IC-U4", "GRY-ORG", "J3-P4"), ("IC-U4", "GRY-YEL", "J3-P5"), ("IC-U4", "GRY-GRN", "J3-P6"), ("IC-U4", "GRY-BLU", "J3-P7"), ("IC-U4", "GRY-VIO", "J3-P8"), ("IC-U4", "GRY-BLK", "J3-P9"),
	("IC-41", "LGN-BRN", "J13-P1"), ("IC-41", "LGN-RED", "J13-P3"), ("IC-41", "LGN-ORG", "J13-P4"), ("IC-41", "LGN-YEL", "J13-P5"), ("IC-41", "LGN-BLK", "J13-P6"), ("IC-41", "LGN-BLU", "J13-P7"), ("IC-41", "LGN-VIO", "J13-P8"), ("IC-41", "LGN-GRY", "J13-P9"),
]
DEDICATED_GROUNDS = [("BLK", "J2-P1/11 and J3-P10")] * 16 + [("BLK", "J13-P10")] * 8


def dedicated_id(number: int) -> str:
	return f"switch.d{number}-{slug(DEDICATED_LABELS[number - 1])}"


def dedicated_switch(number: int) -> dict[str, Any]:
	index = number - 1
	device = DEDICATED_DEVICES[index]
	availability = DEDICATED_AVAILABILITY[index]
	ic, wire, pin = DEDICATED_WIRES[index]
	notes = [f"Manual name for D-{number}: \"{DEDICATED_MANUAL_NAMES[index]}\"."]
	if availability == "unused" and number not in {13, 14, 15, 16}:
		notes.append("Printed NOT USED (shaded) in the manual.")
	rom_name = DEDICATED_ROM_NAMES.get(number)
	if rom_name:
		notes.append(f"The ROM's switch test prints \"{rom_name}\" and \"LAST SW. D-{number}\" for public {device} with the wire colours {wire} / BLK.")
	if number in {9, 11}:
		side, eos = ("left", 10) if number == 9 else ("right", 12)
		notes.append(f"Holding public {device} makes the ROM's switch test mark both D-{number} and D-{eos} and print the {side} E.O.S. name: pinned PinMAME's samswitch_r copies the button bit into the EOS bit of the word the CPU reads. The public EOS switch itself does not change. The manual's flipper circuit page draws the button switch normally open.")
	sources = [MANUAL, CORE]
	if number in DEDICATED_ROM_NAMES or number in {9, 11, 13, 15}:
		sources.append(RT_DEDICATED)
	normally_closed = number in {10, 12}
	if number in {10, 12}:
		notes.append("Normally closed: the manual's flipper circuit page draws the end-of-stroke switch N.C. on the flipper assembly. Pinned PinMAME copies the flipper button's bit into this one only in the word the CPU reads (samswitch_r); the public switch stays at the level the host wrote, 0 by default, while the button is held. A consumer need not drive it, and its public level says nothing about the contact's rest state.")
	if number in {13, 14, 15, 16}:
		notes.append("Printed in light grey on a grey field with no part and no location: this machine has two flippers and fits no upper flipper. The ROM's switch test still steps through the address, and pinned PinMAME's samswitch_r copies the button bit D-13/D-15 into its EOS bit D-14/D-16, which the ROM names \"DEDICATED SW. #14\" and \"DEDICATED SW. #16\".")
	if number == 18:
		notes.append("Normally open: an optional coin-door kit whose contact closes when the game is slammed.")
	if number == 17:
		notes.append("Plumb-bob tilt in the cabinet; the contact closes when the bob touches its ring.")
	if number == 19:
		notes.append("Optional ticket-dispenser notch switch, printed \"IF USED\".")
	if number == 5:
		notes.append("Fifth coin slot, printed \"IF USED\".")
	if number in {21, 22, 23, 24}:
		notes.append("Coin-door service button; drawn normally open.")
	physical: dict[str, Any] = {"switch_type": DEDICATED_TYPES[index]}
	if DEDICATED_PARTS[index]:
		physical["part_number"] = DEDICATED_PARTS[index]
	if DEDICATED_LOCATIONS[index]:
		physical["location"] = DEDICATED_LOCATIONS[index]
	physical["notes"] = " ".join(notes)
	result: dict[str, Any] = {
		"id": dedicated_id(number), "label": DEDICATED_LABELS[index], "kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": device},
		"aliases": aliases("pinmame.switch", device, f"D-{number}"),
		"normally_closed": normally_closed, "pulse": number in {1, 2, 3, 4, 5, 19}, "availability": availability, "physical": physical,
		"wiring": {"board": "CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": pin, "return_wire": DEDICATED_GROUNDS[index][0], "return_connection": DEDICATED_GROUNDS[index][1], "return_component": ic},
		"provenance": provenance(*sources),
	}
	if device in DEDICATED_ROLES and availability in {"used", "optional"}:
		result["roles"] = [DEDICATED_ROLES[device]]
	return result


def dip_switch(number: int) -> dict[str, Any]:
	note = "Position of the eight-position CPU/Sound board DIP switch SW1 (located between connectors J3 and J13); the manual prints D-25 to D-32 as \"DIP ... SW. POS. #n ON\". The positions select the country and pricing option."
	return {
		"id": f"switch.dip-{number}", "label": f"CPU/Sound board DIP switch {number}", "kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": number}, "aliases": aliases("pinmame.dip", number, f"D-{24 + number}"),
		"availability": "used", "physical": {"switch_type": "dip", "location": "CPU/Sound board, between connectors J3 and J13", "notes": note},
		"provenance": provenance(MANUAL, CORE),
	}


def inputs() -> list[dict[str, Any]]:
	items = [matrix_switch(number) for number in range(1, 65)]
	items.extend(dedicated_switch(number) for number in range(1, 25))
	items.extend(dip_switch(number) for number in range(1, 9))
	return items


# --------------------------------------------------------------------------------------------
# Coils and flashers
# --------------------------------------------------------------------------------------------

CONTROL_WIRE = ["BRN-BLK", "BRN-RED", "BRN-ORG", "BRN-YEL", "BRN-GRN", "BRN-BLU", "BRN-VIO", "BRN-GRY", "BLU-BRN", "BLU-RED", "BLU-ORG", "BLU-YEL", "BLU-GRN", "BLU-BLK", "ORG-GRY", "ORG-VIO", "VIO-BRN", "VIO-RED", "VIO-ORG", "VIO-WHT", "VIO-GRN", "VIO-BLU", "VIO-BLK", "VIO-GRY", "BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO", "BLK-GRY"]
CONTROL_CONNECTION = ["J8-P1", "J8-P3", "J8-P4", "J8-P5", "J8-P6", "J8-P7", "J8-P8", "J8-P9", "J9-P1", "J9-P2", "J9-P4", "J9-P5", "J9-P6", "J9-P7", "J9-P8", "J9-P9", "J7-P2", "J7-P3", "J7-P4", "J7-P6", "J7-P7", "J7-P8", "J7-P9", "J7-P10", "J6-P1", "J6-P2", "J6-P3", "J6-P4", "J6-P5", "J6-P6", "J6-P7", "J6-P8"]
# Power feed per coil as printed (wire, connection, volts); flashers default to the 20 V ORANGE feed.
POWER_50V = ("YEL-VIO", "J10-P9/10", 50)
POWER_20V = ("BROWN", "J7-P1", 20)
POWER_FLASH = ("ORANGE", "J6-P10", 20)
COIL_POWER: dict[int, tuple[str, str, int]] = {
	1: POWER_50V, 2: POWER_50V, 3: ("VIO-YEL", "J10-P8", 50), 4: POWER_50V, 5: POWER_50V, 6: POWER_20V, 7: POWER_50V, 8: ("RED-WHT", "J17-P7", 16),
	9: POWER_50V, 10: POWER_50V, 11: POWER_50V, 12: POWER_50V, 13: POWER_20V, 14: POWER_20V,
	15: ("GRY-YEL via 3 A fuse from RED-YEL", "J10-P6/7", 50), 16: ("BLU-YEL via 3 A fuse from RED-YEL", "J10-P6/7", 50),
	17: POWER_20V, 18: POWER_20V, 24: ("RED", "J16-P4>8", 5), 26: POWER_20V, 27: POWER_20V, 30: POWER_20V,
}

# address: (label, kind, availability, part number or bulb, quantity, note)
COILS: dict[int, tuple[str, str, str, str, int, str]] = {
	1: ("Trough up-kicker", "coil", "used", "26-1200 (090-5044-ND)", 1, "Lifts the trough ball past the up-kicker opto 21 toward the shooter lane switch 23; the manual's chart notes it can be substituted with a 25-1240 (090-5034-ND) coil."),
	2: ("Auto launch", "coil", "used", "23-800 (090-5001-ND)", 1, "Autoplunger that fires the shooter-lane ball onto the playfield."),
	3: ("Ark magnet", "magnet", "used", "22-650 (511-5065-ND)", 1, "Magnet in front of the Ark, fed from its own 50 V line (VIO-YEL at J10-P8); the script holds a ball on it while it is energized."),
	4: ("Grail scoop eject", "coil", "used", "24-940 (090-5036-ND)", 1, "Ejects the ball held on the grail eject switch 11."),
	5: ("Ball stop (ramp)", "coil", "used", "32-1800 (090-5031-00-ND)", 1, "Ball stop on the ramp; the script models it as a wall raised while the coil is energized."),
	6: ("Temple motor relay", "relay", "used", "Relay assembly 500-6700-00", 1, "Q6 energizes relay assembly 500-6700-00, whose contact switches 24 VAC to the temple motor (manual name \"TEMPLE MOTOR / RELAY\"), a one-direction 12 RPM synchronous motor (511-5063-00 with its connector; the motor alone is printed 041-5103-01 on PDF page 97 and 041-5103-00 on page 111) that raises and lowers the Temple captive-ball target through a driver disc and linkage; switches 52 (up) and 53 (down) sit beside the driver disc."),
	7: ("Ark diverter (ramp)", "coil", "used", "23-1500 (090-5062-ND)", 1, "Diverter on the ramp that sends the ball toward the Ark."),
	8: ("Shaker motor (optional)", "motor", "optional", "Shaker motor kit 502-5027-00", 1, "Optional shaker motor kit; the manual shades the row and prints \"16 VAC / 12 VDC\". The 16 VAC feed (RED-WHT, J17-P7) comes through the coin-door interlock and goes to the shaker motor PCB 520-5065-00, which rectifies it for the motor marked +12VDC; Q8 switches the low side through the same board (PDF page 120)."),
	9: ("Left pop bumper", "coil", "used", "26-1200 (090-5044-ND)", 1, ""),
	10: ("Top pop bumper", "coil", "used", "26-1200 (090-5044-ND)", 1, ""),
	11: ("Bottom pop bumper", "coil", "used", "26-1200 (090-5044-ND)", 1, ""),
	12: ("Right pop bumper", "coil", "used", "26-1200 (090-5044-ND)", 1, ""),
	13: ("Left upper slingshot", "coil", "used", "23-800 (090-5001-ND)", 1, "Upper left slingshot (manual name \"L. SLINGSHOT (TOP)\") whose switch is 46."),
	14: ("Right upper slingshot", "coil", "used", "23-800 (090-5001-ND)", 1, "Upper right slingshot (manual name \"R. SLINGSHOT (TOP)\") whose switch is 47."),
	15: ("Left flipper", "coil", "used", "22-1080 (090-5032-ND)", 1, "Fused 3 A on the GRY-YEL feed."),
	16: ("Right flipper", "coil", "used", "22-1080 (090-5032-ND)", 1, "Fused 3 A on the BLU-YEL feed."),
	17: ("Left slingshot", "coil", "used", "23-800 (090-5001-ND)", 1, ""),
	18: ("Right slingshot", "coil", "used", "23-800 (090-5001-ND)", 1, ""),
	19: ("Flash: Temple of Doom", "flasher", "used", "#89 bulb (165-5000-89-HF)", 1, ""),
	20: ("Flash: Raiders", "flasher", "used", "#89 bulb (165-5000-89-HF)", 1, "The backbox wiring page (PDF page 112) prints the J7-P6 wire as VIO-YEL; the coil chart, the coil wiring page and the ROM print VIO-WHT."),
	21: ("Flash: slingshots", "flasher", "used", "#89 bulb (165-5000-89-HF)", 2, "Printed \"(X2)\": two flash lamps on the one drive, under red covers on the slingshots (PDF pages 11 and 66)."),
	22: ("Flash: Sankara Stone", "flasher", "used", "#89 bulb (165-5000-89-HF)", 1, ""),
	23: ("Flash: Kingdom", "flasher", "used", "#89 bulb (165-5000-89-HF)", 1, "The I/O board wiring page (PDF page 111) prints the control wire as VIO-VIO; the coil chart and the ROM print VIO-BLK."),
	24: ("Optional 5 V output (coin meter)", "coil", "optional", "Optional 5 VDC", 1, "Shaded optional position printed \"OPTIONAL (e.g. COIN METER)\"; the retained known-working script binds no callback to it. The ROM's Single Coil Test shows \"OPTIONAL COIL\" #24 (RED / VIO-GRY) but publishes no change when SELECT is pressed there, while the retained boot-start run shows public solenoid 24 pulsing six times across the six coin inputs and Start. The pulses do not line up with the inputs one by one: five rise before the sixth coin input and the last during the Start step. That is consistent with a coin meter."),
	25: ("Flash: ramp", "flasher", "used", "#89 bulb (165-5000-89-HF)", 2, "Printed \"(X2)\": two flash lamps on the one drive, under fluorescent-orange covers (PDF pages 11 and 66)."),
	26: ("Map eject", "coil", "used", "26-1200 (090-5044-ND)", 1, "Kicks out the ball held on the map eject switch 45."),
	27: ("Ark motor", "motor", "used", "Motor 511-5120-00", 1, "A 24 VDC 12 RPM motor (511-5120-00) in the Ark bottom assembly that opens and closes the Ark lid, emptying the four pinballs it holds into play; switches 50 (up) and 51 (down) report its ends."),
	28: ("Flash: back panel left", "flasher", "used", "#89 bulb (165-5000-89-HF)", 1, ""),
	29: ("Flash: Ark front", "flasher", "used", "#89 bulb (165-5000-89-HF)", 2, "Two flash lamps on the one drive: the location drawing DR.9 shows two in both of its views, and the parts pages count 15 #89 bulbs and 15 large bayonet sockets (PDF page 81), which is the 13 of the other flash lamps plus two here. The coil chart prints no \"(X2)\", and the I/O board wiring page (PDF page 111) prints \"X1\" with one lamp drawn."),
	30: ("Swordsman motor relay", "relay", "used", "Relay assembly 500-6700-00", 1, "Q30 energizes relay assembly 500-6700-00, whose contact switches 24 VAC to the Swordsman motor (manual name \"SWORDSMAN MOTOR / RELAY\"), a one-direction 12 RPM synchronous motor (041-5103-02, mounted upside-down) that opens and closes the Swordsman gate above the Map Room; switch 63 (back) and the opto interrupter 64 (forward) report its ends."),
	31: ("Flash: pop bumpers", "flasher", "used", "#89 bulb (165-5000-89-HF)", 3, "Printed \"(X3)\": three flash lamps on the one drive."),
	32: ("Flash: Crusade", "flasher", "used", "#89 bulb (165-5000-89-HF)", 1, ""),
}
# Solenoids the retained known-working script binds a SolCallback to.
SCRIPT_COILS = {1, 2, 3, 4, 5, 6, 7, 15, 16, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32}
# Pinned PinMAME types these public solenoids as #89 bulbs (sam.c, ij4_ branch): the manual's flasher list exactly.
PINMAME_BULB_TYPED = {19, 20, 21, 22, 23, 25, 28, 29, 31, 32}
# The ROM's Single Coil Test text per public solenoid (name, wires as printed), from the retained coil sweep.
COIL_ROM_NAMES: dict[int, tuple[str, str]] = {
	1: ("TROUGH UP-KICKER", "YEL-VIO / BRN-BLK"), 2: ("AUTO LAUNCH", "YEL-VIO / BRN-RED"), 3: ("ARK MAGNET", "VIO-YEL / BRN-ORG"), 4: ("GRAIL SCOOP EJECT", "YEL-VIO / BRN-YEL"),
	5: ("BALL STOP (RAMP)", "YEL-VIO / BRN-GRN"), 6: ("TEMPLE MOTOR/RELAY", "BRN / BRN-BLU"), 7: ("ARK DIVERTER", "YEL-VIO / BRN-VIO"), 8: ("SHAKER MOTOR (OPTIONAL)", "RED-WHT / BRN-GRY"),
	9: ("LEFT POP BUMPER", "YEL-VIO / BLU-BRN"), 10: ("TOP POP BUMPER", "YEL-VIO / BLU-RED"), 11: ("BOTTOM POP BUMPER", "YEL-VIO / BLU-ORG"), 12: ("RIGHT POP BUMPER", "YEL-VIO / BLU-YEL"),
	13: ("L. SLINGSHOT (TOP)", "BRN / BLU-GRN"), 14: ("R. SLINGSHOT (TOP)", "BRN / BLU-BLK"), 15: ("LEFT FLIPPER", "GRY-YEL / ORG-GRY"), 16: ("RIGHT FLIPPER", "BLU-YEL / ORG-VIO"),
	17: ("LEFT SLINGSHOT", "BRN / VIO-BRN"), 18: ("RIGHT SLINGSHOT", "BRN / VIO-RED"), 19: ("FLASH: TEMPLE OF DOOM", "ORG / VIO-ORG"), 20: ("FLASH: RAIDERS", "ORG / VIO-WHT"),
	21: ("FLASH: SLINGSHOT (X2)", "ORG / VIO-GRN"), 22: ("FLASH: SANKARA STONE", "ORG / VIO-BLU"), 23: ("FLASH: KINGDOM", "ORG / VIO-BLK"), 24: ("OPTIONAL COIL", "RED / VIO-GRY"),
	25: ("FLASH: RAMP (X2)", "ORG / BLK-BRN"), 26: ("MAP EJECT", "BRN / BLK-RED"), 27: ("ARK MOTOR", "BRN / BLK-ORG"), 28: ("FLASH: BACKPANEL LEFT", "ORG / BLK-YEL"),
	29: ("FLASH: ARK FRONT", "ORG / BLK-GRN"), 30: ("SWORDSMAN MOTOR/RELAY", "BRN / BLK-BLU"), 31: ("FLASH: POP BUMPER (X3)", "ORG / BLK-VIO"), 32: ("FLASH: CRUSADE", "ORG / BLK-GRY"),
	54: ("FLASH: ARK LEDS (X2) #36", "ORG / BLK / ORG-YEL"), 55: ("FLASH: SWORDSMAN LEDS #37", "ORG / BLK / ORG-GRN"), 56: ("FLASH: SKULL LEDS #38", "ORG / BLK / ORG-BLU"),
}


def output_id(address: int) -> str:
	label, kind = COILS[address][0], COILS[address][1]
	prefix = {"flasher": "flasher", "motor": "motor", "relay": "relay", "magnet": "magnet"}.get(kind, "coil")
	return f"{prefix}.{address}-{slug(label)}"


def coil_wiring(address: int) -> dict[str, Any]:
	wire, connection, volts = COIL_POWER.get(address, POWER_FLASH)
	return {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", "control_wire": CONTROL_WIRE[address - 1], "control_connection": CONTROL_CONNECTION[address - 1], "power_wire": wire, "power_connection": connection, "nominal_voltage_v": volts, "voltage_type": "ac" if address == 8 else "dc"}


def make_output(address: int, label: str, kind: str, availability: str, sources: tuple[str, ...], group: str = "pinmame.output.solenoid", manual_address: str | None = None, physical: dict[str, Any] | None = None, wiring: dict[str, Any] | None = None, stable_id: str | None = None) -> dict[str, Any]:
	namespace = {"pinmame.output.lamp": "pinmame.lamp", "pinmame.output.gi": "pinmame.gi", "physical.output.ticket": "manual.service-output"}.get(group, "pinmame.solenoid")
	result: dict[str, Any] = {"id": stable_id or f"device.{slug(label)}", "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(namespace, address, manual_address), "availability": availability, "provenance": provenance(*sources)}
	if physical:
		result["physical"] = physical
	if wiring:
		result["wiring"] = wiring
	return result


# LED flash boards on the AUX_DRV latch. public solenoid: (label, manual name, manual number, data bit, data wire, data pin, quantity)
AUX_LEDS: dict[int, tuple[str, str, int, str, str, str, int]] = {
	54: ("Flash: Ark LEDs", "FLASH: ARK LEDS (X2)", 36, "B3", "ORG-YEL", "J2-P5", 2),
	55: ("Flash: Swordsman LEDs", "FLASH: SWORDSMAN LEDS", 37, "B4", "ORG-GRN", "J2-P6", 1),
	56: ("Flash: Skull LEDs", "FLASH: SKULL LEDS", 38, "B5", "ORG-BLU", "J2-P7", 1),
}


def aux_led_output(address: int) -> dict[str, Any]:
	label, manual_name, number, bit, wire, pin, quantity = AUX_LEDS[address]
	notes = (
		f"Manual coil-chart row #{number} \"{manual_name}\" of the \"Aux. Out: LED Flash Lamps\" group: LED flash board PCB 520-5289-00, fed 20 VDC (ORANGE, J6-P10) and driven directly by data bit {bit} of the I/O Power Driver board's connector J2 ({wire} at {pin}) with no strobe. The board carries two LEDs. "
		"The board's wiring page (PDF page 157) prints the feed as +18 VDC and the ground as J16-P10>16, where the coil chart prints 20 VDC and J16-P9>15. "
		f"Pinned PinMAME publishes that latch bit (sam.c AUX_DRV 0x02400026, SAM_GAME_IJ4) on public solenoid {address} and types it as an LED output. "
		f"The retained known-working script binds this flasher to SolCallback({number}), a number pinned PinMAME never publishes, so its handler never fires there; a consumer binds public {address}."
	)
	if quantity > 1:
		notes += f" Printed \"(X{quantity})\": {quantity} LED boards on the one data line."
	if address in COIL_ROM_NAMES:
		rom_name, rom_wires = COIL_ROM_NAMES[address]
		notes += f" The ROM's Single Coil Test shows \"{rom_name}\" ({rom_wires}) and drives public solenoid {address}."
	wiring = {"board": "I/O Power Driver board", "control_wire": wire, "control_connection": pin, "power_wire": "ORANGE", "power_connection": "J6-P10", "nominal_voltage_v": 20, "voltage_type": "dc"}
	sources = (MANUAL, CORE, RT_COIL, SCRIPT) if address in COIL_ROM_NAMES else (MANUAL, CORE, SCRIPT)
	return make_output(address, label, "flasher", "used", sources, manual_address=f"#{number}", physical={"part_number": "LED PCB 520-5289-00", "quantity": quantity, "notes": notes}, wiring=wiring, stable_id=f"flasher.{address}-{slug(label)}")


# The optional ticket outputs of the auxiliary driver board: number -> (label, kind, pin, wire, note).
TICKET_OUTPUTS: dict[int, tuple[str, str, str, str, str]] = {
	33: ("Ticket advance", "control_signal", "J2-P3", "WHT", "Optional enable signal to the ticket dispenser board (Deltronics DL-1275 or compatible), not a coil. The wiring page prints \"AUX 1: TICKET ADVANCE ( ENABLE )\" and runs the white wire, with a 1K pull-up to 5 V, to the dispenser's \"Drive Signal (Tix. Enable)\" pin."),
	34: ("Ticket meter", "coil", "J2-P4", "BRN", "Optional electromechanical ticket counter, printed \"AUX 2: TICKET METER\", fed 5 V."),
	35: ("Ticket switched ground", "control_signal", "J2-P7", "BLK-WHT", "Optional switched ground to the ticket dispenser board, not a coil, printed \"AUX 3: SWITCHED GROUND\"."),
}
TICKET_TAIL = (
	"The board sits in the backbox and is wired as the manual's auxiliary driver page shows (PDF page 155); the coil wiring page says #33-#35 apply when a ticket dispenser and meter are fitted and Standard Adjustment 56, Ticket Dispenser, is YES (PDF page 111). "
	"The page gives no transistor for each output. On fresh NVRAM the ROM's Single Coil Test goes from #32 to #36 and skips them. "
	"Pinned PinMAME publishes nothing for these outputs: public solenoid 33 is the synthetic game-on state, not #33 here."
)


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, (label, kind, availability, part, quantity, note) in COILS.items():
		physical: dict[str, Any] = {"part_number": part, "quantity": quantity}
		sentences = [note] if note else []
		if address in COIL_ROM_NAMES and address != 24:
			rom_name, rom_wires = COIL_ROM_NAMES[address]
			sentences.append(f"The ROM's Single Coil Test shows \"{rom_name}\" ({rom_wires}) for this output and drives public solenoid {address} when SELECT is pressed.")
		if address in PINMAME_BULB_TYPED:
			sentences.append("Pinned PinMAME types this public solenoid as a #89 bulb output, so a consumer receives a smoothed filament brightness.")
		physical["notes"] = " ".join(sentences) if sentences else "Coil as listed in the manual's coils chart."
		sources = (MANUAL, RT_COIL, CORE, SCRIPT) if address in SCRIPT_COILS else (MANUAL, RT_COIL, CORE)
		if address == 24:
			sources += (RT_BOOT,)
		items.append(make_output(address, label, kind, availability, sources, manual_address=f"Q{address}", physical=physical, wiring=coil_wiring(address), stable_id=output_id(address)))
	items.append(make_output(33, "PinMAME S.A.M. game-on state", "virtual", "used", (CORE,), physical={"notes": "Synthetic S.A.M. fast-flip game-on state that pinned PinMAME publishes on public solenoid 33 (sam.c SAM_FASTFLIPSOL): it is 1 while the ROM's RAM byte at the driver's fast-flip address reads 1. Pinned sam.c carries a fast-flip address for ij4_210 only (0x01072dea), so the older Indiana Jones drivers never assert it. It is not a driver-board transistor. The retained boot-start run never reaches a game in progress (the host supplies no ball travel, and Start did not begin a game), so no retained run observes 33 asserted."}, stable_id="virtual.game-on"))
	for address, (label, kind, pin, wire, note) in TICKET_OUTPUTS.items():
		items.append(make_output(address, label, kind, "optional", (MANUAL, CORE, RT_COIL), group="physical.output.ticket", manual_address=f"#{address}", stable_id=f"output.ticket.{address}-{slug(label)}",
			wiring={"board": "Auxiliary (3X transistor) driver PCB 520-5068-01", "control_wire": wire, "control_connection": pin}, physical={"notes": note + " " + TICKET_TAIL}))
	for address in range(51, 67):
		if address in AUX_LEDS:
			items.append(aux_led_output(address))
			continue
		note = "Public custom-solenoid space of the S.A.M. platform. For Indiana Jones pinned PinMAME writes only 54-56 (the AUX_DRV LED flash bits), so nothing publishes state here."
		if address == 57:
			note += " Pinned sam.c's LED output typing for the Skull LEDs spans two addresses (56 and 57), so 57 carries an LED output type but no state."
		items.append(make_output(address, f"Unused S.A.M. auxiliary address {address}", "virtual", "unused", (CORE,), physical={"notes": note}, stable_id=f"virtual.aux-{address}"))
	return items


# --------------------------------------------------------------------------------------------
# Lamps and G.I.
# --------------------------------------------------------------------------------------------

# Column 07 of the lamp grid prints no IC.
LAMP_COLUMN = [("IC-U17", "YEL-BRN", "J13-P9"), ("IC-U16", "YEL-RED", "J13-P8"), ("IC-U15", "YEL-ORG", "J13-P7"), ("IC-U14", "YEL-BLK", "J13-P6"), ("IC-U13", "YEL-GRN", "J13-P5"), ("IC-U12", "YEL-BLU", "J13-P4"), ("", "YEL-VIO", "J13-P3"), ("IC-U10", "YEL-GRY", "J13-P1")]
LAMP_ROW = [("Q33", "RED-BRN", "J12-P1"), ("Q34", "RED-BLK", "J12-P2"), ("Q35", "RED-ORG", "J12-P3"), ("Q36", "RED-YEL", "J12-P4"), ("Q37", "RED-GRN", "J12-P5"), ("Q38", "RED-BLU", "J12-P6"), ("Q39", "RED-VIO", "J12-P8"), ("Q40", "RED-GRY", "J12-P9"), ("Q41", "RED-WHT", "J12-P10"), ("Q42", "RED", "J12-P11")]

# address: (label, manual name, ROM lamp-test name, bulb key)
LAMPS: dict[int, tuple[str, str, str, str]] = {
	1: ("Start button", "START BUTTON", "START BUTTON", "555"), 2: ("Tournament Start button", "TOURNAMENT START BUTTON", "TOURNAMENT START BUTTON", "555"),
	7: ("Last Crusade", "LAST CRUSADE", "LAST CRUSADE", "44"), 8: ("Crusade arrow", "CRUSADE ARROW", "CRUSADE ARROW", "44"),
	9: ("Raiders 5 (top)", "RAIDERS #5 (TOP)", "RAIDERS #5 (TOP)", "555"), 10: ("Raiders 4", "RAIDERS #4", "RAIDERS #4", "555"), 11: ("Raiders 3", "RAIDERS #3", "RAIDERS #3", "555"), 12: ("Light Mystery", "LITE MYSTERY", "LIGHT MYSTERY", "555"),
	13: ("Right special", "RIGHT SPECIAL", "RIGHT SPECIAL", "555"), 14: ("Raiders 2", "RAIDERS #2", "RAIDERS #2", "555"), 15: ("Shoot again", "SHOOT AGAIN", "SHOOT AGAIN", "555"), 16: ("Raiders 1 (bottom)", "RAIDERS #1 (BOT)", "RAIDERS #1 (BOT)", "555"),
	19: ("INDY letter D", "IN ( D ) Y", "IN(D)Y", "555"), 20: ("INDY letter N", "I ( N ) DY", "I(N)DY", "555"), 21: ("Skill: Indy Jones", "SKILL: INDY JONES", "SKILL: INDY JONES", "555"), 22: ("Skill: Cairo Swordsman", "SKILL: CAIRO SWORDSMAN", "SKILL: CAIRO SWORDSMAN", "555"),
	23: ("Skill: Mystery", "SKILL: MYSTERY", "SKILL: MYSTERY", "555"), 24: ("Skill: Super Pops", "SKILL: SUPER POPS", "SKILL: SUPER POPS", "555"),
	25: ("Skill: Advance Scene", "SKILL: ADVANCE SCENE", "SKILL: ADVANCE SCENE", "555"), 26: ("Right orbit arrow", "RIGHT ORBIT ARROW", "RIGHT ORBIT ARROW", "555"), 27: ("INDY letter I", "( I ) NDY", "(I)NDY", "555"), 28: ("JONES letter J", "( J ) ONES", "(J)ONES", "555"),
	29: ("JONES letter O", "J ( O ) NES", "J(O)NES", "555"), 30: ("JONES letter N", "JO ( N ) ES", "JO(N)ES", "555"), 31: ("JONES letter E", "JON ( E ) S", "JON(E)S", "555"), 32: ("JONES letter S", "JONE ( S )", "JONE(S)", "555"),
	33: ("Extra ball", "EXTRA BALL", "EXTRA BALL", "555"), 34: ("Right ramp arrow", "RIGHT RAMP ARROW", "RIGHT RAMP ARROW", "555"), 35: ("Temple 5 (top)", "TEMPLE #5 (TOP)", "TEMPLE #5 (TOP)", "555"), 36: ("Temple 4", "TEMPLE #4", "TEMPLE #4", "555"),
	37: ("Temple 3", "TEMPLE #3", "TEMPLE #3", "555"), 38: ("Temple 2", "TEMPLE #2", "TEMPLE #2", "555"), 39: ("Temple 1 (bottom)", "TEMPLE #1 (BOT)", "TEMPLE #1 (BOT)", "555"),
	41: ("MAP letter M", "( M ) AP", "(M)AP", "555"), 42: ("MAP letter A", "M ( A ) P", "M(A)P", "555"), 43: ("MAP letter P", "MA ( P )", "MA(P)", "555"),
	45: ("Kingdom", "KINGDOM", "KINGDOM", "555"), 46: ("2X Marks the Spot", "2X MARKS THE SPOT", "X MARKS THE SPOT", "555"), 47: ("8-Ball", "8-BALL", "8-BALL", "555"), 48: ("Cairo Swordsman", "CAIRO SWORDSMAN", "CAIRO SWORDSMAN", "555"),
	49: ("Crusade 5 (top)", "CRUSADE #5 (TOP)", "CRUSADE #5 (TOP)", "555"), 50: ("Crusade 4", "CRUSADE #4", "CRUSADE #4", "555"), 51: ("Crusade 3", "CRUSADE #3", "CRUSADE #3", "555"), 52: ("Crusade 2", "CRUSADE #2", "CRUSADE #2", "555"),
	53: ("Crusade 1 (bottom)", "CRUSADE #1 (BOT)", "CRUSADE #1 (BOT)", "555"), 54: ("Right spinner", "RIGHT SPINNER", "RIGHT SPINNER", "555"), 55: ("Left spinner", "LEFT SPINNER", "LEFT SPINNER", "555"), 56: ("Left orbit arrow", "LEFT ORBIT ARROW", "LEFT ORBIT ARROW", "555"),
	60: ("Left bumper", "LEFT BUMPER", "LEFT BUMPER", "led"), 61: ("Top bumper", "TOP BUMPER", "TOP BUMPER", "led"), 62: ("Bottom bumper", "BOTTOM BUMPER", "BOTTOM BUMPER", "led"), 63: ("Right bumper", "RIGHT BUMPER", "RIGHT BUMPER", "led"),
	64: ("Temple arrow", "TEMPLE ARROW", "TEMPLE ARROW", "555"), 65: ("Temple of Doom", "TEMPLE OF DOOM", "TEMPLE OF DOOM", "44"),
	66: ("Kingdom 5 (top)", "KINGDOM #5 (TOP)", "KINGDOM #5 (TOP)", "555"), 67: ("Kingdom 4", "KINGDOM #4", "KINGDOM #4", "555"), 68: ("Kingdom 3", "KINGDOM #3", "KINGDOM #3", "555"), 69: ("Kingdom 2", "KINGDOM #2", "KINGDOM #2", "555"),
	70: ("Left special", "LEFT SPECIAL", "LEFT SPECIAL", "555"), 71: ("Raiders arrow", "RAIDERS ARROW", "RAIDERS ARROW", "555"), 72: ("Kingdom 1 (bottom)", "KINGDOM #1 (BOT)", "KINGDOM #1 (BOT)", "555"),
	73: ("Mystery", "MYSTERY", "MYSTERY", "44amber"), 77: ("INDY letter Y", "IND ( Y )", "IND(Y)", "555"), 79: ("Raiders", "RAIDERS", "RAIDERS", "555"), 80: ("Grail", "GRAIL", "GRAIL", "555amber"),
}
LAMP_UNUSED = [n for n in range(1, 81) if n not in LAMPS]
LAMP_BULBS = {
	"555": ("165-5002-00", "#555 clear wedge-base bulb (printed \"#555 Clear\")"),
	"44": ("165-5000-44-HF", "#44 clear heavy-filament bulb (printed \"#44 Clear\")"),
	"44amber": ("165-5053-03-HF", "#44 amber heavy-filament bulb (printed \"#44 Amber\")"),
	"555amber": ("165-5054-03", "#555 amber wedge-base bulb, as the Holy Grail parts page (PDF page 107) and the bulb table (PDF page 82, one amber #555 in the game) list it; the lamp grid prints \"#555 Clear\" 165-5002-00"),
	"led": ("112-5024-08", "white LED on a wedge base (printed \"LED WB WHT\")"),
}
DOTS_LAMPS = {60, 61, 62, 63, 80}
# The 20-lamp insert PCB 520-5287-00 (PDF pages 152-154): connector -> (row pin, lamps in socket order with their column pins).
INSERT_PCB = (
	("J1", 1, 1, ((9, 2), (10, 3), (11, 4), (14, 5), (16, 6))),
	("J1", 8, 6, ((35, 9), (36, 10), (37, 11), (38, 12), (39, 13))),
	("J2", 1, 11, ((49, 2), (50, 3), (51, 4), (52, 5), (53, 6))),
	("J2", 9, 16, ((66, 10), (67, 11), (68, 12), (69, 13), (72, 14))),
)
# lamp -> (socket number, connector, column pin, row pin)
INSERT_SOCKETS = {lamp: (first + offset, connector, pin, row_pin) for connector, row_pin, first, lamps in INSERT_PCB for offset, (lamp, pin) in enumerate(lamps)}
# The two lamps of the Holy Grail assembly (PDF page 107); neither is an insert.
GRAIL_LAMPS = {73: "Holy Grail assembly, on the plastic plate under the cup, above the playfield", 80: "Holy Grail assembly, inside the cup, above the playfield"}


def lamp_id(address: int) -> str:
	label = LAMPS[address][0] if address in LAMPS else f"Unused lamp {address}"
	return f"lamp.{address}-{slug(label)}"


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 81):
		ic, drive_wire, drive_pin = LAMP_COLUMN[(address - 1) % 8]
		transistor, return_wire, return_pin = LAMP_ROW[(address - 1) // 8]
		if address in LAMPS:
			label, manual_name, rom_name, bulb = LAMPS[address]
			part, bulb_text = LAMP_BULBS[bulb]
			notes = [f"Manual name \"{manual_name}\"; the ROM's Single Lamp Test prints \"{rom_name}\" with the wire colours {drive_wire} / {return_wire} and lights public lamp {address}.", f"Printed bulb: {bulb_text}."]
			physical: dict[str, Any] = {"part_number": part, "quantity": 1}
			if address in {1, 2}:
				physical["location"] = "Cabinet front start button" if address == 1 else "Cabinet front tournament start button"
				notes.append("Cabinet lamp.")
			elif address in GRAIL_LAMPS:
				physical["location"] = GRAIL_LAMPS[address]
			elif bulb == "led":
				physical["location"] = "Pop bumper, above the playfield"
			else:
				physical["location"] = "Below the playfield (insert lamp)"
			if address in INSERT_SOCKETS:
				socket, connector, column_pin, row_pin = INSERT_SOCKETS[address]
				notes.append(f"Socket LMP{socket} with diode D{socket} on the 20-lamp insert PCB 520-5287-00: the {drive_wire} column wire enters at the PCB's {connector}-P{column_pin} and the {return_wire} row wire at {connector}-P{row_pin} (PDF pages 152-154).")
			if address in DOTS_LAMPS:
				notes.append("Printed D.O.T.S.: the lamp's diode is on a playfield terminal strip.")
			if address == 27:
				notes.append("Pinned PinMAME types public lamp 27 as an LED strobe output (sam.c comment \"Bumper 3 LEDs\"), but the manual and the ROM's lamp test put the INDY letter I insert, a #555 bulb, at lamp 27, and the bumper LEDs are lamps 60-63; a consumer receives an LED-shaped brightness for a filament insert at this address.")
			physical["notes"] = " ".join(notes)
			availability = "used"
			sources: tuple[str, ...] = (MANUAL, RT_LAMP, CORE) if address in {1, 2} else (MANUAL, RT_LAMP, CORE, SCRIPT)
		else:
			label = f"Unused lamp {address}"
			physical = {"notes": f"Printed NOT USED (shaded, no bulb and no part) in the manual's lamp grid; the ROM's lamp test still steps through the address and prints \"NOT USED #{address}\"."}
			availability = "unused"
			sources = (MANUAL, RT_LAMP, CORE)
		wiring: dict[str, Any] = {"board": "I/O Power Driver board lamp matrix", "driver_transistor": transistor, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "nominal_voltage_v": 18, "voltage_type": "dc"}
		if ic:
			wiring["return_component"] = ic
		items.append(make_output(address, label, "lamp", availability, sources, group="pinmame.output.lamp", manual_address=str(address), physical=physical, wiring=wiring, stable_id=lamp_id(address)))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	notes = (
		"PinMAME publishes one aggregate GI channel (public GI 0): the G.I. relay RLY1 on the I/O Power Driver board (520-5249-00), driven by Q44 from the U21 data latch, switches the 5.7 VAC feed of all four fused general-illumination circuits on connector J15. "
		"The manual's G.I. wiring page lists circuit 1 (F1, BRN-WHT to WHT-BRN, J15-P6 to P1): 14 #44 bulbs, mainly the upper left corner; circuit 2 (F2, YELLOW to WHT-YEL, J15-P7 to P2): 14 #44 and 2 #555 bulbs, mainly the left playfield and the upper right corner; "
		"circuit 3 (F3, GREEN to WHT-GRN, J15-P8 to P3): 10 #44 bulbs on the back panel plus 2 #555 bulbs on the coin door (the page prints 3 for the European door, which would make 61 in all); circuit 4 (F4, VIOLET to WHT-VIO, J15-P9 to P4): 16 #44 and 2 #555 bulbs, the main right playfield. "
		"G.I. lamps above the playfield are #555 bulbs, and the manual notes the quantities may change during production."
	)
	return [make_output(0, "General illumination", "gi", "used", (MANUAL, CORE, RT_BOOT), group="pinmame.output.gi", manual_address="GI-0", physical={"location": "Playfield, back panel and coin door", "quantity": 60, "notes": notes}, stable_id="gi.master")]


def outputs() -> list[dict[str, Any]]:
	return solenoid_outputs() + lamp_outputs() + gi_outputs()

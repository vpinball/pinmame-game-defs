"""Names, parts and notes of Stern Wheel of Fortune (2007) for ``sam_devices``.

The names and wire colours are the ones that the ROM's own switch, coil, lamp and wheel LED tests print; the parts come from
the service manual.
"""

from __future__ import annotations

import sam_devices as sam
from sam_devices import CORE, LAMP_GROUP, Coil, Dedicated, Game, Lamp, Switch

STEM = "wheel-of-fortune-2007"
MANUAL = "manual.stern.wheel-of-fortune.2007"
IPDB = "ipdb.machine-5254"
ROM = "rom.stern.wheel-of-fortune"
TABLE, SCRIPT = "vpx-table.wof-stern-2007", "vpx-script.wof-stern-2007"
PHOTOS = "photos.wheel-of-fortune.2027-01-01"
REGISTER = "register.wheel-of-fortune.2027-01-01"
CAMERAS = "cameras.wheel-of-fortune.2027-01-01"
WHEEL_BOARD = "wheel-board.wheel-of-fortune.2027-01-01"
RT_SWITCH, RT_COIL, RT_LAMP, RT_LED, RT_MOTOR, RT_DOT, RT_PLAY, RT_BANK = (
	f"runtime.{STEM}.{kind}" for kind in ("switch-test-sweep", "coil-sweep", "lamp-sweep", "wheel-led-sweep", "wheel-motor-test", "mini-display-test", "gameplay-probe", "drop-bank-probe"))

RETURNS = ("WHT-BRN", "WHT-RED", "WHT-ORG", "WHT-YEL", "WHT-GRN", "WHT-BLU", "WHT-VIO", "WHT-GRY", "TAN-BLK", "TAN-RED", "TAN-ORG", "TAN-YEL", "TAN-GRN", "TAN-BLU", "TAN-VIO", "TAN-WHT")
RUN = (SCRIPT, RT_PLAY)

LANE = "Rollover switch assembly whose wire comes up through the lane's slot."
TARGET = "Stand-up target assembly."
BUMPER_SWITCH = "Bumper stack switch with a spoon actuator 180-5015-04 below the bumper (PDF page 89, item 17)."
BUMPER_TABLE = " The retained table pulses the right bumper's 31 correctly but 30 from the bottom bumper and 32 from the left one, so those two fire each other's coil."
SLING = "Two stack (blade) switches 180-5054-00 on one address, one on each side of the kicker arm (PDF page 88, item 7, \"2/per\"); only one of them carries a diode."
TROUGH_ROLLER = "One of the trough's three Micro Switches (Roller Actuator, Lite-Force) 180-5119-02 (PDF page 85, item 9), each with a 1N4004 diode."
TROUGH_OPTO = "A beam of the trough's dual opto boards, transmitter 515-0173-00 and receiver 515-0174-00 (PDF page 85, items 12 and 13)."
CONTESTANT = "Stand-up target in the contestant's colour, in front of the bobble-head. In play the ROM answers a hit with the contestant's jump and flash lamp."
DROP = "Slotted opto board 520-5255-00 behind the target (PDF page 93, item 7); the falling target's flag enters the slot. Closed while the target is down."
RAMP_GATE = "Microswitch on a wire gate (part 180-5087-00)."
BEAM = "A pair of opto boards 500-6775-01 (PDF pages {page}) works through the opto transceiver amplifier board 520-5239-01 (PDF page 151). The ball interrupts the beam."

SWITCHES = {
	1: Switch("Center drain, left", "CENTER DRAIN (L)", "microswitch", LANE + " It lies in the drain between the flippers.", (MANUAL, *RUN), "500-6227-04"), 2: Switch("Center drain, right", "CENTER DRAIN (R)", "microswitch", LANE + " It lies in the drain between the flippers.", (MANUAL, *RUN), "500-6227-03"),
	6: Switch("Left ramp made", "LEFT RAMP MADE", "microswitch", RAMP_GATE + " It hangs at the ramp's exit (PDF page 103).", (MANUAL, *RUN), "180-5087-00", "Left plastic ramp, exit gate", True),
	7: Switch("MULTIBALL target U", "M(U)LTIBALL", "leaf", TARGET, (MANUAL, *RUN), "515-7568-04", pulse=True), 8: Switch("MULTIBALL target M", "(M)ULTIBALL", "leaf", TARGET, (MANUAL, *RUN), "515-7568-04", pulse=True),
	9: Switch("MULTIBALL target B", "MULTI(B)ALL", "leaf", TARGET, (MANUAL, *RUN), "515-7568-04", pulse=True), 10: Switch("MULTIBALL target A", "MULTIB(A)LL", "leaf", TARGET, (MANUAL, *RUN), "515-7568-04", pulse=True),
	11: Switch("MULTIBALL target first L", "MULTIBA(L)L", "leaf", TARGET + " The first L of BALL.", (MANUAL, *RUN), "515-7568-04", pulse=True), 12: Switch("MULTIBALL target last L", "MULTIBAL(L)", "leaf", TARGET + " The last L of BALL.", (MANUAL, *RUN), "515-7568-04", pulse=True),
	13: Switch("MULTIBALL target L of MULTI", "MU(L)TIBALL", "leaf", TARGET + " The L of MULTI.", (MANUAL, *RUN), "515-7581-04", pulse=True), 14: Switch("MULTIBALL target I", "MULT(I)BALL", "leaf", TARGET, (MANUAL, *RUN), "515-7581-04", pulse=True),
	61: Switch("MULTIBALL target T", "MUL(T)IBALL", "leaf", TARGET, (MANUAL, *RUN), "515-7581-04", pulse=True),
	15: Switch("Tournament Start button", "TOURNAMENT START", "button", "Push button with a lamp in the cabinet's front.", (MANUAL,), "180-5174-00", "Cabinet front", True, ("cabinet.tournament",)),
	16: Switch("Start button", "START BUTTON", "button", "Push button with a lamp in the cabinet's front.", (MANUAL, RT_PLAY), "180-5174-00", "Cabinet front", True, ("cabinet.start",)),
	18: Switch("Trough position 4 (left)", "TROUGH #4 (L)", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough, far end", closed_at_start=True), 19: Switch("Trough position 3", "TROUGH #3", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough", closed_at_start=True),
	20: Switch("Trough position 2", "TROUGH #2", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough", closed_at_start=True),
	21: Switch("Trough position 1 (right, at the up-kicker)", "TROUGH #1 (R)", "opto", TROUGH_OPTO + " The manual calls it the VUK opto.", (MANUAL, *RUN), "515-0174-00", "Ball trough, at the up-kicker", closed_at_start=True),
	22: Switch("Trough jam", "TROUGH JAM", "opto", TROUGH_OPTO + " The manual calls it the stack opto. A ball on its way out crosses it for a moment; it stays interrupted only when a second ball lies on top of the one at the up-kicker.", (MANUAL, SCRIPT), "515-0174-00", "Ball trough, above the up-kicker", True),
	23: Switch("Shooter lane", "SHOOTER LANE", "microswitch", "Rollover switch of the shooter lane, assembly 500-6096-00.", (MANUAL, *RUN), "180-5157-00"),
	24: Switch("Left outlane, top", "LEFT OUTLANE (TOP)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-04"), 29: Switch("Right outlane, top", "RIGHT OUTLANE (TOP)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-03"),
	42: Switch("Left outlane, bottom", "L. OUTLANE (BOTTOM)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-04"), 43: Switch("Right outlane, bottom", "R. OUTLANE (BOTTOM)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-04"),
	25: Switch("Left return lane", "LEFT RETURN", "microswitch", LANE, (MANUAL, *RUN), "500-6227-03"), 28: Switch("Right return lane", "RIGHT RETURN", "microswitch", LANE, (MANUAL, *RUN), "500-6227-04"),
	26: Switch("Left slingshot", "LEFT SLINGSHOT", "leaf", SLING, (MANUAL, *RUN), "180-5054-00", pulse=True, quantity=2), 27: Switch("Right slingshot", "RIGHT SLINGSHOT", "leaf", SLING, (MANUAL, *RUN), "180-5054-00", pulse=True, quantity=2),
	30: Switch("Left pop bumper", "LEFT BUMPER", "leaf", BUMPER_SWITCH + BUMPER_TABLE, (MANUAL, *RUN), "180-5015-04", pulse=True), 31: Switch("Right pop bumper", "RIGHT BUMPER", "leaf", BUMPER_SWITCH + BUMPER_TABLE, (MANUAL, *RUN), "180-5015-04", pulse=True),
	32: Switch("Bottom pop bumper", "BOTTOM BUMPER", "leaf", BUMPER_SWITCH + BUMPER_TABLE, (MANUAL, *RUN), "180-5015-04", pulse=True),
	33: Switch("Mini ramp lock", "MINI-RAMP (LOCK)", "microswitch", LANE + " It lies behind the mini ramp, where the down-post of coil 22 holds the ball.", (MANUAL, *RUN), "500-6227-03"),
	36: Switch("Red contestant target", "RED CONTESTANT", "leaf", CONTESTANT + " Red is Lonnie.", (MANUAL, *RUN), "515-7568-02", pulse=True), 37: Switch("Yellow contestant target", "YELLOW CONTESTANT", "leaf", CONTESTANT + " Yellow is Maria.", (MANUAL, *RUN), "515-7568-06", pulse=True),
	38: Switch("Blue contestant target", "BLUE CONTESTANT", "leaf", CONTESTANT + " Blue is Keith.", (MANUAL, *RUN), "515-7568-05", pulse=True),
	39: Switch("In-line drop target, front", "DROP TARGET FRONT", "opto", DROP, (MANUAL, *RUN), "520-5255-00"), 40: Switch("In-line drop target, middle", "DROP TARGET MIDDLE", "opto", DROP, (MANUAL, *RUN), "520-5255-00"), 41: Switch("In-line drop target, back", "DROP TARGET BACK", "opto", DROP, (MANUAL, *RUN), "520-5255-00"),
	45: Switch("Wild Card lane", "WILD CARD LANE", "microswitch", LANE, (MANUAL, *RUN), "500-6227-04"),
	47: Switch("Wheel home", "WHEEL HOME", "opto", "Slotted opto OPTO1 on the wheel's board 520-5283-00 (PDF pages 98, 99 and 152 to 155). The flag bracket 535-0042-00 on the turning hub passes through it once a turn. In the ROM's Wheel Motor Test the wheel stops when this switch closes. With mechanics mask 1 pinned PinMAME turns a wheel of its own from outputs 4 and 6 and closes public 47 at 358 to 360 of 360 positions.", (MANUAL, RT_MOTOR, SCRIPT), "520-5283-00", "On the wheel's board, behind the wheel", True),
	50: Switch("Skill shot made", "SKILL SHOT MADE", "microswitch", RAMP_GATE + " It hangs at the exit of the skill shot's part of the right plastic ramp (PDF page 105).", (MANUAL, *RUN), "180-5087-00", "Right plastic ramp, skill shot exit", True),
	51: Switch("Right ramp made", "RIGHT RAMP MADE", "opto", BEAM.format(page="104 and 105"), (MANUAL, *RUN), "500-6775-01", "Right plastic ramp", True),
	52: Switch("Left ramp entered", "LEFT RAMP ENTER", "microswitch", RAMP_GATE + " It hangs at the ramp's entrance (PDF page 103).", (MANUAL, *RUN), "180-5087-00", "Left plastic ramp, entrance gate", True),
	53: Switch("Center ramp made", "CENTER RAMP MADE", "opto", BEAM.format(page="105 and 106"), (MANUAL, *RUN), "500-6775-01", "Wire ramp behind the center ramp", True),
	57: Switch("Left orbit, top", "LEFT ORBIT (TOP)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-03"), 58: Switch("Left orbit, bottom", "LEFT ORBIT (BOTTOM)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-03"),
	59: Switch("Right orbit, top", "RIGHT ORBIT (TOP)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-03"), 60: Switch("Right orbit, bottom", "R. ORBIT (BOTTOM)", "microswitch", LANE, (MANUAL, *RUN), "500-6227-04"),
}

DOOR = "Coin door switch 180-5204-00 (PDF page 6, {name})."
GENERIC = "The ROM prints only a generic name for this bit, and the manual's chart calls it not used."
EOS = "Power (EOS / End-of-Stroke) Switch 180-5149-00 of the flipper assembly ({page}, item 3). normally_closed is true: the flipper's crank opens this contact at the end of the stroke (the flipper circuit on PDF page 117 draws it closed). PinMAME makes the public bit from the button next to it, so it does not show what the contact does."
NO_UPPER = "No upper flipper is fitted: the manual's chart calls this input not used."
BRACKET, BRACKET_NOTE = "Coin door, service buttons", "One of the four push buttons inside the coin door."
DEDICATED = {
	1: Dedicated("Left coin slot", "LEFT COIN SLOT", "button", "used", DOOR.format(name="D-1"), (MANUAL, RT_PLAY), "180-5204-00", "Coin door", "cabinet.coin.left", pulse=True),
	2: Dedicated("Center coin slot", "CENTER COIN SLOT", "button", "used", DOOR.format(name="D-2"), (MANUAL,), "180-5204-00", "Coin door", "cabinet.coin.center", pulse=True),
	3: Dedicated("Right coin slot", "RIGHT COIN SLOT", "button", "used", DOOR.format(name="D-3"), (MANUAL,), "180-5204-00", "Coin door", "cabinet.coin.right", pulse=True),
	4: Dedicated("Fourth coin slot", "FOURTH COIN SLOT", "button", "optional", DOOR.format(name="D-4") + " It serves doors with more than three coin slots.", (MANUAL,), "180-5204-00", "Coin door (if used)", "cabinet.coin.fourth", pulse=True),
	5: Dedicated("Fifth coin slot", "FIFTH COIN SLOT", "button", "optional", "The chart marks the input \"IF USED\" and gives no part (PDF page 6, D-5). It serves doors with more than three coin slots.", (MANUAL,), "", "Coin door (if used)", "cabinet.coin.fifth", pulse=True),
	6: Dedicated("Unused dedicated switch D6", "DEDICATED SW. #6", "unknown", "unused", GENERIC, (MANUAL,)), 7: Dedicated("Unused dedicated switch D7", "DEDICATED SW. #7", "unknown", "unused", GENERIC, (MANUAL,)), 8: Dedicated("Unused dedicated switch D8", "DEDICATED SW. #8", "unknown", "unused", GENERIC, (MANUAL,)),
	9: Dedicated("Left flipper button", "L. FLIPPER BUTTON", "button", "used", "Flipper button switch in the cabinet. The ROM fires coil 15 while public 84 is held.", (MANUAL, *RUN), "180-5160-01", "Cabinet side, left", "flipper.lower.left.button"),
	10: Dedicated("Left flipper end-of-stroke", "LEFT FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 86"), (MANUAL,), "180-5149-00", "Left flipper assembly 500-6543-13-ND", "flipper.lower.left.eos", True),
	11: Dedicated("Right flipper button", "R. FLIPPER BUTTON", "button", "used", "Flipper button switch in the cabinet. The ROM fires coil 16 while public 82 is held.", (MANUAL, *RUN), "180-5160-01", "Cabinet side, right", "flipper.lower.right.button"),
	12: Dedicated("Right flipper end-of-stroke", "RIGHT FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 87"), (MANUAL,), "180-5149-00", "Right flipper assembly 500-6543-03-ND", "flipper.lower.right.eos", True),
	**{n: Dedicated(f"Unused dedicated switch D{n}", f"DEDICATED SW. #{n}", "unknown", "unused", NO_UPPER, (MANUAL,)) for n in range(13, 17)},
	17: Dedicated("Pendulum tilt", "TILT PENDULUM", "tilt", "used", "Plumb-bob tilt in the cabinet: a hanger bracket 535-5319-00 and a contact wire 535-7563-01 (PDF page 7, note on D-17). The contact closes when the bob touches the wire.", (MANUAL, SCRIPT), "535-7563-01", "Cabinet, plumb-bob tilt", "cabinet.tilt"),
	18: Dedicated("Slam tilt", "SLAM TILT", "tilt", "optional", "The chart calls it optional and gives the kit 502-5032-00. An open contact is its rest: the gameplay probe holds public -6 at 0 through a whole game without a slam tilt.", (MANUAL, RT_PLAY), "502-5032-00", "Coin door (if fitted)", "cabinet.slam-tilt"),
	19: Dedicated("Ticket notch", "TICKET NOTCH", "unknown", "optional", "Input for an optional ticket dispenser, marked \"IF USED\" in the chart.", (MANUAL,), "180-5119-02", "Ticket dispenser (if fitted)", "service.ticket", pulse=True),
	20: Dedicated("Unused dedicated switch D20", "DEDICATED SW. #20", "unknown", "unused", GENERIC, (MANUAL,)),
	21: Dedicated("Coin-door Back button", "BACK", "button", "used", BRACKET_NOTE + " Green.", (MANUAL,), "180-5192-04", BRACKET, "service.back"), 22: Dedicated("Coin-door Minus button", "MINUS", "button", "used", BRACKET_NOTE + " Red.", (MANUAL,), "180-5192-02", BRACKET, "service.down"),
	23: Dedicated("Coin-door Plus button", "PLUS", "button", "used", BRACKET_NOTE + " Red.", (MANUAL,), "180-5192-02", BRACKET, "service.up"), 24: Dedicated("Coin-door Select button", "SELECT", "button", "used", BRACKET_NOTE + " Black.", (MANUAL,), "180-5192-00", BRACKET, "service.enter"),
}

STEPPER = ("One of the four windings of the wheel's six-wire stepper motor 511-5072-00 (Lin Engineering 4118570-RO, 12 V; PDF page 99, item 1); the yellow and white leads carry the supply. The ROM keeps two windings on at a time and steps them in the order 4, 6, 5, 7 for one direction and 4, 7, 5, 6 for the other. "
           "The Single Coil Test leaves #4 to #7 out; the Wheel Motor Test drives them. The chart puts the red, blue, green and black lead on #4 to #7, the ROM's list of names black, red, blue and green.")
FLASH = "#89 bulb."
COILS = {
	1: Coil("Trough up-kicker", "coil", "TROUGH UP-KICKER", "YEL-VIO", "Lifts the ball at switch 21 out of the trough into the shooter lane (PDF page 85, item 4).", (MANUAL, *RUN), "26-1200 (090-5044-ND)", assembly="500-6318-14-ND"),
	2: Coil("Auto launch", "coil", "AUTO LAUNCH", "YEL-VIO", "Coil of the auto-plunger (PDF page 84), which fires the ball out of the shooter lane.", (MANUAL, *RUN), "24-940 (090-5036-ND)", assembly="500-6092-02-ND"),
	**{n: Coil(f"Wheel stepper motor, {lead} lead", "motor", rom, "YEL & WHT", STEPPER, (MANUAL, RT_MOTOR, RT_PLAY), "511-5072-00", assembly="500-7083-00", fires=False, listed=False)
	   for n, lead, rom in ((4, "red", "STEPPER MOTOR: BLACK"), (5, "blue", "STEPPER MOTOR: RED"), (6, "green", "STEPPER MOTOR: BLUE"), (7, "black", "STEPPER MOTOR: GREEN"))},
	8: Coil("In-line drop target reset", "coil", "INLINE DROP TARGET RESET", "YEL-VIO", "Raises the three in-line drop targets together (PDF pages 92 and 93). When a game starts with the three targets down, the ROM fires it as it starts the ball (the drop bank probe). It does not fire when the third target falls, and in the gameplay probe, where the script let the targets stand again by itself, it never fires.", (MANUAL, *RUN, RT_BANK), "24-940 (090-5036-ND)", assembly="500-6982-03"),
	9: Coil("Left pop bumper", "coil", "LEFT POP BUMPER", "YEL-VIO", "Fired when switch 30 closes (PDF page 89).", (MANUAL, RT_PLAY), "26-1200 (090-5044-ND)"), 10: Coil("Right pop bumper", "coil", "RIGHT POP BUMPER", "YEL-VIO", "Fired when switch 31 closes (PDF page 89).", (MANUAL, RT_PLAY), "26-1200 (090-5044-ND)"),
	11: Coil("Bottom pop bumper", "coil", "BOTTOM POP BUMPER", "YEL-VIO", "Fired when switch 32 closes (PDF page 89).", (MANUAL, RT_PLAY), "26-1200 (090-5044-ND)"),
	**{n: Coil(f"{colour} contestant jump ({name})", "coil", f"{colour.upper()} CONTESTANT JUMP", "BROWN", f"Mini-coil of the contestant pop-up 500-7103-00 (PDF pages 96 and 97), which lifts the bobble-head of {name}, in the {colour.lower()} shirt. A hit of target {target} fires it.", (MANUAL, *RUN), "27-950 (090-5046-01-ND)", assembly="500-7103-00")
	   for n, colour, name, target in ((12, "Red", "Lonnie", 36), (13, "Yellow", "Maria", 37), (14, "Blue", "Keith", 38))},
	15: Coil("Left flipper", "coil", "LEFT FLIPPER", "GRY-YEL", "Left flipper (PDF page 86). The chart calls the coil 22-900, the assembly page 23-900; both give the part number 090-5020-30-ND.", (MANUAL, *RUN), "23-900 (090-5020-30-ND)", assembly="500-6543-13-ND"), 16: Coil("Right flipper", "coil", "RIGHT FLIPPER", "BLU-YEL", "Right flipper (PDF page 87). The chart calls the coil 22-900, the assembly page 23-900; both give the part number 090-5020-30-ND.", (MANUAL, *RUN), "23-900 (090-5020-30-ND)", assembly="500-6543-03-ND"),
	17: Coil("Left slingshot", "coil", "LEFT SLINGSHOT", "BROWN", "Fired when switch 26 closes (PDF page 88).", (MANUAL, RT_PLAY), "23-800 (090-5001-ND)", assembly="500-5849-00-ND"), 18: Coil("Right slingshot", "coil", "RIGHT SLINGSHOT", "BROWN", "Fired when switch 27 closes (PDF page 88).", (MANUAL, RT_PLAY), "23-800 (090-5001-ND)", assembly="500-5849-00-ND"),
	**{n: Coil(f"{colour} contestant flash", "flasher", f"FLASH: {colour.upper()} CONTESTANT", "ORANGE", f"{FLASH} Socket below the playfield at the {colour.lower()} contestant.", (MANUAL, *RUN), "165-5000-89") for n, colour in ((19, "Red"), (20, "Yellow"), (21, "Blue"))},
	22: Coil("Mini ramp down-post", "coil", "MINI-RAMP DOWN-POST", "BROWN", "The post stands up by itself and holds a ball on switch 33, behind the mini ramp; the coil pulls it down and lets the ball go (PDF page 90).", (MANUAL, *RUN), "26-1200 (090-5044-ND)", assembly="500-5867-12-ND"),
	23: Coil("Left ramp up-post", "coil", "LEFT RAMP UP-POST", "BROWN", "The post lies below the playfield; the coil pushes it up (PDF page 91).", (MANUAL, *RUN), "26-1200 (090-5044-ND)", assembly="500-7094-00"),
	24: Coil("Optional 5 V coil (coin meter)", "coil", "OPTIONAL COIL", "RED", "Place for an optional coin meter in the cabinet. The ROM pulses it for the coins it counts; the Single Coil Test leaves it out.", (MANUAL, RT_PLAY), availability="optional", role="cabinet.coin-meter", fires=False, listed=False),
	25: Coil("Wheel flash x4", "flasher", "FLASH: WHEEL (X4)", "ORANGE", "Four bright white LEDs F1 to F4 (LXCL-PWF3) on the wheel's board (PDF pages 154 and 155), which light the turning wheel from behind.", (MANUAL, *RUN), "520-5283-00", 4),
	26: Coil("Back panel flash, left", "flasher", "FLASH: BACKPANEL LEFT", "ORANGE", f"{FLASH} Stands behind a red dome 550-5031-02 on the back panel (PDF page 107).", (MANUAL, *RUN, PHOTOS), "165-5000-89"), 32: Coil("Back panel flash, right", "flasher", "FLASH: BACKPANEL RIGHT", "ORANGE", f"{FLASH} Stands behind a red dome 550-5031-02 on the back panel (PDF page 107).", (MANUAL, *RUN, PHOTOS), "165-5000-89"),
	27: Coil("Left orbit flash", "flasher", "FLASH: LEFT ORBIT", "ORANGE", f"{FLASH} Socket below the playfield.", (MANUAL, *RUN), "165-5000-89"), 28: Coil("Right ramps flash", "flasher", "FLASH: RIGHT RAMPS", "ORANGE", f"{FLASH} Socket below the playfield.", (MANUAL, *RUN), "165-5000-89"),
	29: Coil("Right orbit flash", "flasher", "FLASH: RIGHT ORBIT", "ORANGE", f"{FLASH} Socket below the playfield.", (MANUAL, *RUN), "165-5000-89"), 30: Coil("Pop bumper flash", "flasher", "FLASH: POP BUMPER", "ORANGE", f"{FLASH} Socket below the playfield between the bumpers.", (MANUAL, *RUN), "165-5000-89"),
	31: Coil("Mini ramp flash", "flasher", "FLASH: MINI-RAMP", "ORANGE", f"{FLASH} Socket below the playfield.", (MANUAL, *RUN), "165-5000-89"),
}
DC20, DC50 = ({"power_connection": pin, "nominal_voltage_v": volts, "voltage_type": "dc"} for pin, volts in (("J7-P1", 20), ("J10-P9/10", 50)))
SUPPLIES = {
	"YEL-VIO": DC50, "BROWN": DC20, "ORANGE": {**DC20, "power_connection": "J6-P10"}, "GRY-YEL": {**DC50, "power_connection": "J10-P6/7"}, "BLU-YEL": {**DC50, "power_connection": "J10-P6/7"},
	"YEL & WHT": {"power_connection": "J16-P3", "nominal_voltage_v": 12, "voltage_type": "dc"}, "RED": {"power_connection": "J16-P4>8", "nominal_voltage_v": 5, "voltage_type": "dc"},
}

LAMP_NAMES = {
	3: ("Yellow bank Extra Ball", "YELLOW BANK EXTRA BALL"), 4: ("Bonus Wheel", "BONUS WHEEL"), 5: ("Super Jackpot", "SUPER JACKPOT"), 6: ("Left outlane, bottom", "LEFT OUTLANE (BOTTOM)"), 7: ("Center drain, left", "CENTER DRAIN (L)"), 8: ("Center drain, right", "CENTER DRAIN (R)"),
	9: ("Right outlane, bottom", "RIGHT OUTLANE (BOTTOM)"), 10: ("Left outlane, top", "LEFT OUTLANE (TOP)"), 11: ("Left return lane", "LEFT RETURN"), 12: ("Right return lane", "RIGHT RETURN"), 13: ("Right outlane, top", "RIGHT OUTLANE (TOP)"),
	14: ("MULTIBALL letter U", "M(U)LTIBALL"), 15: ("MULTIBALL letter M", "(M)ULTIBALL"), 16: ("Wild Card lane", "WILD CARD"), 17: ("MULTIBALL letter B", "MULTI(B)ALL"), 18: ("MULTIBALL letter A", "MULTIB(A)LL"), 19: ("MULTIBALL letter first L of BALL", "MULTIBA(L)L"), 20: ("MULTIBALL letter last L of BALL", "MULTIBAL(L)"),
	21: ("BONUS letter B", "(B)ONUS"), 22: ("Left orbit Jackpot", "LEFT ORBIT JACKPOT"), 23: ("Bonus", "BONUS"), 24: ("Mini ramp Jackpot", "MINI RAMP JACKPOT"), 25: ("MULTIBALL letter L of MULTI", "MU(L)TIBALL"), 26: ("BONUS letter O", "B(O)NUS"),
	27: ("Red contestant", "RED CONTESTANT"), 28: ("Yellow contestant", "YELLOW CONTESTANT"), 29: ("Blue contestant", "BLUE CONTESTANT"), 30: ("MULTIBALL letter T", "MUL(T)IBALL"), 31: ("BONUS letter S", "BONU(S)"), 32: ("Right orbit Jackpot", "RIGHT ORBIT JACKPOT"),
	33: ("Multiball", "MULTIBALL"), 34: ("Extra Ball", "EXTRA BALL"), 35: ("BONUS letter U", "BON(U)S"), 36: ("Right ramp Jackpot", "RIGHT RAMP JACKPOT"), 37: ("BONUS letter N", "BO(N)US"), 38: ("Center ramp Jackpot", "CENTER RAMP JACKPOT"), 39: ("MULTIBALL letter I", "MULT(I)BALL"), 40: ("Spin Wheel", "SPIN WHEEL"),
	45: ("Blue bank Extra Ball", "BLUE BANK EXTRA BALL"), 46: ("Blue bank Trip", "BLUE BANK TRIP"), 47: ("Blue bank Special", "BLUE BANK SPECIAL"), 48: ("Puzzles solved, blue", "PUZZLES SOLVED (BLU)"), 49: ("Yellow bank Trip", "YELLOW BANK TRIP"), 50: ("Yellow bank Special", "YELLOW BANK SPECIAL"), 51: ("Puzzles solved, yellow", "PUZZLES SOLVED (YEL)"),
	52: ("Red bank Extra Ball", "RED BANK EXTRA BALL"), 53: ("Red bank Trip", "RED BANK TRIP"), 54: ("Red bank Special", "RED BANK SPECIAL"), 55: ("Puzzles solved, red", "PUZZLES SOLVED (RED)"), 56: ("Wizard bonus 4", "WIZARD BONUS 4"), 57: ("Wizard bonus 3", "WIZARD BONUS 3"), 58: ("Wizard bonus 2", "WIZARD BONUS 2"), 59: ("Wizard bonus 1", "WIZARD BONUS 1"),
	63: ("Buy a Vowel", "BUY A VOWEL"), 64: ("Solve Puzzle", "SOLVE PUZZLE"), 65: ("Left ramp Jackpot", "LEFT RAMP JACKPOT"), 66: ("Wheel Frenzy", "WHEEL FRENZY"), 67: ("Risky Spinning", "RISKY SPINNING"), 68: ("Ramp Rampage", "RAMP RAMPAGE"), 69: ("Combos", "COMBOS"), 70: ("Keep It Spinning", "KEEP IT SPINNING"), 71: ("Stop the Wheel", "STOP THE WHEEL"), 72: ("Contestant Hurry-up", "CONTESTANT HURRYUP"),
	73: ("4 Puzzles", "4 PUZZLES"), 74: ("Round 1", "ROUND 1"), 75: ("Round 2", "ROUND 2"), 76: ("Round 3", "ROUND 3"), 77: ("Round 4", "ROUND 4"), 78: ("Shoot Again", "SHOOT AGAIN"), 79: ("2X, left", "2X LEFT"), 80: ("2X, right", "2X RIGHT"),
}
BULB_555, LED_08 = "165-5002-00", "112-5024-08"
SIGN = "#44 bulb, {colour}, in a three-lug stand-up socket 077-5008-00 riveted to the back of the sign over the mini ramp (PDF page 100)."
BUMPER_LAMP = "White LED module 112-5024-08 in a wedge socket 077-5206-00 (PDF page 89, items 1 and 2)."
LAMPS = {
	1: Lamp("Start button", "START BUTTON", (MANUAL,), "Cabinet front, start button", "#555 wedge-base bulb inside the button.", BULB_555, "cabinet.start"), 2: Lamp("Tournament Start button", "TOURNAMENT START BUTTON", (MANUAL,), "Cabinet front, tournament button", "#555 wedge-base bulb inside the button.", BULB_555, "cabinet.tournament"),
	**{number: Lamp(label, rom, (MANUAL, SCRIPT, TABLE), part=LED_08 if number == 78 else BULB_555, note="LED module instead of a bulb (PDF page 8)." if number == 78 else "#555 wedge-base bulb (PDF page 8).") for number, (label, rom) in LAMP_NAMES.items()},
	**{number: Lamp(f"Sign: {label}", rom, (MANUAL, SCRIPT, PHOTOS), "Sign over the mini ramp", SIGN.format(colour=colour), part)
	   for number, label, rom, colour, part in ((41, "Buy a Vowel", "BUY VOWEL (SIGN)", "clear", "165-5000-44-HF"), (42, "Solve Puzzle", "SOLVE PUZZLE (SIGN)", "yellow", "165-5053-06-HF"), (43, "Multiball", "MULTIBALL (SIGN)", "green", "165-5053-04-HF"), (44, "Extra Ball", "EXTRA BALL (SIGN)", "amber", "165-5053-03-HF"))},
	**{number: Lamp(f"{side} pop bumper", f"{side.upper()} BUMPER", (MANUAL, SCRIPT), f"In the cap of the {side.lower()} pop bumper", BUMPER_LAMP, LED_08) for number, side in ((60, "Left"), (61, "Right"), (62, "Bottom"))},
}

# The wheel's board: the LED's public address -> (designator, the ROM's name, colour).
BORDER = dict(zip(range(1, 25), (98, 108, 107, 106, 105, 109, 110, 111, 84, 83, 82, 81, 85, 86, 87, 92, 91, 90, 89, 93, 94, 95, 100, 99)))
BORDER_PART = dict(zip(range(1, 25), (31, *range(8, 15), *range(22, 29), *range(1, 8), 29, 30)))
WHEEL_LEDS = {
	**{BORDER[n]: (f"D{BORDER_PART[n]}", f"BORDER #{n:02d}" + (" (TOP)" if n == 1 else ""), "red") for n in BORDER},
	97: ("D32", "CONTESTANT RED", "red"), 101: ("D33", "CONTESTANT YELLOW", "yellow"), 102: ("D34", "CONTESTANT BLUE", "blue"),
	118: ("D40", "YELLOW WEDGE TOP", "white"), 117: ("D39", "YELLOW WEDGE MIDDLE", "white"), 113: ("D38", "YELLOW WEDGE BOTTOM", "white"),
	114: ("D37", "BLUE WEDGE TOP", "white"), 115: ("D36", "BLUE WEDGE MIDDLE", "white"), 116: ("D35", "BLUE WEDGE BOTTOM", "white"),
	122: ("D17", "RED WEDGE TOP", "white"), 123: ("D16", "RED WEDGE MIDDLE", "white"), 124: ("D15", "RED WEDGE BOTTOM", "white"),
	126: ("D20", "GI LOWER RIGHT", "white"), 125: ("D19", "GI LOWER LEFT", "white"),
}
NOT_STUFFED = {121: ("D18", "GI UPPER LEFT"), 127: ("D21", "GI UPPER RIGHT")}
LATCH = {81: "U5", 89: "U2", 97: "U6", 105: "U3", 113: "U7", 121: "U4"}
OLD_NUMBERS = " The retained table uses the numbers that PinMAME gave these LEDs before its commit 4440bcc40 of 2024-02-09, so its numbers light other LEDs with the pinned revision."


def wheel_label(name: str) -> str:
	return "Wheel " + name.replace("BORDER #0", "BORDER #").replace("GI ", "G.I. ").lower().replace("border #", "border LED ").replace("g.i.", "G.I.")


def wheel_output(address: int) -> dict:
	latch = LATCH[81 + (address - 81) // 8 * 8]
	part = {"location": "On the board of the wheel, behind it", "assembly_part_number": "520-5283-00"}
	if address in WHEEL_LEDS:
		designator, name, colour = WHEEL_LEDS[address]
		notes = (f"{designator} on the wheel's LED and opto board 520-5283-00, a {colour} LED behind latch {latch} (PDF pages 152 to 155). The ROM's Single Wheel L.E.D. Test calls it \"{name}\", marks it in a picture of the wheel and lights this public address alone. "
		         "The LED stands still; the printed wheel turns in front of it." + OLD_NUMBERS)
		return sam.output(LAMP_GROUP, address, f"lamp.{address}", wheel_label(name), "lamp", "used", (RT_LED, CORE, MANUAL), {"quantity": 1, **part, "notes": notes}, designator, {"board": f"Wheel LED and opto board 520-5283-00, latch {latch}"})
	if address in NOT_STUFFED:
		designator, name = NOT_STUFFED[address]
		notes = f"Place of {designator} on the wheel's board 520-5283-00, which the schematic marks \"NOT STUFFED\" (PDF page 152). The ROM's list of names has \"{name}\" for it and its programs switch the bit with the other G.I. LEDs of the wheel, but the Single Wheel L.E.D. Test passes over it."
	else:
		notes = f"No LED of the wheel's board 520-5283-00 hangs on this bit of latch {latch} (PDF pages 152 to 155), the ROM's list of names calls it \"NOT USED\" and no retained run lights it."
	return sam.output(LAMP_GROUP, address, f"lamp.{address}", f"Unused wheel output {address}", "lamp", "unused", (RT_LED, CORE, MANUAL, RT_PLAY), {"notes": notes})


GI = {
	"label": "General illumination", "sources": (MANUAL, SCRIPT, RT_PLAY), "location": "Playfield, back panel and coin door",
	"notes": ("PinMAME publishes one G.I. channel for the whole machine, the state of the relay RLY1 that switches the 5.7 V supply of all four G.I. circuits (PDF page 113). Circuit 1 (brown) feeds 12 #44 bulbs of the upper playfield, circuit 2 (yellow) 11 #44 bulbs of the left and lower playfield and the #555 bulb in the reflector on the left slingshot's plastic, "
	          "circuit 3 (green) the 10 #44 bulbs of the back panel, the #555 bulbs in the reflectors on the right slingshot's plastic, on the sign over the mini ramp and on the right plastic ramp, and the coin door's two or three bulbs, circuit 4 (violet) 14 #44 bulbs of the middle and lower playfield."),
}
UNUSED = "The chart calls it not used (PDF page 10), the ROM's list of names too, its Single Coil Test leaves #3 out, and no game or test run drives it."
GAME = Game(
	title="Wheel of Fortune", driver="wof_500", manual=MANUAL, rt_switch=RT_SWITCH, rt_coil=RT_COIL, rt_lamp=RT_LAMP, returns=RETURNS, switches=SWITCHES, dedicated=DEDICATED, coils=COILS, lamps=LAMPS, gi=GI, supplies=SUPPLIES,
	game_on_note="PinMAME's synthetic game-on state, not a transistor of the driver board. sam.c publishes public solenoid 33 while the word at the game's fast-flip address in RAM is 1; it knows that address for the 5.00 revisions (0x0106e7e6) and wof_602h (0x0107050a) and for none of the older ones, so with them public 33 stays 0. The retained table binds nothing to it and moves its flippers with coils 15 and 16.",
	aux_note="Public custom-solenoid space of the S.A.M. platform: sam.c declares 51-66 for every S.A.M. game, and only the auxiliary-board handlers of other games write there. This game's handler writes the wheel's LEDs to the lamps 81-128 and the mini display to a display of its own. The ticket outputs of the real auxiliary driver (AUX 1 to AUX 3, PDF page 10) are not published.",
	unused_coils={3: UNUSED}, unused_lamp_note="", unused_lamp_sources=(RT_PLAY,),
	extra_outputs=tuple(wheel_output(address) for address in range(81, 129)),
)


def inputs() -> list[dict]:
	return sam.inputs(GAME)


def outputs() -> list[dict]:
	return sam.outputs(GAME)

"""Names, parts and notes of Stern CSI: Crime Scene Investigation (2008) for ``sam_devices``.

The names and wire colours are the ones that the ROM's own switch, coil and lamp tests print; the parts come from the service
manual's assembly pages. The published manual has no switch, lamp or coil chart.
"""

from __future__ import annotations

from typing import Any

import sam_devices as sam
from sam_devices import CORE, LAMP_GROUP, Coil, Dedicated, Game, Lamp, Switch, aliases
from shrek_devices import provenance

STEM = "csi-crime-scene-investigation-2008"
MANUAL = "manual.stern.csi-crime-scene-investigation.2008"
RULES = "rules.stern.csi-crime-scene-investigation.2011"
IPDB = "ipdb.machine-5348"
ROM = "rom.stern.csi-crime-scene-investigation"
TABLE, SCRIPT = "vpx-table.csi-stern-2008", "vpx-script.csi-stern-2008"
PHOTOS = "photos.csi-crime-scene-investigation.2027-01-01"
REGISTER = "register.csi-crime-scene-investigation.2027-01-01"
# No photograph is solved as a camera, so no device refers to this one.
CAMERAS = "cameras.csi-crime-scene-investigation.2027-01-01"
RT_SWITCH, RT_COIL, RT_LAMP, RT_SKULL, RT_PLAY, RT_SPIN, RT_73 = (f"runtime.{STEM}.{kind}" for kind in ("switch-test-sweep", "coil-sweep", "lamp-sweep", "skull-motor-test", "gameplay-probe", "centrifuge-probe", "switch-test-73-80"))

RETURNS = ("WHT-BRN", "WHT-RED", "WHT-ORG", "WHT-YEL", "WHT-GRN", "WHT-BLU", "WHT-VIO", "WHT-GRY", "TAN-BLK", "TAN-RED", "TAN-ORG", "TAN-YEL", "TAN-GRN", "TAN-BLU", "TAN-VIO", "TAN-WHT")

RUN = (SCRIPT, RT_PLAY)
LANE = "Rollover microswitch whose wire comes up through the lane's slot."
TARGET = "Stand-up target with leaf contacts behind it."
DROP = "Slotted opto on the board 520-5252-03 of the three-bank drop target assembly 500-7029-03-00 (PDF pages 28 and 29). The bit is 1 while the target is down."
SPINNER = "Microswitch 180-5010-04 with a 1N4004 diode on the spinner's side mount 511-5185-00 (PDF page 49), which the crank of the spinner's shaft works. It closes once a turn."
LOCK = "Micro Switch with a wire lever in the skull's body, assembly 511-5014-00 (PDF page 39, item 9, two of them, one for each eye socket). A ball that rests in the eye holds it closed."
SKULL = ("One of the three Micro Switches 180-5119-02 that the cam on the skull motor's shaft works, skull base assembly 511-5013-00 (PDF page 38, item 6, quantity 3; its wires are lettered TAN-RED, TAN-ORANGE and TAN-YELLOW). "
         "The bit is 0 while the skull stands at this position and 1 everywhere else: in the ROM's Skull Motor Test the motor stops when the bit of the position it moves to goes to 0. The retained table's comment calls the switches optos; the manual shows microswitches.")
BUMPER_SWITCH = "Stack switch with a spoon actuator 180-5015-04 below the bumper (PDF page 23, item 17, lettered SW. {number})."
SLING = "Two stack (blade) switches 180-5054-00 on one address, one on each side of the kicker arm (PDF page 24, item 7, \"SW. {number} (Qty. 2)\"); only one of them carries a diode."
TROUGH_ROLLER = "One of the trough's three Micro Switches (Roller Actuator, Lite-Force) 180-5119-02 (PDF page 19, item 9), each with a 1N4004 diode."
TROUGH_OPTO = "A beam of the trough's dual opto boards, transmitter 515-0173-00 and receiver 515-0174-00 (PDF page 19, items 12 and 13); the drawing letters the lower beam SW. 21 and the upper one SW. 22."
AMPLIFIER = " Two opto transceiver amplifier boards 520-5239-01 below the playfield serve such pairs (PDF page 7, item 3)."

SWITCHES = {
	1: Switch("Bullet target 1", "BULLET TARGET #1", "leaf", TARGET + " It stands beside the bullet saucer.", RUN, pulse=True), 49: Switch("Bullet target 2", "BULLET TARGET #2", "leaf", TARGET + " It stands left of the centrifuge's entrance.", RUN, pulse=True),
	44: Switch("Bullet target 3", "BULLET TARGET #3", "leaf", TARGET + " The rear one of the two targets at the right that face the upper flipper.", RUN, pulse=True), 45: Switch("Bullet target 4", "BULLET TARGET #4", "leaf", TARGET + " The front one of the two targets at the right that face the upper flipper.", RUN, pulse=True),
	41: Switch("Bullet target 5", "BULLET TARGET #5", "leaf", TARGET + " It stands between the two entrances of the microscope's loop.", RUN, pulse=True),
	2: Switch("DNA drop target A", "DN(A) DROP TARGET", "opto", DROP, (MANUAL, *RUN), "520-5252-03", "Drop target bank at the left edge, below the playfield"), 3: Switch("DNA drop target N", "D(N)A DROP TARGET", "opto", DROP, (MANUAL, *RUN), "520-5252-03", "Drop target bank at the left edge, below the playfield"),
	4: Switch("DNA drop target D", "(D)NA DROP TARGET", "opto", DROP, (MANUAL, *RUN), "520-5252-03", "Drop target bank at the left edge, below the playfield"),
	5: Switch("Microscope loop, left", "MICROSCOPE (LEFT)", "microswitch", LANE, RUN), 6: Switch("Microscope loop, right", "MICROSCOPE (RIGHT)", "microswitch", LANE, RUN),
	7: Switch("Left spinner", "LEFT SPINNER", "microswitch", SPINNER, (MANUAL, *RUN), "180-5010-04", "Left orbit, spinner assembly 500-7150-00", True), 38: Switch("Right spinner", "RIGHT SPINNER", "microswitch", SPINNER, (MANUAL, *RUN), "180-5010-04", "Right of the center ramp, spinner assembly 500-7151-00", True),
	8: Switch("Skull lock 1 (left eye)", "SKULL LOCK 1 (LEFT)", "microswitch", LOCK, (MANUAL, *RUN), "", "In the skull, left eye"), 9: Switch("Skull lock 2 (right eye)", "SKULL LOCK 2 (RIGHT)", "microswitch", LOCK, (MANUAL, *RUN), "", "In the skull, right eye"),
	10: Switch("Skull position 3 (up)", "SKULL POS. #3 (UP)", "microswitch", SKULL, (MANUAL, RT_SKULL, *RUN), "180-5119-02", "Below the playfield, on the skull's motor", closed_at_start=True),
	11: Switch("Skull position 2 (middle)", "SKULL POS. #2 (MID.)", "microswitch", SKULL, (MANUAL, RT_SKULL, *RUN), "180-5119-02", "Below the playfield, on the skull's motor", closed_at_start=True),
	12: Switch("Skull position 1 (down)", "SKULL POS. #1 (DOWN)", "microswitch", SKULL, (MANUAL, RT_SKULL, *RUN), "180-5119-02", "Below the playfield, on the skull's motor"),
	14: Switch("Left orbit", "LEFT ORBIT", "microswitch", LANE, RUN), 39: Switch("Right orbit", "RIGHT ORBIT", "microswitch", LANE, RUN),
	15: Switch("Tournament Start button", "TOURNAMENT START", "button", "Square yellow button with switch and lamp, assembly 500-6587-06-TL (PDF page 4, item 4T).", (MANUAL,), "180-5174-00", "Cabinet front", True, ("cabinet.tournament",)),
	16: Switch("Start button", "START BUTTON", "button", "Round green button with switch and lamp, assembly 500-6388-44-TL (PDF page 4, item 3S).", (MANUAL, RT_PLAY), "180-5174-00", "Cabinet front", True, ("cabinet.start",)),
	18: Switch("Trough position 4 (left)", "TROUGH #4 (L)", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough, far end", closed_at_start=True), 19: Switch("Trough position 3", "TROUGH #3", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough", closed_at_start=True),
	20: Switch("Trough position 2", "TROUGH #2", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough", closed_at_start=True),
	21: Switch("Trough position 1 (right, at the up-kicker)", "TROUGH #1 (R)", "opto", TROUGH_OPTO, (MANUAL, *RUN), "515-0174-00", "Ball trough, at the up-kicker", closed_at_start=True),
	22: Switch("Trough jam", "TROUGH JAM", "opto", TROUGH_OPTO + " A ball on its way out crosses it for a moment; it stays interrupted only when a second ball lies on top of the one at the up-kicker.", (MANUAL, SCRIPT), "515-0174-00", "Ball trough, above the up-kicker", True),
	23: Switch("Shooter lane", "SHOOTER LANE", "microswitch", "Microswitch 180-5157-00 with a wire actuator, shooter lane switch assembly 500-6096-00 (PDF page 18, items 10 to 12, lettered SW. 23).", (MANUAL, *RUN), "180-5157-00", "Shooter lane"),
	24: Switch("Left outlane", "LEFT OUTLANE", "microswitch", LANE, RUN), 29: Switch("Right outlane", "RIGHT OUTLANE", "microswitch", LANE, (SCRIPT,)),
	25: Switch("Left return lane (S)", "LEFT RETURN LANE", "microswitch", LANE + " It is the inner one of the two return lanes on the left.", RUN), 51: Switch("Outer left return lane (C)", "LEFT RETURN LANE -S", "microswitch", LANE + " It is the outer one of the two return lanes on the left.", RUN),
	28: Switch("Right return lane (I)", "RIGHT RETURN LANE", "microswitch", LANE, RUN),
	26: Switch("Left slingshot", "LEFT SLINGSHOT", "leaf", SLING.format(number=26), (MANUAL, *RUN), "180-5054-00", pulse=True, quantity=2), 27: Switch("Right slingshot", "RIGHT SLINGSHOT", "leaf", SLING.format(number=27), (MANUAL, *RUN), "180-5054-00", pulse=True, quantity=2),
	30: Switch("Top pop bumper", "TOP POP BUMPER", "leaf", BUMPER_SWITCH.format(number=30), (MANUAL, *RUN), "180-5015-04", pulse=True), 31: Switch("Right pop bumper", "RIGHT POP BUMPER", "leaf", BUMPER_SWITCH.format(number=31), (MANUAL, *RUN), "180-5015-04", pulse=True),
	32: Switch("Left pop bumper", "LEFT POP BUMPER", "leaf", BUMPER_SWITCH.format(number=32), (MANUAL, *RUN), "180-5015-04", pulse=True),
	33: Switch("Centrifuge entrance", "CENTRIFUGE ENTER", "opto", "Opto pair across the entrance of the centrifuge, which the manual's drawing of the underside shows on both sides of the entrance." + AMPLIFIER, (MANUAL, *RUN), "500-6775-01", "Entrance of the centrifuge"),
	34: Switch("Centrifuge made", "CENTRIFUGE MADE", "unknown", "A ball that circles in the centrifuge passes it once a turn, and the ROM counts the turns with it. No page of the manual names its part.", (*RUN, RT_SPIN), location="In the ring of the centrifuge"),
	35: Switch("Bullet saucer", "BULLET EJECT", "microswitch", "Simulated-roller microswitch 180-5209-00 with a 1N4004 diode on the eject assembly 500-6846-01 (PDF page 26, item 7, lettered SW. 35).", (MANUAL, *RUN), "180-5209-00", "Bullet saucer (scoop)"),
	36: Switch("A/V Lab and Morgue hole", "A/V EJECT", "microswitch", "Simulated-roller microswitch 180-5209-00 on the vertical up-kicker (PDF page 25, item 8, lettered SW. 36); its diode sits on a terminal strip.", (MANUAL, *RUN), "180-5209-00", "A/V Lab hole at the right"),
	37: Switch("Center ramp made", "CENTER RAMP MADE", "opto", "Opto transceiver pair 500-6775-01 at the end of the center ramp 500-7148-00 (PDF page 40, item 10, quantity 2)." + AMPLIFIER, (MANUAL, *RUN), "500-6775-01", "Center ramp, upper end", True),
	40: Switch("Microscope opto", "MICROSCOPE OPTO", "opto", "The ROM's name calls it an opto. Its beam crosses the microscope's loop at the magnet, and a ball that the magnet holds interrupts it." + AMPLIFIER, RUN, location="Microscope loop, at the magnet"),
}

DOOR = "Coin Door Switch (USA) 180-5024-01 (PDF page 5, item 19, quantity 2)."
EXTRA = "The coin door of the manual has two coin switches; this input serves doors with more coin slots."
GENERIC = "The ROM prints only a generic name for this bit, and the manual has no switch for it."
BRACKET, BRACKET_NOTE = "Coin door service-button bracket 535-6860-04", "One of the four push-button switches on the coin door's bracket 535-6860-04 (PDF page 5, item 20: one black 180-5192-00, two red 180-5192-02 and one 180-5192-04). The service menu is worked with these four buttons."
EOS = "Power (EOS / End-of-Stroke) Switch 180-5149-00 of the flipper assembly ({page}, item 3, \"DEDICATED SW. {address}\"). normally_closed is true: the flipper's crank opens this contact at the end of the stroke. PinMAME makes the public bit from the button next to it, so it does not show what the contact does."
DOUBLE = "The manual lists one single flipper switch 500-6889-01 and one double one 500-6890-01 (PDF page 4, items 6S and 6D). The double one has two contacts on one button and sits on the left, where the button works two flippers."

DEDICATED = {
	1: Dedicated("Left coin slot", "LEFT COIN SLOT", "button", "used", DOOR, (MANUAL, RT_PLAY), "180-5024-01", "Coin door", "cabinet.coin.left", pulse=True),
	2: Dedicated("Center coin slot / bill validator", "CENTER COIN SLOT", "button", "used", "The coin door is a two-slot door with a place for a bill validator (PDF page 5, items 17 and 32).", (MANUAL,), "", "Coin door", "cabinet.coin.center", pulse=True),
	3: Dedicated("Right coin slot", "RIGHT COIN SLOT", "button", "used", DOOR, (MANUAL,), "180-5024-01", "Coin door", "cabinet.coin.right", pulse=True),
	4: Dedicated("Fourth coin slot", "FOURTH COIN SLOT", "button", "optional", EXTRA, (MANUAL,), "", "Coin door (if used)", "cabinet.coin.fourth", pulse=True),
	5: Dedicated("Fifth coin slot", "FIFTH COIN SLOT", "button", "optional", EXTRA, (MANUAL,), "", "Coin door (if used)", "cabinet.coin.fifth", pulse=True),
	**{n: Dedicated(f"Unused dedicated switch D{n}", f"DEDICATED SW. #{n}", "unknown", "unused", GENERIC, (MANUAL,)) for n in (6, 7, 8, 15, 16, 20)},
	9: Dedicated("Left flipper button", "L. FLIPPER BUTTON", "button", "used", DOUBLE + " The ROM fires coil 15 while public 84 is held.", (MANUAL, *RUN), "180-5164-01", "Cabinet side, left", "flipper.lower.left.button"),
	10: Dedicated("Left flipper end-of-stroke", "LEFT FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 20", address="D-10"), (MANUAL,), "180-5149-00", "Left flipper assembly 500-6543-15-ND", "flipper.lower.left.eos", True),
	11: Dedicated("Right flipper button", "R. FLIPPER BUTTON", "button", "used", "Flipper Switch Single Assembly 500-6889-01 (PDF page 4, item 6S). The ROM fires coil 16 while public 82 is held.", (MANUAL, *RUN), "180-5160-01", "Cabinet side, right", "flipper.lower.right.button"),
	12: Dedicated("Right flipper end-of-stroke", "RIGHT FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 21", address="D-12"), (MANUAL,), "180-5149-00", "Right flipper assembly 500-6543-05-ND", "flipper.lower.right.eos", True),
	13: Dedicated("Upper left flipper button", "U.L. FLIPPER BUTTON", "button", "used", DOUBLE + " The ROM fires coil 14 while public 88 is held. A consumer writes 84 and 88 together from the left button.", (MANUAL, RT_PLAY), "180-5164-01", "Cabinet side, left, second contact", "flipper.upper.left.button"),
	14: Dedicated("Upper left flipper end-of-stroke", "U.L. FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 22", address="D-14"), (MANUAL,), "180-5149-00", "Upper left flipper assembly 500-6543-16-ND", "flipper.upper.left.eos", True),
	17: Dedicated("Pendulum tilt", "TILT PENDULUM", "tilt", "used", "Plumb-bob tilt (PDF page 5, item 25): bracket 535-5221-00, contact wire form 535-7563-01, hanger wire 535-5319-02 and weight 535-5029-00. The contact closes when the bob touches the wire.", (MANUAL,), "", "Cabinet, plumb-bob tilt", "cabinet.tilt"),
	18: Dedicated("Slam tilt", "SLAM TILT", "tilt", "optional", "The manual lists no slam-tilt switch. An open contact is its rest: the gameplay probe holds public -6 at 0 through a whole game without a slam tilt.", (MANUAL, RT_PLAY), "", "Coin door (if fitted)", "cabinet.slam-tilt"),
	19: Dedicated("Ticket notch", "TICKET NOTCH", "unknown", "optional", "The manual lists no ticket dispenser.", (MANUAL,), "", "Ticket dispenser (if fitted)", "service.ticket", pulse=True),
	21: Dedicated("Coin-door Back button", "BACK", "button", "used", BRACKET_NOTE, (MANUAL,), "", BRACKET, "service.back"), 22: Dedicated("Coin-door Minus button", "MINUS", "button", "used", BRACKET_NOTE, (MANUAL,), "180-5192-02", BRACKET, "service.down"),
	23: Dedicated("Coin-door Plus button", "PLUS", "button", "used", BRACKET_NOTE, (MANUAL,), "180-5192-02", BRACKET, "service.up"), 24: Dedicated("Coin-door Select button", "SELECT", "button", "used", BRACKET_NOTE, (MANUAL,), "", BRACKET, "service.enter"),
}

BULB = "#89 bulb (PinMAME's type for this output)"
DOME = "Mini Mars dome"
BUMPER = "Fired when switch {switch} closes (PDF page 23, \"Q9-Q11\")."
COLOUR = " The colours of the socket's wires, {wires}, identify it on the undersides of two machines."
CENTRIFUGE = "The motor 511-5024-04 turns the rubber-covered disk of the centrifuge, assembly 500-7144-00 (PDF page 34, \"Motor Q6, Relay Q27\")."
SKULL_MOTOR = "The skull's motor turns a cam below the playfield that lifts the skull and lets it down, skull base assembly 511-5013-00 (PDF pages 36 and 38)."
RELAYS = " The manual's drawing of the underside shows two relay assemblies, 511-5181-00 and 511-5181-01 (PDF page 7, items 2c and 2s)."
COILS = {
	1: Coil("Trough up-kicker", "coil", "TROUGH UP-KICKER", "YEL-VIO", "Lifts the ball at switch 21 out of the trough into the shooter lane (PDF page 19, item 4, lettered Q1).", (MANUAL, *RUN), "26-1200 (090-5044-ND)", assembly="500-6318-24-ND"),
	2: Coil("Auto launch", "coil", "AUTO LAUNCH", "YEL-VIO", "Swings the autoplunger's arm, which fires the ball out of the shooter lane (PDF page 18, items 1 to 9, lettered Q2).", (MANUAL, SCRIPT, RT_COIL), "24-940 (090-5036-ND)", assembly="500-6092-02-ND"),
	3: Coil("Microscope magnet", "magnet", "MICROSCOPE MAGNET", "VIO-YEL", "Electromagnet below the microscope's loop, whose core ends flush with the playfield (PDF page 27, lettered Q3). It holds the ball in the beam of switch 40.", (MANUAL, *RUN), "22-650 (511-5065-ND)"),
	4: Coil("Bullet saucer eject", "coil", "BULLET SCOOP EJECT", "YEL-VIO", "Kicks the ball out of the saucer of switch 35 (PDF page 26, lettered Q4).", (MANUAL, *RUN), "27-1500 (090-5004-ND)", assembly="500-6846-01"),
	5: Coil("Left orbit up/down post", "coil", "LEFT UP/DOWN POST", "YEL-VIO", "Raises the left one of the two posts in the loop at the rear, which turn the ball into the bumpers or into the top hole (PDF page 32, lettered LEFT Q5). In the gameplay probe the ROM raises it for the right orbit 39, and both posts for the left spinner. A spring draws the post back.", (MANUAL, SCRIPT, RT_COIL, RT_PLAY), "26-1200 (090-5044-ND)", assembly="500-7081-00"),
	30: Coil("Right orbit up/down post", "coil", "RIGHT UP/DOWN POST", "BRN", "Raises the right one of the two posts in the loop at the rear (PDF page 32, lettered RIGHT Q30). A spring draws the post back. The ROM raises it with coil 5 for the left spinner; the retained table leaves its callback commented out.", (MANUAL, RT_COIL, RT_PLAY, SCRIPT), "26-1200 (090-5044-ND)", assembly="500-7081-00"),
	12: Coil("Center lock post", "coil", "CENTER LOCK POST", "YEL-VIO", "Raises the post in front of the centrifuge that keeps the ball inside while the disk turns (PDF page 33, lettered Q12). In the centrifuge probe the ROM raises it at the second pulse of switch 34 once the lock is ready.", (MANUAL, SCRIPT, RT_SPIN), "26-1200 (090-5044-ND)", assembly="500-7153-04"),
	6: Coil("Centrifuge motor", "motor", "CENTRIFUGE MOTOR", "BRN", CENTRIFUGE + " The ROM switches the relay of coil 27 on with it, and while a ball circles it cuts this output off and on again with the turns.", (MANUAL, *RUN, RT_SPIN), "511-5024-04", assembly="500-7144-00"),
	27: Coil("Centrifuge motor relay", "relay", "CENTRIFUGE MOTOR RELAY", "BRN", CENTRIFUGE + RELAYS + " The retained table leaves its callback commented out.", (MANUAL, RT_COIL, SCRIPT), "190-5004-00"),
	7: Coil("DNA drop target reset", "coil", "3-BANK DROP TARGET", "YEL-VIO", "Lifts the three drop targets (PDF pages 28 and 29, lettered Q7).", (MANUAL, *RUN), "24-940 (090-5036-ND)", assembly="500-7029-03-00"),
	8: Coil("Optional shaker motor", "motor", "SHAKER MOTOR (OPTIONAL)", "RED-WHT", "Optional kit 502-5027-00 in the cabinet (PDF page 44, \"Q8 Motor\"). The ROM drives the output whether a kit is fitted or not.", (MANUAL, RT_COIL), "041-5029-04", availability="optional"),
	9: Coil("Top pop bumper", "coil", "TOP POP BUMPER", "YEL-VIO", BUMPER.format(switch=30), (MANUAL, *RUN), "26-1200 (090-5044-ND)"), 10: Coil("Right pop bumper", "coil", "RIGHT POP BUMPER", "YEL-VIO", BUMPER.format(switch=31), (MANUAL, *RUN), "26-1200 (090-5044-ND)"),
	11: Coil("Left pop bumper", "coil", "LEFT POP BUMPER", "YEL-VIO", BUMPER.format(switch=32), (MANUAL, *RUN), "26-1200 (090-5044-ND)"),
	13: Coil("A/V Lab up-kicker", "coil", "A/V EJECT", "YEL-VIO", "Vertical up-kicker below the hole of switch 36; it lifts the ball through the top gate onto the right wire ramp (PDF page 25, lettered Q13).", (MANUAL, *RUN), "26-1200 (090-5044-ND)"),
	14: Coil("Upper left flipper", "coil", "UPPER LEFT FLIPPER", "BLU-YEL", "Small flipper at the left (PDF page 22, \"Left, Q14\"). The retained table moves it with coil 15 and does not bind this output.", (MANUAL, RT_COIL, RT_PLAY), "24-1570 (090-5025-ND)", assembly="500-6543-16-ND"),
	15: Coil("Left flipper", "coil", "LEFT FLIPPER", "GRY-YEL", "Left flipper assembly (PDF page 20, \"Left, Q15\").", (MANUAL, *RUN), "23-1500 (090-5062-ND)", assembly="500-6543-15-ND"), 16: Coil("Right flipper", "coil", "RIGHT FLIPPER", "BLU-YEL", "Right flipper assembly (PDF page 21, \"Right, Q16\").", (MANUAL, *RUN), "23-1500 (090-5062-ND)", assembly="500-6543-05-ND"),
	17: Coil("Left slingshot", "coil", "LEFT SLINGSHOT", "BRN", "Fired when switch 26 closes. PDF page 24 letters the coil \"Left, Q7\", a leftover of another game's sheet; the ROM and its coil test decide.", (MANUAL, *RUN), "23-800 (090-5001-ND)", assembly="500-5849-00-ND"),
	18: Coil("Right slingshot", "coil", "RIGHT SLINGSHOT", "BRN", "Fired when switch 27 closes. PDF page 24 letters the coil \"Right, Q8\", a leftover of another game's sheet; the ROM and its coil test decide.", (MANUAL, *RUN), "23-800 (090-5001-ND)", assembly="500-5849-00-ND"),
	19: Coil("Slingshot flash x2", "flasher", "FLASH: SLINGSHOT (X2)", "ORG", f"Lamps under the two yellow {DOME}s 550-5031-06 on the plastics over the slingshots (PDF page 6, item 4Y, quantity 2).", (MANUAL, SCRIPT, RT_COIL), BULB, 2),
	20: Coil("Centrifuge flash x2", "flasher", "FLASH: CENTRIFUGE (X2)", "ORG", "Two sockets below the playfield, one on each side of the centrifuge." + COLOUR.format(wires="orange and violet-white"), (MANUAL, PHOTOS, SCRIPT, RT_COIL), BULB, 2),
	21: Coil("Skull flash x3", "flasher", "FLASH: SKULL (X3)", "ORG", f"Two sockets below the playfield in front of the skull, whose wires are orange and violet with a stripe that the photographs do not resolve. The third lamp is probably the one under the red {DOME} 550-5031-02 on the plastic at the upper left corner (PDF page 6, item 4R): it is the only dome that no other output's name accounts for.", (MANUAL, PHOTOS, SCRIPT, RT_COIL), BULB, 3),
	22: Coil("Pop bumper flash x3", "flasher", "FLASH: POP BUMPER (X3)", "ORG", "Two #89 sockets below the playfield between the bumpers, and a #161 bulb for 12 V behind the photographer's figure 510-5088-00 above the playfield (PDF page 46), whose bulb shines through the camera's flash window." + COLOUR.format(wires="orange and violet-blue") + " sam.c's comment gives the same three bulbs.", (MANUAL, PHOTOS, CORE, SCRIPT, RT_COIL), "#89 bulb x2 and #161 bulb 165-5032-00", 3),
	23: Coil("Back panel flash x2", "flasher", "FLASH: BACKPANEL (X2)", "ORG", f"Lamps under the two green {DOME}s 550-5031-11 in the back panel (PDF page 42, items 5 and 6, quantity 2).", (MANUAL, SCRIPT, RT_COIL), BULB, 2),
	25: Coil("Bullet flash", "flasher", "FLASH: BULLET", "ORG", "Flash lamp at the bullet above the saucer. No page of the manual shows its socket, and the retained table binds nothing to it.", (MANUAL, RT_COIL), BULB),
	26: Coil("Left spinner flash", "flasher", "FLASH: LEFT SPINNER", "ORG", "Flash lamp on the billboard of the left spinner, assembly 500-7150-00 (PDF page 47, \"CABLE LEFT BILLBOARD FLASH\"), below the amber light hat 550-5032-03 (PDF page 6, item 6).", (MANUAL, SCRIPT, RT_COIL), BULB),
	31: Coil("Right spinner flash", "flasher", "FLASH: RIGHT SPINNER", "ORG", "Flash lamp on the billboard of the right spinner, assembly 500-7151-00 (PDF page 48, \"CABLE RIGHT BILLBOARD FLASH\"), below the amber light hat 550-5032-03 (PDF page 6, item 6).", (MANUAL, SCRIPT, RT_COIL), BULB),
	28: Coil("Microscope flash", "flasher", "FLASH: MICROSCOPE", "ORG", "Socket below the playfield at the microscope." + COLOUR.format(wires="orange and black-yellow"), (PHOTOS, SCRIPT, RT_COIL), BULB),
	24: Coil("Optional 5 V coil (coin meter)", "coil", "OPTIONAL COIL", "RED", "Place for an optional coin meter in the cabinet (PDF page 5, item 37). The ROM pulses it once for each of the four coins of the gameplay probe, and selecting it in the coil test changes no public solenoid.", (MANUAL, RT_PLAY), availability="optional", role="cabinet.coin-meter", fires=False),
	29: Coil("Skull motor", "motor", "SKULL MOTOR", "BRN", SKULL_MOTOR + " The ROM runs it until the switch of the wanted position reads 0.", (MANUAL, RT_SKULL, *RUN), assembly="511-5013-00"),
	32: Coil("Skull motor relay", "relay", "SKULL MOTOR RELAY", "BRN", SKULL_MOTOR + " The relay selects the direction: with it on, the skull goes down." + RELAYS, (MANUAL, RT_SKULL, *RUN), "190-5004-00"),
}

INSERTS = {
	3: ("Shoot Again", "SHOOT AGAIN"), 4: ("Skull Multiball", "SKULL MULTIBALL"), 5: ("Centrifuge Multiball", "CENTRIFUGE MULTIBALL"), 6: ("Microscope Multiball", "MICROSCOPE MULTIBALL"), 9: ("Evidence: Tire Track", "TIRE TRACK"), 10: ("Evidence: Blood", "BLOOD"), 11: ("Evidence: Fingerprints", "FINGERPRINTS"), 12: ("Evidence: Hair / Fiber", "HAIR / FIBER"),
	13: ("CSI Bonus X", "CSI BONUS X"), 14: ("Lab", "LAB"), 15: ("Ballistics", "BALLISTICS"), 16: ("Left outlane", "LEFT OUTLANE"), 17: ("CSI letter C", "(C)SI"), 18: ("CSI letter S", "C(S)I"), 19: ("Bullet 1", "BULLET #1"), 22: ("Bullet 3", "BULLET #3"), 23: ("Bullet 4", "BULLET #4"),
	24: ("CSI letter I", "CS(I)"), 25: ("Special", "SPECIAL"), 26: ("Left orbit (green)", "LEFT ORBIT (GREEN)"), 27: ("Left orbit (blue)", "LEFT ORBIT (BLUE)"), 28: ("DNA letter A", "DN(A)"), 29: ("DNA letter N", "D(N)A"), 30: ("DNA letter D", "(D)NA"), 34: ("Evidence: Foot Prints", "FOOT PRINTS"), 35: ("Evidence: Defense Wounds", "DEFENSE WOUNDS"), 36: ("Left orbit arrow", "L. ORBIT ARROW"),
	37: ("Left orbit (red)", "LEFT ORBIT (RED)"), 38: ("Evidence: Insects", "INSECTS"), 40: ("Microscope, right (red)", "MICROSCOPE (R.) (RED)"), 41: ("Microscope, right (green)", "MICROSCOPE (R.) (GREEN)"), 42: ("Microscope, right (blue)", "MICROSCOPE (R.) (BLUE)"), 43: ("CSI Bonus X at the right orbit", "CSI BONUS X (R. ORBIT)"), 44: ("Right orbit arrow", "R. ORBIT ARROW"), 45: ("Extra Ball", "EXTRA BALL"),
	47: ("Centrifuge Multiball (top)", "CENTRIFUGE MB (TOP)"), 48: ("Centrifuge Multiball (bottom)", "CENTRIFUGE MB (BOT)"), 49: ("Centrifuge arrow", "CENTRIFUGE ARROW"), 50: ("Centrifuge (red)", "CENTRIFUGE (RED)"), 51: ("Centrifuge (green)", "CENTRIFUGE (GREEN)"), 52: ("Centrifuge (blue)", "CENTRIFUGE (BLUE)"), 53: ("Light Lock", "LIGHT LOCK"), 54: ("Center ramp arrow", "C. RAMP ARROW"),
	55: ("Center ramp (red)", "CENTER RAMP (RED)"), 56: ("Center ramp (green)", "CENTER RAMP (GREEN)"), 57: ("Lock 1", "LOCK 1"), 58: ("Lock 2", "LOCK 2"), 59: ("Center ramp (blue)", "CENTER RAMP (BLUE)"), 63: ("Bullet 2", "BULLET #2"), 64: ("Skill Shot", "SKILL SHOT"), 65: ("Microscope arrow (left)", "MICROSCOPE ARROW (LEFT)"), 66: ("Microscope arrow (right)", "MICROSCOPE ARROW (RIGHT)"),
	67: ("Right spinner arrow", "RIGHT SPINNER ARROW"), 68: ("A/V arrow", "A/V ARROW"), 69: ("Microscope, left (red)", "MICROSCOPE (L.) (RED)"), 70: ("Microscope, left (green)", "MICROSCOPE (L.) (GREEN)"), 71: ("Microscope, left (blue)", "MICROSCOPE (L.) (BLUE)"), 72: ("Bullet 5", "BULLET #5"), 73: ("Evidence: Bite Marks", "BITE MARKS"), 74: ("Evidence: GSR", "GSR"), 75: ("Evidence: Skin Cells", "SKIN CELLS"),
	76: ("Evidence: Cartridge Casings", "CARTRIDGE CASINGS"), 77: ("Evidence: Broken Glass", "BROKEN GLASS"), 78: ("Evidence: Audio / Video", "AUDIO / VIDEO"), 79: ("Evidence: Tool Marks", "TOOL MARKS"), 80: ("Evidence: Paper Trail", "PAPER TRAIL"),
}
BUMPER_LAMP = "White LED module 112-5024-08 in a wedge socket 077-5206-00 (PDF page 23, \"LAMPS 60 (TOP), 61 (RIGHT), 62 (LEFT)\")."
BILLBOARD = "Lamp on the billboard of the {side} spinner, assembly {part} ({page}, \"CABLE {cable} BILLBOARD\"). It lights the sign in front of the amber light hat, which covers the flash lamp on the same billboard."
ILLUMINATION = "Lights the {toy} and is no insert. No page of the manual shows its socket."
LAMPS = {
	1: Lamp("Start button", "START BUTTON", (MANUAL,), "Cabinet front, start button", "#555 wedge-base bulb inside the button assembly 500-6388-44-TL (PDF page 4, item 3S).", "165-5002-00", "cabinet.start"),
	2: Lamp("Tournament Start button", "TOURNAMENT START BUTTON", (MANUAL,), "Cabinet front, tournament button", "#555 wedge-base bulb inside the button assembly 500-6587-06-TL (PDF page 4, item 4T).", "165-5002-00", "cabinet.tournament"),
	**{number: Lamp(label, rom, (SCRIPT, TABLE)) for number, (label, rom) in INSERTS.items()},
	20: Lamp("Suspect Shakedown (left spinner)", "SUSPECT SHAKEDOWN", (MANUAL, PHOTOS, SCRIPT, TABLE), "On the billboard of the left spinner", BILLBOARD.format(side="left", part="500-7150-00", page="PDF page 47", cable="LEFT")),
	21: Lamp("Fingerprint Frenzy (right spinner)", "FINGERPRINT FRENZY", (MANUAL, PHOTOS, SCRIPT, TABLE), "On the billboard of the right spinner", BILLBOARD.format(side="right", part="500-7151-00", page="PDF page 48", cable="RIGHT")),
	31: Lamp("Skull illumination", "SKULL ILLUMINATION", (SCRIPT, TABLE), "At the skull", ILLUMINATION.format(toy="skull")), 32: Lamp("Centrifuge illumination", "CENTRIFUGE ILLUMINATION", (SCRIPT, TABLE), "At the centrifuge", ILLUMINATION.format(toy="centrifuge")),
	33: Lamp("Microscope illumination", "MICROSCOPE ILLUMINATION", (SCRIPT, TABLE), "At the microscope", ILLUMINATION.format(toy="microscope")),
	46: Lamp("Bullet LED", "BULLET L.E.D.", (MANUAL, SCRIPT, TABLE), "In the bullet above the saucer", "LED module 112-5024-08 that shines into the plastic bullet 880-5107-03, bullet assembly 500-7042-00 (PDF page 45, item 4; the number is written in by hand over a struck-out cable).", "112-5024-08"),
	60: Lamp("Top pop bumper", "TOP POP BUMPER", (MANUAL, SCRIPT), "In the cap of the top pop bumper", BUMPER_LAMP, "112-5024-08"), 61: Lamp("Right pop bumper", "RIGHT POP BUMPER", (MANUAL, SCRIPT), "In the cap of the right pop bumper", BUMPER_LAMP, "112-5024-08"),
	62: Lamp("Left pop bumper", "LEFT POP BUMPER", (MANUAL, SCRIPT), "In the cap of the left pop bumper", BUMPER_LAMP, "112-5024-08"),
}


def led(number: int, colour: str) -> dict[str, Any]:
	return {
		"id": f"lamp.{number}", "label": f"Microscope LED ({colour})", "kind": "lamp", "binding": {"group": LAMP_GROUP, "device": number}, "aliases": aliases("pinmame.lamp", number, str(number)), "availability": "used",
		"physical": {
			"location": "In the lens of the microscope", "part_number": "520-5297-00",
			"notes": (
				f"The {colour} LED of the board \"PCB, LED X3 RED GREEN BLUE\" 520-5297-00 in the microscope's lens 880-5107-02 (PDF page 35, item 3). Its circuit is not in the lamp matrix: sam.c publishes the three LEDs of this game's board 520-5290-00 as public lamps 86 to 88, with their brightness as the value. "
				f"The ROM's table of lamp names calls number {number} \"MICROSCOPE L.E.D. ({colour.upper()})\", and its Single Lamp Test lights it at position {number}."
			),
		},
		"provenance": provenance(RT_LAMP, CORE, ROM, MANUAL, SCRIPT),
	}


GI = {
	"label": "General illumination", "sources": (MANUAL, SCRIPT), "location": "Playfield, plastics and back panel",
	"notes": ("PinMAME publishes one G.I. channel for the whole machine, the state of the relay that switches the supply of all G.I. lamps. No page that lists this game's G.I. circuits or counts its bulbs has been found. "
	          "The placements are the sockets that the manual's drawings show and that no lamp or flash output accounts for: those in the playfield (PDF page 7), the five reflector lamps on the plastics (PDF page 6, item 5, #555 bulbs 165-5002-00) and the ten #44 bulbs of the back panel (PDF page 42, item 2)."),
}
GAME = Game(
	title="CSI: Crime Scene Investigation", driver="csi_240", manual=MANUAL, rt_switch=RT_SWITCH, rt_coil=RT_COIL, rt_lamp=RT_LAMP, returns=RETURNS, switches=SWITCHES, dedicated=DEDICATED, coils=COILS, lamps=LAMPS, gi=GI,
	game_on_note="PinMAME's synthetic game-on state, not a transistor of the driver board. sam.c publishes public solenoid 33 while the word at the game's fast-flip address in RAM is 1. The retained table binds nothing to it and moves its flippers with coils 15 and 16.",
	aux_note="Public custom-solenoid space of the S.A.M. platform: sam.c declares 51-66 for every S.A.M. game, and only the auxiliary-board handlers of other games write there. The auxiliary board of this game has the three microscope LEDs and no coil, so nothing writes this address.",
	unused_coils={},
	unused_lamp_note="The ROM's Single Lamp Test calls it NOT USED, and no game probe lights it.", unused_lamp_sources=(RT_PLAY,),
	extended_note="The public switch array has this address, but the ROM's switch test does not see it: the display stays the same while it is held, and switch 1, held before and after, shows BULLET TARGET #1.",
	extended_sources=(RT_73,),
	extra_outputs=tuple(led(number, colour) for number, colour in ((86, "blue"), (87, "green"), (88, "red"))),
)


def inputs() -> list[dict]:
	return sam.inputs(GAME)


def outputs() -> list[dict]:
	return sam.outputs(GAME)

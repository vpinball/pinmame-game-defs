"""Names, parts and notes of Stern Big Buck Hunter Pro (2010) for ``sam_devices``.

The names and wire colours are the ones that the ROM's own switch, coil and lamp tests print; the parts come from the partial
service manual, which has no switch, lamp or coil chart.
"""

from __future__ import annotations

import sam_devices as sam
from sam_devices import CORE, Coil, Dedicated, Game, Lamp, Switch

STEM = "big-buck-hunter-pro-2010"
MANUAL = "manual.stern.big-buck-hunter-pro.2010"
IPDB = "ipdb.machine-5513"
ROM = "rom.stern.big-buck-hunter-pro"
TABLE, SCRIPT = "vpx-table.bbh-stern-2010", "vpx-script.bbh-stern-2010"
TABLE_110, SCRIPT_110 = "vpx-table.bbh-stern-2010-v1.10", "vpx-script.bbh-stern-2010-v1.10"
PHOTOS = "photos.big-buck-hunter-pro.2027-01-01"
REGISTER = "register.big-buck-hunter-pro.2027-01-01"
CAMERAS = "cameras.big-buck-hunter-pro.2027-01-01"
ATTRACT = "runtime-scenario.bbh-attract-observe"
RT_SWITCH, RT_COIL, RT_LAMP, RT_BUCK, RT_PLAY, RT_ELK, RT_CONTACT, RT_73 = (f"runtime.{STEM}.{kind}" for kind in ("switch-test-sweep", "coil-sweep", "lamp-sweep", "buck-test", "gameplay-probe", "elk-probe", "elk-contact", "switch-test-73-80"))

RETURNS = ("RED-YEL", "WHT-RED", "WHT-ORG", "WHT-YEL", "RED-BLK", "WHT-BLU", "WHT-VIO", "WHT-GRY", "TAN-BLK", "TAN-RED", "TAN-ORG", "TAN-YEL", "TAN-GRN", "TAN-BLU", "TAN-VIO", "TAN-WHT")

LANE = "Rollover microswitch whose wire comes up through the lane's slot."
TARGET = "Stand-up target with leaf contacts behind it."
BUMPER_SWITCH = "Stack switch with a spoon actuator 180-5015-04 below the bumper (PDF page 20, item 17)."
BUMPER_TABLE = " The retained tables mix the three bumpers up: the left one pulses 32, the right one 30 and the bottom one 31. The ROM's names and the coils it fires (9, 10 and 11 for 30, 31 and 32) decide."
SLING = "Two stack (blade) switches 180-5054-00 on one address, one on each side of the kicker arm (PDF page 6, item 7, \"Qty. 2\"); only one of them carries a diode."
TROUGH_ROLLER = "One of the trough's three Micro Switches (Roller Actuator, Lite-Force) 180-5119-02 (PDF page 3, item 9), each with a 1N4004 diode."
TROUGH_OPTO = "A beam of the trough's dual opto boards, transmitter 515-0173-00 and receiver 515-0174-00 (PDF page 3, items 12 and 13); the drawing letters the lower beam SW. 21 and the upper one SW. 22."
WHEEL = "One of the two opto interrupters 520-5292-01 on the opto board assembly 511-5209-00 (PDF pages 14 and 15). The slotted disk 535-0308-00 on the shaft of the Buck's motor turns through both, so the ROM can count the travel and tell the direction."
BEAM = "An opto transceiver 500-6775-01 in a ball guide (PDF pages 23 and 24)."
RUN = (SCRIPT, RT_PLAY)

SWITCHES = {
	1: Switch("Buck hit", "BUCK HIT", "other", "The Buck's figure hangs loose on its carriage (PDF page 10): a hit swings the metal pivot plate against the carriage, and a green lead on the carriage closes the circuit. The contact travels with the Buck along its track.", (MANUAL, PHOTOS, *RUN, RT_ELK), "511-5226-00", "On the Buck's carriage above the playfield", True),
	5: Switch("Left ramp entrance", "L. RAMP ENTRANCE", "microswitch", "Wire gate at the ramp's entrance, gate assembly 515-6556-01 (PDF page 21, item 7).", (MANUAL, *RUN), "515-6556-01", "Left ramp, entrance", True),
	6: Switch("Left orbit", "LEFT ORBIT", "microswitch", LANE, RUN), 7: Switch("Left top lane", "LEFT TOP LANE", "microswitch", LANE, RUN), 8: Switch("Center top lane", "CENTER TOP LANE", "microswitch", LANE, RUN), 9: Switch("Right top lane", "RIGHT TOP LANE", "microswitch", LANE, RUN),
	10: Switch("BUCK target C", "BU(C)K", "leaf", TARGET, RUN, pulse=True), 13: Switch("Right orbit", "RIGHT ORBIT", "microswitch", LANE, RUN),
	14: Switch("Left ramp exit", "L. RAMP EXIT", "microswitch", "Wire gate at the end of the ramp, above the right orbit. A ball that passes it counts as a Moose shot.", RUN, location="Left ramp, exit at the upper right", pulse=True),
	15: Switch("Tournament Start button", "TOURNAMENT START", "button", "Square yellow button with switch and lamp, assembly 500-6587-06-TL (PDF page 29, item 4T).", (MANUAL, SCRIPT), "180-5174-00", "Cabinet front", True, ("cabinet.tournament",)),
	16: Switch("Start button", "START BUTTON", "button", "Round green button with switch and lamp, assembly 500-6388-44-TL (PDF page 29, item 3S).", (MANUAL, RT_PLAY), "180-5174-00", "Cabinet front", True, ("cabinet.start",)),
	18: Switch("Trough position 4 (left)", "TROUGH #4 (L)", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough, far end", closed_at_start=True), 19: Switch("Trough position 3", "TROUGH #3", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough", closed_at_start=True),
	20: Switch("Trough position 2", "TROUGH #2", "microswitch", TROUGH_ROLLER, (MANUAL, *RUN), "180-5119-02", "Ball trough", closed_at_start=True),
	21: Switch("Trough position 1 (right, at the up-kicker)", "TROUGH #1 (R)", "opto", TROUGH_OPTO, (MANUAL, *RUN), "515-0174-00", "Ball trough, at the up-kicker", closed_at_start=True),
	22: Switch("Trough jam", "TROUGH JAM", "opto", TROUGH_OPTO + " A ball on its way out crosses it for a moment; it stays interrupted only when a second ball lies on top of the one at the up-kicker.", (MANUAL, *RUN), "515-0174-00", "Ball trough, above the up-kicker", True),
	23: Switch("Shooter lane", "SHOOTER LANE", "microswitch", LANE, RUN), 24: Switch("Left outlane", "LEFT OUTLANE", "microswitch", LANE, (SCRIPT,)), 29: Switch("Right outlane", "RIGHT OUTLANE", "microswitch", LANE, (SCRIPT,)),
	25: Switch("ELK lane E", "(E)LK", "microswitch", LANE + " It is the left return lane.", (*RUN, RT_ELK)), 28: Switch("ELK lane L", "E(L)K", "microswitch", LANE + " It is the right return lane.", (*RUN, RT_ELK)),
	33: Switch("ELK lane K", "EL(K)", "microswitch", LANE + " It lies on the right, above the right return lane.", (*RUN, RT_ELK)),
	26: Switch("Left slingshot", "LEFT SLINGSHOT", "leaf", SLING, (MANUAL, *RUN), "180-5054-00", pulse=True, quantity=2), 27: Switch("Right slingshot", "RIGHT SLINGSHOT", "leaf", SLING, (MANUAL, *RUN), "180-5054-00", pulse=True, quantity=2),
	30: Switch("Left pop bumper", "LEFT BUMPER", "leaf", BUMPER_SWITCH + BUMPER_TABLE, (MANUAL, *RUN), "180-5015-04", pulse=True), 31: Switch("Right pop bumper", "RIGHT BUMPER", "leaf", BUMPER_SWITCH + BUMPER_TABLE, (MANUAL, *RUN), "180-5015-04", pulse=True),
	32: Switch("Bottom pop bumper", "BOTTOM BUMPER", "leaf", BUMPER_SWITCH + BUMPER_TABLE, (MANUAL, *RUN), "180-5015-04", pulse=True),
	34: Switch("Ram opto", "RAM OPTO", "opto", BEAM + " A ball in front of the Ram interrupts it, and the ROM fires the Ram's coil 12 at once.", (MANUAL, *RUN), "500-6775-01", "Ball guide at the Ram"),
	43: Switch("Bird opto", "BIRD OPTO", "opto", BEAM + " A ball on its way to the Bird target interrupts it. In the gameplay probe it does nothing by itself.", (MANUAL, *RUN), "500-6775-01", "Ball guide at the Bird shot"),
	35: Switch("Bird target", "BIRD TARGET", "leaf", TARGET + " It stands at the end of the Bird shot, behind the up/down post of coil 7.", RUN, pulse=True),
	36: Switch("BUCK target U", "B(U)CK", "leaf", TARGET, RUN, pulse=True), 38: Switch("BUCK target B", "(B)UCK", "leaf", TARGET, RUN, pulse=True), 39: Switch("BUCK target K", "BUC(K)", "leaf", TARGET, RUN, pulse=True),
	37: Switch("Buck wheel opto 1", "BUCK WHEEL OPTO #1", "opto", WHEEL, (MANUAL, RT_BUCK, SCRIPT), "520-5292-01", "On the Buck's motor", True), 45: Switch("Buck wheel opto 2", "BUCK WHEEL OPTO #2", "opto", WHEEL, (MANUAL, RT_BUCK, SCRIPT), "520-5292-01", "On the Buck's motor", True),
	40: Switch("Jug 1 (top)", "JUG 1 (TOP)", "leaf", TARGET + " The rear one of the row of three on the left.", RUN, pulse=True), 41: Switch("Jug 2", "JUG 2", "leaf", TARGET + " The middle one of the row of three on the left.", RUN, pulse=True),
	42: Switch("Jug 3 (bottom)", "JUG 3 (BOT)", "leaf", TARGET + " The front one of the row of three on the left.", RUN, pulse=True),
	44: Switch("Spinner", "SPINNER", "microswitch", "Spinning target at the entrance of the right loop; the switch closes once a turn.", RUN, pulse=True),
}

DOOR = "Coin Door Switch (USA) 180-5024-01 (PDF page 30, item 19, quantity 2)."
EXTRA = "The coin door of the manual has two coin switches; this input serves doors with more coin slots."
GENERIC = "The ROM prints only a generic name for this bit, and the manual has no switch for it."
BRACKET, BRACKET_NOTE = "Coin door service-button bracket 535-6860-04", "One of the four push-button switches on the coin door's bracket 535-6860-04 (PDF page 30, item 20: one black 180-5192-00, two red 180-5192-02 and one 180-5192-04). The service menu is worked with these four buttons."
EOS = "Power (EOS / End-of-Stroke) Switch 180-5149-00 of the flipper assembly ({page}, item 3, \"DEDICATED SW. {address}\"). normally_closed is true: the flipper's crank opens this contact at the end of the stroke. PinMAME makes the public bit from the button next to it, so it does not show what the contact does."
NO_UPPER = "No upper flipper is fitted: the manual lists no double flipper switch (PDF page 29, item 6D, quantity 0)."
LIMIT = ("The {name} limit switch of the Buck's lead screw, assembly {part} (PDF page 11, item {item}), at the {end} of the track. The carriage's actuator 515-7727-00 closes it. In the ROM's Buck Motor Test a move ends when it closes. "
         "sam.c's comment calls the address a post-save button of British cabinets; the ROM's own name and the manual decide.")
ELK_CONTACT = ("End-of-stroke contact of the Elk's mechanism, which is a flipper assembly with another coil (PDF page 9, item 3, 180-5149-00). An owner writes that the switch test reports this contact when the arm is moved (Pinside post 7010075), and D-16 is the only switch that the test calls ELK. It is no cabinet button. "
               "normally_closed is true: the contact is closed while the Elk's arm is in and opens when the arm is all the way out. A ball that knocks the arm back closes it again, and the ROM scores the Elk jackpot at that closure and not when the contact opens (the elk-contact run). "
               "A consumer drives public 85 to 1 while the arm is in and to 0 while it is out, and leaves public 86 at 0, because PinMAME copies 86 into 85.")

DEDICATED = {
	1: Dedicated("Left coin slot", "LEFT COIN SLOT", "button", "used", DOOR, (MANUAL, RT_PLAY), "180-5024-01", "Coin door", "cabinet.coin.left", pulse=True),
	2: Dedicated("Center coin slot / bill validator", "CENTER COIN SLOT", "button", "used", "The coin door is a two-slot door with a place for a bill validator (PDF page 30, items 17 and 32).", (MANUAL,), "", "Coin door", "cabinet.coin.center", pulse=True),
	3: Dedicated("Right coin slot", "RIGHT COIN SLOT", "button", "used", DOOR, (MANUAL,), "180-5024-01", "Coin door", "cabinet.coin.right", pulse=True),
	4: Dedicated("Fourth coin slot", "FOURTH COIN SLOT", "button", "optional", EXTRA, (MANUAL,), "", "Coin door (if used)", "cabinet.coin.fourth", pulse=True),
	5: Dedicated("Fifth coin slot", "FIFTH COIN SLOT", "button", "optional", EXTRA, (MANUAL,), "", "Coin door (if used)", "cabinet.coin.fifth", pulse=True),
	6: Dedicated("Unused dedicated switch D6", "DEDICATED SW. #6", "unknown", "unused", GENERIC, (MANUAL,)),
	7: Dedicated("Buck motor home switch", "BUCK MOTOR (HOME)", "microswitch", "used", LIMIT.format(name="home", part="511-5219-00", item=11, end="motor's end, at the right"), (MANUAL, PHOTOS, RT_BUCK, SCRIPT), "511-5219-00", "Below the playfield, right end of the Buck's track", closed_at_start=True),
	8: Dedicated("Buck motor away switch", "BUCK MOTOR (AWAY)", "microswitch", "used", LIMIT.format(name="away", part="511-5219-01", item=10, end="far end, at the left"), (MANUAL, PHOTOS, RT_BUCK, SCRIPT), "511-5219-01", "Below the playfield, left end of the Buck's track"),
	9: Dedicated("Left flipper button", "L. FLIPPER BUTTON", "button", "used", "Flipper Switch Single Assembly 500-6889-01 (PDF page 29, item 6S). The ROM fires coil 15 while public 84 is held.", (MANUAL, *RUN), "180-5160-01", "Cabinet side, left", "flipper.lower.left.button"),
	10: Dedicated("Left flipper end-of-stroke", "LEFT FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 4", address="D-10"), (MANUAL,), "180-5149-00", "Left flipper assembly 500-6543-15-ND", "flipper.lower.left.eos", True),
	11: Dedicated("Right flipper button", "R. FLIPPER BUTTON", "button", "used", "Flipper Switch Single Assembly 500-6889-01 (PDF page 29, item 6S). The ROM fires coil 16 while public 82 is held.", (MANUAL, *RUN), "180-5160-01", "Cabinet side, right", "flipper.lower.right.button"),
	12: Dedicated("Right flipper end-of-stroke", "RIGHT FLIPPER E.O.S.", "leaf", "used", EOS.format(page="PDF page 5", address="D-12"), (MANUAL,), "180-5149-00", "Right flipper assembly 500-6543-05-ND", "flipper.lower.right.eos", True),
	13: Dedicated("Unused dedicated switch D13", "DEDICATED SW. #13", "unknown", "unused", NO_UPPER, (MANUAL,)), 14: Dedicated("Unused dedicated switch D14", "DEDICATED SW. #14", "unknown", "unused", NO_UPPER, (MANUAL,)),
	15: Dedicated("Unused dedicated switch D15", "DEDICATED SW. #15", "unknown", "unused", "The button bit beside the Elk's contact D-16. The Elk has no button, and PinMAME copies this bit into public 85.", (MANUAL,)),
	16: Dedicated("Elk end-of-stroke", "ELK", "leaf", "used", ELK_CONTACT, (MANUAL, PHOTOS, RT_ELK, RT_CONTACT, SCRIPT), "180-5149-00", "Below the playfield, on the Elk's mechanism", normally_closed=True, closed_at_start=True),
	17: Dedicated("Pendulum tilt", "TILT PENDULUM", "tilt", "used", "Plumb-bob tilt (PDF page 30, item 25): bracket 535-5221-00, contact wire form 535-7563-01, hanger wire 535-5319-02 and weight 535-5029-00. The contact closes when the bob touches the wire.", (MANUAL, SCRIPT), "", "Cabinet, plumb-bob tilt", "cabinet.tilt"),
	18: Dedicated("Slam tilt", "SLAM TILT", "tilt", "optional", "The manual lists no slam-tilt switch. An open contact is its rest: the gameplay probe holds public -6 at 0 through a whole game without a slam tilt.", (MANUAL, RT_PLAY), "", "Coin door (if fitted)", "cabinet.slam-tilt"),
	19: Dedicated("Ticket notch", "TICKET NOTCH", "unknown", "optional", "The manual lists no ticket dispenser.", (MANUAL,), "", "Ticket dispenser (if fitted)", "service.ticket", pulse=True),
	20: Dedicated("Unused dedicated switch D20", "DEDICATED SW. #20", "unknown", "unused", GENERIC, (MANUAL,)),
	21: Dedicated("Coin-door Back button", "BACK", "button", "used", BRACKET_NOTE, (MANUAL,), "", BRACKET, "service.back"), 22: Dedicated("Coin-door Minus button", "MINUS", "button", "used", BRACKET_NOTE, (MANUAL,), "180-5192-02", BRACKET, "service.down"),
	23: Dedicated("Coin-door Plus button", "PLUS", "button", "used", BRACKET_NOTE, (MANUAL,), "180-5192-02", BRACKET, "service.up"), 24: Dedicated("Coin-door Select button", "SELECT", "button", "used", BRACKET_NOTE, (MANUAL,), "", BRACKET, "service.enter"),
}

NO_CHART = " The retained manual has no coil chart, and no page of it shows this coil's part number."
BULB = "#89 bulb (PinMAME's type for this output)"
DOME = "Mini Mars dome"
MOTOR = ("The Buck's motor 511-5190-00 turns a lead screw (PDF pages 11 and 15). Two outputs and the relay of coil 5 drive it: the ROM switches coil 4 on with the relay on to move the Buck forward, from the home switch 71 at the right to the away switch 72 at the left, and coil 3 on with the relay off to bring it back. "
         "It switches the coil off when the switch at the end closes. The coil test does not fire #3, #4 and #5 in the retained sweep; the ROM's Buck Motor Test shows them.")
COILS = {
	1: Coil("Trough up-kicker", "coil", "TROUGH UP-KICKER", "YEL-VIO", "Lifts the ball at switch 21 out of the trough into the shooter lane (PDF page 3, item 4, lettered Q1).", (MANUAL, *RUN), "26-1200 (090-5044-ND)", assembly="500-6318-24-ND"),
	2: Coil("Auto launch", "coil", "AUTO LAUNCH", "YEL-VIO", "Fires the ball out of the shooter lane." + NO_CHART, (SCRIPT, RT_PLAY, MANUAL)),
	3: Coil("Buck motor backward", "motor", "BUCK MOTOR BACKWARD", "YEL", MOTOR, (MANUAL, RT_BUCK, RT_ELK, SCRIPT), "511-5190-00", assembly="516-0048-00", fires=False),
	4: Coil("Buck motor forward", "motor", "BUCK MOTOR FORWARD", "YEL", MOTOR + " In play the ROM switches it on again and again while it waits for the Buck to leave the home switch.", (MANUAL, RT_BUCK, RT_PLAY, SCRIPT), "511-5190-00", assembly="516-0048-00", fires=False),
	5: Coil("Buck motor direction relay", "relay", "BUCK MOTOR RELAY", "YEL-BLK", MOTOR + " An owner's photograph (Pinside post 5744581) shows two relays beside the motor.", (MANUAL, RT_BUCK, PHOTOS, SCRIPT), "190-5007-00", fires=False),
	7: Coil("Bird up/down post", "coil", "BIRD UP/DOWN POST", "YEL-VIO", "Moves the post in front of the Bird target. In the gameplay probe the first two hits of the target fire it. The manual shows two kinds of post assembly, 500-7153-04 (PDF page 19) and 500-7081-00 (PDF page 22, quantity 2), both with coil 26-1200 090-5044-ND; their letters Q12, Q5 and Q30 belong to other games, so it does not say which one stands here.", (MANUAL, *RUN), "26-1200 (090-5044-ND)"),
	8: Coil("Optional shaker motor", "motor", "SHAKER MOTOR (OPTIONAL)", "YEL-BLK", "Optional kit in the cabinet, for which the manual has no page. The ROM runs it with the big awards, whether a kit is fitted or not.", (RT_PLAY, MANUAL), availability="optional"),
	9: Coil("Left pop bumper", "coil", "LEFT POP BUMPER", "YEL-VIO", "Fired when switch 30 closes (PDF page 20, \"Q9-Q11\").", (MANUAL, RT_PLAY), "26-1200 (090-5044-ND)"), 10: Coil("Right pop bumper", "coil", "RIGHT POP BUMPER", "YEL-VIO", "Fired when switch 31 closes (PDF page 20, \"Q9-Q11\").", (MANUAL, RT_PLAY), "26-1200 (090-5044-ND)"),
	11: Coil("Bottom pop bumper", "coil", "BOTTOM POP BUMPER", "YEL-VIO", "Fired when switch 32 closes (PDF page 20, \"Q9-Q11\").", (MANUAL, RT_PLAY), "26-1200 (090-5044-ND)"),
	12: Coil("Ram kicker", "coil", "RAM", "YEL-VIO", "Coil of the Ram's mechanism (PDF pages 16 to 18), which pushes the Ram at the ball and throws it back. The ROM fires it when the beam of switch 34 is interrupted.", (MANUAL, *RUN), "23-800 (090-5001-ND)", assembly="500-7166-00"),
	14: Coil("Elk mechanism", "coil", "ELK", "YEL-VIO", "Coil of the flipper mechanism that turns the Elk's platform (PDF pages 8 and 9). While the Elk is to stand in the ball's way, the ROM sends a train of short pulses, several a second, which holds the arm out. The train stops after the jackpot is scored (the elk-contact run).", (MANUAL, PHOTOS, SCRIPT, RT_ELK, RT_CONTACT), "23-1500 (090-5062-ND)"),
	15: Coil("Left flipper", "coil", "LEFT FLIPPER", "GRY-YEL", "Left flipper assembly (PDF page 4, \"Left, Q15\").", (MANUAL, *RUN), "23-900 (090-5020-30)", assembly="500-6543-15-ND"), 16: Coil("Right flipper", "coil", "RIGHT FLIPPER", "BLU-YEL", "Right flipper assembly (PDF page 5, \"Right, Q16\").", (MANUAL, *RUN), "23-900 (090-5020-30)", assembly="500-6543-05-ND"),
	17: Coil("Left slingshot", "coil", "LEFT SLINGSHOT", "YEL-BLK", "Fired when switch 26 closes (PDF page 6, \"Left, 17\").", (MANUAL, RT_PLAY), "23-800 (090-5001-ND)", assembly="500-5849-00-ND"), 18: Coil("Right slingshot", "coil", "RIGHT SLINGSHOT", "YEL-BLK", "Fired when switch 27 closes (PDF page 6, \"Right, 18\").", (MANUAL, RT_PLAY), "23-800 (090-5001-ND)", assembly="500-5849-00-ND"),
	19: Coil("Pop bumper flash x2", "flasher", "FLASH: POP BUMPER (X2)", "ORG", "Two sockets below the playfield between the bumpers. Every bumper hit flashes them.", (MANUAL, *RUN, PHOTOS), BULB, 2),
	20: Coil("Left ramp flash, left", "flasher", "FLASH: RAMP (LEFT)", "ORG", f"Lamp under the green {DOME} 550-5031-04 at the ramp's entrance, flash lamp assembly 511-5222-05 (PDF page 21).", (MANUAL, *RUN), BULB),
	21: Coil("Bird flash", "flasher", "FLASH: BIRD", "ORG", "Socket below the playfield at the Bird shot.", (MANUAL, *RUN, PHOTOS), BULB),
	22: Coil("Left ramp flash, right", "flasher", "FLASH: RAMP (RIGHT)", "ORG", f"Lamp under the green {DOME} 550-5031-04 at the ramp's right end, flash lamp assembly 511-5222-06 (PDF page 21).", (MANUAL, *RUN), BULB),
	23: Coil("Orbit up/down post", "coil", "ORBIT UP/DOWN POST", "YEL-BLK", "Post at the top of the orbit. The ROM fires it as the ball leaves the shooter lane, so that the ball stops there and falls into the top lanes. The manual shows two kinds of post assembly, both with coil 26-1200 090-5044-ND (PDF pages 19 and 22), and does not say which one stands here.", (MANUAL, *RUN), "26-1200 (090-5044-ND)"),
	24: Coil("Optional 5 V coil (coin meter)", "coil", "OPTIONAL COIL", "WHT-VIO", "Place for an optional coin meter in the cabinet (PDF page 30, item 37), which the ROM pulses for the coins it counts. Selecting it in the coil test changes no public solenoid.", (MANUAL, RT_PLAY), availability="optional", role="cabinet.coin-meter", fires=False),
	25: Coil("Left side flash", "flasher", "FLASH: LEFT SIDE", "ORG", "One socket below the playfield at the left edge. The retained tables draw four lights for it; the ROM's name, which counts the bumpers' two lamps, counts none here, and the manual's drawing and two undersides show one.", (MANUAL, *RUN, PHOTOS), BULB),
	26: Coil("Deer Blind flash", "flasher", "FLASH: DEER BLIND", "ORG", "Lamp inside the Deer Blind, the hut 511-5217-20 over the right part of the Buck's track, at its rear wall (PDF page 7).", (MANUAL, PHOTOS, *RUN, RT_ELK), BULB),
	27: Coil("Ram flash", "flasher", "FLASH: RAM", "ORG", "One socket below the playfield in front of the Ram. The retained tables draw four lights for it; the manual's drawing and two undersides show one.", (MANUAL, *RUN, PHOTOS), BULB),
	29: Coil("Right side flash", "flasher", "FLASH: RIGHT SIDE", "ORG", f"Lamp under a yellow {DOME} at the right edge (PDF page 31).", (MANUAL, *RUN), BULB),
	31: Coil("Left slingshot flash", "flasher", "FLASH: SLINGSHOT (LEFT)", "ORG", f"Lamp under the yellow {DOME} on the left slingshot's plastic (PDF page 31).", (MANUAL, *RUN), BULB), 32: Coil("Right slingshot flash", "flasher", "FLASH: SLINGSHOT (RIGHT)", "ORG", f"Lamp under the yellow {DOME} on the right slingshot's plastic (PDF page 31).", (MANUAL, *RUN), BULB),
}
UNUSED = "The ROM's Single Coil Test leaves #{n} out, no game or test run drives it, and neither the manual nor a retained table has a load here."
ARROW, EYE = "Arrow insert.", "Bullseye insert."
LAMP_NAMES = {
	3: ("Shoot Again", "SHOOT AGAIN"), 5: ("Left outlane", "LEFT OUTLANE"), 6: ("ELK letter E", "(E)LK"), 7: ("ELK letter L", "E(L)K"), 8: ("ELK letter K", "EL(K)"), 9: ("Right outlane", "RIGHT OUTLANE"), 10: ("Right loop arrow", "R. LOOP ARROW"), 11: ("Bonus Round", "BONUS ROUND"), 14: ("Elk", "ELK"), 15: ("Left loop arrow", "L. LOOP ARROW"),
	16: ("Shotgun shell 5", "SHOTGUN SHELL #5"), 17: ("Shotgun shell 4", "SHOTGUN SHELL #4"), 18: ("Shotgun shell 3", "SHOTGUN SHELL #3"), 19: ("Shotgun shell 2", "SHOTGUN SHELL #2"), 20: ("Shotgun shell 1", "SHOTGUN SHELL #1"), 21: ("BUCK letter K", "BUC(K)"), 22: ("Right loop bullseye", "R. LOOP BULLSEYE"),
	23: ("Left top lane", "LEFT TOP LANE"), 24: ("Middle top lane", "MIDDLE TOP LANE"), 25: ("Right top lane", "RIGHT TOP LANE"), 26: ("Elk jackpot", "ELK JACKPOT"), 31: ("Bird arrow", "BIRD ARROW"), 32: ("Ram double scoring", "RAM DOUBLE SCORING"), 33: ("Bird Multiball", "BIRD MULTIBALL"), 35: ("Ram arrow", "RAM ARROW"), 38: ("Left loop bullseye", "L. LOOP BULLSEYE"),
	39: ("Special", "SPECIAL"), 40: ("Extra Ball", "EXTRA BALL"), 41: ("Left ramp bullseye", "L. RAMP BULLSEYE"), 42: ("Ram bullseye", "RAM BULLSEYE"), 43: ("Left ramp arrow", "L. RAMP ARROW"), 45: ("Jug 1 (top)", "JUG 1 (TOP)"), 46: ("Jug 2", "JUG 2"), 47: ("Jug 3 (bottom)", "JUG 3 (BOT)"), 49: ("Buck Multiball", "BUCK MULTIBALL"), 50: ("Jackpot", "JACKPOT"),
	51: ("Double Jackpot", "DOUBLE JACKPOT"), 52: ("Super Jackpot", "SUPER JACKPOT"), 53: ("Monster Buck", "MONSTER BUCK"), 54: ("BUCK letter U", "B(U)CK"), 55: ("Bird bullseye", "BIRD BULLSEYE"), 57: ("Pop bumper arrow", "POP BUMPER ARROW"), 59: ("BUCK letter B", "(B)UCK"), 63: ("BUCK letter C", "BU(C)K"),
	65: ("Open Season: Buck", "OPEN SEASON: BUCK"), 66: ("Open Season: Elk", "OPEN SEASON: ELK"), 67: ("Open Season: Bonus Round", "OPEN SEASON: BONUS ROUND"), 68: ("Open Season: Moose", "OPEN SEASON: MOOSE"), 69: ("Open Season: Ram", "OPEN SEASON: RAM"), 70: ("Open Season: Bird", "OPEN SEASON: BIRD"),
}
BIRD_NOTE = "One of the four bird figures that stand one above the other on the back of the Bird shot; a lamp in each lights it."
BUMPER_LAMP = "White LED module 112-5024-08 in a wedge socket 077-5206-00 (PDF page 20). The page letters LAMPS 60 (TOP), 61 (RIGHT) and 62 (LEFT); the ROM's LEFT, RIGHT and BOTTOM decide."
LAMPS = {
	1: Lamp("Start button", "START BUTTON", (MANUAL,), "Cabinet front, start button", "#555 wedge-base bulb inside the button assembly 500-6388-44-TL (PDF page 29, item 3S).", "165-5002-00", "cabinet.start"),
	2: Lamp("Tournament Start button", "TOURNAMENT START BUTTON", (MANUAL,), "Cabinet front, tournament button", "#555 wedge-base bulb inside the button assembly 500-6587-06-TL (PDF page 29, item 4T).", "165-5002-00", "cabinet.tournament"),
	**{number: Lamp(label, rom, (SCRIPT, TABLE), note=ARROW if "ARROW" in rom else EYE if "BULLSEYE" in rom else "") for number, (label, rom) in LAMP_NAMES.items()},
	27: Lamp("Pheasant (top)", "PHEASANT (TOP)", (SCRIPT, TABLE, PHOTOS), "Bird figures above the Bird target", BIRD_NOTE), 28: Lamp("Dove", "DOVE", (SCRIPT, TABLE, PHOTOS), "Bird figures above the Bird target", BIRD_NOTE),
	29: Lamp("Duck", "DUCK", (SCRIPT, TABLE, PHOTOS), "Bird figures above the Bird target", BIRD_NOTE), 30: Lamp("Turkey (bottom)", "TURKEY (BOT)", (SCRIPT, TABLE, PHOTOS), "Bird figures above the Bird target", BIRD_NOTE),
	60: Lamp("Left pop bumper", "LEFT BUMPER", (MANUAL, SCRIPT), "In the cap of the left pop bumper", BUMPER_LAMP, "112-5024-08"), 61: Lamp("Right pop bumper", "RIGHT BUMPER", (MANUAL, SCRIPT), "In the cap of the right pop bumper", BUMPER_LAMP, "112-5024-08"),
	62: Lamp("Bottom pop bumper", "BOTTOM BUMPER", (MANUAL, SCRIPT), "In the cap of the bottom pop bumper", BUMPER_LAMP, "112-5024-08"),
}
GI = {
	"label": "General illumination", "sources": (MANUAL, SCRIPT, ATTRACT), "location": "Playfield and back panel",
	"notes": ("PinMAME publishes one G.I. channel for the whole machine, the state of the relay that switches the supply of all G.I. lamps. No page that lists this game's G.I. circuits or counts its bulbs has been found. "
	          "The placements are the sockets that the manual's drawings show: 31 in the playfield (PDF page 32), two reflector lamps on the slingshots' plastics (PDF page 31) and five in the back panel (PDF page 25, item 2, quantity 5)."),
}
GAME = Game(
	title="Big Buck Hunter Pro", driver="bbh_160", manual=MANUAL, rt_switch=RT_SWITCH, rt_coil=RT_COIL, rt_lamp=RT_LAMP, returns=RETURNS, switches=SWITCHES, dedicated=DEDICATED, coils=COILS, lamps=LAMPS, gi=GI,
	game_on_note="PinMAME's synthetic game-on state, not a transistor of the driver board. sam.c publishes public solenoid 33 while the word at the game's fast-flip address in RAM is 1; it knows that address for bbh_170 (0x0106acae) and for none of the older revisions, so with them public 33 stays 0. The retained tables bind nothing to it and move their flippers with coils 15 and 16.",
	aux_note="Public custom-solenoid space of the S.A.M. platform: sam.c declares 51-66 for every S.A.M. game, and only the auxiliary-board handlers of other games write there. This game is declared with SAM_NO_AUX, so nothing writes this address.",
	unused_coils={n: UNUSED.format(n=n) for n in (6, 13, 28, 30)},
	unused_lamp_note="The attract mode of the ROM flashes it with the rest of the matrix (78 of the 80 addresses); no game probe lights it.", unused_lamp_sources=(ATTRACT, RT_PLAY),
	extended_note="The public switch array has this address, but the ROM's switch test does not see it: the display stays the same while it is held, and switch 1, held before and after, shows BUCK HIT. Table version 1.10 writes 73, 75 and 79 from its flipper and start keys; those writes have no effect.",
	extended_sources=(RT_73, SCRIPT_110),
)


def inputs() -> list[dict]:
	return sam.inputs(GAME)


def outputs() -> list[dict]:
	return sam.outputs(GAME)

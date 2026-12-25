"""Device tables for the Stern Shrek (2008) definition.

Every literal below was read from the retained manual excerpts under
``evidence/excerpts/stern.shrek.2008/``, the ROM's own service tests (retained runs summarised in
``evidence/runtime/sam/shrek-*.json`` and transcribed in the ROM service-test excerpt), or the
pinned PinMAME ``sam.c``. The builders turn the tables into schema-shaped inputs and outputs;
``curate_shrek.py`` owns the source records, mechanisms and artifact writes, and
``shrek_runtime.py`` reuses the ROM names to write the runtime summaries.
"""

from __future__ import annotations

import re
from typing import Any


MANUAL = "manual.stern-shrek.2008-service"
CORE = "pinmame.core.46e1a01a0f73"
CATALOG = "pinmame.catalog.46e1a01a0f73"
SCRIPT = "vpx.script.shrek-vpx-1-0-embedded"
TABLE = "vpx.table.shrek-vpx-1-0"
ROM = "rom.stern-shrek.shr-130"
IPDB = "ipdb.shrek.5301"
RT_SWITCH = "runtime.shrek.shr-130.switch-test-sweep"
RT_COIL = "runtime.shrek.shr-130.coil-test-sweep"
RT_LAMP = "runtime.shrek.shr-130.lamp-test-sweep"
RT_PLAY = "runtime.shrek.shr-130.gameplay-probe"
RT_FASTFLIP = "runtime.shrek.shr-141.gameplay-probe"
RT_CG_CLOSED = "runtime.shrek.shr-130.castle-guard-probe-closed"
RT_CG_OPEN = "runtime.shrek.shr-130.castle-guard-probe-open"
RT_CG_CLOSED_141 = "runtime.shrek.shr-141.castle-guard-probe-closed"
RT_CG_OPEN_141 = "runtime.shrek.shr-141.castle-guard-probe-open"
RT_LATCH = "runtime.shrek.shr-130.latch-gate-probe"
RT_LATCH_141 = "runtime.shrek.shr-141.latch-gate-probe"
CASTLE_GUARD_SOURCES = (RT_CG_CLOSED, RT_CG_OPEN, RT_CG_CLOSED_141, RT_CG_OPEN_141, RT_LATCH, RT_LATCH_141)
# What the castle-guard and latch-gate probes record; the timelines in their summaries are read from the raw traces.
CASTLE_GUARD_OBSERVED = (
	"In the retained probes of both firmware revisions the ROM pulses Q19 only while 35 reads open, about 1.6 s apart, stops as soon as 35 reads closed, and otherwise ends the train by itself, mostly after five pulses. "
	"It does so at Start when 35 is open, and never at Start when 35 is closed. During play the rules decide when an open gate comes down. The latch-gate probes opened 35 five times: the first, fourth and fifth time the ROM pulsed Q19 at once; the second and third time "
	"it left Q19 alone, also when a control target (switch 8) was hit, and pulsed it only when the Puss In Boots target (switch 3) was hit. Two older probes opened 35 once for 4 s after a Puss In Boots hit and drew no pulse either. A Puss In Boots hit while 35 was open always started a new train."
)
TICKET_SOURCES = (MANUAL, RT_COIL, "runtime.shrek.shr-141.coil-test-sweep")


# Each slingshot carries two blade switches on one matrix address.
SLINGSHOT_SWITCHES = frozenset({26, 27})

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

# number: (label, pulse, roles, switch_type, part number, location, ROM switch-test name, note)
# pulse follows the retained script's controller-facing behaviour (vpmTimer.PulseSw = True,
# Controller.Switch held = False); a switch the script does not bind takes the class default.
SWITCHES: dict[int, tuple[str, bool, tuple[str, ...], str, str, str, str, str]] = {
	1: ("Ball saver post up", False, (), "microswitch", "180-5010-04", "Up/Down post (center drain) assembly 500-7022-00, below playfield", "BALL SAVER UP", "Microswitch with a 1-1/4 in. blade actuator on the Up/Down post assembly (parts item Q-1; the assembly page's item 10 \"Switch, 1-1/4\" Actuator\" is drawn as a microswitch body fitted with switch body protect plate 535-6539-00, item 12, and the drawing prints \"SW. 1 Actuator Blade Pointing Up\"). The retained script asserts it when it raises the post and clears it when it lowers it."),
	2: ("Ball saver post down", False, (), "microswitch", "180-5010-04", "Up/Down post (center drain) assembly 500-7022-00, below playfield", "BALL SAVER DOWN", "Second microswitch with a 1-1/4 in. blade actuator on the Up/Down post assembly (parts item Q-2; assembly page item 10, quantity 2). The retained script asserts it when it lowers the post."),
	3: ("Left orbit stand-up (Puss In Boots target)", True, (), "leaf", "515-5162-08", "Upper left, below playfield", "LEFT ORBIT S/U", "The instruction card calls this the Puss In Boots target (upper left): shooting it lowers the Castle Guard target and advances the Castle Guard award. Riveted switch-and-target assembly 515-5162-08 (stack switch 180-5133-00 with a 1 in. square white target; parts item G-3)."),
	4: ("Right 2-bank bottom stand-up", True, (), "leaf", "515-5162-08", "Right side, below playfield", "R. 2-BANK BOTTOM", "Riveted switch-and-target assembly 515-5162-08 (parts item G-4)."),
	5: ("Right 2-bank top stand-up", True, (), "leaf", "515-5162-08", "Right side, below playfield", "R. 2-BANK TOP", "Riveted switch-and-target assembly 515-5162-08 (parts item G-5)."),
	6: ("Left Newton ball rollover", False, (), "leaf", "500-6227-01", "Left Newton ball rollover, below playfield", "LT NEWTON ROLLOVER", "Roll-over switch, standard force, left-mount style (parts item E-6). The instruction card says to hit the Newton balls to spell P-I-N-B-A-L-L."),
	7: ("Right Newton ball rollover", False, (), "leaf", "500-6227-02", "Right Newton ball rollover, below playfield", "RT NEWTON ROLLOVER", "Roll-over switch, standard force, right-mount style (parts item F-7)."),
	8: ("Fairy Godmother stand-up target", True, (), "leaf", "515-5967-04", "Below playfield", "GODMOTHER TARGET", "The grid prints \"GODMO-THER [S-UP] TARGET\". Riveted switch-and-target assembly 515-5967-04: stack switch 180-5132-00 with a 1/2 in. narrow green target (parts item H-8)."),
	9: ("Pinocchio 1-bank drop target", False, ("position.down",), "opto", "520-5252-01", "1-bank drop target assembly 500-7029-01, below playfield", "1-BANK DROP TARGET", "Slotted OPTO interrupter PCB 520-5252-01 on the 1-bank drop-target assembly (parts item T-9). The instruction card says hitting the Pinocchio 1-bank drop target raises the ball saver post; the retained gameplay probe shows the ROM firing Q12 (ball saver up) and the lower-left flash Q23 when public 9 closes."),
	10: ("Fiona stand-up target", True, (), "leaf", "515-5162-08", "Left side, below playfield", "FIONA TARGET", "The grid prints \"FIONA [STAND-UP] TARGET\". Riveted switch-and-target assembly 515-5162-08 (parts item G-10)."),
	13: ("Swamp eject (scoop)", False, ("ball.position",), "microswitch", "180-5183-00", "Scoop and vertical up-kicker assembly 500-7028-00", "SWAMP EJECT", "Happ #95-1128-00 scoop switch (assembly page item 7, 180-5183-00). The playfield-parts row O-13 prints 180-5189-00 and an assembly name belonging to an earlier S.A.M. game for the same switch (a carry-over); the grid and the assembly page agree on 180-5183-00. The grid prints the location word \"a / b playfield\"."),
	15: ("Tournament Start", False, ("cabinet.tournament-start",), "button", "180-5119-03", "Cabinet front molding", "TOURNAMENT START", "Tournament button (yellow square, 500-6587-06-TL), lit by lamp 2 and fitted as standard; the cabinet parts page offers a black button plug (500-6566-00) \"If 4T is not desired\", a delete option. The cabinet parts page says the start and tournament button assemblies include microswitch 180-5174-00, while the grid prints 180-5119-03 for this switch: a part-number difference between two printed pages that does not change the device."),
	16: ("Start button", False, ("cabinet.start",), "button", "180-5174-00", "Cabinet front, green round start button", "START BUTTON", "Microswitch of the start-button assembly 500-6388-44-TL (green round), lit by lamp 1."),
	18: ("Trough 4 (left)", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough assembly 500-6318-14-ND, below playfield", "TROUGH #4 (L)", "Roller-actuator Lite-Force microswitch (parts item K-18)."),
	19: ("Trough 3", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough assembly 500-6318-14-ND", "TROUGH #3", "Roller-actuator Lite-Force microswitch (parts item K-19)."),
	20: ("Trough 2", False, ("ball.position",), "microswitch", "180-5119-02", "4-ball trough assembly 500-6318-14-ND", "TROUGH #2", "Roller-actuator Lite-Force microswitch (parts item K-20)."),
	21: ("Trough 1 (right, up-kicker opto)", False, ("ball.position",), "opto", "515-0173-00 / 515-0174-00", "4-ball trough assembly 500-6318-14-ND, dual OPTO boards", "TROUGH #1 (R)", "Printed \"(VUK OPTO)\". Dual OPTO transmitter and receiver boards (TX 515-0173-00, RX 515-0174-00; parts items R-21 and S-22, both boards required per switch)."),
	22: ("Trough jam (stack opto)", False, ("ball.position",), "opto", "515-0173-00 / 515-0174-00", "4-ball trough assembly 500-6318-14-ND, dual OPTO boards", "TROUGH JAM", "Printed \"(STACK OPTO)\"; the second beam of the same dual OPTO board pair. The manual's Ball Trough Test calls it the stacking opto. The retained script pulses it each time the trough up-kicker fires."),
	23: ("Shooter lane", False, ("ball.position",), "microswitch", "180-5157-00", "Shooter lane switch assembly 500-6096-00", "SHOOTER LANE", "Shooter-lane switch (assembly page item 10, parts item i-23)."),
	24: ("Left outlane", False, (), "leaf", "500-6227-02", "Below playfield", "LEFT OUTLANE", "Roll-over switch, right-mount style (parts item F-24)."),
	25: ("Left return lane", False, (), "leaf", "500-6227-02", "Below playfield", "LEFT RETURN", "Roll-over switch, right-mount style (parts item F-25)."),
	26: ("Left slingshot", True, (), "leaf", "180-5054-00", "Left slingshot assembly 500-5849-02-ND (two switches per assembly)", "LEFT SLING", "Two stack (blade) switches per slingshot (parts item M-26; the assembly drawing prints \"LEFT SW. 26 (Qty. 2)\"), one on each side of the slingshot rubber. They share this matrix address: the diode wiring note jumpers the second switch to both lugs of the first in white wire, and only the first carries the diode."),
	27: ("Right slingshot", True, (), "leaf", "180-5054-00", "Right slingshot assembly 500-5849-02-ND (two switches per assembly)", "RIGHT SLING", "Two stack (blade) switches per slingshot (parts item M-27; the assembly drawing prints \"RIGHT SW. 27 (Qty. 2)\"), one on each side of the slingshot rubber. They share this matrix address: the diode wiring note jumpers the second switch to both lugs of the first in white wire, and only the first carries the diode."),
	28: ("Right return lane", False, (), "leaf", "500-6227-01", "Below playfield", "RIGHT RETURN", "Roll-over switch, left-mount style (parts item E-28)."),
	29: ("Right outlane", False, (), "leaf", "500-6227-01", "Below playfield", "RIGHT OUTLANE", "The grid prints the part number as 500-6227--01 (double hyphen); the parts page lists 500-6227-01 for switches 6, 28 and 29."),
	30: ("Top pop bumper", True, (), "leaf", "180-5015-04", "Top pop bumper, below playfield", "TOP BUMPER", "Stack (blade) switch with spoon actuator in switch assembly 515-6459-09 (the bumper page labels the switches \"TOP RIGHT BOT.\" over \"SW. 30 SW. 31 SW. 32\")."),
	31: ("Right pop bumper", True, (), "leaf", "180-5015-04", "Right pop bumper, below playfield", "RIGHT BUMPER", "Stack (blade) switch with spoon actuator in switch assembly 515-6459-09."),
	32: ("Bottom pop bumper", True, (), "leaf", "180-5015-04", "Bottom pop bumper, below playfield", "BOTTOM BUMPER", "Stack (blade) switch with spoon actuator in switch assembly 515-6459-09."),
	33: ("Left ramp made", True, (), "microswitch", "180-5087-00", "Left ramp exit gate, above and below playfield", "LEFT RAMP MADE", "Exit-gate microswitch on the exit gate assembly (parts item A-33; the left ramp page lists it as item 5 \"Switch, Exit Gate\" 180-5087-00 with switch body protect plate 535-6539-00, item 6, and labels it SW. 33). The continuation page (PDF page 107) also prints \"SW. 35\" beside these exit-gate items; page 106's labels and the ROM's switch test (LEFT RAMP MADE 33, CASTLE GUARD 35) identify the exit-gate switch as 33, so that label is not followed. The retained script pulses it from the left gate's hit event."),
	35: ("Castle guard", False, (), "microswitch", "180-5119-02", "Latch gate housing and trip coil assembly 500-6590-01-ND on the left ramp, above playfield", "CASTLE GUARD", "Roller-actuator Lite-Force microswitch of the latch gate (parts item C-35; left ramp page item 2 [I]) whose trip coil is Q19. Closed means the flap is down and blocks the ramp; open means a ball has lifted it and the latch holds it up. " + CASTLE_GUARD_OBSERVED + " The retained script opens 35 when the ball hits its castle-guard wall and closes it from its Q19 callback, which is the same sense."),
	39: ("Right orbit spinner", True, (), "microswitch", "180-5010-04", "Right orbit spinner assembly, above playfield", "RIGHT ORBIT SPINNER", "Microswitch with a 1-1/4 in. actuator blade on the spinner and switch assembly (parts item B-39); 180-5010-04 is the part the Up/Down post page draws as a microswitch body with a blade actuator."),
	40: ("Pinocchio return (inner lane)", False, (), "leaf", "500-6227-02", "Left inner lane, below playfield", "PINOCCHIO RETURN", "The grid prints \"PINOCCHIO RETURN [INNER LT.]\". Roll-over switch, right-mount style (parts item F-40)."),
	41: ("3-bank stand-up bottom", True, (), "leaf", "515-5162-08", "Below playfield", "3 BANK BOT", "Riveted switch-and-target assembly 515-5162-08 (parts item G-41)."),
	42: ("3-bank stand-up middle", True, (), "leaf", "515-5162-08", "Below playfield", "3 BANK MID", "Riveted switch-and-target assembly 515-5162-08 (parts item G-42)."),
	43: ("3-bank stand-up top", True, (), "leaf", "515-5162-08", "Below playfield", "3 BANK TOP", "Riveted switch-and-target assembly 515-5162-08 (parts item G-43)."),
	44: ("Baby 4 drop target (bottom)", False, ("position.down",), "opto", "520-5252-04", "4-bank drop target assembly 500-7029-04, below playfield", "BABY 4 (BOT)", "Slotted OPTO interrupter PCB 520-5252-04 (four interrupters, one per target; parts item U-44). The front (bottom) target of the bank: the ROM names it BABY 4 (BOT) and in the retained gameplay probe lights lamp 38 (BABY 4 (BOT)) when public 44 closes."),
	45: ("Baby 3 drop target", False, ("position.down",), "opto", "520-5252-04", "4-bank drop target assembly 500-7029-04", "BABY 3", "Slotted OPTO interrupter PCB 520-5252-04 (parts item U-45). The third target from the rear of the bank."),
	46: ("Baby 2 drop target", False, ("position.down",), "opto", "520-5252-04", "4-bank drop target assembly 500-7029-04", "BABY 2", "Slotted OPTO interrupter PCB 520-5252-04 (parts item U-46). The second target from the rear: the retained gameplay probe lights lamp 36 (BABY 2) when public 46 closes."),
	47: ("Baby 1 drop target (top)", False, ("position.down",), "opto", "520-5252-04", "4-bank drop target assembly 500-7029-04", "BABY 1 (TOP)", "Slotted OPTO interrupter PCB 520-5252-04 (parts item U-47). The rear (top) target of the bank: the ROM names it BABY 1 (TOP) and in the retained gameplay probe lights lamp 35 (BABY 1 (TOP)) when public 47 closes."),
	48: ("Sneak ramp", False, (), "microswitch", "180-5183-00", "Flat ramp and flap assembly (sneak lanes)", "SNEAK RAMP", "Happ #95-1128-00 switch on the flat ramp assembly (parts item D-48)."),
	49: ("Magic Mirror", True, (), "microswitch", "180-5190-28", "Magic Mirror (Prince Charming) assembly 500-7025-01", "MAGIC MIRROR", "The grid prints \"MAGIC MIRROR ( CAN )\" with part 180-5189-00; the Magic Mirror assembly page prints its switch as item 9, \"Switch (Omron SS-01-FT)\" 180-5190-28, and the structured part follows that page. The spring-returned mirror on a can pivot closes it when hit; the retained script pulses it on the ball's hit. The playfield-parts row P-49 names an earlier S.A.M. game's assembly for the same switch (a carry-over)."),
	50: ("Mini Man target", True, (), "other", "511-5081-00", "Donkey mini-playfield stand-up, below mini-playfield", "MINI MAN TARGET", "Mini stand-up switch target 511-5081-00 (the mini-pinball overview prints this number). The full-size grid on PDF page 23 prints 500-7098-00 for the same switch: a part-number difference between two printed pages."),
	51: ("Mini Shrek target", True, (), "other", "511-5081-00", "Donkey mini-playfield stand-up, below mini-playfield", "MINI SHREK TARGET", "Mini stand-up switch target 511-5081-00; the full-size grid on PDF page 23 prints 500-7098-00."),
	52: ("Mini right orbit", False, (), "opto", "500-6775-00", "Donkey mini-playfield", "MINI RIGHT ORBIT", "Mini OPTO transceiver pair on playfield OPTO amplifier PCB 520-5239-01."),
	53: ("Mini left orbit", False, (), "opto", "500-6775-00", "Donkey mini-playfield", "MINI LEFT ORBIT", "Mini OPTO transceiver pair on playfield OPTO amplifier PCB 520-5239-01."),
	54: ("Mini ramp", False, (), "opto", "500-6775-00", "Donkey mini-playfield plastic ramp", "MINI RAMP", "Mini OPTO transceiver pair on the mini-playfield plastic ramp; the ramp page lists the pair as 500-6775-01 (15 in. leads) while the grid prints 500-6775-00."),
	55: ("Mini trough (mini shooter)", False, ("ball.position",), "opto", "500-6775-01", "Donkey mini-playfield shooter ramp, mini-playfield shooter assembly 500-7023-00", "MINI TROUGH", "Mini OPTO transceiver pair (15 in. leads) on the mini-shooter ramp's OPTO bracket; the page draws the beam across the resting mini-pinball."),
	57: ("Right orbit", False, (), "leaf", "500-6227-02", "Below playfield", "RIGHT ORBIT", "Roll-over switch, right-mount style (parts item F-57)."),
	64: ("Merlin eject", False, ("ball.position",), "microswitch", "180-5209-00", "Eject / vertical up-kicker assembly 500-6846-01", "MERLIN EJECT", "Simulated-roller actuator switch (Omron 100MA SS01GL1373FT, parts item N-64)."),
}
DOTS_SWITCHES = {13, 64}
ROM_UNUSED_SWITCH_NAME = "SWITCH #{n}"
UNUSED_SWITCHES = [n for n in range(1, 65) if n not in SWITCHES]
INITIAL_ACTIVE = {18, 19, 20, 21, 55}
PROBE_SWITCHES = {9, 13, 16, 26, 27, 30, 31, 32, 44, 45, 46, 47, 64}
SCRIPT_UNBOUND_SWITCHES = {15, 16}


def switch_id(number: int) -> str:
	label = SWITCHES[number][0] if number in SWITCHES else f"Unused matrix switch {number}"
	return f"switch.{number}-{slug(label)}"


def matrix_wires(number: int) -> tuple[str, str]:
	run, position = divmod(number - 1, 16)
	return MATRIX_DRIVE[run][1], MATRIX_RETURN[position][1]


def matrix_switch(number: int) -> dict[str, Any]:
	spec = SWITCHES.get(number)
	drive_index, return_index = divmod(number - 1, 16)
	drive_q, drive_wire, drive_pin = MATRIX_DRIVE[drive_index]
	return_ic, return_wire, return_pin = MATRIX_RETURN[return_index]
	label = spec[0] if spec else f"Unused matrix switch {number}"
	sources = [MANUAL, RT_SWITCH, CORE]
	if spec and number not in SCRIPT_UNBOUND_SWITCHES:
		sources.append(SCRIPT)
	if number in PROBE_SWITCHES:
		sources.append(RT_PLAY)
	if number in {3, 35}:
		sources.extend(CASTLE_GUARD_SOURCES)
	physical: dict[str, Any] = {"switch_type": spec[3] if spec else "unknown"}
	if spec:
		physical["part_number"] = spec[4]
		physical["location"] = spec[5]
		if number in SLINGSHOT_SWITCHES:
			physical["quantity"] = 2
		note = f"Manual name \"{_MANUAL_NAMES[number]}\"; the ROM's switch test prints \"{spec[6]}\" with the wire colours {drive_wire} / {return_wire}. {spec[7]}".strip()
		if number in DOTS_SWITCHES:
			note += " Printed D.O.T.S.: the switch's diode is on a playfield terminal strip (PDF page 126)."
		note += " normally_closed is false: the public bit is active-high (pinned PinMAME's samswitch_r complements the matrix word on its way to the CPU's active-low port, and the ROM treats a held public 1 as the active reading in its switch test)."
		physical["notes"] = note
	else:
		physical["notes"] = f"Printed NOT USED in the manual's grid; the ROM's switch test prints its generic name \"{ROM_UNUSED_SWITCH_NAME.format(n=number)}\" and no hardware is listed."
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
	if number in INITIAL_ACTIVE:
		result["initial_active"] = True
	return result


_MANUAL_NAMES = {
	1: "BALL SAVER UP", 2: "BALL SAVER DOWN", 3: "LEFT ORBIT STAND-UP", 4: "RIGHT 2-BANK BOTTOM", 5: "RIGHT 2-BANK TOP", 6: "LEFT NEWTON ROLLOVER", 7: "RIGHT NEWTON ROLLOVER",
	8: "GODMO-THER [S-UP] TARGET", 9: "1-BANK DROP TARGET", 10: "FIONA [STAND-UP] TARGET", 13: "SWAMP EJECT", 15: "TOURNA-MENT START", 16: "START BUTTON",
	18: "(4-BALL) TROUGH #4 (L)", 19: "(4-BALL) TROUGH #3", 20: "(4-BALL) TROUGH #2", 21: "(VUK OPTO) TROUGH #1 (R)", 22: "(STACK OPTO) TROUGH JAM", 23: "SHOOTER LANE",
	24: "LEFT OUTLANE", 25: "LEFT RETURN [LANE]", 26: "LEFT SLING", 27: "RIGHT SLING", 28: "RIGHT RETURN [LANE]", 29: "RIGHT OUTLANE", 30: "TOP BUMPER", 31: "RIGHT BUMPER", 32: "BOTTOM BUMPER",
	33: "LEFT RAMP MADE", 35: "CASTLE GUARD", 39: "RIGHT ORBIT SPINNER", 40: "PINOCCHIO RETURN [INNER LT.]", 41: "3 BANK [STAND-UP] BOTTOM", 42: "3 BANK [STAND-UP] MIDDLE", 43: "3 BANK [STAND-UP] TOP",
	44: "BABY 4 (BOT) [4- BANK]", 45: "BABY 3 [4-BANK]", 46: "BABY 2 [4-BANK]", 47: "BABY 1 (TOP) [4-BANK]", 48: "SNEAK RAMP", 49: "MAGIC MIRROR ( CAN )",
	50: "MINI MAN TARGET [STAND-UP]", 51: "MINI SHREK TARGET [STAND-UP]", 52: "MINI RIGHT ORBIT", 53: "MINI LEFT ORBIT", 54: "MINI RAMP", 55: "MINI TROUGH", 57: "RIGHT ORBIT", 64: "MERLIN EJECT",
}


# --------------------------------------------------------------------------------------------
# Dedicated switches and DIP switch
# --------------------------------------------------------------------------------------------

DEDICATED_DEVICES = [65, 66, 67, 68, 69, 70, 71, 72, 84, 83, 82, 81, 88, 87, 86, 85, -7, -6, -5, -4, -3, -2, -1, 0]
DEDICATED_LABELS = [
	"Left coin slot", "Center coin slot / bill validator", "Right coin slot", "Fourth coin slot", "Fifth coin slot (if used)", "Unused dedicated switch D6", "Unused dedicated switch D7", "Unused dedicated switch D8",
	"Left flipper button", "Left flipper end-of-stroke", "Right flipper button", "Right flipper end-of-stroke", "Upper left flipper button", "Unused dedicated switch D14", "Unused upper right flipper button D15", "Unused dedicated switch D16",
	"Pendulum tilt", "Slam tilt", "Ticket notch", "Unused dedicated switch D20", "Coin-door Back button", "Coin-door Minus button", "Coin-door Plus button", "Coin-door Select button",
]
DEDICATED_MANUAL_NAMES = [
	"LEFT COIN SLOT", "CENTER COIN SLOT/DBA", "RIGHT COIN SLOT", "4TH COIN SLOT", "5TH COIN SLOT", "NOT USED", "NOT USED", "NOT USED",
	"LEFT FLIPPER BUTTON", "LEFT FLIPPER E.O.S.", "RIGHT FLIPPER BUTTON", "RIGHT FLIPPER E.O.S.", "UPR. LT. FLIPPER BUTTON", "NOT USED", "UPR. RT. FLIPPER BUTTON", "NOT USED",
	"TILT PENDULUM (PLUMB BOB)", "SLAM TILT", "TICKET NOTCH", "NOT USED", "BACK (GREEN BUTTON)", "MINUS (< / – RED BUTTON)", "PLUS (+ / > RED BUTTON)", "SELECT (BLACK BUTTON)",
]
DEDICATED_TYPES = ["button", "button", "button", "button", "button", "unknown", "unknown", "unknown", "button", "leaf", "button", "leaf", "button", "unknown", "unknown", "unknown", "tilt", "tilt", "microswitch", "unknown", "button", "button", "button", "button"]
DEDICATED_AVAILABILITY = ["used", "used", "used", "optional", "optional", "unused", "unused", "unused", "used", "used", "used", "used", "used", "unused", "unused", "unused", "used", "optional", "optional", "unused", "used", "used", "used", "used"]
DEDICATED_PARTS = ["180-5204-00", "180-5204-00", "180-5204-00", "180-5204-00", "", "", "", "", "180-5164-01", "180-5149-00", "180-5160-01", "180-5149-00", "180-5164-01", "", "", "", "", "502-5032-00", "180-5119-02", "", "180-5192-04", "180-5192-02", "180-5192-02", "180-5192-00"]
DEDICATED_LOCATIONS = ["Coin door", "Coin door", "Coin door", "Coin door", "Coin door (if used)", "", "", "", "Cabinet side, inside the left double-stack flipper switch", "Lower left flipper assembly 500-6543-14-ND", "Cabinet side, inside the right double-stack flipper switch", "Lower right flipper assembly 500-6543-04-ND", "Cabinet side, inside the left double-stack flipper switch (full press)", "", "", "", "Cabinet, plumb-bob tilt", "Coin door (optional kit)", "Below playfield (if used)", "", "Coin door service-button bracket 535-6860-04", "Coin door service-button bracket 535-6860-04", "Coin door service-button bracket 535-6860-04", "Coin door service-button bracket 535-6860-04"]
# What the ROM's switch test printed while the public address was held: (name, LAST SW line, wire colours).
DEDICATED_ROM_TEXT: dict[int, tuple[str, str, str]] = {
	65: ("LEFT COIN SLOT", "D-1", "PNK-BRN / BLK"), 66: ("CENTER COIN SLOT", "D-2", "PNK-RED / BLK"), 67: ("RIGHT COIN SLOT", "D-3", "PNK-ORG / BLK"), 68: ("FOURTH COIN SLOT", "D-4", "PNK-YEL / BLK"),
	69: ("FIFTH COIN SLOT", "D-5", "PNK-GRN / BLK"), 70: ("DEDICATED SW. #6", "D-6", "PNK-BLU / BLK"), 71: ("L. POST SAVE", "D-7", "PNK-VIO / BLK"), 72: ("R. POST SAVE", "D-8", "PNK-GRY / BLK"),
	81: ("RIGHT FLIPPER E.O.S.", "D-12", "GRY-YEL / BLK"), 82: ("RIGHT FLIPPER E.O.S.", "D-12", "GRY-YEL / BLK"), 83: ("LEFT FLIPPER E.O.S.", "D-10", "GRY-RED / BLK"), 84: ("LEFT FLIPPER E.O.S.", "D-10", "GRY-RED / BLK"),
	85: ("U.R. FLIPPER E.O.S.", "D-16", "GRY-BLK / BLK"), 86: ("U.R. FLIPPER E.O.S.", "D-16", "GRY-BLK / BLK"), 87: ("U.L. FLIPPER E.O.S.", "D-14", "GRY-BLU / BLK"), 88: ("U.L. FLIPPER E.O.S.", "D-14", "GRY-BLU / BLK"),
	-7: ("TILT PENDULUM", "D-17", "LGN-BRN / BLK"), -6: ("SLAM TILT", "D-18", "LGN-RED / BLK"), -5: ("TICKET NOTCH", "D-19", "LGN-ORG / BLK"), -4: ("DEDICATED SW. #20", "D-20", "LGN-YEL / BLK"),
}
DEDICATED_ROLES = {65: "cabinet.coin.left", 66: "cabinet.coin.center", 67: "cabinet.coin.right", 68: "cabinet.coin.fourth", 69: "cabinet.coin.fifth", 84: "flipper.lower.left.button", 83: "flipper.lower.left.eos", 82: "flipper.lower.right.button", 81: "flipper.lower.right.eos", 88: "flipper.upper.left.button", -7: "cabinet.tilt", -6: "cabinet.slam-tilt", -5: "service.ticket", -3: "service.back", -2: "service.down", -1: "service.up", 0: "service.enter"}
# Button bits whose test frame shows the EOS of their pair (samswitch_r copies the button into the EOS bit).
BUTTON_SHOWS_EOS = {84: 83, 82: 81, 88: 87, 86: 85}
DEDICATED_WIRES = [
	("IC-U2", "PNK-BRN", "J2-P2"), ("IC-U2", "PNK-RED", "J2-P3"), ("IC-U2", "PNK-ORG", "J2-P4"), ("IC-U2", "PNK-YEL", "J2-P6"), ("IC-U2", "PNK-GRN", "J2-P7"), ("IC-U2", "PNK-BLU", "J2-P8"), ("IC-U2", "PNK-VIO", "J2-P9"), ("IC-U2", "PNK-GRY", "J2-P10"),
	("IC-U4", "GRY-BRN", "J3-P1"), ("IC-U4", "GRY-RED", "J3-P2"), ("IC-U4", "GRY-ORG", "J3-P4"), ("IC-U4", "GRY-YEL", "J3-P5"), ("IC-U4", "GRY-GRN", "J3-P6"), ("IC-U4", "GRY-BLU", "J3-P7"), ("IC-U4", "GRY-VIO", "J3-P8"), ("IC-U4", "GRY-BLK", "J3-P9"),
	("IC-41", "LGN-BRN", "J13-P1"), ("IC-41", "LGN-RED", "J13-P3"), ("IC-41", "LGN-ORG", "J13-P4"), ("IC-41", "LGN-YEL", "J13-P5"), ("IC-41", "LGN-BLK", "J13-P6"), ("IC-41", "LGN-BLU", "J13-P7"), ("IC-41", "LGN-VIO", "J13-P8"), ("IC-41", "LGN-GRY", "J13-P9"),
]
DEDICATED_GROUNDS = [("BLK", "J2-P1/11")] * 8 + [("BLK", "J3-P10")] * 8 + [("BLK", "J13-P10")] * 8


def dedicated_id(number: int) -> str:
	return f"switch.d{number}-{slug(DEDICATED_LABELS[number - 1])}"


def dedicated_switch(number: int) -> dict[str, Any]:
	index = number - 1
	device = DEDICATED_DEVICES[index]
	availability = DEDICATED_AVAILABILITY[index]
	ic, wire, pin = DEDICATED_WIRES[index]
	notes = [f"Manual name for D-{number}: \"{DEDICATED_MANUAL_NAMES[index]}\"."]
	rom = DEDICATED_ROM_TEXT.get(device)
	sources = [MANUAL, CORE]
	if rom and device in BUTTON_SHOWS_EOS:
		notes.append(f"Holding public {device} makes the ROM's switch test show \"{rom[0]}\" / LAST SW. {rom[1]} with both grid cells of the pair marked: pinned PinMAME's samswitch_r copies this button bit into the EOS bit of public {BUTTON_SHOWS_EOS[device]} as the CPU reads the dedicated word, so the test never names the button itself.")
	elif rom:
		notes.append(f"The ROM's switch test prints \"{rom[0]}\" / LAST SW. {rom[1]} with the wire colours {rom[2]} while public {device} is held.")
	if number <= 16:
		connector = "J2's ground pins 1 and 11 (the coin-door wiring, PDF page 131)" if number <= 8 else "J3 pin 10 (the cabinet wiring, PDF page 130)"
		notes.append(f"Ground return: {connector}. The dedicated-switch table prints one ground block, \"J2-P1/11 & J3-P10\", for D-1 to D-16; the wiring diagrams return the coin-door switches to J2 and the flipper switches to J3.")
	if rom:
		sources.append(RT_SWITCH)
	if number in {1, 9, 11, 13}:
		sources.append(RT_PLAY)
	if availability == "unused" and number not in {7, 8, 14, 15, 16}:
		notes.append("Printed NOT USED in the manual; no hardware is listed.")
	normally_closed = number in {10, 12}
	if number in {10, 12}:
		notes.append("Normally closed: the manual's flipper circuit page draws it N.C. and states the EOS switch opens about 1/16 in. when the flipper is energized. PinMAME synthesizes this public bit, so it rests at 0 in the emulator whatever the contact does; never infer the physical rest state from the public level.")
	if number in {9, 11, 13}:
		notes.append("Drawn normally open on the manual's flipper circuit page. The cabinet buttons are double-stacked: pressing half-way operates the lower flipper and pressing fully operates the lower and upper flippers.")
	if number == 13:
		notes.append("The full-press contact of the left cabinet button. The upper-left flipper (coil Q14) carries no end-of-stroke switch: its assembly page prints a plastic spacer where the lower assemblies carry the EOS switch and states \"POWER (End-of-Stroke) SWITCH NOT REQUIRED FOR UPPER FLIPPERS\". The retained gameplay probe shows the ROM firing Q14 while public 88 is held.")
	if number == 9:
		notes.append("The retained gameplay probe shows the ROM firing Q15 while public 84 is held.")
	if number == 11:
		notes.append("The retained gameplay probe shows the ROM firing Q16 while public 82 is held.")
	if number == 15:
		notes.append("The grid shades the name cell grey, prints part 180-5164-01 and the location in light grey and labels it NOT USED; the flipper circuit page still draws an upper-right button on J3 pin 8. The ROM's switch test names public 86 as D-16 \"U.R. FLIPPER E.O.S.\" when it is held, a generic S.A.M. name (samswitch_r copies the button bit D-15 into the EOS bit). This machine fits no upper-right flipper: the coil chart has no upper-right flipper coil.")
	if number in {14, 16}:
		notes.append("Printed NOT USED. The ROM's switch test names the address as an upper-flipper EOS, a generic S.A.M. firmware name (samswitch_r copies the flipper button bit into the EOS bit of an upper pair); no such switch is fitted.")
	if number in {7, 8}:
		notes.append("Printed NOT USED in the manual; the ROM's generic S.A.M. firmware names these addresses \"L. POST SAVE\" and \"R. POST SAVE\". This machine's ball saver post reports on matrix switches 1 and 2, so no hardware is listed here.")
	if number == 18:
		notes.append("Normally open: the coin-door wiring draws the optional slam-tilt switch as an open contact.")
	if number == 17:
		notes.append("Plumb-bob tilt in the cabinet: the DR.5 part note prints a hanger bracket 535-5319-00 and contact wire 535-7563-01; the cabinet parts page lists bracket 535-5221-00, contact wire form 535-7563-01, hanger wire 535-5319-02 and weight 535-5029-00. The contact closes when the bob touches the wire.")
	if number == 5:
		notes.append("Fifth coin slot, printed \"IF USED\".")
	if number == 19:
		notes.append("Ticket dispenser notch switch, printed \"IF USED\" (Below P/F).")
	if number == 1:
		notes.append("The retained gameplay probe shows the ROM pulsing public solenoid 24 (the optional coil) once per coin credited on public 65.")
	if number in {21, 22, 23, 24}:
		notes.append("Coin-door service button; the S.A.M. service menu is navigated with these four buttons.")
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
	note = "Position of the eight-position CPU/Sound board DIP switch SW1 (printed \"CPU/SOUND BD. SW1 DIP SWITCH (located between Connectors J3/J13)\", positions D-25 to D-32, each ON / OFF)."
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
# Coils and flash lamps
# --------------------------------------------------------------------------------------------

CONTROL_WIRE = ["BRN-BLK", "BRN-RED", "BRN-ORG", "BRN-YEL", "BRN-GRN", "BRN-BLU", "BRN-VIO", "BRN-GRY", "BLU-BRN", "BLU-RED", "BLU-ORG", "BLU-YEL", "BLU-GRN", "BLU-BLK", "ORG-GRY", "ORG-VIO", "VIO-BRN", "VIO-RED", "VIO-ORG", "VIO-WHT", "VIO-GRN", "VIO-BLU", "VIO-BLK", "VIO-GRY", "BLK-BRN", "BLK-RED", "BLK-ORG", "BLK-YEL", "BLK-GRN", "BLK-BLU", "BLK-VIO", "BLK-GRY"]
CONTROL_CONNECTION = ["J8-P1", "J8-P3", "J8-P4", "J8-P5", "J8-P6", "J8-P7", "J8-P8", "J8-P9", "J9-P1", "J9-P2", "J9-P4", "J9-P5", "J9-P6", "J9-P7", "J9-P8", "J9-P9", "J7-P2", "J7-P3", "J7-P4", "J7-P6", "J7-P7", "J7-P8", "J7-P9", "J7-P10", "J6-P1", "J6-P2", "J6-P3", "J6-P4", "J6-P5", "J6-P6", "J6-P7", "J6-P8"]

# address: (label, kind, availability, ROM coil-test name, ROM power wire, ROM control wire, part number or bulb, manual name, note)
COILS: dict[int, tuple[str, str, str, str, str, str, str, str, str]] = {
	1: ("Trough up-kicker", "coil", "used", "TROUGH UP-KICKER", "YEL-VIO", "BRN-BLK", "26-1200 (090-5044-ND)", "TROUGH UP-KICKER", "Lifts the right-most trough ball (position 21) past the stacking opto 22 into the shooter lane; the manual's Ball Trough Test fires it once per SELECT. The coil chart (DR.8) and the coil wiring page (PDF page 121, \"+50VDC YEL-VIO HIGH POWER J10-P9/10 I/O PCB\") give its power connection as J10-P9/10, which the wiring records; the \"Typical Coil Wiring & Schematic\" box that uses this coil as its example (PDF pages 11 and 39) prints \"J10-P4/5 I/O BD.\" instead, a wiring-detail difference that does not change the device."),
	2: ("Auto launch", "coil", "used", "AUTO LAUNCH", "YEL-VIO", "BRN-RED", "24-940 (090-5036-ND)", "AUTO LAUNCH", "Autoplunger coil assembly 500-6092-02-ND that fires the shooter-lane ball onto the playfield."),
	3: ("4-bank drop target reset", "coil", "used", "4-BANK DROP TARGET", "YEL-VIO", "BRN-BLK", "24-940 (090-5036-ND)", "4-BANK DROP TARGET", "Resets the four Baby drop targets (4-bank assembly 500-7029-04); the retained gameplay probe shows the ROM firing it once the whole bank is down."),
	4: ("Ball saver post down", "coil", "used", "BALL SAVER DOWN", "YEL-VIO", "BRN-YEL", "32-1800 (090-5031-00-ND)", "BALL SAVER DOWN (PINOCCHIO POST)", "The mini-coil of the post's latch-and-frame assembly 515-7595-00-ND (Up/Down post assembly 500-7022-00)."),
	5: ("Merlin eject", "coil", "used", "MERLIN EJECT", "YEL-VIO", "BRN-GRN", "27-1500 (090-5004-ND)", "MERLIN EJECT (VUK)", "Vertical up-kicker (eject assembly 500-6846-01) that ejects the ball held on Merlin eject switch 64; the retained gameplay probe shows the ROM firing it once switch 64 has closed and reopened."),
	6: ("Pinocchio 1-bank drop target reset", "coil", "used", "1-BANK DROP TARGET", "YEL-VIO", "BRN-BLU", "24-940 (090-5036-ND)", "1-BANK DROP TARGET", "Resets the Pinocchio 1-bank drop target (assembly 500-7029-01)."),
	7: ("Left slingshot", "coil", "used", "LEFT SLINGSHOT", "YEL-VIO", "BRN-VIO", "27-1500 (090-5004-ND)", "LEFT SLINGSHOT", "Slingshot assembly 500-5849-02-ND; the retained gameplay probe shows the ROM firing it when switch 26 closes."),
	8: ("Right slingshot", "coil", "used", "RIGHT SLINGSHOT", "YEL-VIO", "BRN-GRY", "27-1500 (090-5004-ND)", "RIGHT SLINGSHOT", "Slingshot assembly 500-5849-02-ND; the retained gameplay probe shows the ROM firing it when switch 27 closes."),
	9: ("Bottom pop bumper", "coil", "used", "BOTTOM BUMPER", "YEL-VIO", "BLU-BRN", "26-1200 (090-5044-ND)", "BOTTOM BUMPER", "Pop bumper coil (bumper bottom assembly 515-6459-04-ND); the retained gameplay probe shows the ROM firing it when switch 32 closes."),
	10: ("Right pop bumper", "coil", "used", "RIGHT BUMPER", "YEL-VIO", "BLU-RED", "26-1200 (090-5044-ND)", "RIGHT BUMPER", "Pop bumper coil (bumper bottom assembly 515-6459-04-ND); the retained gameplay probe shows the ROM firing it when switch 31 closes."),
	11: ("Top pop bumper", "coil", "used", "TOP BUMPER", "YEL-VIO", "BLU-ORG", "26-1200 (090-5044-ND)", "TOP BUMPER", "Pop bumper coil (bumper bottom assembly 515-6459-04-ND); the retained gameplay probe shows the ROM firing it when switch 30 closes."),
	12: ("Ball saver post up", "coil", "used", "BALL SAVER UP", "YEL-VIO", "BLU-YEL", "26-1200 (090-5044-ND)", "BALL SAVER UP (PINOCCHIO POST)", "Raises the Up/Down post; the assembly page says the energized post keeps the ball from draining between the lower flippers. The retained gameplay probe shows the ROM firing it when the Pinocchio drop target (switch 9) goes down."),
	13: ("Swamp eject", "coil", "used", "SWAMP EJECT", "YEL-VIO", "BLU-GRN", "23-800 (090-5001-ND)", "SWAMP EJECT (SCOOP)", "Scoop and vertical up-kicker (assembly 500-7028-00) that ejects the ball held on swamp eject switch 13; the retained gameplay probe shows the ROM firing it while switch 13 is closed."),
	14: ("Upper left flipper", "coil", "used", "UPPER LEFT FLIPPER", "BLU-YEL", "BLU-BLK", "23-1500 (090-5062-ND)", "UPPER LEFT FLIPPER", "Upper-left flipper assembly 500-6543-35-NDM with a yellow mini-flipper bat; fused 3 A on the playfield and driven with the left cabinet button's full press (dedicated D-13, public 88). The retained script binds no callback to Q14: it moves its upper-left flipper from the lower-left flipper's callback."),
	15: ("Left flipper", "coil", "used", "LEFT FLIPPER", "GRY-YEL", "ORG-GRY", "23-1100 (090-5030-ND)", "LEFT FLIPPER (50v RED/YEL)", "Lower-left flipper assembly 500-6543-14-ND; fused 3 A on the playfield (GRY-YEL feed)."),
	16: ("Right flipper", "coil", "used", "RIGHT FLIPPER", "BLU-YEL", "ORG-VIO", "23-1100 (090-5030-ND)", "RIGHT FLIPPER (50v RED/YEL)", "Lower-right flipper assembly 500-6543-04-ND; fused 3 A on the playfield (BLU-YEL feed)."),
	17: ("Left mini-flipper", "coil", "used", "LEFT MINI FLIPPER", "BRN", "VIO-BRN", "27-950 (090-5046-01-ND)", "LEFT MINI FLIPPER (UPR. P/F)", "Left flipper of the Donkey mini-playfield (mini-flipper assembly 500-7019-00, no EOS switch); the flipper circuit page says the mini-playfield flippers operate with the lower button presses when programming allows."),
	18: ("Right mini-flipper", "coil", "used", "RIGHT MINI FLIPPER", "BRN", "VIO-RED", "27-950 (090-5046-01-ND)", "RIGHT MINI FLIPPER (UPR. P/F)", "Right flipper of the Donkey mini-playfield (mini-flipper assembly 500-7019-01, no EOS switch)."),
	19: ("Castle guard gate trip coil", "coil", "used", "CASTLE GUARD", "BRN", "VIO-ORG", "32-1250 (515-6916-01-ND)", "CASTLE GUARD (LEFT RAMP GATE)", "Trip coil of the latch gate housing 500-6590-01-ND on the left ramp. A pulse releases the latch and the flap falls shut. The ROM repeats the pulse while switch 35 reads open and never fires the coil while 35 reads closed (see switch 35)."),
	20: ("Donkey motor drive", "motor", "used", "", "", "", "Stepper motor 511-5043-00", "DONKEY MOTOR DRIVE", "5 V stepper motor (NPM PF35T-48D4STD) and stepper motor controller PCB 511-5045-00 that turn the Donkey figure toward the Donkey mini-pinball machine; absent from the Single and Cycling Coil Tests and exercised by the ROM's Donkey Motor Test (\"'S'\" icon)."),
	21: ("Mini-trough (mini-playfield shooter)", "coil", "used", "MINI TROUGH", "BRN", "VIO-GRN", "27-950 (090-5046-01-ND)", "MINI TROUGH (SHOOTER UPR. P/F)", "Mini-playfield shooter assembly 500-7023-00 that shoots the 5/8 in. mini-pinball resting on mini-trough opto 55."),
	22: ("Unused driver Q22", "coil", "unused", "", "", "", "", "NOT USED", "The coil chart prints row #22 NOT USED, shaded grey with blank power, voltage and coil cells (control line VIO-BLU at J7-P8 still printed), and the ROM's Single Coil Test skips the position. No retained run publishes any state at public solenoid 22."),
	23: ("Flash: lower left", "flasher", "used", "FLASH: LOWER LEFT", "ORG", "VIO-BLK", "#89 bulb (165-5000-89)", "FLASH: LOWER LEFT", "Flash lamp with a yellow cover (colour box printed beside the starburst on the DR.9 drawing). The I/O board's coil-label page prints its control wire as VIO-VIO where the chart and the ROM print VIO-BLK; the structured wiring follows the chart. The retained gameplay probe shows the ROM flashing it when the Pinocchio drop target (switch 9) goes down."),
	24: ("Optional 5 V coil (coin meter)", "coil", "optional", "", "", "", "Opt. 5 V", "OPTIONAL COIL", "Optional coil: the DR.9 note says a coin meter, token dispenser or knocker is wired here when required, and the auxiliary-board wiring page draws the coin meter on Q24 at J7-P10. The ROM's Single Coil Test skips the position; the retained gameplay probe shows the ROM pulsing public 24 once per coin credited."),
	25: ("Flash: back panel left (green)", "flasher", "used", "FLASH: BACK LEFT", "ORG", "BLK-BRN", "#89 bulb (165-5000-89)", "FLASH:  BACK(PANEL) LEFT", "Back-panel flasher behind light cover 6G (fluorescent green)."),
	26: ("Flash: back panel center (yellow)", "flasher", "used", "FLASH: BACK CENTER", "ORG", "BLK-RED", "#89 bulb (165-5000-89)", "FLASH:  BACK(PANEL) CENTER", "Back-panel flasher behind light cover 6Y (yellow)."),
	27: ("Flash: back panel right (clear)", "flasher", "used", "FLASH: BACK RIGHT", "ORG", "BLK-ORG", "#89 bulb (165-5000-89)", "FLASH:  BACK(PANEL) RIGHT", "Back-panel flasher behind light cover 6C (clear). The castle-guard probes show the ROM flashing it when the Puss In Boots target (switch 3) is hit."),
	28: ("Flash: Magic Mirror", "flasher", "used", "FLASH: MIRROR", "ORG", "BLK-YEL", "#89 bulb (165-5000-89)", "FLASH:  (MAGIC) MIRROR", ""),
	29: ("Flash: Fiona", "flasher", "used", "FLASH: FIONA", "ORG", "BLK-GRN", "#89 bulb (165-5000-89)", "FLASH:  FIONA", ""),
	30: ("Flash: right orbit (spinner)", "flasher", "used", "FLASH: RIGHT ORBIT", "ORG", "BLK-BLU", "#89 bulb (165-5000-89)", "FLASH:  RIGHT ORBIT (SPINNER)", ""),
	31: ("Flash: pop bumpers", "flasher", "used", "FLASH: POPS", "ORG", "BLK-VIO", "#89 bulb (165-5000-89)", "FLASH:  POPS (BUMPERS)", "The retained gameplay probe shows the ROM flashing it with every pop bumper hit."),
	32: ("Flash: lower right", "flasher", "used", "FLASH: LOWER RIGHT", "ORG", "BLK-GRY", "#89 bulb (165-5000-89)", "FLASH:  LOWER RIGHT", "Flash lamp with a yellow cover (colour box printed beside the starburst on the DR.9 drawing). The retained gameplay probe shows the ROM flashing it while the swamp scoop holds a ball."),
}
SCRIPT_COILS = {1, 2, 3, 4, 5, 6, 12, 13, 15, 16, 17, 18, 19, 20, 21, 23, 25, 26, 27, 28, 29, 30, 31, 32}
PLAY_COILS = {1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 20, 23, 24, 31, 32}
COIL_TEST_SKIPPED = {20, 22, 24}
# The ROM's coil test prints wire colours that can differ from the chart's; the chart wins in structured wiring.
CHART_CONTROL_DIFFERS = {3: "BRN-ORG"}


def output_id(address: int) -> str:
	return f"device.{address}-{slug(COILS[address][0])}"


def coil_wiring(address: int) -> dict[str, Any]:
	wiring: dict[str, Any] = {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", "control_wire": CONTROL_WIRE[address - 1], "control_connection": CONTROL_CONNECTION[address - 1]}
	if address <= 13:
		wiring.update({"power_wire": "YEL-VIO", "power_connection": "J10-P9/10", "nominal_voltage_v": 50, "voltage_type": "dc"})
	elif address == 14:
		wiring.update({"power_wire": "BLU-YEL via 3 A fuse from RED-YEL", "power_connection": "J10-P6/7", "nominal_voltage_v": 50, "voltage_type": "dc"})
	elif address == 15:
		wiring.update({"power_wire": "GRY-YEL via 3 A fuse from RED-YEL", "power_connection": "J10-P6/7", "nominal_voltage_v": 50, "voltage_type": "dc"})
	elif address == 16:
		wiring.update({"power_wire": "BLU-YEL via 3 A fuse from RED-YEL", "power_connection": "J10-P6/7", "nominal_voltage_v": 50, "voltage_type": "dc"})
	elif address in {17, 18, 19, 21}:
		wiring.update({"power_wire": "BROWN", "power_connection": "J7-P1", "nominal_voltage_v": 20, "voltage_type": "dc"})
	elif address == 20:
		wiring.update({"power_wire": "RED", "power_connection": "J16-P4/8", "nominal_voltage_v": 5, "voltage_type": "dc"})
	elif address == 22:
		pass
	elif address == 24:
		wiring.update({"power_wire": "RED", "power_connection": "J16-P4>8", "nominal_voltage_v": 5, "voltage_type": "dc"})
	else:
		wiring.update({"power_wire": "ORANGE", "power_connection": "J6-P10", "nominal_voltage_v": 20, "voltage_type": "dc"})
	return wiring


OUTPUT_ROLES = {
	("pinmame.output.solenoid", 24): "cabinet.coin-meter", ("pinmame.output.lamp", 1): "cabinet.start", ("pinmame.output.lamp", 2): "cabinet.tournament",
	**{("physical.output.ticket", address): "service.ticket" for address in (33, 34, 35)},
}


def make_output(address: int, label: str, kind: str, availability: str, sources: tuple[str, ...], group: str = "pinmame.output.solenoid", manual_address: str | None = None, physical: dict[str, Any] | None = None, wiring: dict[str, Any] | None = None, stable_id: str | None = None, status: str = "validated") -> dict[str, Any]:
	namespace = {"pinmame.output.lamp": "pinmame.lamp", "pinmame.output.gi": "pinmame.gi", "physical.output.ticket": "manual.service-output"}.get(group, "pinmame.solenoid")
	result: dict[str, Any] = {"id": stable_id or f"device.{slug(label)}", "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(namespace, address, manual_address), "availability": availability, "provenance": provenance(*sources, status=status)}
	if (group, address) in OUTPUT_ROLES:
		result["roles"] = [OUTPUT_ROLES[group, address]]
	if physical:
		result["physical"] = physical
	if wiring:
		result["wiring"] = wiring
	return result


GAME_ON_NOTE = (
	"PinMAME's synthetic S.A.M. game-on state, not a driver-board transistor. sam.c's VBLANK handler reads the game-RAM word at samlocals.fastflipaddr (0x01068fde, set for shr_141 only) and publishes public solenoid 33 while that word is 1; shr_130 has no fast-flip address, so on it public 33 stays 0. "
	"The retained shr_141 gameplay probe ran under a diagnostic wrapper that logged that RAM word and PinmameGetSolenoid(33) whenever either changed: both are first observed on in a sample taken between 32 and 47 ms after Start is pressed (the sample falls between two recorded trace events; the wrapper logs only changes, so the last poll that still read 0 carries no time) and stay on through the rest of the run (fast-flip diagnostic excerpt). That run's solenoid callback stream holds no event for public 33, although pinned core.c includes public 33 in the S.A.M. solenoid state it reports (core_getAllPhysicSols), so the run shows only that polling the solenoid state returns it; whether a callback consumer receives it under other output settings is not established. "
	"The retained table binds no callback to public 33: it drives its flippers from the ROM's Q15 and Q16."
)


def solenoid_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address, (label, kind, availability, rom_name, rom_power, rom_control, part, manual_name, note) in COILS.items():
		sentences = [f"Manual name \"{manual_name}\"."]
		if note:
			sentences.append(note)
		if rom_name:
			sentences.append(f"The ROM's Single Coil Test shows \"{rom_name}\" / #{address} / {rom_power} {rom_control} and fires public solenoid {address} when SELECT is pressed.")
		if address in CHART_CONTROL_DIFFERS:
			sentences.append(f"The ROM's coil test prints the control wire as {rom_control}; the manual's coil chart prints {CHART_CONTROL_DIFFERS[address]} at {CONTROL_CONNECTION[address - 1]} and the structured wiring follows the chart (a wiring-detail difference, not a device disagreement).")
		if address == 20:
			sentences.append("The retained gameplay probes show the ROM pulsing public solenoid 20 during the 30 s power-up wait (21 pulses on shr_130, 18 on shr_141, counted as rising edges), again around the second coin, game start and the served ball in both, and at the swamp scoop on shr_130.")
		if address in {25, 26, 27}:
			sentences.append("The back panel assembly page (PDF page 113) draws Q25 behind green cover 6G, Q26 behind yellow cover 6Y and Q27 behind clear cover 6C; the DR.9 location drawing prints the colour boxes Blue, Red and Clear beside them with the note \"COLORS MAY DIFFER.\", and the structured labels follow the assembly page.")
		if kind == "flasher":
			sentences.append("Pinned PinMAME types this output as a #89 bulb on 20 V DC (sam.c types solenoid 23 and solenoids 25-32 for shr_). The manual's flash-lamp test covers Q23 and Q25-Q32 on this game.")
		physical: dict[str, Any] = {"notes": " ".join(sentences)}
		if part:
			physical["part_number"] = part
			physical["quantity"] = 1
		sources: tuple[str, ...] = (MANUAL, CORE) if address in COIL_TEST_SKIPPED else (MANUAL, RT_COIL, CORE)
		if address in SCRIPT_COILS:
			sources += (SCRIPT,)
		if address in PLAY_COILS:
			sources += (RT_PLAY,)
		if address in {19, 27}:
			sources += CASTLE_GUARD_SOURCES
		items.append(make_output(address, label, kind, availability, sources, manual_address=f"Q{address}", physical=physical, wiring=coil_wiring(address), stable_id=output_id(address)))
	items.append(make_output(33, "PinMAME S.A.M. game-on state", "virtual", "used", (CORE, RT_FASTFLIP), physical={"notes": GAME_ON_NOTE}, stable_id="virtual.game-on"))
	board = "Auxiliary (3X transistor) driver PCB 520-5068-01"
	nets = "The board's schematic (PDF page 168) takes the drains of Q1, Q2 and Q3 to J2-3 (WHT), J2-4 (RED) and J2-7 (ORG). "
	pairing = ("The manual prints no table pairing the AUX numbers with Q1-Q3; that pairing rests on the coil test's wire colours, the numbering and the roles "
	           "the manual's Ticket Dispenser Test (PDF page 44) gives each output, which match the pins page 167 wires them to. ")
	tail = ("This is a physical service identity: pinned PinMAME publishes nothing for it (it has no public address; public solenoid 33 is the synthetic game-on "
	        "state and public 51-66 are unused compatibility addresses), so a consumer has no runtime state for it.")
	tickets = (
		(33, "Ticket advance", "control_signal", "Q1", "J2-P3", "WHT",
		 "Optional control output of the auxiliary (3X transistor) driver PCB 520-5068-01 in the backbox to the Deltronics DL-1275 (or compatible) ticket dispenser board, not a coil. "
		 "The Single Coil Test of both firmware revisions lists it as \"AUX 1: TICKET ADVANCE\" / #33 / BRN / WHT after #32. The retained sweeps press Select at that position and record no public solenoid change; PinMAME publishes no auxiliary-board output, so the traces cannot show what the board does. "
		 "The manual's Ticket Dispenser Test (PDF page 44) calls it \"Coil #33, Aux 1: Ticket Advance (Enable)\" and says it is always energized while the test runs, which is what lets the dispenser pull in fed tickets; that behaviour rests on the manual, not on a retained run. "
		 + nets + "The test's second wire colour pairs #33 with Q1 at J2-P3, and page 167 runs J2-3 (WHT) through the cabinet terminal strip, where a 1K pull-up to 5 V is labelled \"TIX. ENABLE\", to the dispenser's \"Drive Signal (Tix. Enable)\" pin. " + pairing + tail),
		(34, "Ticket meter", "coil", "Q2", "J2-P4", "BRN",
		 "Optional ticket meter (an electromechanical counter) driven by Q2 of the auxiliary (3X transistor) driver PCB 520-5068-01 in the backbox. "
		 "The manual's Ticket Dispenser Test (PDF page 44) names it \"Coil #34, Aux 2: Ticket Meter\" and says one click is fired to the meter for each ticket that passes through the dispenser. "
		 + nets + "The wiring diagram (PDF page 167) runs J2-4 as a BRN wire through a 2-pin connector, whose other cable-side wire is RED, to the \"Ticket Meter\" (counter \"02008\"; RED and BLK on the meter side). The harness colour follows the wiring diagram; the schematic's RED label for J2-4 is a wiring-detail difference. "
		 "The Single Coil Test of both firmware revisions steps from AUX 1 (#33) straight to AUX 3 (#35) and has no AUX 2 position, so no retained run selects it. " + pairing + tail),
		(35, "Ticket enable", "control_signal", "Q3", "J2-P7", "BLK-WHT",
		 "Optional control output of the auxiliary (3X transistor) driver PCB 520-5068-01 in the backbox to the Deltronics DL-1275 (or compatible) ticket dispenser board, not a coil. "
		 "The Single Coil Test of both firmware revisions lists it as \"AUX 3: TICKET ENABLE\" / #35 / BRN / ORG after AUX 1. The retained sweeps press Select at that position and record no public solenoid change; PinMAME publishes no auxiliary-board output, so the traces cannot show what the board does. "
		 "The manual's Ticket Dispenser Test (PDF page 44) calls it \"Coil #35, Aux 3: Switched Ground\": pressing Select there energizes it to advance a ticket. That behaviour rests on the manual, not on a retained run. "
		 + nets + "The test's second wire colour (ORG) pairs #35 with Q3 at J2-P7 as the schematic labels that pin, and the wiring diagram (PDF page 167) runs J2-7 as a BLK-WHT wire to the dispenser's \"Switched Ground\" pin. "
		 "The harness colour follows the wiring diagram; the schematic's and the ROM's ORG is a wiring-detail difference. "
		 "The coil test's name for it (TICKET ENABLE) is not the dispenser test's (Switched Ground); the label keeps the coil test's name, and the role follows the dispenser test and page 167's pin label. " + pairing + tail),
	)
	for address, label, kind, transistor, pin, wire, notes in tickets:
		suffix = "optional ticket meter" if address == 34 else "optional ticket dispenser"
		items.append(make_output(address, f"{label} ({suffix})", kind, "optional", TICKET_SOURCES, group="physical.output.ticket", manual_address=f"#{address}", stable_id=f"output.ticket.{address}.{slug(label)}",
			wiring={"board": board, "driver_transistor": transistor, "control_connection": pin, "control_wire": wire}, physical={"notes": notes}))
	for address in range(51, 67):
		items.append(make_output(address, f"Unused S.A.M. auxiliary compatibility address {address}", "virtual", "unused", (CORE,), physical={"notes": "Public custom-solenoid space of the S.A.M. platform: pinned sam.c's INITGAME declares 16 custom solenoids (51-66) for every S.A.M. game, but only other games' auxiliary-board handlers write them. Shrek's auxiliary output (SAM_GAME_FG) drives the mini-playfield LED board (public lamps 81-128) instead, so nothing writes this address and no retained run reports a change here. The manual describes auxiliary coils only as the optional ticket outputs #33-#35 (kept as physical ticket outputs)."}, stable_id=f"virtual.aux-{address}"))
	return items


# --------------------------------------------------------------------------------------------
# Lamps
# --------------------------------------------------------------------------------------------

LAMP_COLUMN = [("IC-U17", "YEL-BRN", "J13-P9"), ("IC-U16", "YEL-RED", "J13-P8"), ("IC-U15", "YEL-ORG", "J13-P7"), ("IC-U14", "YEL-BLK", "J13-P6"), ("IC-U13", "YEL-GRN", "J13-P5"), ("IC-U12", "YEL-BLU", "J13-P4"), ("IC-U11", "YEL-VIO", "J13-P3"), ("IC-U10", "YEL-GRY", "J13-P1")]
LAMP_ROW = [("Q33", "RED-BRN", "J12-P1"), ("Q34", "RED-BLK", "J12-P2"), ("Q35", "RED-ORG", "J12-P3"), ("Q36", "RED-YEL", "J12-P4"), ("Q37", "RED-GRN", "J12-P5"), ("Q38", "RED-BLU", "J12-P6"), ("Q39", "RED-VIO", "J12-P8"), ("Q40", "RED-GRY", "J12-P9"), ("Q41", "RED-WHT", "J12-P10"), ("Q42", "RED", "J12-P11")]

# lamp: (label, ROM single-lamp-test name, manual grid name)
LAMPS: dict[int, tuple[str, str, str]] = {
	1: ("Start button", "START BUTTON", "START BUTTON"), 2: ("Tournament Start button", "TOURNAMENT START BUTTON", "TOURNAMENT START BUTTON"),
	3: ("Shrek (character)", "SHREK", "SHREK"), 4: ("Fiona (character)", "FIONA", "FIONA"), 5: ("Puss In Boots (character)", "PUSS IN BOOTS", "PUSS IN BOOTS"), 6: ("Gingy (character)", "GINGY", "GINGY"),
	7: ("Prince Charming (character)", "PRINCE CHARMING", "PRINCE CHARMING"), 8: ("Donkey (character)", "DONKEY", "DONKEY"),
	9: ("Pinball P", "(P)INBALL", "( P ) INBALL"), 10: ("Pinball I", "P(I)NBALL", "P ( I ) NBALL"), 11: ("Pinball N", "PI(N)BALL", "PI ( N ) BALL"), 12: ("Pinball B", "PIN(B)ALL", "PIN ( B ) ALL"),
	13: ("Pinball A", "PINB(A)LL", "PINB ( A ) LL"), 14: ("Pinball L (first)", "PINBA(L)L", "PINBAL ( L ) L"), 15: ("Pinball L (second)", "PINBAL(L)", "PINBAL ( L )"), 16: ("Left outlane (extra ball)", "LEFT OUTLANE", "LEFT OUTLANE [EXTRA BALL]"),
	17: ("Left return (2x Gingy)", "LEFT RETURN", "LEFT RETURN [2X GINGY]"), 18: ("Tell a Lie (left inner lane)", "TELL A LIE", "TELL A LIE [LEFT INNER]"), 19: ("Bridge to Fiona", "BRIDGE TO FIONA", "BRIDGE TO FIONA"), 20: ("Dinner Theatre", "DINNER THEATRE", "DINNER THEATRE"),
	21: ("Wrestling Match", "WRESTLING MATCH", "WRESTLING MATCH"), 22: ("Potion Problems", "POTION PROBLEMS", "COOKIE CRUMBLES"), 23: ("Ogres Are Onions", "OGRES ARE ONIONS", "OGRES ARE ONIONS"), 24: ("By right sling (1)", "(1)", "( 1 ) [BY RT. SLING]"),
	25: ("By right sling (2)", "(2)", "( 2 ) [BY RT. SLING]"), 26: ("By right sling (3)", "(3)", "( 3 ) [BY RT. SLING]"), 27: ("Right return (2x Fiona)", "RIGHT RETURN", "RT RETURN [2X FIONA]"), 28: ("Right outlane (special)", "RIGHT OUTLANE", "RT. OUTLANE [SPECIAL]"),
	29: ("Swamp (scoop)", "SWAMP", "SWAMP [SCOOP]"), 30: ("Pinball (scoop)", "PINBALL", "PINBALL [SCOOP]"), 31: ("Multiball (scoop)", "MULTIBALL", "MULTIBALL [SCOOP]"), 32: ("Fiona jackpot", "FIONA JACKPOT", "FIONA JACKPOT"),
	33: ("Fairy Godmother stand-up", "FAIRY GODMOTHER", "FAIRY GOD-MOTHER [STD-UP]"), 34: ("Right Newton jackpot", "RIGHT NEWTON JACKPOT", "RT. NEWTON JACKPOT"), 35: ("Baby 1 (top)", "BABY 1 (TOP)", "BABY 1 (TOP) [4-BNK DRP/TRG]"), 36: ("Baby 2", "BABY 2", "BABY 2 [4-BNK DRP/TRG]"),
	37: ("Baby 3", "BABY 3", "BABY 3 [4-BNK DRP/TRG]"), 38: ("Baby 4 (bottom)", "BABY 4 (BOT)", "BABY 4 (BOT) [4-BNK DRP/TRG]"), 39: ("Left orbit Puss", "LEFT ORBIT PUSS", "LEFT ORBIT PUSS (IN BOOTS)"), 40: ("Left orbit jackpot", "LEFT ORBIT JACKPOT", "LEFT ORBIT JACKPOT"),
	41: ("Pinocchio Lies (1-bank drop target)", "PINOCCHIO LIES", "PINOCCHIO LIES [1-BNK DRP/TRG]"), 42: ("Skill shot", "SKILL SHOT", "SKILL SHOT"), 43: ("200K to left ramp", "200K", "200K [TO LEFT RAMP]"), 44: ("300K to left ramp", "300K", "300K [TO LEFT RAMP]"),
	45: ("400K to left ramp", "400K", "400K [TO LEFT RAMP]"), 46: ("500K to left ramp", "500K", "500K [TO LEFT RAMP]"), 47: ("Repay Your Debt (to left ramp)", "REPAY YOUR DEBT", "REPAY YOUR DEBT [TO L RAMP]"), 48: ("Rally the Villains (mirror)", "VILLIANS", "RALLY THE VIL-LIANS [MIRROR]"),
	49: ("3 Little Pigs (mirror)", "3 LITTLE PIGS", "3 LITTLE PIGS [MIRROR]"), 50: ("Un-Happy Hour (mirror)", "UN-HAPPY HOUR", "UN-HAPPY HOUR [MIRROR]"), 51: ("Once Upon a Time (mirror)", "ONCE UPON A TIME", "ONCE UPON A TIME [MIRROR]"), 52: ("Dragon Multiball (mirror)", "DRAGON MULTIBALL", "DRAGON MULTI-BALL [MIRROR]"),
	53: ("Extra ball (left Newton)", "EXTRA BALL", "EXTRA BALL [LEFT NEWTON]"), 54: ("Left Newton jackpot", "LEFT NEWTON JACKPOT", "LEFT NEWTON JACKPOT"), 55: ("Puss In Boots jackpot", "PUSS IN BOOTS JACKPOT", "PUSS IN BOOTS JACKPOT"), 56: ("3-bank top (X stand-up)", "3 BANK TOP", "3 BANK TOP [ 'X' STAND-UP]"),
	57: ("3-bank middle (X stand-up)", "3 BANK MID", "3 BANK MID [ 'X' STAND-UP]"), 58: ("3-bank bottom (X stand-up)", "3 BANK BOT", "3 BANK BOT [ 'X' STAND-UP]"), 59: ("Not used 59", "NOT USED #59", "NOT USED"), 60: ("Not used 60", "NOT USED #60", "NOT USED"),
	61: ("Bottom and top pop bumpers", "BOTTOM & TOP BUMPERS", "BOTTOM & TOP BUMPERS"), 62: ("Merlin (mystery)", "MERLIN", "MERLIN [MYSTERY]"), 63: ("Donkey (stand-up x2)", "DONKEY", "DONKEY [STAND-UP X2]"), 64: ("Shoot again", "SHOOT AGAIN", "SHOOT AGAIN"),
	65: ("Right orbit Gingy", "RIGHT ORBIT GINGY", "RIGHT ORBIT GINGY"), 66: ("Right orbit jackpot", "RIGHT ORBIT JACKPOT", "RIGHT ORBIT JACKPOT"), 67: ("Spinner (Gingy)", "SPINNER", "SPINNER [GINGY]"), 68: ("Mini shoot again", "MINI SHOOT AGAIN", "MINI-PLAYFIELD SHOOT AGAIN"),
	69: ("Ball saver post", "BALL SAVER POST", "BALL SAVER POST"), 70: ("Donkey spot light", "DONKEY SPOT LIGHT", "DONKEY SPOT LIGHT"),
	**{n: (f"Not used {n}", f"NOT USED #{n}", "NOT USED") for n in range(71, 81)},
}
LAMP_UNUSED = {59, 60, *range(71, 81)}
# The faint part number printed below each shaded NOT USED cell where it is not 165-5000-44-HF.
LAMP_FAINT_PART = {73: "165-5002-00"}
# Printed NOT USED and named NOT USED by the ROM's lamp test; the ROM also publishes state there outside the test.
LAMP_LIVE_UNFITTED = {59, 60, 75, 76}
LAMP_LIVE_NOTE = {
	**dict.fromkeys((59, 60), "in every retained run it blinks with the attract-mode lamp effects, together with more than sixty other lamps, and in play it only strobes in the same sweeps as lamp 61 and the first lamps of the other groups, so the state is the lamp shows' own"),
	**dict.fromkeys((75, 76), "in every retained run the ROM turns it on about 1.2 s after power-up, keeps it on through attract mode and play, and turns it off when the service menu opens; it never changes with play"),
}
LAMP_555 = {1, 3, 9, 17, 25, 33, 41, 49, 57, 65}
LAMP_ABOVE_PLAYFIELD = {61, 68, 70}
LAMP_NO_LEGEND = {69, 70}
# Lamps the retained script does not bind (the cabinet buttons and the NOT USED cells it leaves alone).
LAMP_SCRIPT_UNBOUND = {1, 2, 59, 60, *range(71, 76), *range(77, 81)}  # 75's script lines are commented out
LAMP_NAME_DIFFERS = {
	22: "The ROM prints POTION PROBLEMS where the manual's lamp grid prints COOKIE CRUMBLES; the IPDB playfield photograph (machine 5301, image 22) shows the insert between WRESTLING MATCH and OGRES ARE ONIONS reading \"Potion Problems\", so the label follows the ROM and the photograph.",
	48: "The ROM prints VILLIANS (sic) where the grid prints RALLY THE VIL-LIANS [MIRROR]: the same insert under a shorter name.",
	14: "The grid prints \"PINBAL ( L ) L\" for this cell (the first L), as transcribed.",
}


def lamp_wires(address: int) -> tuple[str, str]:
	row, column = divmod(address - 1, 8)
	return LAMP_COLUMN[column][1], LAMP_ROW[row][1]


def lamp_part(address: int) -> tuple[str, str]:
	if address == 2:
		return "165-5103-00", "#CM86 clear mini-wedge bulb (printed legend \"#CM86 Clear\")"
	if address == 61:
		return "112-5024-08", "white LED module on a wedge base (printed \"LED WB WHT\")"
	if address in LAMP_555:
		return "165-5002-00", "#555 clear wedge-base bulb"
	return "165-5000-44-HF", "#44 clear heavy-filament bayonet bulb"


def lamp_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(1, 81):
		label, rom_name, manual_name = LAMPS[address]
		availability = "unused" if address in LAMP_UNUSED else "used"
		row, column = divmod(address - 1, 8)
		ic, drive_wire, drive_pin = LAMP_COLUMN[column]
		transistor, return_wire, return_pin = LAMP_ROW[row]
		physical: dict[str, Any] = {}
		if availability == "used":
			part, bulb = lamp_part(address)
			physical = {"part_number": part, "quantity": 2 if address == 61 else 1}
			notes = [f"Manual name \"{manual_name}\"; the ROM's Single Lamp Test prints \"{rom_name}\" with the wire colours {drive_wire} / {return_wire}.", f"Printed bulb: {bulb}."]
			if address in LAMP_NO_LEGEND:
				notes.append("The grid prints no bulb legend in this cell, only the faint part number 165-5000-44-HF.")
			if address in LAMP_NAME_DIFFERS:
				notes.append(LAMP_NAME_DIFFERS[address])
			if address in {1, 2}:
				physical["location"] = "Cabinet front start button" if address == 1 else "Cabinet front-molding tournament button"
				notes.append("Cabinet lamp; it has no box on the playfield lamp-location drawing.")
				if address == 2:
					notes.append("Fitted as standard with the tournament button it lights; the cabinet parts page offers a black button plug (500-6566-00) \"If 4T is not desired\", a delete option that removes this lamp with the button.")
					notes.append("The cabinet parts page says the start and tournament button assemblies include a #555 wedge-base clear bulb (165-5002-00), while the lamp grid prints #CM86 165-5103-00 for this cell: a part-number difference between two printed pages that does not change the device.")
			elif address == 61:
				physical["location"] = "Above the playfield, in the bottom and top pop bumper caps"
				notes.append("One lamp-matrix address drives two white LED modules: the bumper top page lists the LED module (112-5024-08) and its wedge-base socket with quantity 2 and labels the lamp \"LAMPS 61 (BOT.)\", and the grid and the ROM name the address for the bottom and top bumpers. Pinned PinMAME types this output as an LED strobe (CORE_MODOUT_LED_STROBE_1_10MS, commented \"Bumper 2 LEDs\").")
			elif address in LAMP_ABOVE_PLAYFIELD:
				physical["location"] = "Donkey mini-playfield" if address == 68 else "Above the playfield"
			else:
				physical["location"] = "Below the playfield (insert lamp)"
			if address in {61, 70}:
				notes.append("Printed D.O.T.S.: the lamp's diode is on a playfield terminal strip (PDF page 126).")
			physical["notes"] = " ".join(notes)
		elif address in LAMP_LIVE_UNFITTED:
			cell = "the cell prints no bulb legend or part number" if address in {59, 60} else "the shaded cell prints no bulb legend, only a faint part number 165-5000-44-HF below it"
			text = f"Printed NOT USED in the manual's lamp grid ({cell}), and the ROM's own lamp test steps through the address printing \"{rom_name}\". The ROM also publishes state here outside the test: {LAMP_LIVE_NOTE[address]}. No lamp is fitted, so a recreation places no bulb here."
			if address == 75:
				text += " The retained script carries commented-out lines that would bind public lamp 75 to its nineteen G.I. lights (GI1-GI19); it binds no live callback to the G.I. at all."
			if address == 76:
				text += " The retained script binds public lamp 76 to its decorative Strip1-Strip10 flasher objects, a table choice no manual page supports."
			physical["notes"] = text
		else:
			physical["notes"] = f"Printed NOT USED in the manual's lamp grid: the cell is shaded, prints no bulb legend and carries only a faint part number {LAMP_FAINT_PART.get(address, '165-5000-44-HF')} below it. The ROM's Single Lamp Test still steps through the address, prints \"{rom_name}\" and drives it while the position is shown, in the lamp sweeps of both firmware revisions; among the retained runs, no other (the gameplay and castle-guard probes, or the switch and coil sweeps) publishes any state here. The address is unused on the manual's fitment evidence; the retained runs explain the state they show here as the diagnostic's, and do not establish what other play would publish."
		physical["notes"] += f" Wiring: the 18 V DC column drive comes from {ic} and the row's ground return is switched by {transistor}."
		wiring = {"board": "I/O Power Driver board lamp matrix", "driver_transistor": transistor, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "return_component": transistor, "nominal_voltage_v": 18, "voltage_type": "dc"}
		sources: tuple[str, ...] = (MANUAL, RT_LAMP, CORE) if address in LAMP_SCRIPT_UNBOUND else (MANUAL, RT_LAMP, CORE, SCRIPT)
		if address == 22:
			sources += (IPDB,)
		if address in {35, 36, 38} | LAMP_LIVE_UNFITTED:
			sources += (RT_PLAY, RT_FASTFLIP) if address in LAMP_LIVE_UNFITTED else (RT_PLAY,)
		items.append(make_output(address, label, "lamp", availability, sources, group="pinmame.output.lamp", manual_address=str(address), physical=physical, wiring=wiring, stable_id=f"lamp.{address}-{slug(label)}"))
	return items


# --------------------------------------------------------------------------------------------
# Mini-playfield LED letters (board 520-5264-00)
# --------------------------------------------------------------------------------------------

# lamp address: (LED reference, letter, character word, resistor, latch bit, column)
LEDS: dict[int, tuple[str, str, str, str, int, str]] = {
	84: ("LED5", "C", "CHARM", "R17", 3, "A"), 83: ("LED6", "H", "CHARM", "R18", 2, "A"), 82: ("LED7", "A", "CHARM", "R19", 1, "A"), 81: ("LED8", "R", "CHARM", "R20", 0, "A"), 97: ("LED24", "M", "CHARM", "R1", 0, "A"),
	98: ("LED23", "M", "MAN", "R6", 1, "A"), 99: ("LED22", "A", "MAN", "R5", 2, "A"), 100: ("LED21", "N", "MAN", "R4", 3, "A"),
	125: ("LED44", "F", "FIONA", "R2", 4, "B"), 124: ("LED45", "I", "FIONA", "R4", 3, "B"), 123: ("LED46", "O", "FIONA", "R5", 2, "B"), 122: ("LED47", "N", "FIONA", "R6", 1, "B"), 121: ("LED48", "A", "FIONA", "R1", 0, "B"),
	114: ("LED39", "S", "SHREK", "R12", 1, "B"), 89: ("LED16", "H", "SHREK", "R13", 0, "A"), 90: ("LED15", "R", "SHREK", "R12", 1, "A"), 91: ("LED14", "E", "SHREK", "R11", 2, "A"), 92: ("LED13", "K", "SHREK", "R10", 3, "A"),
	108: ("LED29", "P", "PUSS", "R17", 3, "B"), 107: ("LED30", "U", "PUSS", "R18", 2, "B"), 106: ("LED31", "S (first)", "PUSS", "R19", 1, "B"), 105: ("LED32", "S (second)", "PUSS", "R20", 0, "B"),
}
WORD_CHARACTER = {"CHARM": "Prince Charming", "MAN": "Gingerbread Man", "FIONA": "Fiona", "SHREK": "Shrek", "PUSS": "Puss In Boots"}
LED_COLOURS = {5: "amber", 6: "amber", 7: "amber", 8: "amber", 24: "amber", 44: "amber", 45: "amber", 46: "amber", 47: "amber", 48: "amber", 13: "white", 14: "white", 15: "white", 16: "white", 39: "white", 21: "yellow", 22: "yellow", 23: "yellow", 29: "yellow", 30: "yellow", 31: "yellow", 32: "yellow"}
LED_PARTS = {"amber": "Omron LA E65B", "white": "Omron LW 67C", "yellow": "Omron LY E65B"}
# Published by PinMAME's 520-5264-00 model but with no LED on the board: latch bit 4 of column A (101), and the unfitted bits of group 2 column B (113, 115, 116).
LED_LIVE_UNFITTED = {101, 113, 115, 116}
LED_BOARD_NOTE = (
	"The manual's mini-playfield lamp PCB pages (PDF pages 164-165) print an earlier S.A.M. game's letters beside the LEDs, a carry-over: the board (520-5264-00, assembly 511-5046-00) is the same part, so its nets and LED positions hold, but the letters this machine shows come from its own mini-playfield. "
	"The layout page draws the board a quarter turn counter-clockwise from the player's view (turn the page a quarter turn clockwise to see the board as the player does): its horizontal row of five white LEDs is the vertical SHREK column of the mini-playfield (S at the top), its upper diagonal LED5-LED8 and LED24 the right-hand CHARM diagonal (C at the top), its lower diagonal LED44-LED48 the left-hand FIONA diagonal (F at the top), the three-LED row below the white row the vertical MAN word to the left of SHREK and the four-LED diagonal above it the PUSS word to its right (IPDB machine 5301, image 16, shows the five words in those places). "
	"The retained script's LED bindings name the same letter for every address."
)


def led_outputs() -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	for address in range(81, 129):
		if address in LEDS:
			ref, letter, word, resistor, bit, column = LEDS[address]
			number = int(ref[3:])
			colour = LED_COLOURS[number]
			label = f"Mini-playfield {word} letter {letter} ({ref})"
			physical = {"part_number": LED_PARTS[colour], "quantity": 1, "location": f"Donkey mini-playfield, letter {letter[0]} of {word} ({WORD_CHARACTER[word]}) on LED board 511-5046-00", "notes": f"{colour.capitalize()} LED {ref} on the mini-playfield LED board (schematic 520-5264-00). Reading of the board's nets: resistor {resistor}, latch bit {bit}, LED column {column}. Public lamp {address} is the PinMAME output of that bit and column (sam.c SAM_GAME_FG block); every retained run drives exactly this set of 22 addresses. Pinned PinMAME types these outputs as LED pulses (8 ms over 16 ms). {LED_BOARD_NOTE}"}
			if number == 24:
				physical["notes"] += " The schematic's caption groups LED24 with the yellow LEDs while the parts list (item A-6) and the layout print it amber; the structured part follows the parts list."
			sources = (MANUAL, CORE, RT_LAMP, RT_PLAY, SCRIPT, IPDB)
			state_availability = "used"
		else:
			label = f"Unused mini-playfield LED matrix position {address}"
			if address in LED_LIVE_UNFITTED:
				text = "A bit position PinMAME's 520-5264-00 model publishes (it passes the latch mask) but where the board has no LED: the schematic gives the resistor line of this bit no load on this column, and no retained run drives it."
			else:
				text = "Outside the bits PinMAME's 520-5264-00 model publishes (latch masks 0x0F, 0x0F and 0x1F), so the address is always zero."
			physical = {"notes": text}
			sources = (CORE, MANUAL)
			state_availability = "unused"
		items.append(make_output(address, label, "lamp", state_availability, sources, group="pinmame.output.lamp", manual_address=None, physical=physical, wiring={"board": "Mini-playfield LED board 511-5046-00 (520-5264-00)"} if address in LEDS else None, stable_id=f"lamp.{address}-{slug(label)}"))
	return items


def gi_outputs() -> list[dict[str, Any]]:
	notes = (
		"PinMAME publishes one aggregate GI channel (public GI 0), the on/off state of the G.I. relay RLY1 that switches the 5.7 VAC feed of all four general-illumination circuits. "
		"The manual lists four fused circuits on connector J15: circuit 1 (F1, BRN-WHT to WHT-BRN) is printed \"Location: Not Used\" with no bulbs; circuit 2 (F2, YELLOW to WHT-YEL) feeds 13 #44 and 3 #555 bulbs on the left side and in spot lights above the playfield; "
		"circuit 3 (F3, GREEN to WHT-GRN) feeds 10 #44 and 2 #555 bulbs, the ten yellow #44 G.I. bulbs of the back panel (165-5053-06-HF, drawn on WHT-GRN and GRN) plus the coin-door lamps; circuit 4 (F4, VIOLET to WHT-VIO) feeds 8 #44 bulbs on the right side and the two #555 spot lights of the mini playfield. The page prints \"10 each #555 Bulb\" for circuit 4, but its last bulb position is \"#10*\", as circuit 2 ends at \"#16*\" with 13 and 3 bulbs and circuit 3 at \"#12*\" with 10 and 2, so ten is the circuit's total. "
		"The page's four boxed spot-light captions name an earlier S.A.M. game's characters, a carry-over; the reflectors themselves are on Shrek's own assembly drawings (PDF pages 72 and 115, six reflectors 545-5409-01) and photographs. Four stand above the main playfield: three carry circuit 2's #555 bulbs and the fourth is controlled lamp 70. "
		"The 36 placements are the 13 #44 sockets of circuit 2 (gi-1 to gi-13), the 8 of circuit 4 (gi-14 to gi-21), the spot lights at the 4-bank drop targets (gi-22), at the left side (gi-23) and on the castle guard's latch gate housing (gi-24), the front (gi-25) and rear (gi-26) spot lights of the mini playfield, and the ten yellow back-panel bulbs from left to right (gi-27 to gi-36). The coin-door bulbs have no place on the playfield. "
		"The manual notes G.I. bulb quantities may change during production. Every retained run shows GI 0 on from power-up. The retained table binds none of its G.I. lights to this output."
	)
	return [make_output(0, "General illumination", "gi", "used", (MANUAL, CORE, RT_PLAY), group="pinmame.output.gi", manual_address="GI-0", physical={"location": "Below the playfield, spot lights above the playfield and the mini playfield, back panel and coin door", "notes": notes}, stable_id="gi.master")]


def outputs() -> list[dict[str, Any]]:
	return solenoid_outputs() + lamp_outputs() + led_outputs() + gi_outputs()

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from curate_revenge_from_mars import (
	DIRECT_WIRING,
	LAMP_COLUMN_WIRING,
	LAMP_ROW_WIRING,
	MATRIX_COLUMN_WIRING,
	MATRIX_ROW_WIRING,
	aliases,
	lamp_manual_address,
	parse_numbered_names,
	provenance,
	public_solenoid,
	slug,
)
from curate_star_wars_episode_i_spatial import (
	FRAMES,
	OPTO_BEAM_ENDS,
	PAGE_PIXELS,
	PHOTOGRAPH_FITS,
	apply_spatial,
)
from pinmame_game_defs.jsonio import write_json, write_text


ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "williams.star-wars-episode-i.1999"
STEM = "williams/star-wars-episode-i-1999"
PROTOTYPE_ID = "williams.star-wars-episode-i-prototype.1999"
PROTOTYPE_STEM = "williams/star-wars-episode-i-prototype-1999"
PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG_SOURCE = "pinmame.catalog.46e1a01a0f73"
CORE_SOURCE = "pinmame.core.46e1a01a0f73"
MANUAL_SOURCE = "manual.swe1.operations-1999"
PARTS_SOURCE = "manual.swe1.parts-list-50069-pl"
SCHEMATIC_SOURCE = "manual.swe1.schematics"
REVISION_SOURCE = "service-bulletin.swe1.rom-revision-history"
PHOTO_SOURCE = "human-review.swe1.ipdb-playfield-photos"
IDENTITY_SOURCE = "human-review.swe1.ipdb-4458"
TROUGH_KIT_SOURCE = "manual.mypinballs.opto-expansion-v2"
SERVICE_SOURCE = "service-diagnostic.swe1.1-50"
GAMEPLAY_SOURCE = "runtime.swe1.1-50-gameplay"
FALLBACK_SOURCE = "service-diagnostic.swe1.0-40"
RULESHEET_SOURCES = {
	"rulesheet.swe1.milen-0-3": ("https://web.archive.org/web/20101127044810id_/http://pinball.org/rules/starwarsepisodei.txt", "pinball-org-starwarsepisodei-milen-v0.3.txt", "13697e3a00d6c8f994a5d5600e0a944f2b2146c436769d4bdcbe4d37812fa21a", "Rule sheet version 0.3 of 15 February 2000, written by a player of the finished game on software 1.3", "Milen; hosted by the Pinball Archive"),
	"rulesheet.swe1.frazer-1-0": ("https://web.archive.org/web/20160407112630id_/http://www.ipdb.org/rulesheets/4458/swe1rule.htm", "ipdb-4458-swe1rule-frazer.htm", "76d8cae6dd4be34204f9fe56e0a0daa6dbb03492b50b1b1bffe966fa807c0bc1", "Rule sheet version 1.0 of 1 February 2000, written by a player of the finished game on software 1.2", "Scott Frazer; hosted by the Internet Pinball Database"),
	"rulesheet.swe1.blueneon": ("http://blueneon.xidus.net/star_wars_pin.html", "blueneon-star-wars-pin.html", "42730438406a6127cd572d38a335ea311697644d7d51970b1c8f3d1d09b96f52", "Unfinished rule sheet by a third player, who had read an early Pinball Archive sheet", "blueneon.xidus.net"),
}
OPDB_SOURCE = "opdb.snapshot.690f784a7968"
KIT_ROM_SOURCE = "service-diagnostic.swe1.2-10"
TROUGH_KIT_SHA256 = "00a744e1cc6507c328b22f33fc4f3aa6f8ec4826dce0a8874493023ee8d48fbf"
RUNTIME_SHA256 = {
	"1-50-service-tests": "4b081b34512930f1f05608c9208fc3ae3d37722ced48a7a85a0a43c96b5723ea",
	"1-50-gameplay": "91c93375a40e98591c533a9d1a2f2a8a71e63285959efa56250b59d8b505270f",
	"0-40": "2b0bf6f5871239a46b9474402946151ade8198ea0c18be99eb1260f1294d0546",
	"2-10": "7c986d5762c0b69a152fccbd1ff68e48f21dc2edf4e04e28e9fba9726c3f9fcc",
}

DEFINITION_PATH = ROOT / f"machines/partial/{STEM}.json"
AUTHOR_READY_PATHS = [ROOT / f"machines/author-ready/{stem}.json" for stem in (STEM, PROTOTYPE_STEM)]
KNOWLEDGE_PATH = ROOT / f"knowledge/{STEM}.md"
KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/{STEM}-knowledge.md"
PROTOTYPE_PATH = ROOT / f"machines/partial/{PROTOTYPE_STEM}.json"
PROTOTYPE_KNOWLEDGE_PATH = ROOT / f"knowledge/{PROTOTYPE_STEM}.md"
PROTOTYPE_KNOWLEDGE_SEED_PATH = ROOT / f"tools/seeds/{PROTOTYPE_STEM}-knowledge.md"
SPATIAL_REPORT_PATH = ROOT / f"reports/spatial/{STEM}.json"
EXCERPT_SEED_PATH = ROOT / f"tools/seeds/{STEM}-excerpts.json"
OBSOLETE_PATHS = [
	ROOT / "machines/partial/midway/pinball-2000-star-wars-episode-i-1-50-2003.json",
	ROOT / "knowledge/midway/pinball-2000-star-wars-episode-i-1-50-2003.md",
	*AUTHOR_READY_PATHS,
]

OPTO_SWITCHES = {41, 42, 43, 44, 45, 46, 47, 48, 51, 52, 58}
OPTIONAL_SWITCHES = {2, 4, 7, 8, 23, 48, 52}
# named by the matrix or the ROM, but the factory machine has no contact there
UNFITTED_SWITCHES = {24: "Always Closed"}
UNUSED_NAMED_SWITCHES = {107, 108}
SWITCH_NAMES = parse_numbered_names("""
13|Start Button
15|Left Drop Target
16|Left Outlane
17|Right Inlane
18|Shooter Lane
21|Captive Ball
23|Launch Button
25|Right Drop Target
26|Left Inlane
27|Right Outlane
28|Sneaky Lane
31|Right Bank Upper
32|Right Bank Middle
33|Right Bank Lower
34|Left Bank Upper
35|Left Bank Middle
36|Left Bank Lower
37|Left Saucer
38|Right Saucer
41|Trough Jam
42|Trough Ball 1
43|Trough Ball 2
44|Trough Ball 3
45|Trough Ball 4
46|Left Ramp Enter
47|Right Ramp Enter
48|Trough Ball 5
51|Shield Popper
52|Trough Ball 6
53|Left Shield Target
54|Right Shield Target
55|Ramp Made Left
56|Ramp Made Right
57|Shield Up
58|Shield Hit
61|Left Slingshot
62|Right Slingshot
63|Upper Jet Bumper
64|Middle Jet Bumper
65|Lower Jet Bumper
66|Jets Rollover
67|Left Loop Upper
68|Left Loop Rollover
1|Left Coin Slot
2|Center Coin Slot
3|Right Coin Slot
4|4th Coin Option
7|Coin 7 (Dollar Bill Validator)
8|Coin 8
101|Escape Button
102|Down Button
103|Up Button
104|Enter Button
105|Lower Right Flipper E.O.S.
106|Lower Left Flipper E.O.S.
111|Slam Tilt
112|Coin Door Closed
113|Plumb Bob Tilt
115|Right Flipper Button
116|Left Flipper Button
117|Right Action Button
118|Left Action Button
""")
# switch type, assembly part, switch part
SWITCH_PARTS: dict[int, tuple[str, str | None, str | None]] = {
	13: ("button", "20-10696", None),
	15: ("microswitch", "A-23293", "5647-12693-31"),
	18: ("microswitch", "A-20842", "5647-12693-32"),
	25: ("microswitch", "A-23407", "5647-12693-31"),
	31: ("leaf", "A-21576-15", None), 32: ("leaf", "A-21576-15", None), 33: ("leaf", "A-21576-15", None),
	34: ("leaf", "A-23289-6", None), 35: ("leaf", "A-23289-6", None), 36: ("leaf", "A-23289-6", None),
	37: ("microswitch", "A-21829-1", "5647-12693-66"), 38: ("microswitch", "A-21829-1", "5647-12693-66"),
	53: ("leaf", "A-17793-3", None), 54: ("leaf", "A-17799-3", None),
	55: ("reed", "A-23149", "20-10293"), 56: ("reed", "A-23149", "20-10293"),
	57: ("microswitch", "A-23010", "5647-12693-06"),
	61: ("leaf", "A-17801", "A-17800 / A-17794"), 62: ("leaf", "A-17801", "A-17800 / A-17794"),
	63: ("leaf", "B-12030-2", "A-16443"), 64: ("leaf", "B-12030-2", "A-16443"), 65: ("leaf", "B-12030-2", "A-16443"),
	66: ("leaf", "A-18008-2", "A-16443"), 68: ("leaf", "A-18008-2", "A-16443"),
	105: ("leaf", "A-23001-R-3", "SW-1A-194"), 106: ("leaf", "A-23001-L-3", "SW-1A-194"),
	115: ("button", "A-22984", None), 116: ("button", "A-22984", None), 117: ("button", "A-22984", None), 118: ("button", "A-22984", None),
	**{address: ("microswitch", "A-17813", "5647-12693-19") for address in (16, 17, 21, 26, 27, 28, 67)},
	**{address: ("opto", None, "A-18617-1 (LED) / A-18618-1 (photo transistor)") for address in (41, 42, 43, 44, 45, 48, 52)},
	46: ("opto", "A-23031", "A-16908 (LED) / A-16909 (photo transistor)"),
	47: ("opto", "A-23031", "A-16908 (LED) / A-16909 (photo transistor)"),
	51: ("opto", "A-23170", "A-16908 (LED) / A-16909 (photo transistor)"),
	58: ("opto", "A-23032", "A-16908 (LED) / A-16909 (photo transistor)"),
	**{address: ("button", None, None) for address in (23, 1, 2, 3, 4, 101, 102, 103, 104)},
	**{address: ("other", None, None) for address in (7, 8)},
	111: ("tilt", None, None), 113: ("tilt", None, None),
	112: ("other", "A-23024", "5643-15190-00"),
}
SWITCH_ROLES = {
	13: ["cabinet.start"], 23: ["cabinet.launch"],
	1: ["cabinet.coin.1"], 2: ["cabinet.coin.2"], 3: ["cabinet.coin.3"], 4: ["cabinet.coin.4"], 7: ["cabinet.coin"], 8: ["cabinet.coin"],
	101: ["service.escape"], 102: ["service.down"], 103: ["service.up"], 104: ["service.enter"],
	105: ["internal.flipper.lower.right.eos"], 106: ["internal.flipper.lower.left.eos"],
	111: ["cabinet.slam-tilt"], 112: ["cabinet.coin-door"], 113: ["cabinet.tilt"],
	115: ["cabinet.flipper.right"], 116: ["cabinet.flipper.left"], 117: ["cabinet.action.right"], 118: ["cabinet.action.left"],
}
SWITCH_NOTES = {
	15: "Closed while the target is down. The unofficial 2.10 test calls it Left Drop Target Down.",
	25: "Closed while the target is down. The unofficial 2.10 test calls it Right Drop Target Down.",
	21: "The loose ball of the captive-ball lane rolls over this switch when a shot hits the fixed Newton ball in front of it.",
	23: "The factory manual, 1.50 and every official ROM print this cell NOT USED: the factory machine has a hand plunger and no launch button. The unofficial myPinballs 2.10 names it Launch Button for its auto-plunger kit. If the host passes key states, PinMAME writes this switch from the Enter key in every frame, so such a host has to press Enter; a host without that key handling writes 23 itself.",
	46: "The drawing's leader ends on one half of the pair; the placement is the middle of the beam across the ramp entrance.",
	47: "The drawing's leader ends on one half of the pair; the placement is the middle of the beam across the ramp entrance.",
	51: "The matrix prints SHIELD POPPER 1; there is no second popper switch. The beam crosses the popper cup.",
	53: "Left of the two round purple targets beside the shield.",
	54: "Right of the two round purple targets beside the shield.",
	55: "The switch-location parts list leaves both part cells blank. The factory parts list puts reed switch 20-10293 on the large main ramp, twice. A reed closes only for a real ball, never by hand.",
	56: "The switch-location parts list leaves both part cells blank. The factory parts list puts reed switch 20-10293 on the large main ramp, twice. A reed closes only for a real ball, never by hand.",
	57: "Closed while the shield is lifted, which opens the way to the popper. At rest the shield stands down on the playfield and this switch is open. The ROM pulses the lift coil again while this stays open after a raise command.",
	58: "The beam runs across the front of the shield. The page that explains the circuit is headed switch #41, but its drawing, wiring and text describe switch 58.",
	61: "Each slingshot has two leaf switches in parallel, one on either side of the kicker arm: the kick switch A-17800 and the score switch A-17794, which has a diode. Either one gives a 1. No source says which of the two stands on which side.",
	62: "Each slingshot has two leaf switches in parallel, one on either side of the kicker arm: the kick switch A-17800 and the score switch A-17794, which has a diode. Either one gives a 1. No source says which of the two stands on which side.",
	66: "A rollover button. In the 0.40 prototype code this address is an upper saucer; see the prototype's own record.",
	1: "Direct switch D1. The factory coin door for the USA has two slots, this one and the right one. PinMAME's keyboard handling never sets it: with key states passed, the coin column is rewritten in every frame and this bit stays 0. A host that writes the switches itself can use it: a pulse here earns half a credit in 1.50.",
	2: "Direct switch D2. The USA door has no centre slot and the coin-door interface board prints J4-5 N/C; other doors may use it. PinMAME's first coin key arrives here, and a direct pulse earns half a credit in 1.50. The Switch Test prints it as (D2) Center Coin Slot.",
	3: "Direct switch D3. The factory coin door for the USA has two slots, this one and the left one. PinMAME's second coin key arrives here, and a direct pulse earns half a credit in 1.50.",
	4: "Direct switch D4, for a door with a fourth coin option. A pulse earns nothing in 1.50 with its default pricing.",
	8: "Direct switch D8. The manual lists a coin 8 input without a use and the 1.50 Switch Test calls it Not Used, but 1.50 accepts it: a pulse earns half a credit. PinMAME's third coin key arrives here.",
	105: "The manual requires a .062 inch gap at rest and says the switch must close when the flipper is energized. PinMAME models no end-of-stroke contact here: the address stays 0 unless the host writes it. If the host passes key states, PinMAME sets the whole diagnostic column again in every frame, this bit to 0; to hold it at 1, run without PinMAME's keyboard handling.",
	106: "The manual requires a .062 inch gap at rest and says the switch must close when the flipper is energized. PinMAME models no end-of-stroke contact here: the address stays 0 unless the host writes it. If the host passes key states, PinMAME sets the whole diagnostic column again in every frame, this bit to 0; to hold it at 1, run without PinMAME's keyboard handling.",
	112: "1 while the coin door is closed. The cabinet parts list calls A-23024 the Coin Door Interlock Switch Assembly and the board list calls this input Interlock, although the switch list prints that part beside switch 24. Opening the door opens it, and the ROM refuses coil tests and ball recovery while the door is open.",
}

COIL_NAMES = parse_numbered_names("""
1|Left Saucer
2|Left Drop Target Up
3|Left Drop Target Down
4|Magnet
5|Optional Kit Drive
6|Right Drop Target Down
7|Right Drop Target Up
8|Shield Popper
9|Trough Eject
10|Left Slingshot
11|Right Slingshot
12|Upper Jet Bumper
13|Middle Jet Bumper
14|Lower Jet Bumper
15|Upper Hotdog Flashers
16|Right Saucer
17|Lower Left Hotdog Flasher
18|Lower Right Hotdog Flasher
19|Back Panel Right Upper Flasher
20|Back Panel Right Middle Flasher
21|Jet Flasher
22|Left Inlane Flasher
23|Right Inlane Flasher
24|Back Panel Middle Flasher
25|Back Panel Right Lower Flasher
26|Back Panel Left Upper Flasher
27|Back Panel Left Middle Flasher
28|Back Panel Left Lower Flasher
33|Right Flipper Power
34|Right Flipper Hold
35|Left Flipper Power
36|Left Flipper Hold
37|Shield Power
38|Shield Hold
39|Left Laser Flasher
40|Right Laser Flasher
41|Neon Saber
42|Knocker
43|Shaker Motor
44|Topper
48|Ticket Dispenser
""")
# driver transistor, drive connection, drive wire, power connection, power wire, coil or bulb, assembly
_FLASHLAMP = ("J102-8", "RED-WHT")
COIL_WIRING: dict[int, tuple[str | None, str, str, str | None, str | None, str | None, str | None]] = {
	1: ("Q59", "J111-13", "VIO-BRN", "J102-1", "RED-BRN", "AE1-27-1200", "A-21829-1"),
	2: ("Q60", "J111-14", "VIO-RED", "J102-1", "RED-BRN", "AE1-26-1200", "A-23293"),
	3: ("Q61", "J111-15", "VIO-ORG", "J102-1", "RED-BRN", "SM1-26-600", "A-23293"),
	4: ("Q62", "J111-16", "VIO-YEL", "J102-1", "RED-BRN", "20-10197", None),
	5: ("Q63", "J111-17", "VIO-GRN", "J102-2", "RED-BLK", None, None),
	6: ("Q64", "J111-18", "VIO-BLU", "J102-2", "RED-BLK", "SM1-26-600", "A-23407"),
	7: ("Q65", "J111-19", "VIO-BLK", "J102-2", "RED-BLK", "AE1-26-1200", "A-23407"),
	8: ("Q66", "J111-20", "VIO-GRY", "J102-2", "RED-BLK", "AE1-26-1500", "A-23170"),
	9: ("Q51", "J112-11", "BRN-BLK", "J102-3", "RED-ORG", "AE1-26-1500", "A-19963-4"),
	10: ("Q52", "J112-12", "BRN-RED", "J102-3", "RED-ORG", "AE1-27-1200", "A-22207-7"),
	11: ("Q53", "J112-13", "BRN-ORG", "J102-3", "RED-ORG", "AE1-27-1200", "A-22206-7"),
	12: ("Q54", "J112-14", "BRN-YEL", "J102-3", "RED-ORG", "AE1-26-1200", "A-22205-4"),
	13: ("Q55", "J112-15", "BRN-GRN", "J102-7", "RED-YEL", "AE1-26-1200", "A-22204-4"),
	14: ("Q56", "J112-16", "BRN-BLU", "J102-7", "RED-YEL", "AE1-26-1200", "A-22205-4"),
	15: ("Q57", "J112-17", "BRN-VIO", *_FLASHLAMP, "24-8802 (#906)", "A-17802"),
	16: ("Q58", "J112-18", "BRN-GRY", "J102-7", "RED-YEL", "AE1-27-1200", "A-21829-1"),
	17: ("Q43", "J111-1", "BLU-BRN", *_FLASHLAMP, "24-8802 (#906)", "A-17802"),
	18: ("Q44", "J111-2", "BLU-RED", *_FLASHLAMP, "24-8802 (#906)", "A-17802"),
	19: ("Q45", "J111-3", "BLU-ORG", *_FLASHLAMP, "24-8802 (#906)", "A-14265-13"),
	20: ("Q46", "J111-4", "BLU-YEL", *_FLASHLAMP, "24-8802 (#906)", "A-14265-13"),
	21: ("Q47", "J111-5", "BLU-GRN", *_FLASHLAMP, "24-8802 (#906)", "A-17802"),
	22: ("Q48", "J111-6", "BLU-BLK", *_FLASHLAMP, "24-8704 (#89)", "A-17983"),
	23: ("Q49", "J111-7", "BLU-VIO", *_FLASHLAMP, "24-8704 (#89)", "A-17983"),
	24: ("Q50", "J111-8", "BLU-GRY", *_FLASHLAMP, "24-8802 (#906)", "A-17802"),
	25: ("Q67", "J112-9", "BLK-BRN", *_FLASHLAMP, "24-8802 (#906)", "A-14265-13"),
	26: ("Q68", "J112-10", "BLK-RED", *_FLASHLAMP, "24-8802 (#906)", "A-14265-13"),
	27: ("Q69", "J112-19", "BLK-ORG", *_FLASHLAMP, "24-8802 (#906)", "A-14265-13"),
	28: ("Q70", "J112-20", "BLK-YEL", *_FLASHLAMP, "24-8802 (#906)", "A-14265-13"),
	33: ("Q35", "J112-1", "YEL-GRN", "J103-1", "RED-GRN", "FL1-11722", "A-23001-R-3"),
	34: ("Q36", "J112-2", "ORG-GRN", "J103-1", "RED-GRN", "FL1-11722", "A-23001-R-3"),
	35: ("Q37", "J112-3", "YEL-BLU", "J103-2", "RED-BLU", "FL1-11722", "A-23001-L-3"),
	36: ("Q38", "J112-4", "ORG-BLU", "J103-2", "RED-BLU", "FL1-11722", "A-23001-L-3"),
	37: ("Q39", "J112-5", "YEL-VIO", "J103-3", "RED-VIO", "FL1-15411", "A-23010"),
	38: ("Q40", "J112-6", "ORG-VIO", "J103-3", "RED-VIO", "FL1-15411", "A-23010"),
	39: ("Q41", "J112-7", "YEL-GRY", *_FLASHLAMP, "24-8704 (#89)", "A-17983"),
	40: ("Q42", "J112-8", "ORG-GRY", *_FLASHLAMP, "24-8704 (#89)", "A-17983"),
	41: ("U35", "J111-9", "BRN-WHT", "J102-9", "GRY-YEL", "24-8901", "A-23157"),
	42: (None, "J111-10", "ORG-WHT", None, None, None, None),
	43: (None, "J111-11", "YEL-WHT", None, None, None, None),
	44: (None, "J111-12", "BLU-WHT", None, None, None, None),
	45: (None, "J111-21", "VIO-WHT", None, None, None, None),
	46: (None, "J111-22", "GRY-WHT", None, None, None, None),
	47: (None, "J111-23", "BLK-WHT", None, None, None, None),
	48: (None, "J117-3", "WHT", None, None, None, None),
}
FLASHERS = set(range(17, 29)) | {15, 39, 40}
OPTIONAL_DRIVERS = {5, 31, 42, 43, 44, 48}
# Drives 29-32 are bits 4-7 of the board's solenoid register D (U32). They leave through U33, not through the playfield headers.
BOARD_DRIVERS: dict[int, tuple[str, str, str]] = {
	29: ("Board Health LED", "lamp", "Red LED2 on the power driver board, driven by U33 pin 18. The firmware blinks it about once a second from power-up on."),
	30: ("Coil Power Relay", "relay", "U33 and Q71 (2N3904) pull relay K1 on the power driver board. Its contacts feed 50 V to the fuses of every coil, flippers included, and 20 V to the flashlamps, so without this output no coil or flasher has power on the real machine. The firmware turns it on within about a second of the coin door closing and never while the door stays open. PinMAME does not gate the other drives with it: the Switch Test of 1.50 shows jet and slingshot pulses with this output off. A table must hold back the coils and flashers itself while it is 0. The coin meter is not on this relay."),
	31: ("Coin Meter", "coil", "Optional coin counter at the coin door, driven by U33 pin 16 through J117-7. The firmware pulses it once for each coin."),
	32: ("Lamp Test Control", "control_signal", "U33 pin 15 pulls -LMPTCTR low, which lowers the reference of the current sensors in both lamp matrices. The board uses it to check lamps; nothing visible is connected. It is on for two to three and a half seconds at power-up and for about 1.5 when the Single Lamp Test opens."),
}
BOARD_WIRING = {
	29: {"drive_connection": "U33-18", "driver_transistor": "U33"},
	30: {"drive_connection": "U33-13", "driver_transistor": "Q71"},
	31: {"drive_connection": "J117-7", "drive_wire": "BLU", "driver_transistor": "U33", "power_connection": "J117-4", "power_wire": "GRY-VIO"},
	32: {"drive_connection": "U33-15", "driver_transistor": "U33"},
}
OUTPUT_KINDS = {5: "control_signal", 4: "magnet", 41: "lamp", 43: "motor", 44: "lamp", 48: "control_signal"}
OUTPUT_ROLES = {29: ["service.diagnostic"], 30: ["cabinet.relay"], 31: ["cabinet.coin-meter"], 32: ["internal.lamp-test"], 42: ["cabinet.knocker"], 43: ["cabinet.shaker"], 44: ["cabinet.topper"], 48: ["service.ticket"]}
OUTPUT_NOTES = {
	2: "Lifts the target through reset plate A-11388-2. Lift and release coil share one position.",
	3: "Releases the target, which its spring pulls down. ROM text and manual agree on the drive wire; the ROM prints power wires by a pattern that does not match the harness, so the manual's are recorded.",
	4: "Magnet core below the playfield, held with wave washer 20-9612. The operator can turn it off with the Disable Magnet adjustment. During play a hit on the right target bank starts a pulse train of three seconds or more.",
	5: "The factory manual prints drive 5 NOT USED and leaves both connector cells blank; the connections recorded here come from the board's connector lists. The factory machine launches with a hand plunger. The 1.50 ball search still pulses this output, which does nothing without a load. What a pulse means depends on the version. In the unofficial myPinballs 2.x it fires an auto-plunger kit, which launches the ball resting on the shooter-lane switch (18). In the unofficial 1.66 it runs a shaker motor in the cabinet. So check the version before you connect it to the ball shooter. (The 0.40 prototype code has an upper saucer here; see the prototype's own record.) The kits' mounting places are not known, so the drive has no placement.",
	8: "Throws the ball up from the cup behind the shield into scoop 01-15207.1.",
	9: "Kicks one ball from the trough up into the shooter lane.",
	15: "One drive lights two #906 bulbs, one below each blue upper insert.",
	24: "A bare #906 behind the back panel's centre plastic. Its bracket is screwed to the rear of the panel and the bulb points forward through a slot; the other six back-panel flashers have yellow twist-lock domes.",
	39: "One #89 bulb at the rear (head) end of the left light tunnel A-23162. The tunnel carries its light forward under the row of nine red slots; the drawing's bracket points at the whole row, and the factory parts list counts one bulb per tunnel.",
	40: "One #89 bulb at the rear (head) end of the right light tunnel A-23162. The tunnel carries its light forward under the row of nine red slots; the drawing's bracket points at the whole row, and the factory parts list counts one bulb per tunnel.",
	41: "Neon tube 24-8901 inside green saber tube 03-10009, fed by transformer 04-10947. The drive is a logic output from U35 with no transistor of its own. The tube lies above the right side from about y 0.055 to the hilt at y 0.657, at x 0.89; the placement is its middle. On at power-up and in attract mode; the ROM turns it off when it serves a ball and on again when the ball leaves the shooter lane.",
	42: "Not factory equipment. The manual prints no drive 42. The unofficial myPinballs 2.00 and later fire an aftermarket knocker here through an added cabinet driver board. Official ROMs show a Knocker Test although no Pinball 2000 game shipped with a knocker.",
	43: "Not factory equipment. The unofficial myPinballs 2.00 and later drive an aftermarket shaker motor here through an added cabinet driver board; the unofficial 1.66 line uses drive 5 for its shaker instead.",
	44: "Not factory equipment. The unofficial myPinballs 2.10 names this drive Topper (Optional); its load is a cabinet-top light.",
	48: "Logic output to the coin-door interface board for an optional ticket dispenser. It has no power-driver transistor. The dispenser's Ticket Notch and Ticket Low contacts come in on J8-8 and J8-9 of that board and J117-5 and J117-6 of the driver board, as direct inputs D25 and D26. PinMAME has no public address for them. The board list prints the dispenser connector J9 Not Used.",
	33: "Right flipper power winding.", 34: "Right flipper hold winding. PinMAME also sets this output whenever the power output is on.",
	35: "Left flipper power winding.", 36: "Left flipper hold winding. PinMAME also sets this output whenever the power output is on.",
	37: "Power winding of the shield lift. Lifting the shield opens the way to the popper behind it. The manual calls the assembly Center Bumper and Bumper Target; the ROM calls it Shield.",
	38: "Hold winding of the shield lift. The ROM holds it for as long as the shield is up.",
}
BACK_PANEL_HEIGHTS = {19: "upper", 20: "middle", 25: "lower", 26: "upper", 27: "middle", 28: "lower"}

_LAMPS_A = parse_numbered_names("""
13|Start Button
15|Shield Lower Right
16|Shield Lower 4
17|Shield Lower 3
18|Shield Lower 2
21|Tickets Low
23|Launch Button
24|Coin Door Illumination
25|Shield Middle Right
26|Shield Middle 3
27|Shield Middle 2
28|Shield Lower Left
35|Shield Upper Right
36|Shield Upper Middle
37|Shield Middle Left
38|Shield Upper Left
41|Left Loop Right Leg
42|Left Loop Right Foot
43|Left Loop Left Foot
44|Left Loop Left Leg
45|Jedi E
46|Jedi J
47|Jedi I
48|Jedi D
51|Left Loop Body Middle
52|Left Loop Body Upper
53|Left Loop Head
54|Left Loop Body Lower
55|Right Ramp G.I.
56|Scoop Lower Right G.I.
57|Left Loop Rollover
58|Left Saucer
61|Right Standups Upper
62|Right Standups Middle
63|Right Standups Lower
64|Left Standups Lower
65|Left Standups Middle
66|Left Standups Upper
71|Bottom Arch Left Left
72|Left Inlane G.I. Right
73|Left Sling G.I. Upper
74|Left Loop Lower G.I.
75|Captive Ball G.I.
76|Scoop Lower Left G.I.
77|Scoop Upper Left G.I.
78|Jets Top G.I.
81|Bottom Arch Right Right
82|Right Inlane G.I. Left
83|Right Sling G.I. Upper
84|Shooter Ramp G.I. Lower
85|Shooter Ramp G.I. Middle
86|Right Standups G.I.
87|Middle Jet Bumper
88|Jets Middle G.I.
""")
_LAMPS_B = parse_numbered_names("""
11|Ship Right Wing Upper
12|Ship Right Wing Lower
13|Bonus X5
14|Ship Tail Upper
15|Jedi Spirit
16|Right Hotdog Left
17|Jets Rollover
18|Right Laser End
21|Ship Body Upper Right
22|Ship Body Middle
23|Ship Body Lower
24|Bonus X4
25|Jedi Master
26|Fire Lasers Right
27|Right Saucer
28|Extra Ball
31|Ship Left Wing Upper
32|Ship Left Wing Lower
33|Bonus X2
34|Bonus X3
35|Jedi Youth
36|Left Hotdog Right
37|Shooter
38|Bottom Arch Right Left
41|Ship Body Upper Left
44|Spotlight Right
45|Fire Lasers Left
46|Jedi Knight
47|Shoot Again
48|Left Flipper
51|Left Laser End
52|Left Saucer Insert
53|Right Saucer Insert
54|Spotlight Left
55|Left Hotdog Left
56|Right Hotdog Right
57|Right Flipper
58|Ship Tail Lower
71|Bottom Arch Left Right
72|Left Inlane G.I. Left
73|Left Sling G.I. Lower
74|Left Outlane G.I.
75|Left Standups G.I.
76|Left Loop Middle G.I.
77|Upper Left Corner G.I.
78|Left Ramp G.I.
81|Scoop Upper Right G.I.
82|Upper Right Corner G.I.
83|Upper Jet Bumper
84|Lower Jet Bumper
85|Shooter Ramp G.I. Upper
86|Right Outlane G.I.
87|Right Sling G.I. Lower
88|Right Inlane G.I. Right
""")
LAMP_NAMES = {**{f"{cell}A": name for cell, name in _LAMPS_A.items()}, **{f"{cell}B": name for cell, name in _LAMPS_B.items()}}
OPTIONAL_LAMPS = {"21A", "23A"}
LAMP_ROLES = {"13A": ["cabinet.start"], "21A": ["service.ticket-low"], "23A": ["cabinet.launch"], "24A": ["cabinet.coin-door"]}
_555, _44 = "24-8768 (#555)", "24-6549 (#44)"
# lamp assembly and bulb
LAMP_PARTS: dict[str, tuple[str | None, str | None]] = {
	**{cell: ("04-12747", _555) for cell in "15A 16A 17A 18A 25A 26A 27A 28A 35A 36A 37A 38A".split()},
	**{cell: ("04-12748", _555) for cell in "41A 42A 43A 44A 51A 52A 53A 54A".split()},
	**{cell: ("04-12749", _555) for cell in "45A 46A 47A 48A".split()},
	**{cell: ("04-12751", _555) for cell in "61A 62A 63A".split()},
	**{cell: ("04-12750", _555) for cell in "64A 65A 66A".split()},
	**{cell: ("04-12746", _555) for cell in "11B 12B 13B 14B 15B 16B 21B 22B 23B 24B 25B 26B 31B 32B 33B 34B 35B 36B 41B 45B 46B".split()},
	**{cell: ("A-23163", _44) for cell in "55A 56A 71A 72A 73A 74A 75A 76A 77A 78A 81A 82A 83A 84A 85A 86A 38B 71B 72B 73B 74B 75B 76B 77B 78B 81B 82B 85B 86B 87B 88B".split()},
	**{cell: ("A-17807", _44) for cell in "57A 17B 47B 48B 52B 53B 57B".split()},
	**{cell: ("A-17835", _44) for cell in "18B 28B 51B 55B 56B 58B".split()},
	**{cell: ("A-20507", _44) for cell in "58A 27B".split()},
	"37B": ("04-12975-1", _44),
	**{cell: ("04-12756-18", _44) for cell in "44B 54B".split()},
	**{cell: (None, _555) for cell in "87A 83B 84B".split()},
	"88A": ("A-23408", _44),
	"13A": ("20-10696", None),
}
# Rows 1-4 and columns 1-3 of matrix A leave the board a second time on J109, to the coin-door interface board.
CABINET_LAMPS = {
	"13A": "at its J10 to the cabinet",
	"21A": "at its J9 to the ticket dispenser",
	"23A": "at its J10 to the cabinet",
	"24A": "at its J4 to the coin door",
}
LAMP_NOTES = {
	"88A": "The manual's lamp list gives lamp assembly A-23408 and calls its socket Not Sold Separate. The factory parts list does not have that number. It has one socket and cable A-23164, with the yellow and brown leads of matrix A, and does not say which lamp it is for; that it belongs to 88A is inferred from the count.",
	"21A": "Listed in the matrix and in the ROM lamp test, but the lamp parts list prints Not Used in every part column. It belongs to the optional ticket dispenser on the coin door.",
	"23A": "The factory manual, 1.50 and every official ROM print this cell NOT USED. The unofficial myPinballs 2.10 names it Launch Button for its auto-plunger kit; the coin-door interface board already brings the cell out (J10-11).",
	"37B": "The lamp drawing runs two leaders from 37B: one to a loose bracket socket drawn under the apron card, one to a round opening at the apron's edge beside the shooter gauge. The manual's lamp list names socket A-20507, but the factory parts list has that one only inside the two saucers. It leaves one single cabled lamp, 04-12975-1, which no page names for 37B; that assembly is inferred from the count. The game's own Single Lamp Test marks 37B beside the plunger, at the opening and not at the loose socket, so the record holds one bulb and places its light at the opening. No available picture shows where the bulb itself sits once the bracket is fitted, so the placement is provisional.",
	"44B": "Reflector spotlight aimed at the playfield; the placement is the lamp, not the lit area.",
	"54B": "Reflector spotlight aimed at the playfield; the placement is the lamp, not the lit area.",
	"54A": "The lamp list misprints the name as LET LOOP BODY LOWER.",
	"77A": "The Matrix A drawing's 77A leader ends on the hole that the Matrix B drawing gives to 78B. The placement uses the unlabelled hole at the scoop's upper left on the same drawing, which mirrors 81B, exists on the bare playfield and is where the ROM's own lamp-test map shows 77A.",
	"58A": "Lights the red saucer cup from below.",
	"27B": "Lights the red saucer cup from below.",
}
LAMP_ROM_ONLY = {"23A"}


def manual_refs(*extra: str) -> tuple[str, ...]:
	return (CORE_SOURCE, MANUAL_SOURCE, *extra)


def direct_number(address: int) -> int:
	"""Printed number of a direct switch: D1-D8 are public 1-8, D9-D16 are 101-108 and D17-D24 are 111-118."""
	return address if address < 9 else address - 92 if address < 109 else address - 94


def build_inputs() -> list[dict[str, object]]:
	addresses = [column * 10 + row for column in range(1, 9) for row in range(1, 9)]
	addresses += [*range(1, 9), *range(101, 109), *range(111, 119)]
	result: list[dict[str, object]] = []
	for address in addresses:
		manual_number = str(address) if 10 < address < 90 else f"D{direct_number(address)}"
		used = address in SWITCH_NAMES
		label = SWITCH_NAMES.get(address) or UNFITTED_SWITCHES.get(address, f"Unused input {address}")
		availability = "optional" if address in OPTIONAL_SWITCHES else "used" if used else "unused"
		switch_type, assembly, part = SWITCH_PARTS.get(address, ("unknown", None, None))
		physical: dict[str, object] = {"switch_type": switch_type, "location": label if used else f"Unpopulated position {manual_number}"}
		if assembly:
			physical["assembly_part_number"] = assembly
		if part:
			physical["part_number"] = part
		if address == 24:
			polarity = "Matrix and ROM name this cell Always Closed, but nothing closes it on the factory machine. The interface-board schematic brings it out on J6-7 and the board's connector list prints J6 Not Used. The interlock part the switch list prints beside it belongs to the coin-door switch 112. Leave it at 0: version 1.50 serves and plays a ball that way."
		elif address in OPTO_SWITCHES:
			polarity = "Rest-closed opto. PinMAME's P2K driver already inverts it (coreGlobals.invSw), so the public switch is active-high like every other: 1 while a ball blocks the beam, 0 while it is clear. Consume it as delivered."
		elif address == 7:
			polarity = "Active-high: 1 while the validator reports a bill. Optional: the coin-door interface board has a connector for a dollar-bill validator (J3) and the manual prints that use for D7. PinMAME has no key for it, so a host that passes key states to PinMAME always gets 0 here; for one that writes the direct switches a pulse earns half a credit in 1.50."
		elif used:
			polarity = "Active-high: 1 while the contact is closed."
		elif address in UNUSED_NAMED_SWITCHES:
			polarity = "The board has the input and the 1.50 Switch Test names it (upper flipper E.O.S.), but the manual's switch list prints NOT USED for its parts: the game has no upper flippers."
		else:
			polarity = ""
		if address in (48, 52):
			polarity += " Not factory equipment: the four-ball trough boards have no sensor pair here and the manual prints NOT USED. The myPinballs six-ball kit fills the two blank board positions, and only its 2.x code names them. The placement continues the spacing of balls 1 to 4 along the trough."
		notes = " ".join(text for text in (polarity, SWITCH_NOTES.get(address, "")) if text)
		if notes:
			physical["notes"] = notes
		if address in (48, 52):
			refs = (CORE_SOURCE, KIT_ROM_SOURCE, TROUGH_KIT_SOURCE)
		elif address == 23:
			refs = (CORE_SOURCE, MANUAL_SOURCE, KIT_ROM_SOURCE)
		elif address in (55, 56):
			refs = manual_refs(PARTS_SOURCE, SERVICE_SOURCE)
		elif address in (61, 62):
			refs = manual_refs(PARTS_SOURCE, SERVICE_SOURCE, PHOTO_SOURCE)
		elif address < 9 and used:
			refs = manual_refs(GAMEPLAY_SOURCE) if address in (4, 8) else manual_refs(SERVICE_SOURCE, GAMEPLAY_SOURCE)
		elif used:
			refs = manual_refs(SERVICE_SOURCE)
		else:
			refs = manual_refs()
		item: dict[str, object] = {
			"id": f"switch.{address}.{slug(label)}",
			"label": label,
			"kind": "switch",
			"binding": {"group": "pinmame.input.switch", "device": address},
			"aliases": aliases("pinmame.switch", address, manual_number),
			"availability": availability,
			"physical": physical,
			"provenance": provenance(*refs),
		}
		if used:
			item["normally_closed"] = address in OPTO_SWITCHES
		if roles := SWITCH_ROLES.get(address):
			item["roles"] = roles
		if 10 < address < 90:
			column_wire, column_connection, column_component = MATRIX_COLUMN_WIRING[address // 10 - 1]
			row_wire, row_connection, row_component = MATRIX_ROW_WIRING[address % 10 - 1]
			item["wiring"] = {
				"board": "Pinball 2000 power driver board",
				"control_wire": column_wire, "control_connection": f"{column_connection} ({column_component})",
				"return_wire": row_wire, "return_connection": row_connection, "return_component": row_component,
			}
		else:
			wire, connection, receiver, ground = DIRECT_WIRING[direct_number(address)]
			item["wiring"] = {
				"board": "Pinball 2000 power driver board",
				"drive_wire": wire.replace("ORN", "ORG"), "drive_connection": f"{connection} ({receiver})",
				"return_wire": "BLK", "return_connection": ground,
			}
		reason = None
		if not used:
			reason = "unused"
		elif address in (105, 106):
			reason = "internal_nonvisual"
		elif not 10 < address < 90 or address in (13, 23):
			reason = "cabinet_or_service"
		if reason:
			item["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": provenance(MANUAL_SOURCE)}
		result.append(item)
	return result


def build_drivers_outputs() -> list[dict[str, object]]:
	result: list[dict[str, object]] = []
	for driver in range(1, 49):
		public = public_solenoid(driver)
		board, used = BOARD_DRIVERS.get(driver), driver in COIL_NAMES or driver in BOARD_DRIVERS
		label = board[0] if board else COIL_NAMES.get(driver, f"Unused driver {driver}")
		availability = "optional" if driver in OPTIONAL_DRIVERS else "used" if used else "unused"
		if driver in FLASHERS:
			kind = "flasher"
		elif board:
			kind = board[1]
		elif not used:
			kind = "control_signal"
		else:
			kind = OUTPUT_KINDS.get(driver, "coil")
		if board:
			refs = (CORE_SOURCE, SCHEMATIC_SOURCE, SERVICE_SOURCE, GAMEPLAY_SOURCE)
		elif driver in (5, 42, 43, 44):
			refs = (CORE_SOURCE, MANUAL_SOURCE, KIT_ROM_SOURCE)
		elif not used:
			refs = manual_refs()
		else:
			refs = manual_refs(SERVICE_SOURCE)
		if driver in (39, 40):
			refs = (*refs, PARTS_SOURCE, PHOTO_SOURCE)
		physical: dict[str, object] = {"location": label if used else f"Unpopulated drive {driver}"}
		notes = OUTPUT_NOTES.get(driver, "")
		if driver in BACK_PANEL_HEIGHTS:
			notes = f"Yellow twist-lock dome on the vertical back panel, the {BACK_PANEL_HEIGHTS[driver]} of three on its side. The placement gives its position across the panel and the depth of the dome fronts; the three domes differ mainly in height."
		if board:
			notes = f"Bit {driver - 25} of the board's solenoid register D. {board[2]} The game's Solenoid Test skips it."
		if not used:
			notes = "Spare logic output on the board's J111 header. No load is fitted, and no known version of the game names it."
		if notes:
			physical["notes"] = notes
		item: dict[str, object] = {
			"id": f"driver.{driver}.{slug(label)}",
			"label": label,
			"kind": kind,
			"binding": {"group": "pinmame.output.solenoid", "device": public},
			"aliases": aliases("pinmame.solenoid", public, str(driver)),
			"availability": availability,
			"physical": physical,
			"provenance": provenance(*refs),
		}
		if driver in COIL_WIRING:
			transistor, connection, wire, power_connection, power_wire, part, assembly = COIL_WIRING[driver]
			if part:
				physical["part_number"] = part
			if assembly:
				physical["assembly_part_number"] = assembly
			if driver == 15:
				physical["quantity"] = 2
			wiring = {"board": "Pinball 2000 power driver board", "drive_connection": connection, "drive_wire": wire}
			if transistor:
				wiring["driver_transistor"] = transistor
			if power_connection:
				wiring |= {"power_connection": power_connection, "power_wire": power_wire}
			item["wiring"] = wiring
		if board:
			item["wiring"] = {"board": "Pinball 2000 power driver board", **BOARD_WIRING[driver]}
		if roles := OUTPUT_ROLES.get(driver):
			item["roles"] = roles
		reason = "unused" if not used else "internal_nonvisual" if driver == 32 else "cabinet_or_service" if roles else None
		if driver == 5:
			reason = "no_physical_device"
		if reason:
			item["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": provenance(SCHEMATIC_SOURCE if board else MANUAL_SOURCE)}
		result.append(item)
	return result


def build_lamps() -> list[dict[str, object]]:
	result: list[dict[str, object]] = []
	for address in range(1, 129):
		cell, column, row = lamp_manual_address(address)
		bank = cell[-1]
		used = cell in LAMP_NAMES
		label = LAMP_NAMES.get(cell, f"Unused lamp {cell}")
		column_wire, column_connection, transistor = LAMP_COLUMN_WIRING[bank][column - 1]
		row_wire, row_connection, return_component = LAMP_ROW_WIRING[bank][row - 1]
		if cell in CABINET_LAMPS:
			column_connection, row_connection = f"J109-{column + 8}", f"J109-{row}"
		assembly, bulb = LAMP_PARTS.get(cell, (None, None))
		physical: dict[str, object] = {"location": label if used else f"Unpopulated cell {cell}"}
		if assembly:
			physical["assembly_part_number"] = assembly
		if bulb:
			physical |= {"part_number": bulb, "quantity": 1}
		notes = LAMP_NOTES.get(cell, "")
		if cell in CABINET_LAMPS:
			notes = f"{notes} Wired through J109 and the coin-door interface board, which brings it out {CABINET_LAMPS[cell]}. The matrix table prints the playfield connector J108 for the same lines.".strip()
		if notes:
			physical["notes"] = notes
		if cell in LAMP_ROM_ONLY:
			refs = (CORE_SOURCE, MANUAL_SOURCE, KIT_ROM_SOURCE)
		elif cell in ("37B", "77A"):
			refs = manual_refs(SERVICE_SOURCE, PARTS_SOURCE, PHOTO_SOURCE)
		elif cell == "88A":
			refs = manual_refs(SERVICE_SOURCE, PARTS_SOURCE)
		elif used:
			refs = manual_refs(SERVICE_SOURCE)
		else:
			refs = manual_refs()
		item: dict[str, object] = {
			"id": f"lamp.{address}.{slug(label)}",
			"label": label,
			"kind": "lamp",
			"binding": {"group": "pinmame.output.lamp", "device": address},
			"aliases": aliases("pinmame.lamp", address, cell),
			"availability": "optional" if cell in OPTIONAL_LAMPS else "used" if used else "unused",
			"physical": physical,
			"wiring": {
				"board": "Pinball 2000 power driver board",
				"driver_transistor": transistor,
				"control_wire": column_wire, "control_connection": column_connection,
				"return_wire": row_wire, "return_connection": row_connection, "return_component": return_component,
			},
			"provenance": provenance(*refs),
		}
		if roles := LAMP_ROLES.get(cell):
			item["roles"] = roles
		if not used or roles:
			item["spatial"] = {"status": "not_applicable", "reason": "cabinet_or_service" if roles else "unused", "provenance": provenance(MANUAL_SOURCE)}
		result.append(item)
	return result


def build_mechanisms(inputs: list[dict[str, object]], outputs: list[dict[str, object]]) -> list[dict[str, object]]:
	switch_ids = {device["binding"]["device"]: device["id"] for device in inputs}
	driver_ids = {int(device["id"].split(".")[1]): device["id"] for device in outputs if device["id"].startswith("driver.")}

	def mechanism(name: str, label: str, kind: str, drivers: list[int], switches: list[int], behavior: str, assembly: str | None = None, positions: list[tuple[str, str, list[int], str]] | None = None, refs: tuple[str, ...] = (GAMEPLAY_SOURCE,)) -> dict[str, object]:
		item: dict[str, object] = {
			"id": f"mechanism.{name}", "label": label, "kind": kind,
			"actuators": [driver_ids[number] for number in drivers],
			"sensors": [switch_ids[number] for number in switches],
			"behavior": behavior,
			"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE, *refs),
		}
		if assembly:
			item["assembly_part_number"] = assembly
		if positions:
			item["positions"] = [
				{"id": f"position.{name}.{slug(position)}", "label": position, "sensors": [switch_ids[number] for number in sensors], "description": description}
				for _, position, sensors, description in positions
			]
		return item

	jet = "The ball presses the skirt, which closes the leaf switch; the ROM then pulses the coil, and the ring is pulled down and throws the ball away. During a game the ROM fires the coil on every hit. The Switch Test pulses the same drive when the switch closes, but the coin door is open there and the board's coil power relay (public 30) is off, so PinMAME shows a pulse and a real coil stays still."
	flipper = "The cabinet button closes; the ROM drives the power winding and then keeps the hold winding on until the button opens. The coil has both windings. The end-of-stroke contact is normally open and closes at full stroke; the manual says the game reports a failed contact to the operator and plays on. PinMAME never closes it by itself, and in the retained runs 1.50 plays with both contacts open. What closing it changes in the coil timing was not tested."
	saucer = "A ball settles in the cup and closes the microswitch. The coil's eject plunger kicks it out toward the player. Both saucers are ball locks: the left one is Watto's Junk Shop, the right one Mos Espa Market. In attract mode the ROM repeats the kick until the switch opens. During a game a saucer whose lock is lit keeps its ball and the ROM serves the next one from the trough. With a ball in both, multiball starts and a third ball is served; once that ball is in play both coils fire, one after the other. The rule sheets add that an unlit saucer simply ejects the ball. A coil fires again every few seconds while its switch stays closed."
	drop = "The target stands in front of a ramp entrance and blocks it while up. The lift coil pushes the target up through its reset plate; a latch holds it. A ball hit, or the release coil, frees it and a spring pulls it down flush. The switch is closed while the target is down. The ROM works the targets when the coin door closes: with both up it pulses the release coils about five times, with both down the lift coils, and gives up if the switches do not follow. Game start then fires each release coil once if that attempt was to lift the targets, and neither coil if it was to release them. Raising a target again later in attract mode fires nothing."
	sling = "A ball on the rubber closes either of the two parallel leaf switches behind it, one on each side of the arm, and during a game the ROM pulses the kicker arm. The Switch Test pulses the same drive with the coin door open; the coil power relay (public 30) is off then, so PinMAME shows a pulse and a real coil stays still."
	return [
		mechanism("ball-trough", "Ball trough", "kicker", [9], [41, 42, 43, 44, 45, 48, 52], "Holds the machine's four 1-1/16 inch balls in a row under the apron, ball 1 nearest the exit. Five infrared pairs on boards A-18617-1 and A-18618-1 watch the exit (Trough Jam) and the four ball positions; each beam is broken while a ball is there. The coil lifts the front ball past the jam beam into the shooter lane and the others roll down. At game start, and after each drain, the ROM waits until ball 4 is back before it serves. In a retained run in which the host moved the ball to the shooter lane within a second of each eject, the coil fired once per serve. In another, which emptied position 4 only two and a half seconds after the first eject, the coil fired a second time about five seconds later. The optional six-ball kit adds positions 5 and 6 at the entry end.", "A-19963-4", [
			("full", "All four balls home", [42, 43, 44, 45], "Rest state between games."),
			("served", "Three balls home", [42, 43, 44], "One ball in play; ball position 4 is empty."),
		], (GAMEPLAY_SOURCE, TROUGH_KIT_SOURCE)),
		mechanism("ball-shooter", "Ball shooter", "other", [], [18], "A spring plunger with a knob; the player launches every ball by hand. The ball rests on the shooter-lane switch, which opens when it leaves; the ROM then lights the neon saber again and starts play. The plunger sends the ball up the right side onto the skill-shot ramp. No factory drive launches the ball. The optional kit of the unofficial myPinballs 2.x adds an auto plunger on drive 5; in the unofficial 1.66 the same drive runs a shaker motor instead.", "A-17730-1", None, (GAMEPLAY_SOURCE, KIT_ROM_SOURCE)),
		mechanism("skill-shot-ramp", "Skill shot ramp", "gate", [], [28], "Clear ramp A-23151 carries the plunged ball from the shooter lane up the right side. A one-way gate (A-23172) near its top lets the ball through and stops it from rolling back. A well-judged plunge drops through a hole at the end of the ramp into the Sneaky Lane beside the lower jet bumper and closes its switch 28; that is the skill shot. A plunge that is too hard carries on into the return of the right main ramp. The gate has no switch or coil.", "A-23151", None, (PHOTO_SOURCE, *RULESHEET_SOURCES)),
		mechanism("left-saucer", "Left saucer", "kicker", [1], [37], saucer, "A-21829-1", [("empty", "Empty", [], "No ball in the cup."), ("ball", "Ball held", [37], "A ball rests in the cup until coil 1 fires.")]),
		mechanism("right-saucer", "Right saucer", "kicker", [16], [38], saucer + " Deflector A-23034 over this saucer guides the ejected ball.", "A-21829-1", [("empty", "Empty", [], "No ball in the cup."), ("ball", "Ball held", [38], "A ball rests in the cup until coil 16 fires.")], (GAMEPLAY_SOURCE, PARTS_SOURCE)),
		mechanism("shield", "Shield (lifting bumper target)", "gate", [37, 38], [57, 58], "A wide target with two black rubber rings stands on the playfield in front of the popper. This is its rest position: it takes hits and keeps balls away from the popper. Two posts carry it through bushings in the playfield. The FL1-15411 coil below pushes them up against spring 10-135 and lifts the target clear of the ball, so a centre shot rolls under it into the popper cup. The power winding lifts it, the hold winding keeps it up, and without power the spring pulls it down again. Shield Up closes at the top. Once that switch closes the ROM fires the power winding no more and keeps the hold winding on. In a retained run the shield went up with the hit that completed the right target bank, stayed up while a ball passed below it and was kicked out of the popper, and was let go about three seconds after the ball drained. If the switch stays open after a raise command the ROM pulses the power winding again, about five times, then lets go of the hold winding. When the coin door closes the ROM tries the lift once and holds it for about four seconds. A long opto beam across the front (Shield Hit) sees a ball at the shield. In the retained runs the ROM raised the shield during the first ball, once after the second jet-bumper hit and once after the right target bank was completed. The operator can disable it; it then stays down.", "A-23010", [("down", "Down", [], "Unpowered rest position. The target blocks the popper and takes hits."), ("up", "Up", [57], "Hold winding on. A ball can roll under the target into the popper.")]),
		mechanism("shield-popper", "Shield popper", "kicker", [8], [51], "A cup behind the shield; a ball gets there only while the shield is lifted. Wire gate A-23403 stands between the two: bracket 01-15216 carries a wire (12-7457.1) across the whole opening. It has no switch or coil. Its place suggests a one-way gate that lets the ball in and keeps it from rolling back out under the raised shield, but no source states its direction. A ball in it breaks the popper beam; the AE1-26-1500 coil throws it straight up into the metal scoop (01-15207.1), which curves forward and turns it onto the clear ramp behind the entrances. In attract mode the ROM repeats the kick until the beam is clear. During a game the kick comes after the video scene: 4.8 seconds after the beam broke in a retained run with the shield up. In a run where the shield was already down the kick took about eight seconds. The scoop's flow splits: the ball comes down on the left or the right ramp arm and so reaches an inlane.", "A-23170", [("empty", "Empty", [], "Beam clear."), ("ball", "Ball held", [51], "A ball breaks the beam until coil 8 fires.")]),
		mechanism("shield-targets", "Shield side targets", "other", [], [53, 54], "Two fixed round purple standup targets, one on each side of the shield. The game counts them as shield hits for the first few scenes, and always when the shield opto is bad. A hit closes the leaf switch behind the target; nothing moves.", None, None, (SERVICE_SOURCE, PHOTO_SOURCE)),
		mechanism("left-drop-target", "Left drop target", "drop_target_bank", [2, 3], [15], drop, "A-23293", [("down", "Down", [15], "Flush with the playfield."), ("up", "Up", [], "Standing in the lane.")]),
		mechanism("right-drop-target", "Right drop target", "drop_target_bank", [7, 6], [25], drop, "A-23407", [("down", "Down", [25], "Flush with the playfield."), ("up", "Up", [], "Standing in the lane.")]),
		mechanism("magnet", "Playfield magnet", "other", [4], [31, 32, 33], "Magnet coil 20-10197 sits below the playfield, right of centre in front of the right saucer. Its core sits in a pocket cut from below; the playfield surface and its art run on over it. It pulls a passing ball while driven. There is no sensor. A hit on any target of the right bank (31, 32 or 33) starts it at once: the ROM pulses the coil again and again for some seconds. The lengths varied between two retained runs: three to six seconds after a first or second target, and about seven in one run and eleven in the other after the hit that completes the bank. Single pulses lasted 0.1 to 1.25 seconds. An operator adjustment turns it off.", "20-10197", None, (SERVICE_SOURCE, GAMEPLAY_SOURCE, *RULESHEET_SOURCES)),
		mechanism("left-slingshot", "Left slingshot", "kicker", [10], [61], sling, "A-17811"),
		mechanism("right-slingshot", "Right slingshot", "kicker", [11], [62], sling, "A-17811"),
		mechanism("upper-jet", "Upper jet bumper", "kicker", [12], [63], jet, "B-9414-8"),
		mechanism("middle-jet", "Middle jet bumper", "kicker", [13], [64], jet, "B-9414-8"),
		mechanism("lower-jet", "Lower jet bumper", "kicker", [14], [65], jet, "B-9414-8"),
		mechanism("left-flipper", "Left flipper", "kicker", [35, 36], [106, 116], flipper, "A-23001-L-3", [("rest", "At rest", [], "Return spring holds the flipper down."), ("up", "Up", [106], "End of stroke; hold winding on.")]),
		mechanism("right-flipper", "Right flipper", "kicker", [33, 34], [105, 115], flipper, "A-23001-R-3", [("rest", "At rest", [], "Return spring holds the flipper down."), ("up", "Up", [105], "End of stroke; hold winding on.")]),
		mechanism("captive-ball", "Captive ball", "other", [], [21], "Two balls in a short lane behind the left saucer. The front one is a Newton ball (04-10005), fixed in place, which also stops balls that run over the saucer. A shot hits it and it passes the blow to a loose steel ball (20-6500) behind it, which rolls up the lane over the rollover switch and back down by gravity. No coil.", "04-10005", None, (SERVICE_SOURCE, PARTS_SOURCE, PHOTO_SOURCE)),
		mechanism("main-ramps", "Main ramps", "other", [], [46, 47, 55, 56], "Small ramp A-23150 has a left and a right entrance behind the drop-target lanes, each watched by an opto beam. It leads up behind the scoop to the large clear ramp A-23149, whose left and right arms run down the sides and end above the left and right inlanes. A reed switch at the head of each arm (Ramp Made Left and Right) closes when the ball starts down it. The two sides mirror each other and do not cross: a ball that enters on the left closes 46, then 55, and drops onto the left inlane at its rollover 26; one that enters on the right closes 47, 56 and 17. Plate 01-15210.2 divides the two sides behind the scoop. A ball from the popper, or a plunge that overshoots the skill shot, also comes down on an arm: the overshoot on the right one, the popped ball on either, depending on how level the machine stands. No moving parts.", "A-23149", None, (SERVICE_SOURCE, PARTS_SOURCE, *RULESHEET_SOURCES)),
		mechanism("laser-tunnels", "Laser light tunnels", "toy", [39, 40], [], "Two white plastic light tunnels under the playfield, one below each row of nine red slots running from the shield to the ship. One #89 flashlamp at the rear end of each tunnel lights the whole row, brightest at the rear.", "A-23162", None, (PARTS_SOURCE, PHOTO_SOURCE)),
		mechanism("neon-saber", "Neon light saber", "toy", [41], [], "A green neon tube in a clear saber tube, with a large black and silver hilt, fixed above the right side of the playfield. It only switches on and off and does not move. It is lit in attract mode, goes dark when a ball is served and lights again when the ball leaves the shooter lane.", "A-23157", None, (GAMEPLAY_SOURCE, PHOTO_SOURCE)),
	]


KNOCKER_BLOCKER = "PinMAME's driver notes say that the unofficial 1.65 rev. 2 supports an optional knocker, but no available source names the drive that fires it: PinMAME's name table covers 1.50, 1.66, 2.00 and 2.10 only, and 1.66 of the same author leaves drives 42 to 44 unused. Resolution path: run the Solenoid Test, or the Test Knocker entry of the Audio Tests, on a swep1_165r2 image, which the ROM library does not hold."
SHOOTER_LAMP_BLOCKER = "The manual's lamp drawing points lamp 37B (Shooter) both at a loose bracket socket under the apron and at an opening beside the shooter gauge. The game's lamp test marks the opening, which is the placement here, but no available picture shows where the bulb itself sits once the bracket is fitted. Resolution path: a photograph of the shooter-gauge corner with the apron off, or an owner's check with lamp 37B lit in the Single Lamp Test."
TOPPER_BLOCKER = "PinMAME's driver notes call the topper on drive 44 new in the unofficial 2.10, while its name table lists it for 2.00 as well. Resolution path: run the Solenoid Test on swep1_200m and swep1_201 images, which the ROM library does not hold."
COMPATIBLE_NOTES = {
	"swep1_165r2": "Unofficial hemtoni 1.65 of April 2021 on a newer operating system. Adds more languages and support for an optional knocker, whose drive number is not known. Runs on the factory playfield without it.",
	"swep1_166r1": "Unofficial hemtoni 1.66 of November 2021. Adds an optional shaker motor on drive 5, which the factory leaves unwired. Its captive-ball scoring has a bug that r2 fixes, and it reports a duplicate-resource warning at start-up. Needs no added hardware.",
	"swep1_166r2": "Unofficial hemtoni 1.66 of April 2022: r1 with the captive-ball scoring fixed. Optional shaker motor on drive 5. PinMAME's shared name table shows drive 5 as Auto Plunger on this set, but it means its shaker. Needs no added hardware.",
	"swep1_200m": "Unofficial myPinballs 2.00 (2025), built on 1.60. Adds an optional auto plunger (drive 5), knocker (42) and shaker (43), and reads two extra trough positions (48, 52) when a six-ball kit is fitted. Whether it already drives a topper (44) is not settled. Runs on the factory playfield without any of them.",
	"swep1_201": "Unofficial myPinballs 2.01 (2025), an update of 2.00 with the same optional hardware. Whether it already drives a topper is not settled. Runs on the factory playfield without any of it.",
	"swep1_210": "Unofficial myPinballs 2.10 (2025) with its own sound flash. Its service test offers a topper on drive 44 besides the 2.00 options; PinMAME's driver notes call that new in 2.10 while its name table lists it for 2.00 as well, and no 2.00 or 2.01 image was available to check. It names a launch button (switch 23, lamp 23A). Its service test rewords many names and prints four wrongly (switch 34 and lamps 26A, 27A and 28B; it calls 28B, the Extra Ball lamp, Ship - Body Middle); the drives, lamps and switches behind them are unchanged, as the retained tests show. Runs on the factory playfield without the added hardware.",
}
IDENTICAL_NOTES = {
	"swep1_100": "1.00 of 19 July 1999, the first update package for the production machine.",
	"swep1_110": "1.10 of 1999, between 1.00 and 1.20. The factory revision history does not list it.",
	"swep1_120": "1.20 of 16 September 1999. Adds translations, an optional ball saver, the Gungan and Jar Jar rule for the jet bumpers, and scoring and lamp fixes.",
	"swep1_130": "1.30 of 21 September 1999: 1.20 with a power-cycle fix for the Japanese DIP switch setting.",
	"swep1_140": "1.40 of 31 July 2000. New operating system, better coin and bill handling, and a tournament-mode fix for ramp shots.",
	"swep1_150": "1.50 of 22 September 2003, the last factory release: 1.40 on the final operating system (XINA 1.19). Parent of the PinMAME family.",
	"swep1_160": "Unofficial 1.60 of April 2006 by Tom Uban: 1.50 plus tournament-system code. Same playfield hardware.",
	"swep1_165r1": "Unofficial hemtoni 1.65 of February 2018, built on 1.60. Same playfield hardware.",
	"swep1_200h": "Unofficial hemtoni 2.00 of February 2016, mainly a German translation of 1.60. Older than 1.65 despite its number, and unrelated to myPinballs 2.00. Same playfield hardware.",
}
# 0.40 expects an upper saucer that the production playfield does not have, so it has its own record.
PROTOTYPE_NOTES = {
	"swep1_040": "0.40, the early game copy in the Prism ROMs. Every production set carries it as a fallback, and PinMAME starts it by leaving out the update flash. It is the code of a playfield with an upper saucer: it calls switch 66 Upper Saucer, lamp 17B Upper Saucer Arrow and drive 5 Upper Saucer. Apart from the wording of the two flipper buttons, the other switch, lamp and drive names that the retained tests show match 1.50.",
}
VARIANT_NOTES = IDENTICAL_NOTES | COMPATIBLE_NOTES | PROTOTYPE_NOTES


def build_drivers(notes: dict[str, str]) -> list[dict[str, object]]:
	catalog = json.loads((ROOT / "catalog/pinmame.json").read_text(encoding="utf-8"))
	rows = sorted((row for row in catalog["drivers"] if row["id"].startswith("swep1_")), key=lambda row: row["id"])
	if {row["id"] for row in rows} != set(VARIANT_NOTES):
		raise RuntimeError("catalog Star Wars Episode I driver set no longer matches the curated variant table")
	return [
		{key: row[key] for key in ("id", "description", "year", "manufacturer", "flags", "clone_of") if row.get(key) is not None and (key != "clone_of" or row[key])}
		| {"physical_compatibility": "compatible" if row["id"] in COMPATIBLE_NOTES else "unknown" if row["id"] in PROTOTYPE_NOTES else "identical", "variant_notes": notes[row["id"]]}
		for row in rows if row["id"] in notes
	]


def manual_excerpts() -> list[dict[str, object]]:
	return json.loads(EXCERPT_SEED_PATH.read_text(encoding="utf-8"))["sources"]


def rulesheet_records(excerpts: dict[str, list[dict[str, object]]]) -> list[dict[str, object]]:
	return [
		{"id": source_id, "kind": "human_review", "uri": uri, "sha256": digest, "locator": f"{locator}; page retained as external:pinmame-review-artifacts/star-wars-episode-i-1999/rulesheets/{name}", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[source_id], "license": "NOASSERTION", "rights": "NOASSERTION; retained locally, not redistributed", "attribution": attribution}
		for source_id, (uri, name, digest, locator, attribution) in RULESHEET_SOURCES.items()
	]


def runtime_record(source_id: str, kind: str, name: str, locator: str) -> dict[str, object]:
	return {"id": source_id, "kind": kind, "uri": f"internal:evidence/runtime/p2k/star-wars-episode-i-{name}.json", "sha256": RUNTIME_SHA256[name], "revision": PINMAME_REVISION, "locator": locator, "license": "BSD-3-Clause", "attribution": "PinMAME contributors; pinmame-game-defs curator"}


def build_sources() -> list[dict[str, object]]:
	excerpts = manual_excerpts()
	directory = "external:pinmame-manuals/by-machine/williams.star-wars-episode-i.1999"
	runtime = [
		(SERVICE_SOURCE, "service_diagnostic", "1-50-service-tests", "swep1_150 factory service menus from an empty state: Solenoid Test drives 1-4, 6-28, 33-41 and 48, Single Lamp Test 13A-88B, Switch Test for every named matrix switch and the direct inputs, with the ROM's own name for each public address"),
		(GAMEPLAY_SOURCE, "runtime_scenario", "1-50-gameplay", "swep1_150 power-up with four balls, game start, jets, slingshots, flippers, shield raise, drain into ball 2, and in further runs the kick-out of balls left in the saucers and the popper, the target banks and ramps, saucer multiball, the ball search and full shield lift cycles, and direct pulses on the coin inputs"),
		(KIT_ROM_SOURCE, "service_diagnostic", "2-10", "swep1_210 service tests: added drives 5, 42, 43 and 44, lamp 23A and switches 23, 48 and 52"),
	]
	return [
		{"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames: the swep1_ clone family under parent swep1_150 (16 drivers, one of them in the prototype's record), with descriptions, years, manufacturers and flags", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/p2k.c: public switch, solenoid and lamp numbering, the Episode I opto list, SWITCH_UPDATE(p2k) cabinet inputs, the 640x480 video layout, ROM_START(swep1_*) with the comments on each version's origin, and the aftermarket-kit notes; src/wpc/p2k_names.h: the swep1 switch, lamp and drive names read from the game's ROMs, with their notes on drives 5 and 42-44; src/p2k/README.md", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": MANUAL_SOURCE, "kind": "manual", "uri": f"{directory}/Williams_1999_Star_Wars_Episode_I_Manual.pdf", "sha256": "c2d714f9b5ffb203b1a81374c1aca75f8cc3d3aab15f0e82846b195d2d7532d3", "original_filename": "Williams_1999_Star_Wars_Episode_I_Manual.pdf", "locator": "Star Wars Episode I Operations Manual, 1999, IPDB machine 4458; 136 scanned pages; location drawings, matrices, solenoid table, assembly drawings, opto wiring and board connector lists as cited by each excerpt", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[MANUAL_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; hosted by the Internet Pinball Database"},
		{"id": PARTS_SOURCE, "kind": "manual", "uri": f"{directory}/Williams_1999_Star_Wars_Episode_I_Parts_List.txt", "sha256": "3158914540292fe157a79788e663c433de147b7086c14aa13e42b7dfaaf8ff6c", "original_filename": "Williams_1999_Star_Wars_Episode_I_Parts_List.txt", "locator": "Factory bill of materials for playfield 50069-PL, cabinet 53369-CAB and final assembly 53369-FCS: assembly structure and quantities", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[PARTS_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; hosted by the Internet Pinball Database"},
		{"id": SCHEMATIC_SOURCE, "kind": "manual", "uri": f"{directory}/Williams_1999_Star_Wars_Episode_I_Pinball_2000_Schematic_Manual.pdf", "sha256": "5bbc769a1b0de213e4e53753527404b84481f827b37ab8f15337c8dd3026afa8", "original_filename": "Williams_1999_Star_Wars_Episode_I_Pinball_2000_Schematic_Manual.pdf", "locator": "Pinball 2000 schematic manual for Star Wars Episode I, 15 scanned pages; power driver board, sheets 2, 4 and 5 of 5 on PDF pages 12, 14 and 15", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[SCHEMATIC_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; hosted by the Internet Pinball Database"},
		{"id": REVISION_SOURCE, "kind": "service_bulletin", "uri": f"{directory}/Williams_1999_Star_Wars_Episode_I_ROM_Revision_History.txt", "sha256": "c92c5c166a4bd427d286b21bb2f62712d41cb921b99ed34b31c7386c8bc9aacb", "original_filename": "Williams_1999_Star_Wars_Episode_I_ROM_Revision_History.txt", "locator": "Factory release notes for 1.20, 1.30, 1.40 and 1.50", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[REVISION_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.; hosted by the Internet Pinball Database"},
		{"id": PHOTO_SOURCE, "kind": "human_review", "uri": "external:pinmame-review-artifacts/star-wars-episode-i-1999/ipdb-photos/manifest.json", "sha256": "9ebc64f488e882880a690ea9c0ef991899fe9ee039d63d17df8d7d89b5f26496", "locator": "27 owner photographs from the IPDB page for machine 4458: a bare production playfield, an undrilled-art whitewood from both sides, the underside of a complete playfield and views of the assembled game", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[PHOTO_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Philippe Thibault, Dave Slabiak, Mark Clayton and other contributors to the Internet Pinball Database"},
		{"id": IDENTITY_SOURCE, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=4458", "locator": "Machine entry: Star Wars Episode I, June 1999, model 50069, Williams, 3,525 units confirmed, designed by John Popadiuk", "acquired_at": "2026-12-24T00:00:00Z", "excerpts": excerpts[IDENTITY_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "Internet Pinball Database"},
		{"id": OPDB_SOURCE, "kind": "human_review", "uri": "https://mp-data.sfo3.cdn.digitaloceanspaces.com/latest-opdb.json", "revision": "690f784a7968987e39ef20e1aff7bd15ea0d67385bafb5556a027802d2032c93", "sha256": "690f784a7968987e39ef20e1aff7bd15ea0d67385bafb5556a027802d2032c93", "locator": "Record GRL9r-MD34z in group GRL9r: Star Wars Episode I, Williams, 1999-06-01, IPDB 4458", "acquired_at": "2026-08-14T19:53:00Z", "license": "NOASSERTION", "attribution": "Open Pinball Database contributors"},
		{"id": TROUGH_KIT_SOURCE, "kind": "manual", "uri": "external:pinmame-manuals/_unsorted/mypinballs_rfm_opto_upgrade_kit_instructions_v2-0.pdf", "sha256": TROUGH_KIT_SHA256, "locator": "myPinballs opto-expansion guide for the other Pinball 2000 game, pages 2 and 6: the six-ball kit fills the two blank positions of the same factory trough assembly A-19963-4. Cited for the trough only; the switch numbers of this game come from its own ROM", "excerpts": excerpts[TROUGH_KIT_SOURCE], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "myPinballs Electronics"},
		*rulesheet_records(excerpts),
		*(runtime_record(*row) for row in runtime),
	]


def build_prototype(production: dict[str, object]) -> dict[str, object]:
	"""The playfield of the 0.40 code: identity, its driver and the sources describing it, nothing more yet."""
	sources = {source["id"]: source for source in production["sources"]}
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {"id": PROTOTYPE_ID, "name": "Star Wars Episode I (Prototype)", "manufacturer": "Williams", "year": 1999, "kind": "physical_pinball"},
		"coverage": {
			"status": "partial",
			"missing": [
				"identity", "input_enumeration", "input_semantics", "output_enumeration", "output_semantics",
				"display_inventory", "mechanism_inventory", "mechanism_behavior", "polarity", "variant_differences",
				"recreation_notes", "provenance", "spatial_placement",
			],
			"dimensions": {
				"catalog_identity": "candidate", "address_enumeration": "unknown", "semantic_naming": "unknown", "physical_wiring": "unknown",
				"mechanisms": "unknown", "variant_coverage": "candidate", "recreation_knowledge": "candidate", "spatial_placement": "unknown",
			},
		},
		"controller": production["controller"],
		"drivers": build_drivers(PROTOTYPE_NOTES),
		"inputs": [], "outputs": [], "displays": [], "mechanisms": [], "relationships": [],
		"sources": [
			sources[CATALOG_SOURCE], sources[CORE_SOURCE],
			runtime_record(FALLBACK_SOURCE, "service_diagnostic", "0-40", "swep1_040 service tests compared with 1.50: switch 66, lamp 17B and drive 5 are an upper saucer; and one ball played on the production switch map"),
		],
		"knowledge": {"path": f"knowledge/{PROTOTYPE_STEM}.md", "status": "partial"},
		"conflicts": [],
	}


def build_definition() -> dict[str, object]:
	inputs = build_inputs()
	outputs = build_drivers_outputs() + build_lamps()
	apply_spatial(inputs, outputs, [MANUAL_SOURCE], PHOTO_SOURCE, SERVICE_SOURCE, TROUGH_KIT_SOURCE)
	display_provenance = provenance(CORE_SOURCE, MANUAL_SOURCE, SERVICE_SOURCE, GAMEPLAY_SOURCE)
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Star Wars Episode I", "manufacturer": "Williams", "year": 1999, "kind": "physical_pinball", "model_number": "50069", "ipdb_id": 4458, "opdb_id": "GRL9r-MD34z"},
		"coverage": {
			"status": "partial",
			"missing": ["variant_differences", "spatial_placement"],
			"dimensions": {name: "validated" for name in ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "recreation_knowledge")} | {"variant_coverage": "observed", "spatial_placement": "observed"},
		},
		"controller": {"platform": "pinmame.p2k", "hardware_generation": "0x8000000000000", "inversion_applied_by_emulator": True},
		"drivers": build_drivers(IDENTICAL_NOTES | COMPATIBLE_NOTES),
		"inputs": inputs,
		"outputs": outputs,
		"displays": [{
			"id": "display.pinball-2000-video", "label": "Pinball 2000 reflected playfield video", "kind": "video", "controller_index": 0, "width": 640, "height": 480,
			"spatial": {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": display_provenance},
			"provenance": display_provenance,
		}],
		"mechanisms": build_mechanisms(inputs, outputs),
		"relationships": [],
		"sources": build_sources(),
		"knowledge": {"path": f"knowledge/{STEM}.md", "status": "partial"},
		"conflicts": [],
	}


DRAWINGS = {
	"upper-parts": ("excerpt.swe1.upper-playfield-parts", "PDF page 86 / printed page 2-32", (434, 165)),
	"lamp-a": ("excerpt.swe1.lamp-locations-matrix-a", "PDF page 92 / printed page 2-38", (306, 330)),
	"lamp-b": ("excerpt.swe1.lamp-locations-matrix-b", "PDF page 94 / printed page 2-40", (306, 330)),
	"switches": ("excerpt.swe1.playfield-switch-locations", "PDF page 96 / printed page 2-42", (306, 330)),
	"solenoids": ("excerpt.swe1.solenoid-flasher-locations", "PDF page 98 / printed page 2-44", (306, 330)),
}


def build_spatial_report(definition: dict[str, object]) -> dict[str, object]:
	def binding(device: dict[str, object]) -> dict[str, object]:
		return {"group": device["binding"]["group"], "address": device["binding"]["device"]}

	def not_applicable(devices: list[dict[str, object]], inputs: bool) -> dict[str, list[object]]:
		grouped: dict[str, list[object]] = {}
		for device in devices:
			if device["spatial"]["status"] == "not_applicable":
				grouped.setdefault(str(device["spatial"]["reason"]), []).append(device["binding"]["device"] if inputs else binding(device))
		return dict(sorted(grouped.items()))

	inputs, outputs = definition["inputs"], definition["outputs"]
	located = [device for device in outputs if device["spatial"]["status"] == "validated"]
	excerpts = {excerpt["id"]: excerpt for excerpt in manual_excerpts()[MANUAL_SOURCE]}
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"status": "spatial_observed_machine_partial",
		"coordinate_convention": {
			"space": "playfield",
			"x": "0=left, 1=right in player view",
			"y": "0=rear/backglass, 1=front/apron",
			"source": "Points measured on the manual's scanned location drawings, each divided by the playfield frame of its own page",
			"precision": "Three decimals, about 0.5 mm across and 1 mm deep on paper; repeated callouts agree within 0.01",
		},
		"evidence": [
			{
				"excerpt_id": excerpt_id, "locator": locator,
				"image": excerpts[excerpt_id]["image"], "image_sha256": excerpts[excerpt_id]["image_sha256"], "image_derivation": excerpts[excerpt_id]["image_derivation"],
				"page_render_pixels": list(PAGE_PIXELS), "playfield_frame_page_pixels": list(FRAMES[frame]),
				"crop_origin_page_pixels": list(origin),
			}
			for frame, (excerpt_id, locator, origin) in DRAWINGS.items()
		],
		"independent_checks": [
			{"check": "whitewood photograph", "source": PHOTO_SOURCE, **PHOTOGRAPH_FITS["66955"][1], "detail": "Lamp, switch and coil openings on IPDB picture 66955, fitted by one homography."},
			{"check": "bare production playfield photograph", "source": PHOTO_SOURCE, **PHOTOGRAPH_FITS["28125"][1], "detail": "Inserts, slots and openings on IPDB picture 28125, fitted by one homography."},
			{"check": "ROM lamp-test map", "source": SERVICE_SOURCE, "points": 107, "within": 84, "tolerance": 0.03, "detail": "The ROM marks each lamp on a coarse drawing. It confirms which insert belongs to which address, not its exact position."},
		],
		"placement_count": sum(len(device["spatial"]["placements"]) for device in inputs + outputs if device["spatial"]["status"] != "not_applicable"),
		"resolved_input_addresses": [device["binding"]["device"] for device in inputs if device["spatial"]["status"] != "not_applicable"],
		"resolved_output_bindings": sorted((binding(device) for device in located), key=lambda item: (item["group"], item["address"])),
		"not_applicable_inputs": not_applicable(inputs, True),
		"not_applicable_outputs": not_applicable(outputs, False),
		"projection_classes": [
			{"class": "drawn_part_centre", "detail": "The callout's part or insert is drawn; its centre is the placement. This covers every placement not listed below."},
			{"class": "photograph_measurement", "detail": "Switches 61 and 62: the drawing's callouts end on the kicker-arm slots. The two contacts of each slingshot stand in the holes on either side of its slot, measured on IPDB pictures 66955 and 28125 through the two homographies above. The pictures agree within 0.002; the placement is their mean."},
			{"class": "opto_beam_midpoint", "detail": f"Switches {', '.join(map(str, OPTO_BEAM_ENDS))}: the middle between the two drawn halves of the pair, where the ball breaks the beam."},
			{"class": "back_panel_inset", "detail": "Drives 19, 20 and 24-28: across from the inset that shows the back panel turned flat; depth of the six domes from their fronts in the plan view. Flasher 24 sits in a slot of the panel, with its socket on the rear; its depth is the middle of the panel's thickness, good to about 0.02. Height on the panel is in the device notes."},
			{"class": "light_tunnel_head", "detail": "Drives 39 and 40: the drawing's bracket covers nine slots; the bulb sits at the rear end of the tunnel in the underside photographs, so the placement is the rearmost slot."},
			{"class": "neon_tube_midpoint", "detail": "Drive 41: the middle of the lit tube on the upper-playfield parts drawing, the only page that shows the saber installed."},
			{"class": "corrected_leader", "detail": "Lamp 77A: its leader ends on the hole of lamp 78B; the placement is the unlabelled scoop hole. Lamp 37B: one of two leaders ends on a loose cabled socket at (0.693, 0.887); the placement is the other end, at the shooter gauge, as a provisional point for the light; the bulb's own seat is unknown, so the lamp is not in the resolved list. The ROM's lamp test points to the same end: its mark for 37B, put through a linear fit to the 82 other lamps that it draws near their places here, falls at (0.907, 0.893)."},
			{"class": "aftermarket_projection", "detail": "Switches 48 and 52 continue the spacing of trough balls 1-4. Neither is factory equipment."},
			{"class": "under_apron_projection", "detail": "Drive 9: the leader ends on a blank part of the apron; the trough assembly on PDF page 67 has the coil below it. The placement is the arrow tip, an approximate position under the apron."},
			{"class": "shared_position", "detail": "Power and hold windings (33/34, 35/36, 37/38) and drop-target lift and release coils (2/3, 6/7) share the position of their assembly."},
		],
		"transformations": [
			{"class": "page_frame_normalization", "detail": "x = (page_x - left) / (right - left), y = (page_y - top) / (bottom - top), rounded to three decimals. Every source pixel is in tools/curate_star_wars_episode_i_spatial.py."},
		],
		"promotion_decision": {
			"decision": "remain_partial",
			"coverage_missing": ["variant_differences", "spatial_placement"],
			"reason": "The record stays partial for two open questions about unofficial versions and for the bulb of lamp 37B. Every other fitted playfield switch, coil, flasher and lamp has a measured position, checked against photographs of two bare playfields; the slingshot contacts are measured on those photographs. No table was available, so there is no table geometry behind any point.",
		},
		"unresolved_blockers": [{"dimension": "variant_differences", "blocker": blocker} for blocker in (KNOCKER_BLOCKER, TOPPER_BLOCKER)] + [{"dimension": "spatial_placement", "blocker": SHOOTER_LAMP_BLOCKER}],
	}


def expected_files() -> dict[Path, str]:
	definition = build_definition()
	render = lambda value: json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
	return {
		DEFINITION_PATH: render(definition),
		KNOWLEDGE_PATH: KNOWLEDGE_SEED_PATH.read_text(encoding="utf-8"),
		PROTOTYPE_PATH: render(build_prototype(definition)),
		PROTOTYPE_KNOWLEDGE_PATH: PROTOTYPE_KNOWLEDGE_SEED_PATH.read_text(encoding="utf-8"),
		SPATIAL_REPORT_PATH: render(build_spatial_report(definition)),
	}


def evidence_errors() -> list[str]:
	errors = []
	pinned = {f"evidence/runtime/p2k/star-wars-episode-i-{name}.json": digest for name, digest in RUNTIME_SHA256.items()}
	for excerpts in manual_excerpts().values():
		for excerpt in excerpts:
			pinned[excerpt["path"]] = excerpt["sha256"]
			if "image" in excerpt:
				pinned[excerpt["image"]] = excerpt["image_sha256"]
	for relative_path, digest in pinned.items():
		path = ROOT / relative_path
		if not path.is_file():
			errors.append(f"missing {relative_path}")
		elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
			errors.append(f"hash mismatch for {relative_path}")
	return errors


def check() -> None:
	errors = evidence_errors()
	for path, expected in expected_files().items():
		if not path.is_file():
			errors.append(f"missing {path.relative_to(ROOT)}")
		elif path.read_bytes() != expected.encode("utf-8"):
			errors.append(f"stale {path.relative_to(ROOT)}")
	errors += [f"obsolete {path.relative_to(ROOT)} still exists" for path in OBSOLETE_PATHS if path.exists()]
	if errors:
		raise SystemExit("\n".join(errors))


def write(replace: bool) -> None:
	if errors := evidence_errors():
		raise SystemExit("\n".join(errors))
	for path in AUTHOR_READY_PATHS:
		if path.exists():
			raise SystemExit(f"refusing to write a partial record beside {path.relative_to(ROOT)}")
	files = expected_files()
	for path in (DEFINITION_PATH, PROTOTYPE_PATH):
		if path.exists() and path.read_bytes() != files[path].encode("utf-8") and not replace:
			raise SystemExit(f"refusing to overwrite {path.relative_to(ROOT)} without --replace")
	for path, text in files.items():
		path.parent.mkdir(parents=True, exist_ok=True)
		if path.suffix == ".json":
			write_json(path, json.loads(text))
		else:
			write_text(path, text)


def main() -> None:
	parser = argparse.ArgumentParser(description="Build the curated Star Wars Episode I machine definition")
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--write", action="store_true")
	mode.add_argument("--check", action="store_true")
	parser.add_argument("--replace", action="store_true", help="allow --write to change the existing definition")
	args = parser.parse_args()
	if args.write:
		write(args.replace)
	else:
		check()


if __name__ == "__main__":
	main()

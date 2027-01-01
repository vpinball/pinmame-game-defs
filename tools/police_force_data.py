"""Deterministic curation data of Williams Police Force (1989, System 11B, model 573).

The tables are transcriptions of the manual that the excerpts under ``evidence/excerpts/williams.police-force.1989/`` quote in full,
and ``ROM_*`` are the names the L-4 ROM displays in its own service tests, where the runtime evidence checks each of them.
``system11_record`` builds the definition from this module, ``system11_spatial`` the positions and
``system11_service_evidence`` the runtime evidence.

Police Force is ``INITGAME(polic, GEN_S11B, dispPolic, 12, FLIP_SWNO(58,57), S11_LOWALPHA|S11_DISPINV, S11_MUXSW2)``: the A/C select
relay is solenoid 12, its state is copied into switch 2, and the cabinet flipper buttons into the lane-change switches 58 and 57.
"""

from __future__ import annotations

from urllib.parse import quote

SLUG = "police-force"
MACHINE_ID = "williams.police-force.1989"
MACHINE = {"name": "Police Force", "manufacturer": "Williams", "year": 1989, "model_number": "573", "ipdb_id": 1841, "opdb_id": "G4d8d-MVKOR"}
GAME = "polic_l4"
HARDWARE_GENERATION = "0x100"
CPU_BOARD = "System 11B CPU board (D-11883-573)"
AUX_BOARD = "D-12247-566 Aux Power Driver Board"
KNOWLEDGE = "knowledge/williams/police-force-1989.md"
FLIP_SWNO = (58, 57)
FLIP_SWNO_TEXT = "FLIP_SWNO(58,57)"
MUXSW2 = True

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CATALOG = f"pinmame.catalog.{REVISION[:12]}"
CORE = f"pinmame.core.{REVISION[:12]}"
MANUAL = "manual.williams.police-force.1989"
AMENDMENT = "manual.williams.police-force.1989.amendment"
BULLETIN = "bulletin.williams.ss61"
IPDB = "ipdb.1841"
CARD = "instruction-card.williams.16-573-1"
FLYER = "flyer.williams.police-force"
RUNTIME_SOURCE = "runtime.police-force.l4-service-and-mechanisms"
SCRIPT = "vpx-script.police-force.vpw-1-0"
TABLE = "vpx-table.police-force.vpw-1-0"
EXTRACTION = "vpx-extraction.police-force.vpw-1-0"
PHOTOS = "photographs.police-force.owners"

ROM_ARCHIVE_SHA256 = {
	"polic_l2": "ceabe906f02174a3237ceb844f77dd0cd8b5a951a1122696c5b6bc8b2599ca3c",
	"polic_l3": "3803e2609b3acf4efa7e77f5a023eb4cedf156389ba2c16f1a9227761c2fbf00",
	"polic_l4": "a36637d1b8b6f4f3d8004ed5d14e88883d7dc2470fcd50142d98494feae28f9d",
	"polic_lx5": "d96b9515073d5d826160e77d59663bfdcdce99683659b396d249bc1b74ea1ad4",
	"polic_lx5pi": "bc050e37ba80d2baeb1d31aaee87b9c7f871b6468149658463df7bc818634081",
}

# ---------------------------------------------------------------- what the ROM displays

ROM_SWITCH_NAMES = {
	**dict.fromkeys((13, 16, 28, 29, 30, 33, 39, 40, 42, 43, 44, 47, 48, 53, 59), "NOT USED"), 1: "PLUMB TILT", 2: "A/C RELAY C-SIDE", 3: "CREDIT BUTTON", 4: "RIGHT COIN SW.", 5: "CENTER COIN SW.",
	6: "LEFT COIN SW.", 7: "SLAM TILT", 8: "HI. SCORE RESET", 9: "PLAYFIELD TILT", 10: "OUTHOLE", 11: "TROUGH 1 BALL", 12: "TROUGH 2 BALLS", 14: "SHOOTER LANE", 15: "TOP RIGHT EJECT",
	17: "L. 3BANK (TOP)", 18: "L. 3BANK (MIDDLE)", 19: "L. 3BANK (BOTTOM)", 20: "R. DROP (TOP)", 21: "R. DROP (MIDDLE)", 22: "R. DROP (BOTTOM)", 23: "BOT. RIGHT EJECT", 24: "TOP LEFT EJECT",
	25: "M. DROP (TOP)", 26: "M. DROP (MIDDLE)", 27: "M. DROP (BOTTOM)", 31: "CAR UP", 32: "CAR DOWN", 34: "ENTER R. RAMP", 35: "TOP LEFT TARGET", 36: "DIVERTER IN", 37: "R. RAMP TO CAR",
	38: "R. RAMP TO WIRE", 41: "SKILL SWITCH", 45: "ENTER M. RAMP", 46: "M. RAMP SCORE", 49: "RIGHT OUTLANE", 50: "LEFT OUTLANE", 51: "LEFT RETURN", 52: "RIGHT RETURN", 54: "G", 55: "U", 56: "N",
	57: "RIGHT FLIPPER", 58: "LEFT FLIPPER", 60: "LEFT JET", 61: "RIGHT JET", 62: "BOTTOM JET", 63: "LEFT SLING", 64: "RIGHT SLING",
}
ROM_LAMP_NAMES = {
	1: "INSERT HOTSCORE", 2: "INSERT EX. BALL", 3: "I. 5 FREE GAMES", 4: "I. MULTIBALL", 5: "I. SPOT P.O.L.I.C.E.", 6: "SPOT POLICE", 7: "LOCK 1", 8: "LOCK 2", 9: "2X", 10: "3X", 11: "4X", 12: "5X", 13: "6X",
	14: "SPECIAL", 15: "HOTSHEET", 16: "HANCUFF BONUS", 17: "P", 18: "O", 19: "L", 20: "I", 21: "C", 22: "E", 23: "TOP EXTRA BALL", 24: "SHOOT AGAIN", 25: "M. RAMP 10K", 26: "M. RAMP 20K", 27: "M. RAMP 50K",
	28: "M. RAMP 75K", 29: "M. RAMP 100K", 30: "M. RAMP 150K", 31: "UNLIMITED MIL.", 32: "TOP COP", 33: "SHARK", 34: "CROC", 35: "DRUG RAT", 36: "WEASEL", 37: "SHARK IN JAIL", 38: "CROC IN JAIL",
	39: "DRUG RAT IN JAIL", 40: "WEASEL IN JAIL", 41: "JACKPOT", 42: "SKILL 10K", 43: "SKILL 25K", 44: "SKILL 50K", 45: "SKILL 75K", 46: "SKILL 100K", 47: "CAR HEADLIGHT", 48: "CAR HEADLIGHT", 49: "RIGHT OUTLANE",
	50: "LEFT OUTLANE", 51: "LEFT RETURN", 52: "RIGHT RETURN", 53: "TAKE HIGHEST", 54: "G", 55: "U", 56: "N", 57: "L. 3BANK (TOP)", 58: "L. 3BANK (MIDDLE)", 59: "L. 3BANK (BOTTOM)", 60: "INSERT SCOPE",
	61: "INSERT L. JACKPOT", 62: "INSERT R. JACKPOT", 63: "INSERT L. DOME", 64: "INSERT R. DOME",
}
# step: (A side, C side); the C name belongs to the public address step + 24
ROM_COIL_NAMES = {
	1: ("OUTHOLE", "2F.L. SHARK"), 2: ("TOP LEFT EJECT", "2F.L. CROC"), 3: ("DIVERTER", "2F.L. RAT"), 4: ("R. DROP TARGET", "2F.L. WEASEL"), 5: ("BOT. RIGHT EJECT", "4F.L.JACKPOT/SCOPE"),
	6: ("M. DROP TARGET", "1F.L. MILLION"), 7: ("KNOCKER", "2F.L. I L. DOME"), 8: ("TOP RIGHT EJECT", "2F.L. I R. DOME"), 9: ("2F.L. TAKE HIGHEST",), 10: ("PLAYFIELD G.I.",), 11: ("BACKBOX G.I.",),
	12: ("A/C SELECT",), 13: ("1F.L. SKILL",), 14: ("2F.L. TOP COP",), 15: ("CAR ON/OFF",), 16: ("CAR UP/DOWN",), 17: ("LEFT JET",), 18: ("LEFT SLING",), 19: ("RIGHT JET",), 20: ("RIGHT SLING",), 21: ("BOTTOM JET",),
	22: ("TROUGH",),
}
FLIPPER_COLUMN = {82: 57, 84: 58}

# ---------------------------------------------------------------- Switch-Matrix Table (PDF 105) and Switches list (PDF 76)

SWITCH_MATRIX = {
	**dict.fromkeys((13, 16, 28, 29, 30, 33, 39, 40, 42, 43, 44, 47, 48, 53, 59), ""), 1: "Plumb Bob Tilt", 2: "C Side Power A/C Relay", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute",
	6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 9: "Playfield Tilt", 10: "Outhole", 11: "Ball Trough #1 (R)", 12: "Ball Trough #2 (L)", 14: "Ball Shooter", 15: "Top Right Eject",
	17: "L 3-Bank Stndup Tgt (upr)", 18: "L 3-Bank Stndup Tgt (mid)", 19: "L 3-Bank Stndup Tgt (lwr)", 20: "R 3-Bank Dr Target (upr)", 21: "R 3-Bank Dr Target (mid)", 22: "R 3-Bank Dr Target (lwr)", 23: "BR Eject",
	24: "Top Left Eject", 25: "Mid 3-Bank Dr Target (upr)", 26: "Mid 3-Bank Dr Target (mid)", 27: "Mid 3-Bank Dr Target (lwr)", 31: "Car Up", 32: "Car Down", 34: "Enter Right Ramp", 35: "Top Left Tgt (Top Cop)",
	36: "Diverter In", 37: "R Ramp to Car", 38: "R Ramp to Wire", 41: "SkillSwitch (Spinner)", 45: "Enter Mdl Ramp", 46: "Mdl Ramp Score", 49: "Right Outlane", 50: "Left Outlane", 51: "Left Return Lane",
	52: "Right Return Lane", 54: "G", 55: "U", 56: "N", 57: "Flipper Right", 58: "Flipper Left", 60: "Left Jet Bumper", 61: "Right Jet Bumper", 62: "Lwr Jet Bumper", 63: "BL Kicker (\"sling\")",
	64: "BR Kicker (\"sling\")",
}
UNUSED_SWITCHES = frozenset(number for number, name in SWITCH_MATRIX.items() if not name)
_ROLLOVER = "5647-12073-19"
SWITCH_LIST = {
	**{number: ("Not Used", "") for number in UNUSED_SWITCHES}, 1: ("(See Figure 2)", "Plumb Bob Tilt"), 2: ("5580-09555-01", "C Side Power/A-C Relay"), 3: ("SW-1A-126", "Credit Button"), 4: ("27-1092", "R Coin Chute (USA)"),
	5: ("Not Used (USA)", "Center Coin Chute"), 6: ("27-1092", "L Coin Chute (USA)"), 7: ("27-1066", "Slam Tilt"), 8: ("27-1008", "High Score Reset*"), 9: ("B-8306-1", "Playfield Tilt"), 10: ("5647-12133-12", "Outhole"),
	11: ("5647-12073-08", "Ball Trough 1 (right)"), 12: ("5647-09957-00", "Ball Trough 2 (left)"), 14: ("5647-12073-04", "Ball Shooter Lane"), 15: ("5647-12133-11", "Top Right Eject"),
	17: ("B-11696-15", "Left Standup Target (top)"), 18: ("B-11696-15", "Left Standup Target (mdl)"), 19: ("B-11696-15", "Left Standup Target (lwr)"), 20: ("p/o C-12559", "Rt 3-Bank Dr Tgt (top)"),
	21: ("p/o C-12559", "Rt 3-Bank Dr Tgt (mdl)"), 22: ("p/o C-12559", "Rt 3-Bank Dr Tgt (lwr)"), 23: ("5647-12133-11", "Bottom Right Eject"), 24: ("5647-12133-11", "Top Left Eject"),
	25: ("p/o C-12559", "Mdl 3-Bank Dr Tgt (top)"), 26: ("p/o C-12559", "Mdl 3-Bank Dr Tgt (mdl)"), 27: ("p/o C-12559", "Mdl 3-Bank Dr Tgt (lwr)"), 31: ("5647-12133-12", "Car Up"), 32: ("5647-12133-12", "Car Down"),
	34: ("5647-12133-08", "Enter Right Ramp"), 35: ("B-11696-6", "Top Left Target (TOP COP)"), 36: ("5647-12073-06", "Diverter In"), 37: ("5647-12133-04", "Right Ramp to Car"), 38: ("5647-12073-21", "Right Ramp to Wire"),
	41: ("p/o C-12946", "Skill Switch (spinner)"), 45: ("5647-12133-08", "Enter Mdl Ramp"), 46: ("5647-12073-11", "Middle Ramp Score"), 49: (_ROLLOVER, "Right Outlane (drain)"), 50: (_ROLLOVER, "Left Outlane (drain)"),
	51: (_ROLLOVER, "Left Return Lane"), 52: (_ROLLOVER, "Right Return Lane"), 54: (_ROLLOVER, "G (in G-U-N)"), 55: (_ROLLOVER, "U (in G-U-N)"), 56: (_ROLLOVER, "N (in G-U-N)"), 57: ("", "R Flipper Lane Change**"),
	58: ("", "L Flipper Lane Change**"), 60: ("B-12030-2", "Left Jet Bumper"), 61: ("B-12030-2", "Right Jet Bumper"), 62: ("B-12030-2", "Lower Jet Bumper"), 63: ("", "BL Kicker***"), 64: ("", "BR Kicker***"),
}
OPTIONAL_SWITCHES = frozenset({5})
SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 2: "C-Side Power / A/C Relay", 3: "Credit Button", 4: "Right Coin Chute", 5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset", 9: "Playfield Tilt", 10: "Outhole",
	11: "Ball Trough 1 (Right)", 12: "Ball Trough 2 (Left)", 14: "Ball Shooter Lane", 15: "Top Right Eject", 17: "Left Standup Target (Upper)", 18: "Left Standup Target (Middle)", 19: "Left Standup Target (Lower)",
	20: "Right Drop Target (Upper)", 21: "Right Drop Target (Middle)", 22: "Right Drop Target (Lower)", 23: "Lower Right Eject", 24: "Top Left Eject", 25: "Middle Drop Target (Upper)", 26: "Middle Drop Target (Middle)",
	27: "Middle Drop Target (Lower)", 31: "Car Up", 32: "Car Down", 34: "Enter Right Ramp", 35: "Top Cop Target", 36: "Diverter In", 37: "Right Ramp to Car", 38: "Right Ramp to Wire", 41: "Skill Switch (Spinner)",
	45: "Enter Middle Ramp", 46: "Middle Ramp Score", 49: "Right Outlane", 50: "Left Outlane", 51: "Left Return Lane", 52: "Right Return Lane", 54: "Top Lane G (of GUN)", 55: "Top Lane U (of GUN)", 56: "Top Lane N (of GUN)",
	57: "Flipper Lane Change Right", 58: "Flipper Lane Change Left", 60: "Left Jet Bumper", 61: "Right Jet Bumper", 62: "Lower Jet Bumper", 63: "Left Kicker (Sling)", 64: "Right Kicker (Sling)",
}
SWITCH_TYPES = {1: "tilt", 2: "other", 3: "button", 7: "tilt", 8: "button", 9: "tilt", 41: "opto", 57: "opto", 58: "opto", **dict.fromkeys((20, 21, 22, 25, 26, 27), "opto")}
SWITCH_ROLES = {57: "cabinet.flipper", 58: "cabinet.flipper"}
SWITCH_ELSEWHERE = {2: "internal_nonvisual", 57: "cabinet_or_service", 58: "cabinet_or_service"}

_DROPS = (
	"One of the three opto switches on the C-12559 3-Bank Drop Target Opto Board, whose schematic (PDF 85) gives each target an output transistor: the matrix sees that transistor, not the beam. "
	"It reads 1 while the target is down."
)
SWITCH_NOTES = {
	2: (
		"policGameData sets S11_MUXSW2, so pinned SWITCH_UPDATE(s11) overwrites this switch with the state of solenoid 12 on every update: a recreation reads it and never drives it. It is a contact of the "
		"A/C select relay that closes when the relay feeds the C side; the C-Side Test shows \"C-SIDE\" while it follows the relay."
	),
	5: "A domestic game ships without a centre coin mechanism (the list prints \"Not Used (USA)\" as its part number), so the input is optional.",
	8: "The list's footnote: the part number is for the entire Diagnostic Switch Assembly, which includes the High Score Reset switch.",
	9: (
		"The manual's Game Operation: its first closure loses the ball in play, like the third closure of the plumb bob. It is a leaf tilt contact under the playfield near the front left corner, not a ball sensor, so it takes no "
		"playfield placement."
	),
	10: "With 10 held from power-up (run boot-outhole-l4) the ROM kicked the outhole about every 2 s.",
	11: "The switch of the trough's right-hand place, beside the shooter lane, where the next ball to be served lies. The retained table calls the kicker at this place sw12 and closes 12 there: it has the two trough switches the wrong way round.",
	12: "The switch of the trough's left-hand place. The retained table calls the kicker at this place sw11; see switch 11.",
	15: "In the gameplay run the ROM fired the eject (8) 0.83 s after this switch closed.",
	17: "The bullseye beside the Shark. Completing 17 to 19 in the gameplay run showed \"SHARK IN JAIL\".", 18: "See switch 17.", 19: "See switch 17.",
	20: _DROPS + " Dropping 20 to 22 in the gameplay run showed \"WEASEL IN JAIL\".", 21: _DROPS, 22: _DROPS, 25: _DROPS + " Dropping 25 to 27 in the gameplay run showed \"DRUG RAT IN JAIL\".", 26: _DROPS, 27: _DROPS,
	23: "In the gameplay run a ball here scored \"HANDCUFF BONUS\", and the ROM fired the eject (5) 1.61 s after the closure.",
	24: "A ball here arrests the Machine Gun Croc. In the gameplay run he was the fourth criminal: the display showed \"JACKPOT LIT 15 SEC\", and the ROM fired the eject (2) 2.90 s after the closure.",
	31: (
		"Closed while the police car stands at the rear (upper) end of its road. Its closure stopped the car motor (15) within 0.05 s in every run."
	),
	32: (
		"Closed while the police car stands at the front (lower) end of its road, where the ROM leaves it when no game is played. A switch plate under the left edge carries it. Opening it late makes the ROM doubt the motor: in the Car Test the "
		"ROM reversed the relay (16) for 0.65 s when this switch had not opened 0.5 s after the motor started."
	),
	34: "A wire gate across the entrance of the right ramp.", 35: "The bullseye to the left of the G-U-N lanes. Lit by P-O-L-I-C-E it scores TOP COP; unlit it scored 50,000 in the gameplay run.",
	36: (
		"Closed while the diverter on the right ramp points to the car (\"In\"), open while it points to the wire ramp (\"Out\"). The manual: at turn-on the diverter goes to In, and the second ball through 37 sends it Out. Each pulse of the "
		"coil (3) moves it to the other position; with this switch open from power-up the ROM pulsed 3 until it closed (run boot-diverter-out-l4)."
	),
	37: "On the branch of the right ramp that leads behind the City Jail sign to the police car. In the multi-ball run the first ball here was counted as Lock 1 and the second as Lock 2.",
	38: "On the wire ramp, the other branch of the right ramp. The manual calls it a \"lock switch\" when it lists what can cause Pinball Missing.",
	41: (
		"The opto of the spinning target B-12785 in the shooter lane's Firing Range (C-12946 opto switch, corrected by Service Bulletin SS61). In the gameplay run its first pulse moved the lit value from 10K (lamp 42) to 25K (lamp 43), which the ROM scored; two more pulses 1.6 s apart changed nothing."
	),
	45: "A wire gate across the entrance of the middle ramp.", 46: "A wire switch across the middle ramp on its way to the right return lane. In the gameplay run it scored the lit ramp value and showed \"RAMP BONUS\".",
	54: "In the gameplay run G, U and N together started the jackpot build-up: the display showed \"BLD. JACK\" and counted down from 9 seconds, and every target added 200 to the Jackpot.", 55: "See switch 54.", 56: "See switch 54.",
	57: "An optotransistor on the Backbox Interconnect Board (the list's footnote; 2U3 on the power wiring diagram) that follows the right flipper circuit.",
	58: "An optotransistor on the Backbox Interconnect Board (the list's footnote; 2U2 on the power wiring diagram) that follows the left flipper circuit.",
	63: (
		"The Switches list prints no part number and footnotes the paired kicker actuating switch (A-4834-H; B-8734-1), a separate contact without a matrix address. The retained script pulses 63 from its right slingshot and 64 from its left "
		"one, the wrong way round: the manual and the ROM's names put 63 at the bottom left."
	),
	64: "The Switches list prints no part number and footnotes the paired kicker actuating switch (A-4834-H; B-8734-1), a separate contact without a matrix address. See switch 63 for the retained script.",
}
SWITCH_SCRIPT = {
	1: "vpmNudge.TiltSwitch = swTilt (line 183), which S11.VBS defines as 1", 31: "the car timer closes 31 near the rear end of the road (line 488)", 32: "the car timer closes 32 near the front end and releases the locked balls there (lines 490-501)",
	36: "SolBallDiverter sets 36 to 0 and back to 1 on alternate pulses of 3 (lines 415-427)", 41: "sw41_Spin pulses 41 (line 872)", 60: "Bumper1_Hit pulses 60 (line 838)", 61: "Bumper2_Hit pulses 61 (line 839)",
	62: "Bumper3_Hit pulses 62 (line 840)", 63: "the right slingshot pulses 63 (line 1196)", 64: "the left slingshot pulses 64 (line 1224)", 15: "sw15_Hit closes 15 and SaucerTR opens it (lines 1138-1152)",
	23: "sw23_hit closes 23 and SaucerRight opens it (lines 1155-1169)", 24: "sw24_hit closes 24 and SaucerTL opens it (lines 1172-1186)", 37: "sw37_Hit pulses 37 (line 868)", 38: "sw38_Hit pulses 38 (line 869)",
	**{address: f"sw{address}_Hit and sw{address}_UnHit (lines 1086-1091)" for address in (10, 11, 12)},
	**{address: f"sw{address}_Hit and sw{address}_UnHit (lines 843-860)" for address in (14, 49, 50, 51, 52, 54, 55, 56)},
	**{address: f"sw{address}_Hit pulses {address} (lines 863-865)" for address in (34, 45, 46)},
	**{address: f"a hit on the target pulses {address} through STHit (lines 880-910)" for address in (17, 18, 19, 35)},
	**{address: f"DTHit {address} drops the target and closes {address} (lines 920-942)" for address in (20, 21, 22, 25, 26, 27)},
}
FLIPPER_KEYS = {
	"left": "The retained script passes the flipper keys to S11.VBS vpmKeyDown and vpmKeyUp (lines 805 and 828), which set Controller.Switch(swLLFlip) with swLLFlip = 84.",
	"right": "The retained script passes the flipper keys to S11.VBS vpmKeyDown and vpmKeyUp (lines 805 and 828), which set Controller.Switch(swLRFlip) with swLRFlip = 82.",
}
FLIPPER_BUTTON = "SW-10A-48"
FLIPPER_COILS = "FL 11630/50VDC"
FLIPPER_CALLBACKS = "The retained script binds SolCallback(sLRFlipper) and SolCallback(sLLFlipper) (lines 1254-1255)."
DIP_NOTE = " The manual's ROM and Jumper Table (PDF 2) prints W7 among the jumpers fitted for POLICE FORCE."
GAME_ON_NOTE = "In the gameplay run it rose 0.29 s after the Credit Button and fell at the third plumb-bob closure (1); the ROM also holds it during its diagnostic tests."

# ---------------------------------------------------------------- Lamp-Matrix Table (PDF 105) and Lamps list (PDF 79)

LAMP_MATRIX = {
	1: "Hot Sheet Hot Score", 2: "Hot Sheet Extra Ball", 3: "Hot Sheet 5 Free Games", 4: "Hot Sheet Multi-Ball", 5: "Hot Sheet Spot P-O-L-I-C-E", 6: "Spot Police", 7: "Lock 1", 8: "Lock 2", 9: "2X", 10: "3X", 11: "4X", 12: "5X",
	13: "6X", 14: "Special W/L", 15: "Hotsheet Bonus W/L", 16: "Adv. Handcuff Bonus", 17: "P", 18: "O", 19: "L", 20: "I", 21: "C", 22: "E", 23: "Top Extra Ball", 24: "Shoot Again", 25: "10k (Mdl Ramp)", 26: "20k (Mdl Ramp)",
	27: "50k (Mdl Ramp)", 28: "75k (Mdl Ramp)", 29: "100k (Mdl Ramp)", 30: "150k (Mdl Ramp)", 31: "Unlimited Million W/L", 32: "Top Cop Bonus", 33: "Shark", 34: "Croc", 35: "Drug Rat", 36: "Weasel", 37: "Shark In Jail",
	38: "Croc In Jail", 39: "Drug Rat In Jail", 40: "Weasel In Jail", 41: "Jackpot W/L", 42: "Skill 10K (Firing Range)", 43: "Skill 25K (Firing Range)", 44: "Skill 50K (Firing Range)", 45: "Skill 75K (Firing Range)",
	46: "Skill 100K (Firing Range)", 47: "Car Headlight", 48: "Car Headlight", 49: "Right Outlane", 50: "Left Outlane", 51: "Left Return", 52: "Right Return", 53: "Take Highest", 54: "G", 55: "U", 56: "N",
	57: "L 3-Bank Stndup Tgt (upr)", 58: "L 3-Bank Stndup Tgt (mdl)", 59: "L 3-Bank Stndup Tgt (lwr)", 60: "Scope (Backglass)", 61: "L Jackpot (Backglass)", 62: "R Jackpot (Backglass)", 63: "L Dome (Backglass)",
	64: "R Dome (Backglass)",
}
# where the Lamps list words an entry differently
LAMP_LIST = {
	1: "HOT SCORE (Hot Sheet -B'box)", 2: "EXTRA BALL (Hot Sheet -B'box)", 3: "5 Free Games (Hot Sheet -B'box)", 4: "Multi-ball (Hot Sheet -B'box)", 5: "Spot P-O-L-I-C-E (Hot Sheet -B'box)", 6: "SPOT POLICE W/L",
	7: "LOCK 1", 8: "LOCK 2", 14: "SPECIAL", 15: "HOT SHEET", 16: "ADV. HANDCUFF BONUS", 17: "P (in POLICE)", 18: "O (in POLICE)", 19: "L (in POLICE)", 20: "I (in POLICE)", 21: "C (in POLICE)", 22: "E (in POLICE)",
	23: "Top EXTRA BALL", 24: "SHOOT AGAIN", 25: "10K (Mdl Ramp)", 26: "20K (Mdl Ramp)", 27: "50K (Mdl Ramp)", 28: "75K (Mdl Ramp)", 29: "100K (Mdl Ramp)", 30: "150K (Mdl Ramp)", 31: "UNLIMITED MILLION W/L", 32: "TOP COP",
	37: "Loan Shark (in Jail)", 38: "Machine Gun Croc (in Jail)", 39: "Drug Rat (in Jail)", 40: "Diamond Weasel (in Jail)", 41: "JACKPOT", 49: "R Outlane", 50: "L Outlane", 51: "L Return Lane", 52: "R Return Lane",
	54: "G (in GUN)", 55: "U (in GUN)", 56: "N (in GUN)", 57: "L 3-bank Standup Target (top)", 58: "L 3-bank Standup Target (mdl)", 59: "L 3-bank Standup Target (lwr)", 60: "Scope", 61: "Left Jackpot", 62: "Right Jackpot",
	63: "Left Dome", 64: "Right Dome",
}
LAMP_LABELS = {
	1: "Hot Sheet Hot Score", 2: "Hot Sheet Extra Ball", 3: "Hot Sheet 5 Free Games", 4: "Hot Sheet Multi-Ball", 5: "Hot Sheet Spot POLICE", 6: "Spot POLICE When Lit", 7: "Lock 1", 8: "Lock 2", 9: "2X", 10: "3X", 11: "4X", 12: "5X", 13: "6X",
	14: "Special When Lit", 15: "Hot Sheet Bonus When Lit", 16: "Advance Handcuff Bonus", 17: "P (of POLICE)", 18: "O (of POLICE)", 19: "L (of POLICE)", 20: "I (of POLICE)", 21: "C (of POLICE)", 22: "E (of POLICE)", 23: "Top Extra Ball",
	24: "Shoot Again", 25: "Middle Ramp 10K", 26: "Middle Ramp 20K", 27: "Middle Ramp 50K", 28: "Middle Ramp 75K", 29: "Middle Ramp 100K", 30: "Middle Ramp 150K", 31: "Unlimited Million When Lit", 32: "Top Cop Bonus", 33: "Loan Shark",
	34: "Machine Gun Croc", 35: "Drug Rat", 36: "Diamond Weasel", 37: "Loan Shark in Jail", 38: "Machine Gun Croc in Jail", 39: "Drug Rat in Jail", 40: "Diamond Weasel in Jail", 41: "Jackpot When Lit", 42: "Firing Range 10K",
	43: "Firing Range 25K", 44: "Firing Range 50K", 45: "Firing Range 75K", 46: "Firing Range 100K", 47: "Car Headlight 1", 48: "Car Headlight 2", 49: "Right Outlane Arrow", 50: "Left Outlane Arrow", 51: "Left Return Lane Arrow", 52: "Right Return Lane Arrow",
	53: "Take Highest Score", 54: "G (of GUN)", 55: "U (of GUN)", 56: "N (of GUN)", 57: "Left Standup Target Arrow (Upper)", 58: "Left Standup Target Arrow (Middle)", 59: "Left Standup Target Arrow (Lower)", 60: "Scope (Backglass)",
	61: "Left Jackpot (Backglass)", 62: "Right Jackpot (Backglass)", 63: "Left Dome (Backbox)", 64: "Right Dome (Backbox)",
}
_LOCK = "A lock lamp flashes while its lock is open and stays lit once a ball is locked: in the multi-ball run lamp 8 began to flash after the first lock, when lamp 7 went steady."
_CRIMINAL = "Lit while the criminal is at large; his lamp in the City Jail ({jail}) takes over when he is arrested."
_JAIL = "One of four #555 bulbs on the C-12716 City Jail board behind the jail sign at the rear of the playfield, on the back panel assembly D-12822."
_RANGE = "One of five #555 bulbs on the C-12698 Firing Range board beside the spinner lane at the right; the lit one shows the skill value."
_CAR = (
	"One of the two circuits of the C-12678 Car LED Assembly of the police car (manual amendment, page 79A): {leds}, a yellow one at the front of the car and a red one on its roof. They travel with the car."
)
LAMP_NOTES = {
	**dict.fromkeys((1, 2, 3, 4, 5), "One of the five Hot Sheet awards on the backglass, lit in turn for the Left Eject's HOT SHEET BONUS."), 7: _LOCK, 8: _LOCK, 6: "In the multi-ball run it was lit from the start of Multi-Ball on, and each ball that went over the wire ramp (38) then spelled a letter of P-O-L-I-C-E.",
	28: "In the gameplay run the first shot of the ramp scored 50,000 and then flashed this lamp for the next.", 32: "P-O-L-I-C-E lights the top left bullseye for the Top Cop Bonus (instruction card).",
	33: _CRIMINAL.format(jail=37), 34: _CRIMINAL.format(jail=38) + " The socket is under the crocodile's mouth.", 35: _CRIMINAL.format(jail=39), 36: _CRIMINAL.format(jail=40), **dict.fromkeys((37, 38, 39, 40), _JAIL), **dict.fromkeys((42, 43, 44, 45, 46), _RANGE),
	47: _CAR.format(leds="LED4 and LED1"), 48: _CAR.format(leds="LED3 and LED2"), 53: "Under the police car picture on the right ramp, TAKE THE HIGHEST SCORE WHEN LIT: two right ramp shots in a row on the last ball add the highest score to the player's (instruction card).",
}
LAMP_QUANTITY = {47: 2, 48: 2}
BACKGLASS_LAMPS = frozenset({1, 2, 3, 4, 5, 60, 61, 62, 63, 64})
UNUSED_LAMPS: frozenset[int] = frozenset()

# ---------------------------------------------------------------- Solenoid Table (PDF 2), diagram (PDF 99) and Solenoids/Flashers list (PDF 75)


def _pair(number, a, a_wire, cpu, cpu_wire, load_a, driver, a_part, c, c_wire, load_c, c_part, c_quantity):
	return {
		f"{number:02d}A": {"name": a, "type": "Switched", "wire": a_wire, "cpu": cpu, "cpu_wire": "", "load": load_a, "driver": driver, "part": a_part},
		f"{number:02d}C": {"name": c, "type": "Switched", "wire": c_wire, "cpu": "", "cpu_wire": cpu_wire, "load": load_c, "driver": driver, "part": c_part, "quantity": c_quantity},
	}


def _single(number, name, kind, wire, cpu, load, driver, part, quantity=""):
	return {f"{number:02d}": {"name": name, "type": kind, "wire": wire, "cpu": cpu, "load": load, "driver": driver, "part": part, "quantity": quantity}}


_C, _S, _RELAY = "Controlled", "Special", "5580-09555-01"
SOLENOID_TABLE = {
	**_pair(1, "Outhole Kicker", "Vio-Brn", "1P11-1", "Gry-Brn", "5J1-9:5J4-9", "Q33", "AE-23-800", "Shark Flashers", "Blk-Brn", "5J5-9", "#906/#89 flashlamps", "1p,1i"),
	**_pair(2, "Top Left Eject", "Vio-Red", "1P11-3", "Gry-Red", "5J1-7:5J4-8", "Q25", "AE-23-800", "Croc Flashers", "Blk-Red", "5J5-8", "#906/#89 flashlamps", "1p,1i"),
	**_pair(3, "Ball Diverter", "Vio-Orn", "1P11-4", "Gry-Orn", "5J1-6:5J4-7", "Q32", "AE-26-1200", "Rat Flashers", "Blk-Orn", "5J5-7", "#906/#89 flashlamps", "1p,1i"),
	**_pair(4, "Right 3-Bank Drop Tgt Reset", "Vio-Yel", "1P11-5", "Gry-Yel", "5J1-5:5J4-6", "Q24", "AE-26-1200", "Weasel Flashers", "Blk-Yel", "5J5-5", "#906/#89 flashlamps", "1p,1i"),
	**_pair(5, "Lwr Right Eject", "Vio-Grn", "1P11-6", "Gry-Grn", "5J1-4:5J4-5", "Q31", "AE-23-800", "Jackpot/Scope Flashers", "Blk-Grn", "5J5-4", "#906/#89 flashlamps", "1p,2i"),
	**_pair(6, "Mdl 3-Bank Drop Tgt Reset", "Vio-Blu", "1P11-7", "Gry-Blu", "5J1-3:5J4-4", "Q23", "AE-26-1200", "Million Flasher", "Blk-Blu", "5J5-3", "#906 flashlamp", "1p"),
	**_pair(7, "Knocker", "Vio-Blk", "1P11-8", "Gry-Vio", "5J1-2:5J4-2", "Q30", "AE-23-800", "L Dome Flashers", "Blk-Vio", "5J5-2", "#906 flashlamps", "2d"),
	**_pair(8, "Top Right Eject", "Vio-Gry", "1P11-9", "Gry-Blk", "5J1-1:5J4-1", "Q22", "AE-23-800", "R Dome Flashers", "Blk-Gry", "5J5-1", "#906 flashlamps", "2d"),
	**_single(9, "Take Highest Flashers", _C, "Brn-Blk", "1P12-1", "5J2-9:5J6-9:2J4-3", "Q17", "#89 flashlamps", "1p,1i"),
	**_single(10, "Playfield Gnl Illum Relay", _C, "Brn-Red", "1P12-2", "5J2-8:5J6-8:2J4-5", "Q9", _RELAY),
	**_single(11, "Backbox Gnl Illum Relay", _C, "Brn-Orn", "1P12-4", "5J2-6:5J6-7:2J4-6", "Q16", _RELAY),
	**_single(12, "A/C Select Relay", _C, "Brn-Yel", "1P12-5", "5J2-5", "Q8", _RELAY),
	**_single(13, "Skill Flasher", _C, "Brn-Grn", "1P12-6", "5J2-4:5J6-5", "Q15", "#906 flashlamp", "1p"),
	**_single(14, "Top Cop Flashers", _C, "Brn-Blu", "1P12-7", "5J2-4:5J6-3", "Q7", "#906 flashlamps", "2p"),
	**_single(15, "Car On/Off Motor", _C, "Brn-Vio", "1P12-8", "5J2-2:5J6-2", "Q14", "14-7953"),
	**_single(16, "Car Up/Down Relay", _C, "Brn-Gry", "1P12-9", "5J2-1:5J6-1", "Q6", _RELAY),
	**_single(17, "Left Jet Bumper", f"{_S} #1", "Blu-Brn", "1P19-7", "5J3-7:5J7-7", "Q75", "AE-23-800"),
	**_single(18, "Left Kicker (\"sling\")", f"{_S} #2", "Blu-Red", "1P19-4", "5J3-6:5J7-6", "Q71", "AE-26-1500"),
	**_single(19, "Right Jet Bumper", f"{_S} #3", "Blu-Orn", "1P19-3", "5J3-3:5J7-3", "Q73", "AE-23-800"),
	**_single(20, "Right Kicker (\"sling\")", f"{_S} #4", "Blu-Yel", "1P19-6", "5J3-4:5J7-5", "Q69", "AE-26-1500"),
	**_single(21, "Lower Jet Bumper", f"{_S} #5", "Blu-Grn", "1P19-8", "5J3-2:5J7-2", "Q77", "AE-23-800"),
	**_single(22, "Ball Release (Shtr Lane Feeder)", f"{_S} #6", "Blu-Blk", "1P19-9", "5J3-1:5J7-1", "Q79", "AE-23-800"),
}
# row: (part number, description)
SOLENOID_LIST = {
	"01A": ("AE-23-800", "Outhole Kicker"), "01C": ("#906/89 Flashlamps", "Shark Flashers"), "02A": ("AE-23-800", "Top Left Eject"), "02C": ("#906/89 Flashlamps", "Croc Flashers"), "03A": ("AE-26-1200", "Ball Diverter"),
	"03C": ("#906/89 Flashlamps", "Rat Flashers"), "04A": ("AE-26-1200", "Rt 3-Bank Drop Target Reset"), "04C": ("#906/89 Flashlamps", "Weasel Flashers"), "05A": ("AE-23-800", "Lower Right Eject"),
	"05C": ("#906/89 Flashlamps", "Jackpot/Scope Flashers"), "06A": ("AE-26-1200", "Mdl 3-Bank Drop Target Reset"), "06C": ("#906 Flashlamp", "Million Flasher"), "07A": ("AE-23-800", "Knocker"), "07C": ("#906 Flashlamps", "Left Dome Flashers"),
	"08A": ("AE-23-800", "Top Right Eject"), "08C": ("#906 Flashlamps", "Right Dome Flashers"), "09": ("#89 Flashlamps", "Take Highest Flashers"), "10": (_RELAY, "Playfield Gen Illumin Relay*"), "11": (_RELAY, "Backbox Gen Illumin Relay*"),
	"12": (_RELAY, "Solenoid A/C Select Relay**"), "13": ("#906 Flashlamp", "Skill (Firing Range)Flasher"), "14": ("#906 Flashlamps", "Top Cop Flashers"), "15": ("14-7953", "Car On - Off Motor"), "16": (_RELAY, "Car Up - Down Relay*"),
	"17": ("AE-23-800", "Left Jet Bumper"), "18": ("AE-26-1500", "Left Kicker (\"Sling\")"), "19": ("AE-23-800", "Right Jet Bumper"), "20": ("AE-26-1500", "Right Kicker (\"Sling\")"), "21": ("AE-23-800", "Lower Jet Bumper"),
	"22": ("AE-23-800", "Ball Shooter Lane Feeder"),
}
SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Top Left Eject", 3: "Ball Diverter", 4: "Right 3-Bank Drop Target Reset", 5: "Lower Right Eject", 6: "Middle 3-Bank Drop Target Reset", 7: "Knocker", 8: "Top Right Eject", 9: "Take Highest Flashers",
	10: "Playfield G.I. Relay", 11: "Backbox G.I. Relay", 12: "Solenoid A/C Select Relay", 13: "Skill Flasher", 14: "Top Cop Flashers", 15: "Car On/Off Motor", 16: "Car Up/Down Relay", 17: "Left Jet Bumper", 18: "Left Kicker (Sling)",
	19: "Right Jet Bumper", 20: "Right Kicker (Sling)", 21: "Lower Jet Bumper", 22: "Ball Shooter Lane Feeder", 25: "Shark Flashers", 26: "Croc Flashers", 27: "Rat Flashers", 28: "Weasel Flashers", 29: "Jackpot and Scope Flashers",
	30: "Million Flasher", 31: "Left Dome Flashers", 32: "Right Dome Flashers",
}
SOLENOID_KIND = {
	**dict.fromkeys((*range(1, 9), 17, 18, 19, 20, 21, 22), "coil"), **dict.fromkeys((9, 13, 14, *range(25, 33)), "flasher"), 10: "gi", 11: "gi", 12: "relay", 15: "motor", 16: "relay",
}
UNUSED_SOLENOIDS: dict[int, str] = {}
# address: (bulbs on the insert board, bulbs on the playfield, bulbs in the domes of the backbox)
FLASHLAMPS = {9: (1, 1), 13: (0, 1), 14: (0, 2), **dict.fromkeys((25, 26, 27, 28), (1, 1)), 29: (2, 2), 30: (0, 1), 31: (0, 0, 2), 32: (0, 0, 2)}
SOLENOID_ELSEWHERE = frozenset({7, 11, 31, 32})
SOLENOID_ROLES = {7: ["cabinet.knocker"], 10: ["gi.playfield"], 11: ["cabinet.insert-panel"], 31: ["cabinet.topper"], 32: ["cabinet.topper"]}
_GI = (
	"The relay, on a C-11998-1 relay board {place}, switches the general illumination {what}; energized means G.I. off. Pinned PinMAME types the output as a reverse-acting #44 6.3 V AC bulb, so its modulated level is the brightness of "
	"the lamps. "
)
_RESET = (
	"One pulse raises all three targets of the bank ({bank}). In the gameplay run it fired about 0.6 s after the third target fell and once more about 0.8 s later. With the bank held down from power-up it did not fire."
)
_DROP_DOME = "The playfield bulb is in the red dome above {place}."
SOLENOID_NOTES = {
	1: "In the gameplay run the ROM fired it 0.49 s after the ball closed the outhole switch (10); with 10 held from power-up it repeated about every 2 s.",
	2: "In the gameplay run it fired 2.90 s after the ball closed 24, once the display had announced JACKPOT LIT; with 24 held from power-up it repeated every 1.4-1.6 s.",
	3: (
		"The coil of the C-12808 right ramp diverter. Each pulse moves a two-position cam to the other position, so the coil does not hold the diverter and switch 36 alone tells where it stands. In the multi-ball run the ROM pulsed it 0.19 s after the second ball passed 37, and in the diverter "
		"run it pulsed it at power-up until 36 closed. It gives up after five pulses (\"DIVERTER IN ERR.\")."
	),
	4: _RESET.format(bank="20-22"), 6: _RESET.format(bank="25-27"),
	5: "In the gameplay run it fired 1.61 s after the ball closed 23; with 23 held from power-up it repeated every 1.4-1.6 s. The box of 06A in the solenoid diagram (PDF 99) is misprinted \"Lwr Right Eject\".",
	7: "The knocker assembly is in the cabinet.",
	8: "In the gameplay run it fired 0.83 s after the ball closed 15; with 15 held from power-up it repeated every 1.4-1.6 s.",
	9: "The playfield bulb is under the right ramp, behind lamp 53.",
	10: _GI.format(place="under the playfield", what="of the playfield") + "The manual prints no bulb count.",
	11: _GI.format(place="on the insert board", what="behind the backglass") + "The coin door lamps are fed without a relay (2J10 of the power wiring diagram).",
	12: "The list's footnote puts it on the Aux Power Driver Board in the backbox. In the C-Side Test the ROM alternates it while the display shows \"SELECTED A-SIDE\" and \"SELECTED C-SIDE\"; the contact that reports it is switch 2.",
	13: "The bulb is under the insert with the marksman's muzzle flash at the right edge, beside the skill spinner. In the gameplay run it flashed after the spinner's pulses. The Solenoid Table prints 5J2-4 for both 13 and 14, one of which is a misprint.",
	14: "One bulb stands at the Top Cop target (35), the other lights the TOP COP insert beside lamp 32. The Solenoid Table prints 5J2-4 for both 13 and 14, one of which is a misprint.",
	15: (
		"It runs the belt motor of the police car (car motor bracket B-12806) while it is on; 16 chooses the direction. The ROM stops it on Car Up (31) or Car Down (32), within 0.05 s in every run, and gives up after 5.4 s when neither closes (run car-test-fixed-l4). The manual "
		"amendment adds the C-13094 EMI filter board (24 V AC) between relay and motor. The solenoid diagram misprints its driver as Q79."
	),
	16: (
		"On a C-11998-1 relay board under the playfield beside the car wires. Energized the car travels up (rearward), released it travels down. The Car Test showed \"CAR GOING UP\" with 16 on and \"CAR GOING DOWN\" with 16 off; the ROM sets it "
		"before it starts the motor and reverses it for about 0.65 s when the car has not left its end switch about 0.5 s after the start."
	),
	22: (
		"It feeds the ball on 11 from the trough to the shooter lane. In the gameplay run it fired 0.35 s after the Credit Button; with both balls back in the trough it repeated about every 1.95 s while switch 11 stayed closed."
	),
	25: _DROP_DOME.format(place="the plastic of the left lanes"), 26: "The playfield bulb is in the red dome near the top left eject.", 27: _DROP_DOME.format(place="the middle drop targets"), 28: "The playfield bulb is behind the right drop targets.",
	29: (
		"On the playfield one bulb lights the JACKPOT insert and one the rifle scope on the back panel plastic (SHOOT MAFIOSAURUS REX FOR JACKPOT, back panel assembly D-12822 with an A-12336-1 socket). The Solenoid Table counts only \"1p,2i\"; the "
		"ROM's Coil Test counts four, and photographed wiring shows the orange and black-green pair of this circuit running to the back panel."
	),
	30: "The bulb lights the UNLIMITED MILLION insert below the middle ramp.",
	31: "It is the left (POLICE) dome of the light bar on top of the backbox, where lamp 63 is too.", 32: "It is the right (FORCE) dome of the light bar on top of the backbox, where lamp 64 is too.",
}
SOLENOID_SCRIPT = {
	1: "SolCallback(1) = \"SolTrough\" (lines 308 and 1108)", 2: "SolCallback(2) = \"SaucerTL\"", 3: "SolCallback(3) = \"SolBallDiverter\", which moves the diverter and switch 36 on every pulse (lines 415-428)", 4: "SolCallback(4) = \"dtRightBank\"",
	5: "SolCallback(5) = \"SaucerRight\"", 6: "SolCallback(6) = \"dtLeftBank\"", 7: "SolCallback(7) = \"SolKnocker\"", 8: "SolCallback(8) = \"SaucerTR\"", 9: "SolModCallback(9) = \"FlashMod109\"", 10: "SolModCallback(10) = \"SolModGIBlink\"",
	11: "SolCallback(11) = \"SolBGGIBlink\"", 13: "SolModCallback(13) = \"FlashMod113\"", 14: "SolModCallback(14) = \"FlashMod114\"",
	15: "SolCallback(15) = \"SolCar\", a car that turns round at each end stop; its callback for 16 is commented out (lines 319-320 and 451-523)", 22: "SolCallback(22) = \"SolRelease\", which kicks the ball out of its sw12 kicker (line 1115)",
	**{address: f"SolModCallback({address}) = \"FlashMod{address + 100}\"" for address in range(25, 33)},
}
SPECIAL_RESPONSES = {60: 17, 61: 19, 62: 21, 63: 18, 64: 20}
ATTRACT_OUTPUTS = ()

# ---------------------------------------------------------------- displays, aliases, drivers

DISPLAYS = (
	(0, 20, "jackpot", "Eight-digit jackpot display", 8),
	(1, 0, "alphanumeric", "Sixteen-character alphanumeric display", 16),
	(2, 20, "numeric", "Sixteen-digit numeric display", 16),
)
_NUMBERED = [*range(1, 9), 10, 11, 12, 14, 15, *range(17, 28), 31, 32, *range(34, 39), 41, 45, 46, 49, 50, 51, 52, 54, 55, 56, 57, *range(60, 65), *range(81, 85)]
LEGACY_ALIASES = {
	"switch": {
		**{address: () for address in _NUMBERED}, -7: ("s_advance",), -6: ("s_up_down",), -5: ("s_cpu_diagnostics",), -4: ("s_sound_diagnostics",), 1: ("s_tilt",), 2: ("s_ball_roll_tilt",), 3: ("s_start_button",),
		4: ("s_coin_3",), 5: ("s_coin_2",), 6: ("s_coin_1",), 7: ("s_slam_tilt",), 8: ("s_high_score_reset",), 81: ("s_flipper_upper_right",), 82: ("s_flipper_lower_right",), 83: ("s_flipper_upper_left",),
		84: ("s_flipper_lower_left",),
	},
	"solenoid": {
		**{address: () for address in (*range(1, 12), 13, 14, 15, 22, *range(25, 33))}, 23: ("c_game_on",), 34: ("c_flipper_upper_right",), 36: ("c_flipper_upper_left",), 46: ("c_flipper_lower_right",), 48: ("c_flipper_lower_left",),
	},
	"lamp": {},
}
_TESTED = "Its Coil Test, Single Lamps and Switch Levels tests name every address like the L-4 ROM's, and every step of the scripted game fires the same coils, motor and relays (runtime evidence)."
_LATER = (
	"Its service tests list the same addresses, but give three lamps (2 \"INSERT INLANE\", 41 \"DOUBLECROSS\", 53 \"JACKPOT MAXD\"), coil 5 (\"BO RIGHT EJECT\", C side \"4F.L.JACKPOT/SCOPE\") and switch 23 other names, and call the vacant "
	"switch positions 28 and 29 \"JACKPOT\" and \"READY\". The manual has no switch at 28 or 29, and every step of the scripted game fires the same coils, motor and relays as on the L-4 ROM (runtime evidence)."
)
DRIVERS = {
	"polic_l4": (
		"Production L-4 game ROMs (pfrc_u26.l4, pfrc_u27.l4) of October 1989 and the retained script's cGameName. All drivers use the same policGameData and the same U21, U22, U4 and U19 sound ROMs. Every mechanism run was made on this ROM."
	),
	"polic_l3": "Production L-3 game ROMs of September 1989: the L-4 U26 with another U27 (pfrc_u27.lx3), on the same game data and sound ROMs. " + _TESTED,
	"polic_l2": "Production L-2 game ROMs of August 1989 with their own U26 and U27, on the same game data and sound ROMs. " + _TESTED,
	"polic_g4": "German G-4 game ROMs: the L-4 U26 with another U27 (pfrc_u27.lg4), on the same game data and sound ROMs. No archive of it was available, so it was not run.",
	"polic_lx5": "A later modification of the game ROMs (LX-5a, December 2025) for the same boards, on the same game data and sound ROMs. " + _LATER,
	"polic_lx5pi": "A later modification of the game ROMs (LX-5pi, March 2026) for the same boards, on the same game data and sound ROMs. " + _LATER,
}

# ---------------------------------------------------------------- mechanisms

_R = (MANUAL, RUNTIME_SOURCE, SCRIPT, CORE)
_CARD = (*_R, CARD)
MECHANISMS = (
	{"id": "trough", "label": "Outhole, two-ball trough and shooter lane feeder", "kind": "kicker", "actuators": [1, 22], "sensors": [10, 11, 12, 14], "refs": _R, "behavior": (
		"The game holds two balls and also plays with one. A drained ball rests on the outhole switch (10) until the Outhole Kicker (1) throws it into the trough, where the balls lie on 11 (right, next to be served) and 12 (left). The Ball "
		"Shooter Lane Feeder (22) puts the ball on 11 into the shooter lane, where it closes 14 until it is plunged, and the ball on 12 rolls down to 11. With no ball in the trough at power-up the ROM searches once with 4, 6, 1, 2, 8 and 5 and "
		"shows \"PINBALL MISSING\"; balls locked in the police car count as present."
	)},
	{"id": "firing-range", "label": "Firing Range skill shot spinner", "kind": "other", "actuators": [], "sensors": [41], "assembly": "B-12785", "refs": (*_CARD, BULLETIN), "behavior": (
		"The plunged ball passes a hanging spinning target at the right, whose shaft turns an interrupter through the opto of switch 41. The sign beside the lane shows 10K, 25K, 50K, 75K with SPOT P-O-L-I-C-E, and 100K (lamps 42-46); the shot scores the lit value. "
		"In the gameplay run the first pulse moved it from 10K to 25K and scored 25,000, and the Skill Flasher (13) flashed."
	)},
	{"id": "ramp-diverter", "label": "Right ramp diverter", "kind": "other", "actuators": [3], "sensors": [34, 36, 37, 38], "assembly": "C-12808", "refs": _R, "behavior": (
		"A ball up the right ramp passes the gate 34 and reaches a flap at the rear right corner. In the In position (36 closed) it rolls left behind the City Jail sign over 37 to the police car; in the Out position (36 open) it drops onto the wire "
		"ramp, passes 38 and returns to the left return lane. The coil (3) pulls a plunger that turns a cam by one of its two positions per pulse, with a spring to return the plunger. At power-up and for a new game the ROM puts it "
		"In, and after the second lock Out. When five pulses do not reach the wanted state it reports \"DIVERTER IN ERR.\"."
	)},
	{"id": "police-car", "label": "Motorized police car with two-ball lock", "kind": "motorized", "actuators": [15, 16], "sensors": [31, 32, 37], "assembly": "B-12805 with B-12806 and B-12803", "refs": (*_CARD, AMENDMENT), "behavior": (
		"A model police car runs on a belt along a road at the left edge, between Car Up (31) at the rear below the City Jail and Car Down (32) at the front. It carries up to two locked balls. The motor (15) pulls it while on, the relay (16) gives "
		"the direction: energized up, released down. The ROM's rest position is down. When a game starts the ROM drives the car up (it then waits at the jail), the first right ramp shot over 37 is Lock 1 and a second ball is served, and the "
		"second shot is Lock 2: the diverter goes Out, the ROM plays a light show of about 6 s, drives the car down, where it releases both balls for Multi-Ball, and about 2.4 s after its arrival drives it up again. The run of 1.2 s from end to end was "
		"the host's, not a measured one; the ROM allows about 5.4 s. The retained table releases the balls when its car reaches 32 and takes 3 s for the distance. With the car up at power-up (31 closed) and no answer to the motor the ROM marks the car faulty, pulses the diverter Out and does not lock balls, so a "
		"recreation should start with the car down. The car has two LED circuits (lamps 47 and 48)."
	)},
	{"id": "left-eject", "label": "Top left eject hole", "kind": "kicker", "actuators": [2], "sensors": [24], "refs": _CARD, "behavior": (
		"A ball in the hole at the top left closes 24, and 2 throws it out. The ball arrests the Machine Gun Croc (lamp 38). The right return lane lights the hole for the Hot Sheet Bonus (lamp 15), one of the five awards on the backglass (lamps 1-5); in the gameplay run lamp 15 was lit from the start of the ball, went out with this shot and came back with the right return lane (52)."
	)},
	{"id": "top-right-eject", "label": "Top right eject hole", "kind": "kicker", "actuators": [8], "sensors": [15], "refs": _R, "behavior": (
		"A ball in the hole at the upper right, under the right ramp, closes 15, and 8 throws it out, 0.83 s later in the gameplay run."
	)},
	{"id": "lower-right-eject", "label": "Lower right eject hole", "kind": "kicker", "actuators": [5], "sensors": [23], "refs": _CARD, "behavior": (
		"A ball in the hole at the right below the drop targets closes 23, scores the Handcuff Bonus and advances it, and 5 throws it out, 1.61 s later in the gameplay run."
	)},
	{"id": "right-drop-targets", "label": "Right three-bank drop targets (Weasel)", "kind": "drop_target_bank", "actuators": [4], "sensors": [20, 21, 22], "refs": _CARD, "behavior": (
		"Three drop targets with a C-12559 opto board that closes 20, 21 and 22 as they fall. All three down arrest the Diamond Weasel (lamp 40), and the ROM raises the bank with 4 about 0.6 s after the third target, twice."
	)},
	{"id": "middle-drop-targets", "label": "Middle three-bank drop targets (Drug Rat)", "kind": "drop_target_bank", "actuators": [6], "sensors": [25, 26, 27], "refs": _CARD, "behavior": (
		"Three drop targets with a C-12559 opto board that closes 25, 26 and 27 as they fall. All three down arrest the Drug Rat (lamp 39), and the ROM raises the bank with 6 about 0.6 s after the third target, twice."
	)},
	{"id": "left-standup-targets", "label": "Left three standup targets (Loan Shark)", "kind": "other", "actuators": [], "sensors": [17, 18, 19], "refs": _CARD, "behavior": (
		"Three standup targets, each with its lamp (57-59). All three hit arrest the Loan Shark (lamp 37)."
	)},
	{"id": "jet-bumpers", "label": "Three jet bumpers", "kind": "other", "actuators": [17, 19, 21], "sensors": [60, 61, 62], "refs": _R, "behavior": (
		"Left (17, switch 60), Right (19, switch 61) and Lower (21, switch 62) jet bumpers, special solenoids 1, 3 and 5 with AE-23-800 coils. The driver maps no special-solenoid switch, so in PinMAME the ROM fires each coil after reading its "
		"switch; the gameplay run showed each pair. Their caps are lit by the general illumination."
	)},
	{"id": "slingshots", "label": "Left and right kickers (slingshots)", "kind": "other", "actuators": [18, 20], "sensors": [63, 64], "refs": _R, "behavior": (
		"Left (18, scoring switch 63) and Right (20, scoring switch 64) kickers, special solenoids 2 and 4 with AE-26-1500 coils. Each has a second, actuating switch without a matrix address (the Switches list's footnote). In PinMAME the ROM "
		"fires each coil after reading its scoring switch, as the gameplay run showed."
	)},
	{"id": "flippers", "label": "Two flippers with lane change", "kind": "other", "actuators": [], "sensors": [57, 58], "refs": _R, "behavior": (
		"Two lower flippers with FL 11630/50VDC coils, fired from the cabinet buttons through the flipper circuit, so the manual prints no Sol. No. and PinMAME fabricates 45-48 from the buttons at public 82 and 84. Optotransistors on the Backbox "
		"Interconnect Board report each flipper circuit at 57 (right) and 58 (left); core_updateSw copies them from 82 and 84. They serve the lane change, and a held button shows the status report (apron)."
	)},
	{"id": "middle-ramp", "label": "Middle ramp (Unlimited Million)", "kind": "other", "actuators": [], "sensors": [45, 46], "refs": _CARD, "behavior": (
		"A clear ramp whose entrance lies left of the middle of the playfield, with the gate 45, runs around the jet bumpers and over 46, and returns the ball down the right side to the right return lane. Consecutive shots score and advance the value through 10K to 150K (lamps 25-30), then the "
		"ramp scores the Unlimited Million (lamp 31, flasher 30)."
	)},
	{"id": "lanes-and-top-cop", "label": "G-U-N lanes, Top Cop target, return lanes and outlanes", "kind": "other", "actuators": [], "sensors": [35, 49, 50, 51, 52, 54, 55, 56], "refs": _CARD, "behavior": (
		"The G-U-N rollover lanes (54-56) above the jet bumpers advance the bonus multiplier and start the timed Jackpot build-up. The Top Cop bullseye (35) beside them collects the Top Cop Bonus after P-O-L-I-C-E (lamps 17-22) is complete. Two "
		"return lanes (51, 52) and two outlanes (49, 50) have their lamps."
	)},
	{"id": "general-illumination", "label": "Playfield and backbox G.I. relays", "kind": "other", "actuators": [10, 11], "sensors": [], "assembly": "C-11998-1", "refs": _R, "behavior": (
		"Output 10 switches the playfield G.I. and output 11 the backbox G.I., each through its own relay; energized, they turn the lamps off. The ROM pulses them during effects."
	)},
	{"id": "ac-select", "label": "Solenoid A/C select relay", "kind": "other", "actuators": [12], "sensors": [2], "assembly": "D-12247-566", "refs": _R, "behavior": (
		"The relay on the Aux Power Driver Board switches the eight switched drivers between their A loads (released) and C loads (energized). A contact reports it to switch 2, which PinMAME writes itself. Pinned PinMAME publishes the C loads at 25-32."
	)},
	{"id": "knocker", "label": "Knocker", "kind": "other", "actuators": [7], "sensors": [], "refs": _R, "behavior": "The A-side load of pair 07 (AE-23-800), which sounds for a credit award."},
)

# ---------------------------------------------------------------- evidence

# the later modification words these entries differently
_LX5_NAMES = {
	"switch": {23: "BO RIGHT EJECT", 28: "JACKPOT", 29: "READY"}, "lamp": {2: "INSERT INLANE", 41: "DOUBLECROSS", 53: "JACKPOT MAXD"}, "coil": {5: ("BO RIGHT EJECT", "4F.L.JACKPOT/SCOPE")},
}
_SERVICE = ("coil-test", "single-lamps", "switch-levels", "gameplay")
RUNTIME = {
	"folder": "williams.police-force.1989/harness", "game": GAME, "prefix": "polic", "init": "nvram-init", "display_rows": 3, "commas": True, "low_byte_rows": (2,),
	"frames": "tools/seeds/williams/police-force-1989-display-frames.json", "manifest_sha256": "5e9fafa766f172c1c5a0e79c8f3343c6e8186da29a946e55fa0d31b103e27a88",
	"games": {
		"polic_l4": {"init": "init-l4", "evidence": "evidence/runtime/system-11/police-force-l4-service-and-mechanisms.json", "runs": (
			"coil-test-l4", "single-lamps-l4", "switch-levels-l4", "c-side-test-l4", "car-test-moving-l4", "car-test-fixed-l4", "gameplay-l4", "multi-ball-l4", "boot-baseline-l4", "boot-rest-l4", "boot-car-up-l4",
			"boot-diverter-out-l4", "boot-outhole-l4", "boot-shooter-l4", "boot-top-left-eject-l4", "boot-top-right-eject-l4", "boot-bottom-right-eject-l4", "boot-drops-right-l4", "boot-drops-middle-l4",
		)},
		**{f"polic_{version}": {
			"init": f"init-{version}", "evidence": f"evidence/runtime/system-11/police-force-{version}-service-tests.json", "runs": tuple(f"{name}-{version}" for name in _SERVICE),
			**({"names": _LX5_NAMES} if version.startswith("lx5") else {}),
		} for version in ("l2", "l3", "lx5", "lx5pi")},
	},
}
SPATIAL_SEED = "tools/seeds/williams/police-force-1989-spatial.json"
SPATIAL_SEED_SHA256 = "fd8c811e713c0d064d228f04b55e68deef7452408ca3b18e8c81c3d445f3dee7"

_MANUALS = "by-machine/williams.police-force.1989/ipdb-1841"
_OPERATIONS = "Williams_1989_Police_Force_Operations_Manual.pdf"
_AMENDMENT = "Williams_1989_Police_Force_Manual_Amendment.pdf"
_BULLETIN = "Williams_1989_Police_Force_Service_Bulletin_SS61_9_February_1990_corrections_for_spinning_target_assembly.pdf"
RETAINED_MANUALS = {
	f"{_MANUALS}/{_OPERATIONS}": "2115264c4444df602a4a63e48700bf6cea9ffb8ba1b4383ec20ea1c691b73592",
	f"{_MANUALS}/{_AMENDMENT}": "a87aed5cbd9513466097757e5497bb659d15fc55e6ab0fd21fbf779b21ac6c85",
	f"{_MANUALS}/{_BULLETIN}": "6b05e1f9627dc5d385c12e8b7d2b569eb605089be53597adedfccf8cc5082c5d",
	f"{_MANUALS}/ipdb-1841-page.html": "e51c11df4d3a4e037c27c2d12857fa581b91dad55557d6995ce478e5e8a1690b",
}
_READ = "curator, read from the rendered pages"
_COPIED = "curator, copied from the pinned source"
_SCRIPT_NAME = "Police Force (Williams 1989) VPW v1.0.vbs"
_TABLE_FOLDER = "williams/police-force-1989/vpw-1.0"
_ACQUIRED = "2027-01-01T13:57:00Z"
_NONE = {"license": "NOASSERTION", "rights": "NOASSERTION"}
_SCAN = "Williams Electronics Games, Inc.; scan hosted by the Internet Pinball Database"
SOURCES = (
	{
		"id": CATALOG, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": REVISION,
		"locator": "Pinned PinmameGetGames catalog records polic_l4 (root), polic_l2, polic_l3, polic_g4, polic_lx5 and polic_lx5pi (clones of polic_l4)", "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
	},
	{
		"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{REVISION}", "revision": REVISION,
		"locator": (
			"src/wpc/driver.c lines 2815-2820; src/wpc/s11games.c the Police Force block (lines 902-967); src/wpc/s11.c the special-solenoid loop, pia2a_r, setSSSol, updsol, pia0cb2_w, pia4a_r, the S11_MUXSW2 copy, output sizing and the polic_ "
			"output types (1051-1057); s11.h; gen.h lines 19-22; core.h; core.c core_updateSw and the display layouts (1423-1424, 1446-1447)"
		),
		"license": "BSD-3-Clause", "attribution": "PinMAME contributors",
		"excerpts": (("pinmame-contract", "driver.c 2815-2820; s11games.c 902-967; core.c 1423-1424 and 1446-1447; s11.c 371-372, 537-584, 611-616, 800-801, 1051-1057; s11.h 89-99 and 222-225; gen.h 19-22", _COPIED),),
	},
	{
		"id": MANUAL, "kind": "manual", "uri": f"https://www.ipdb.org/files/1841/{_OPERATIONS}", "original_filename": _OPERATIONS, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_OPERATIONS}"], "acquired_at": _ACQUIRED,
		"source_id": "ipdb.1841",
		"locator": (
			"IPDB machine 1841 (Williams Police Force, model 573; https://www.ipdb.org/machine.cgi?id=1841). The complete Operations Manual with schematics, image-only scans. The printed folio \"POLICE FORCE n\" is PDF page n + 6. PDF 2 Solenoid "
			"Table; 11-13 Game Operation; 24-26 adjustments 31-49; 36-43 tests and messages; 54-69 boards and assemblies; 75, 76 and 79 the Solenoids/Flashers, Switches and Lamps lists with their location drawings; 84 and 85 cabinet wiring and "
			f"3-bank opto board; 99 and 100 solenoid and power wiring diagrams; 105 the Switch-Matrix and Lamp-Matrix Tables. Retained at external:pinmame-manuals/{_MANUALS}/."
		),
		**_NONE, "attribution": _SCAN,
		"excerpts": (
			("switch-matrix", "PDF page 105, Switch-Matrix Table", _READ), ("lamp-matrix", "PDF page 105, Lamp-Matrix Table", _READ), ("solenoid-table", "PDF page 2, Solenoid Table and its notes", _READ),
			("parts-lists", "PDF pages 75, 76 and 79, Solenoids/Flashers, Switches and Lamps lists; pages 54, 55, 63-69 and 85, boards and assemblies", _READ),
			("operation-and-tests", "PDF pages 11-13, 24-26, 36-40, 42 and 43, Game Operation, adjustments 31-49, tests and messages", _READ),
			("power-and-solenoid-diagrams", "PDF pages 99 and 100, solenoid and power wiring diagrams", _READ),
		),
	},
	{
		"id": AMENDMENT, "kind": "manual", "uri": f"https://www.ipdb.org/files/1841/{_AMENDMENT}", "original_filename": _AMENDMENT, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_AMENDMENT}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.1841",
		"locator": f"IPDB machine 1841: manual amendment 16-573-101A, two pages: adjustments 2 and 39, pricing, the car motor's EMI filter board and the Car LED Assembly. Retained at external:pinmame-manuals/{_MANUALS}/.",
		**_NONE, "attribution": _SCAN, "excerpts": (("amendment", "Both pages", _READ),),
	},
	{
		"id": BULLETIN, "kind": "manual", "uri": f"https://www.ipdb.org/files/1841/{_BULLETIN}", "original_filename": _BULLETIN, "sha256": RETAINED_MANUALS[f"{_MANUALS}/{_BULLETIN}"], "acquired_at": _ACQUIRED, "source_id": "ipdb.1841",
		"locator": f"IPDB machine 1841: Service Bulletin SS61 of 9 February 1990, the corrected parts list of the spinning target assembly B-12785. Retained at external:pinmame-manuals/{_MANUALS}/.",
		**_NONE, "attribution": _SCAN, "excerpts": (("service-bulletin", "The corrected parts list", _READ),),
	},
	{
		"id": IPDB, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1841", "sha256": RETAINED_MANUALS[f"{_MANUALS}/ipdb-1841-page.html"], "acquired_at": _ACQUIRED,
		"locator": (
			"IPDB machine 1841: Police Force, Williams, August 1989, model number 573, Williams System 11B, 4,751 units; flippers (2), pop bumpers (3), ramps (2), kick-out holes (3), 2-ball Multi-Ball and a moving car; concept by Python Anghelo, "
			"design by Mark Ritchie and Barry Oursler, art by Python Anghelo and John Youssi, mechanics by Joe Joos Jr., Jack Skalon and Zofia Grabel, sound by Chris Granner, software by Bill Pfutzenreuter."
		),
		"license": "NOASSERTION", "attribution": "The Internet Pinball Database",
	},
	{
		"id": CARD, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1841", "sha256": "5635361775acf15c775abb2cce0ca9b7a11b4b57d35703fad5884c00d6781e30", "acquired_at": "2027-01-01T14:00:00Z",
		"locator": "IPDB machine 1841, image A5: the instruction card 16-573-1 on the apron. Retained at external:pinmame-review-artifacts/williams.police-force.1989/photos/ipdb/ipdb-1841-image-A5.jpg.",
		**_NONE, "attribution": "Williams Electronics Games, Inc.; picture hosted by the Internet Pinball Database", "excerpts": (("instruction-card", "The whole card", "curator, read from the picture"),),
	},
	{
		"id": FLYER, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1841", "sha256": "5162e09bed9b759fcb007f56460873066c8b21b521cd8050f4a4788bc766f6eb", "acquired_at": "2027-01-01T14:00:00Z",
		"locator": "IPDB machine 1841, flyer picture 2: the back of the Williams sales flyer. Retained at external:pinmame-review-artifacts/williams.police-force.1989/photos/ipdb/ipdb-1841-1841f2.jpg.",
		**_NONE, "attribution": "Williams Electronics Games, Inc.; picture hosted by the Internet Pinball Database", "excerpts": (("flyer", "The text of the flyer's back side", "curator, read from the picture"),),
	},
	{
		"id": RUNTIME_SOURCE, "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games']['polic_l4']['evidence']}", "revision": REVISION,
		"locator": (
			"Compact evidence recomputed by tools/system11_service_evidence.py from 19 LibPinMAME harness runs of polic_l4, each in a new state directory: the Coil Test, Single Lamps and Switch Levels tests, the C-Side Test, two Car Tests, a scripted "
			"game, a Multi-Ball run and eleven power-up probes. Raw runs under external:pinmame-review-artifacts/williams.police-force.1989/harness; every cited display frame is pinned in "
			"tools/seeds/williams/police-force-1989-display-frames.json."
		),
		"license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	},
	*({
		"id": f"runtime.police-force.{version}-service-tests", "kind": "runtime_scenario", "uri": f"internal:{RUNTIME['games'][f'polic_{version}']['evidence']}", "revision": REVISION,
		"locator": f"The Coil Test, Single Lamps and Switch Levels runs and the scripted game of polic_{version}, retained beside the L-4 runs.", "license": "NOASSERTION", "attribution": "pinmame-game-defs curation; ROM bytes and NVRAM excluded",
	} for version in ("l2", "l3", "lx5", "lx5pi")),
	{
		"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/{quote(_SCRIPT_NAME)}", "original_filename": _SCRIPT_NAME,
		"sha256": "98379aab6ac63beb5ad5c93185af05e948801ae9875d6360bc4431e2f9d2295a",
		"locator": (
			"The embedded script (5,229 lines) of the retained VPW table: cGameName \"Polic_L4\" (line 64), LoadVPM \"01550000\", \"S11.vbs\", 3.26 (line 86), vpmMapLights (194), the solenoid callbacks (308-349, 1254-1255), G.I. (357-363), "
			"the diverter (413-429), the police car (451-524), the switch handlers (838-942), the trough (1086-1121) and the eject holes (1138-1186). Runtime authority for the bindings in the excerpt."
		),
		**_NONE, "attribution": "VPin Workshop (VPW)", "excerpts": (("script-contract", "The lines named in the source's locator, with omissions marked", "curator, from the embedded script"),),
	},
	{
		"id": TABLE, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/{quote('Police Force (Williams 1989) VPW v1.0.vpx')}", "original_filename": "Police Force (Williams 1989) VPW v1.0.vpx",
		"sha256": "dc47fb78d9726b8404e07c2ec659397492d2f933f8bab10ce5e3d78f4898682f", "acquired_at": "2027-01-01T13:30:00Z",
		"locator": (
			"Retained copy of the VPW table v1.0, which runs polic_l4; playfield bounds 952 by 2103 units. One of its baked textures holds the picture of the playfield face with every hole and insert drawn in. Geometry authority for the objects that a measurement or a callout confirms."
		),
		**_NONE, "attribution": "VPin Workshop (VPW)",
	},
	{
		"id": EXTRACTION, "kind": "vpx_table", "uri": f"external:pinmame-vpx-sources/{_TABLE_FOLDER}/extracted-vpxtool", "sha256": "54cde3a2527fb6ea85b46d3daf8084f03889a477f04b9443b6a5137d879640e0", "acquired_at": "2027-01-01T13:30:00Z",
		"locator": "Canonical manifest of every sorted relative POSIX path, byte size and SHA-256 under extracted-vpxtool/: 2705 files, 583826599 bytes, produced with vpxtool v0.33.3 (tools/build_external_evidence_manifest.py, game polic_l4).",
		"license": "NOASSERTION", "attribution": "vpxtool extraction",
	},
	{
		"id": PHOTOS, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/police-force", "sha256": "3e628518185907261c70773878095260f0de39c83a4efb4eb20d316bc053eb98", "acquired_at": "2027-01-01T14:30:00Z",
		"locator": (
			"163 photographs from closed Pinside classified ads and from IPDB machine 1841: a stripped playfield from above (classified ad 90101), 16-megapixel pictures of the engineering test game with its underside, the underside of a second machine and views of "
			"assembled machines at an angle. Retained under external:pinmame-review-artifacts/williams.police-force.1989/photos/ with sources.json, which gives every picture's address and digest; the digest here is that folder's manifest. The readings lie "
			"beside them in placement-reads/."
		),
		**_NONE, "attribution": "Pinside members and IPDB contributors; each ad or image number is in sources.json",
		"excerpts": (("placement-method", "The photo register, the callout check, the cameras and what the undersides show", "curator, summarizing the spatial seed"),),
	},
)
EXCLUDED_OBJECTS = [
	"Trigger.sw38: 0.1 away from the wire ramp switch that the photographs locate",
	"Light.f129a: the scope's flasher, 0.06 away from the rifle scope on the back panel",
	"Kickers sw11 and sw12: the table has the two trough switches the wrong way round",
	"Holes at (0.774, 0.311), (0.463, 0.390), (0.121, 0.554), (0.064, 0.559), (0.889, 0.404) and (0.818, 0.347): none of them carries a general illumination socket",
	"Lights and bulb meshes of the table's G.I. and insert layers that only carry glow or light maps",
]
# excerpt name: SHA-256 of evidence/excerpts/williams.police-force.1989/<name>.md
EXCERPTS = {
	"amendment": "4ee37c105d0c2c493788255d9100043e2f213a8677daf76bd57991ebc4945eed",
	"flyer": "4522f45b1b9739c718172703878e9304441a3a9abb56fafe62021b959b3c80a6",
	"instruction-card": "57b1ed0680379ba962daec2b357f266aee224eb48b7a713a4897d7699b894b76",
	"lamp-matrix": "9e1bd4611555961fa5a975c6f1c507d053465a2b498f8462b5fbf032459201a3",
	"operation-and-tests": "9a82ca9e0d6c93397c3189791465a0d6dd0dd39c34a42d28c3e6d574bb59008f",
	"parts-lists": "5269d0a14b95c65eb69692cecbfcff785d1819fb739428b9c6d43cdbd1a54966",
	"pinmame-contract": "77d22720e77a62208dd62e384b1513f3a36bc9e69e368c447b1f59d6e62bc6a1",
	"placement-method": "7bd4ae659e407e4efd2bc7c6f4022628dd8b8a1fb46f0f96bb083421d1819541",
	"power-and-solenoid-diagrams": "2dc46091c5a40592819cb2e4efd531231c6c0606272add80bdbcd2339edbfc32",
	"script-contract": "8d8e0aa68348583d78e4bc9872376d4bd05cb15e88f1273c4ce512c0b80b8960",
	"service-bulletin": "486181dd3e0621a77f3be42fadbf8935abd4e75ff68f104b54544aef907b0224",
	"solenoid-table": "8cab69b5cf5b3d73c8e387e4a06973c9630c17fb00e9521e2d68b28f7dafe625",
	"switch-matrix": "4e3bb5263a6b646519c664c694d4dbb35e4104d402a22bf8f5adb73a22838102",
}

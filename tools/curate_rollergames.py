"""Regenerate the Rollergames definition, knowledge note and spatial audit from retained evidence.

    python tools/curate_rollergames.py --regenerate
    python tools/curate_rollergames.py --check
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json
from pinmame_game_defs.spatial import _item_point, _item_record, _round_point, extract_spatial_candidates

import rollergames_spatial as spatial
from build_external_evidence_manifest import check_manifest
from pinmame_flipper_column import (
	VPM_CORE_SHA256,
	VPM_LIBRARY_SOURCE,
	VPM_LIBRARY_URI,
	VPM_S11_SHA256,
	flipper_column_inputs,
	flipper_column_relationships,
	vpm_staged_flipper_notes,
)

MACHINE = "williams.rollergames.1990"
SLUG = "rollergames-1990"
SWITCH = "pinmame.input.switch"
DIP = "pinmame.input.dip"
COIL = "pinmame.output.solenoid"
LAMP = "pinmame.output.lamp"
REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORE = "pinmame.rollr.46e1a01a"
MANUAL = "manual.rollr.operations"
ADDENDUM = "manual.rollr.addendum"
SS63 = "service-bulletin.rollr.ss63"
SS64 = "service-bulletin.rollr.ss64"
MEMO = "service-bulletin.rollr.divert-spring"
SW15 = "ipdb.rollr.switch-15-note"
TABLE = "vpx.rollr.drop-target-mod"
SCRIPT = "vpx-script.rollr.drop-target-mod"
IPDB = "ipdb.rollr.2006"
PHOTO_PLAYFIELD = "ipdb.rollr.playfield-photo"
PHOTO_TARGETS = "ipdb.rollr.skate-targets-photo"
PHOTO_LIT = "ipdb.rollr.illuminated-playfield-photo"
PHOTO_UPPER = "ipdb.rollr.upper-playfield-photo"
PHOTO_BOARDS = "photos.rollr.boards-and-ramps"
RUNTIME_SETS = ("l2", "p2", "e1", "l3", "g3", "ta2", "ex")
# The German runs were made later and stand in a folder of their own.
RUNTIME_FOLDERS = {"g3": (Path("williams.rollergames.1990/runtime-g3"), "20261225")}
RUNTIME = {name: f"runtime.rollr.{name}-service" for name in RUNTIME_SETS}
L2 = RUNTIME["l2"]
SEED = ROOT / "tools/seeds/williams"
EXCERPTS = Path("evidence/excerpts") / MACHINE
DEFINITION = Path("machines/partial/williams") / f"{SLUG}.json"
KNOWLEDGE = Path("knowledge/williams") / f"{SLUG}.md"
REPORT = Path("reports/spatial/williams") / f"{SLUG}.md"
EDITION = "williams.rollergames-drop-target-edition.1990"
EDITION_SLUG = "rollergames-drop-target-edition-1990"
EDITION_DEFINITION = Path("machines/partial/williams") / f"{EDITION_SLUG}.json"
EDITION_KNOWLEDGE = Path("knowledge/williams") / f"{EDITION_SLUG}.md"
RUNTIME_DIRECTORY = Path("evidence/runtime/system-11")
IPDB_FILES = "https://www.ipdb.org/files/2006"
IPDB_URL = "https://www.ipdb.org/machine.cgi?id=2006"
IPDB_HASH = "01809de4f73fece62fbd0a2fad2c56577b5ac8b8e44e7c1cd77999977fe4cc7c"
DOCUMENTS = {
	"operations-manual.pdf": ("Williams_1990_Rollergames_Manual.pdf", "02d97cdc76cdfff50c58dffa6ba7873fef620116f5f08e5ab42150e361a6d880"),
	"RG_ADDENDUMS.pdf": ("RG_ADDENDUMS.pdf", "3aeac60d6c94d9bd697e38dd803517e721eefc043a8dff4bb17db013d2f022f8"),
	"SS63.pdf": ("SS63.pdf", "d2fec1e667ce75fd7196c5c0cc038f5d7e73dedc226f201cd74c481d6d90661a"),
	"SS64.pdf": ("SS64.pdf", "56d0b91ab9c8f1055456eb4610a1a9ebdd7c4afd53cbe66ed9ed23e227217c50"),
	"RG_DIVERT_SPRING.pdf": ("RG_DIVERT_SPRING.pdf", "c878f24b78dd669d0c229c82830aad2fe8cdd02f04ce009ca063582e8942e91d"),
	"Rollerball_Switch_15_Anomaly_in_Early_Game_ROMs.pdf": (
		"Rollerball_Switch_15_Anomaly_in_Early_Game_ROMs.pdf", "da21ae90314aa91143537a83973c4a19928a410ba3fd40b740991fc0018bf970",
	),
}
ACQUIRED = "2026-11-27T10:15:30Z"

SWITCH_LABELS = {
	1: "Plumb Bob Tilt", 2: "A/C Relay C-Side", 3: "Credit Button", 4: "Right Coin Chute",
	5: "Center Coin Chute", 6: "Left Coin Chute", 7: "Slam Tilt", 8: "High Score Reset",
	9: "Outhole", 11: "Ball Trough 1 (Left)", 12: "Ball Trough 2 (Middle)", 13: "Ball Trough 3 (Right)",
	14: "Upper Kickback", 16: "Ball Popper", 18: "Right Return Lane", 19: "Right Outlane",
	20: "Ball Shooter Lane", 21: "Left Jetway Top", 22: "Right Jetway Top", 23: "Left Spinner",
	24: "Right Spinner", 25: "SKATE Target S", 26: "SKATE Target K", 27: "SKATE Target A",
	28: "SKATE Target T", 29: "SKATE Target E", 30: "Standup A", 31: "Standup B", 32: "Standup C",
	33: "Left Slingshot", 34: "Right Slingshot", 35: "Left Jet Bumper", 36: "Right Jet Bumper",
	37: "Lower Jet Bumper", 38: "Ramp Diverter 1", 39: "Ramp Diverter 2", 40: "Left Outlane Kickback",
	41: "Upper Standup 1", 42: "Upper Standup 2", 43: "Upper Standup 3", 44: "Extra Ball Lane",
	46: "Jet Lane J", 47: "Jet Lane E", 48: "Jet Lane T", 49: "Drop Target W", 50: "Drop Target A",
	51: "Drop Target R", 52: "Ramp Lock Entry", 53: "Ball Lock 1", 54: "Ball Lock 2",
	56: "Left Return Lane", 57: "Right Flipper (Lane Change Opto)", 58: "Left Flipper (Lane Change Opto)",
}
SWITCH_ALIASES = {
	-7: "s_advance", -6: "s_up_down", -5: "s_cpu_diagnostics", -4: "s_sound_diagnostics",
	1: "s_tilt", 2: "s_ball_roll_tilt", 3: "s_start_button", 4: "s_coin_3",
	5: "s_coin_2", 6: "s_coin_1", 7: "s_slam_tilt", 8: "s_high_score_reset",
	81: "s_flipper_upper_right", 82: "s_flipper_lower_right",
	83: "s_flipper_upper_left", 84: "s_flipper_lower_left",
}
COIL_ALIASES = {
	23: "c_game_on", 34: "c_flipper_upper_right", 36: "c_flipper_upper_left",
	46: "c_flipper_lower_right", 48: "c_flipper_lower_left",
}
SKATE = (
	"Section 1 of the manual reads S, K, A, T, E from 25 to 29; its Section 2 copy and the location list read E, T, A, K, S. "
	"The LA-2 service test names 25 SKATE 'S' through 29 SKATE 'E', the VPX puts 25 at the rear of the column, and IPDB "
	"photograph 28972 shows S, K, A, T, E from the rear."
)
SKATE_TARGET = (
	"The tables name a 5-bank drop target and the location list prints p/o C-13239; the addendum replaces the C-13457 "
	"five-target bank with five B-11696-1 standup targets on production machines."
)
UPPER_STANDUPS = (
	"LA-2 names 41 STANDUP '1' through 43 STANDUP '3', as do the Section 2 matrix and the location list; the Section 1 "
	"matrix prints 41 (Top Standup) 1. The VPX puts 41 at the rear of the three."
)
SWITCH_NOTES = {
	1: "The location list points to Figure 2 for the plumb bob.",
	2: "The C-side contact of the A/C select relay (5580-09555-01 on the D-12247 Aux Power Driver Board). The driver sets S11_MUXSW2, so PinMAME overwrites public switch 2 with the state of solenoid 12 on every update: a recreation reads it and never drives it. LA-2 Switch Levels names it A/C RELAY.",
	5: "The switch matrix allocates a center coin chute. The location list prints Not Used (USA).",
	8: "The location list's part number 27-1008 is the whole diagnostic switch assembly, including this switch.",
	9: "The manual's drawing points callout 10 at the outhole kicker and 9 at the drain end of the trough. The VPX reports 9 from its trough stack when a ball enters the Drain kicker.",
	11: "The Section 1 matrix calls the left trough position #3; Section 2 and the location list call it #1, and LA-2 names 11 TROUGH 1. Every copy puts 11 on the left. The VPX holds the three balls in a virtual trough stack.",
	12: "The middle trough position. The VPX holds the three balls in a virtual trough stack.",
	13: "The Section 1 matrix calls the right trough position #1; Section 2 and the location list call it #3, and LA-2 names 13 TROUGH 3. The VPX holds the three balls in a virtual trough stack.",
	14: "The manual leaves 14 blank in every table and the location list. LA-2 Switch Levels names it UPPER KICKBACK 1, and the VPX reports it from the UpperKickBack saucer (bsULock), the second stage of the left outlane kickback.",
	20: "LA-2 names it BALL SHOOTER.",
	21: "LA-2 names it LEFT SIDE TOP.",
	22: "LA-2 names it RIGHT SIDE TOP.",
	30: "The location list reads A (B R Standup).",
	33: "The location list's note gives the paired kicker actuating switches A-4834-H and B-8734-1.",
	34: "The location list's note gives the paired kicker actuating switches A-4834-H and B-8734-1.",
	37: "LA-2 names it BOTTOM JET.",
	38: "A ramp switch at the upper diverter. LA-2 names it DIVERTER 1.",
	39: "A ramp switch at the upper diverter. LA-2 names it DIVERTER 2.",
	40: "The left outlane switch in front of the outlane kickback. LA-2 names it LOWER KICKBACK; Section 1 prints Left Outlane (Lower L Kickback).",
	44: "LA-2 names it EXTRA BALL.",
	49: "Part of the C-13205 three-bank opto board.",
	50: "Part of the C-13205 three-bank opto board.",
	51: "Part of the C-13205 three-bank opto board.",
	52: "LA-2 names it RAMP LOCK ENTRY; the location list prints LOCK Ramp Entry.",
	53: "One of the two switches on the B-13507 Two Switch Mounting Assembly (PCB C-13606) at the lock. The VPX counts the lock in a virtual ball stack.",
	54: "One of the two switches on the B-13507 Two Switch Mounting Assembly (PCB C-13606) at the lock. The VPX counts the lock in a virtual ball stack.",
	57: "The location list's note: optotransistor on the Backbox Interconnect Board. PinMAME copies right flipper button 82 into switch 57 on every update (FLIP_SWNO(58,57)); drive 82, not 57. The right button serves both right flippers.",
	58: "The location list's note: optotransistor on the Backbox Interconnect Board. PinMAME copies left flipper button 84 into switch 58 on every update (FLIP_SWNO(58,57)); drive 84, not 58.",
}
for _address in range(25, 30):
	SWITCH_NOTES[_address] = f"{SKATE} {SKATE_TARGET}"
for _address in (41, 42, 43):
	SWITCH_NOTES[_address] = UPPER_STANDUPS
UNUSED_SWITCH_NOTES = {
	10: "The location list prints Not Used and LA-2 names it UNUSED. The drawing's callout 10 points at the outhole kicker, not a switch.",
	15: "The location list leaves 15 blank and LA-2 names it UNUSED. The Williams memo of 23 May 1990 says switch 15 served the pre-production drop-target games and was deleted, and that LA-2 corrects the report early software makes about it. An owner quoted in IPDB's switch 15 note fitted a second switch in the upper kickback's slot to silence that report; the PU-1 prototype names 15 UPPER KICKBACK 2.",
	17: "The location list prints Not Used and LA-2 names it UNUSED.",
	45: "The location list prints Not Used and LA-2 names it UNUSED.",
	55: "The location list prints Not Used and LA-2 names it UNUSED.",
}
SWITCH_TYPES = {1: "tilt", 7: "tilt", 3: "button", 8: "button", 49: "opto", 50: "opto", 51: "opto", 57: "opto", 58: "opto"}
INITIAL_ACTIVE = {11, 12, 13}

SOLENOID_LABELS = {
	1: "Outhole Kicker", 2: "Shooter Lane Feeder", 4: "Ball Popper", 6: "3-Bank Drop Target Reset",
	7: "Knocker", 8: "Lock Diverter", 9: "Flash 9", 10: "Insert Board G.I. Relay",
	11: "Playfield G.I. Relay", 12: "A/C Select Relay", 13: "Upper Kickback", 14: "Lock Kickback",
	15: "Left Slingshot", 16: "Right Slingshot", 17: "Left Jet Bumper", 18: "Ramp Diverter",
	19: "Right Jet Bumper", 20: "Left Outlane Kickback", 21: "Lower Jet Bumper", 22: "Deep Freeze Magnet",
	23: "Game-On / Special-Solenoid Enable", 25: "Flash 1", 26: "Flash 2", 27: "Flash 3", 28: "Flash 4",
	29: "Flash 5", 30: "Flash 6", 31: "Flash 7", 32: "Flash 8",
	45: "Synthetic Right Flipper Power", 46: "Synthetic Right Flipper Hold",
	47: "Synthetic Left Flipper Power", 48: "Synthetic Left Flipper Hold",
}
# Playfield flashlamps: the Solenoid Table's "p" count, which the sockets on the photographed production boards match.
# SS64's Rev. C Upper Diverter Assembly replaces the first sample production coil.
PART_OVERRIDES = {18: "AE-26-1200"}
FLASHER_QUANTITY = {9: 1, 25: 4, 26: 2, 27: 1, 28: 1, 29: 2, 30: 1, 31: 1, 32: 3}
FLASHER_PLACES = {
	9: "Its socket sits under the playfield at the left edge, on the brown wire with a black stripe.",
	25: "Three sit on raised boards under the Bonus 1X, 2X and 4X inserts and one in a socket under the playfield in front of the ball popper, all on the black wire with a brown stripe.",
	26: "Placement 1 is the front left dome of the four on the ramps' island, placement 2 the dome beside the left ramp.",
	27: "The rear left dome of the four on the ramps' island.",
	28: "The rear right dome of the four on the ramps' island.",
	29: "Placement 1 is the front right dome of the four on the ramps' island, placement 2 a socket under the playfield at the left edge.",
	30: "The middle dome, between the ramps.",
	31: "The dome beside the right ramp.",
	32: "Its sockets sit under the playfield beside the upper right flipper, in front of the right slingshot and in front of the left slingshot, on the black wire with a gray stripe. The addendum removes one of the three lamps without saying which; a production board with the standup targets still carries all three sockets, so all three are placed.",
}
BACKGLASS_COUNT = {9: 2, 26: 1, 27: 2, 28: 2, 29: 2, 30: 2, 31: 2}
OUTPUT_NOTES = {
	1: "LA-2 Coil Test step 1, OUTHOLE.",
	2: "LA-2 Coil Test names it BALL RELEASE.",
	3: "The Solenoid Table prints 03A Not Used with no part, and the Solenoids/Flashers list leaves it blank. LA-2 Coil Test pulses it under UNUSED.",
	4: "The Solenoid Table prints AE-24-900; the Solenoids/Flashers list and the D-11335-2 Ball Popper Assembly print AE-23-800.",
	5: "The Solenoid Table prints 05A Not Used with no part, and the Solenoids/Flashers list prints Not Used in its part column with no description. LA-2 Coil Test pulses it under UNUSED.",
	6: "LA-2 Coil Test names it DROP TARGETS.",
	7: "The Solenoid Table prints Knocker (in Backbox); assembly B-10686-1.",
	8: "LA-2 Coil Test names it LOCK RELEASE. Diverter Assembly B-13496.",
	10: "Insert-panel G.I. switched by relay 5580-09555-01 on Relay Board C-11998-1 (Solenoid Table note 4a: Insert Bd Genl Illum Relay); the Locations Diagram puts the Sol. 10 relay board on the insert board in the backbox. LA-2 Coil Test names it INSERT GI. Pinned PinMAME types this address as an AC G.I. bulb output (CORE_MODOUT_BULB_44_6_3V_AC_REV), with a source comment that calls it the playfield G.I.",
	11: "Playfield G.I. switched by relay 5580-09555-01 on Relay Board C-11998-1 under the playfield, as the Solenoids/Flashers list and the Locations Diagram print it; the Solenoid Table prints 5580-12145-00 on C-11902-1 (note 4b). LA-2 Coil Test names it PLAYFIELD GI. The VPX turns its G.I. lights off while this address is on and back on when it drops (SolGi), so a published 1 means playfield G.I. off. Pinned PinMAME types this address first as an AC G.I. bulb output, with a source comment that calls it the backbox G.I., and then again as a #89 25 V DC flasher (CORE_MODOUT_BULB_89_25V_DC_S11); the second call is the one that stands.",
	12: "Relay 5580-09555-01 on the D-12247 Aux Power Driver Board in the backbox (note 5). LA-2 holds it energized through every C-side Coil Test step and pulses it alone in its own A/C SELECT step. PinMAME publishes its state here and copies it into switch 2.",
	13: "The Solenoid Table prints AE-23-800; the Solenoids/Flashers list and the B-13499 Upper Left Kickback Assembly print AE-24-900. The second stage of the left outlane kickback.",
	14: "LOCK Kickback Assembly B-13497. Ejects the locked balls onto the wireform over the playfield.",
	15: "Kicker Arm Assembly B-12665. LA-2 names it LEFT SLING.",
	16: "Kicker Arm Assembly B-12665. LA-2 names it RIGHT SLING.",
	17: "Special #1. Jet Bumper Assembly B-9414-1. LA-2 names it LEFT JET.",
	18: "Special #2. Upper Diverter Assembly C-13489. The Solenoid Table, the Solenoids/Flashers list and the assembly page print AE-23-800. The memo of 23 May 1990 says that coil broke the 10-389 ramp diverter spring on the first sample production (Rev 1 and earlier) games and recommends an AE-26-1200 coil with a 10-389-1 spring. SS64 replaces the coil with an AE-26-1200, the B-13488 solenoid bracket with a revision A bracket, and the plunger, drive link and spring with the B-13843 Link-Plunger-Spring Assembly; its Rev. C parts list prints AE-26-1200 at item 1, B-13843 at item 10 and a 10-362 spring at item 12. This record carries the AE-26-1200. The VPX rotates two diverter walls from this address.",
	19: "Special #3. Jet Bumper Assembly B-9414-1. LA-2 names it RIGHT JET.",
	20: "Special #4. Left Outlane Kickback Assembly B-11873. The table prints Outlane Kickback and LA-2 names it LOWER KICKBACK. The VPX enables its LaserKick kicker from this address.",
	21: "Special #5. Jet Bumper Assembly B-9414-1. LA-2 names it BOTTOM JET.",
	22: "Special #6. Magnet Assembly B-13520 with coil B-13522. LA-2 names it DEEP FRZE. MAGNET. SS63 sets the core about 1/32 inch above the playfield. The VPX drives its cvpmMagnet from this address.",
	23: "PinMAME's CORE_SSFLIPENSOL / S11_GAMEONSOL, set from PIA0 CB2 and gating the six special solenoids and the synthetic flipper outputs 45-48. It has no driver transistor of its own.",
	24: "Unassigned platform gap between the special-solenoid enable (23) and the C-side bank (25-32).",
	49: "Platform-wide simulator-only output (CORE_FIRSTSIMSOL); the driver declares no simulator.",
	50: "Unassigned gap below the custom-solenoid base; the driver declares no custom solenoids.",
}
for _address in (33, 34, 35, 36):
	OUTPUT_NOTES[_address] = "Platform generic upper-flipper address. FLIP_SWNO(58,57) declares no upper flipper bit and core_getSol serves 33-36 only on WPC and SAM, so it reads as always zero. The upper right flipper is wired to the right cabinet button."
for _address in range(37, 45):
	OUTPUT_NOTES[_address] = (
		"Platform sound-overlay range (37-44). rollrGameData's hw.gameSpecific1 is S11_MUXSW2 only, so S11_SNDOVERLAY is unset "
		"and pia5cb2_w never diverts the sound byte to a solenoid pattern. The Solenoid Table's printed remark that solenoids "
		"23-27 come from a Sound Overlay Solenoid Board has no row behind it."
	)
UNUSED_SOLENOID_LABELS = {24: "Unassigned Solenoid Slot 24", 49: "PinMAME Simulator Ball-Shooter Channel", 50: "Unassigned Solenoid Slot 50"}
UNUSED_SOLENOID_LABELS.update({address: f"Unused Upper Flipper Slot {address}" for address in range(33, 37)})
UNUSED_SOLENOID_LABELS.update({address: f"Unused Sound Overlay Slot {address}" for address in range(37, 45)})
for _address in (45, 46, 47, 48):
	_side = "right" if _address < 47 else "left"
	OUTPUT_NOTES[_address] = (
		f"PinMAME fabricates this output from the {_side} cabinet button while 23 enables the flippers (FLIP_SWNO(58,57) without FLIP_SOL). "
		"The Solenoid Table's flipper rows carry no Sol. No. and no driver transistor: the cabinet switch fires the flipper coil directly."
		+ (" The right button and these outputs serve both the lower right and the upper right flipper." if _side == "right" else "")
	)

LAMP_LABELS = {
	9: "Track 13", 10: "Track 11", 11: "Track 4", 12: "Bonus 2X", 13: "Track 7", 14: "Bonus 1X", 15: "Bonus 4X",
	16: "Track 12", 17: "Track 8", 18: "Track 10", 19: "Track 6", 20: "Track 9", 21: "Skate Again",
	22: "Left Jetway", 23: "Roller Motion", 24: "Right Jetway", 25: "SKATE S", 26: "SKATE K", 27: "SKATE A",
	28: "SKATE T", 29: "SKATE E", 30: "Standup A", 31: "Standup B", 32: "Standup C", 33: "Bad Attitude",
	34: "Maniacs", 35: "Violators", 36: "Rockers", 37: "Hot Flash", 38: "T-Birds", 39: "Williams Bonus",
	40: "Lites Jetway", 41: "Upper Standup 3", 42: "Upper Standup 2", 43: "Upper Standup 1", 44: "Extra Ball",
	45: "Outlane Specials", 46: "Jet Lane J", 47: "Jet Lane E", 48: "Jet Lane T", 49: "Drop Target W",
	50: "Drop Target A", 51: "Drop Target R", 52: "Jackpot", 53: "Lock", 54: "Million",
	55: "Deep Freeze Magnet", 56: "Atomic Whip", 57: "Track 1", 58: "Track 2", 59: "Track 3", 60: "Track 5",
	61: "Track 14", 62: "Track 15", 63: "Track 16", 64: "Track 17",
}
for _address, _letter in enumerate("WILLIAMS", start=1):
	LAMP_LABELS[_address] = f"Speaker Panel Letter {_address} ({_letter})"
TRACK_SWAP = (
	"Every printed copy calls lamp 9 Track 8 and lamp 17 Track 13; the LA-2 Single Lamps test names 9 TRACK 13 and 17 TRACK 8, "
	"and with the ROM's numbering the VPX track inserts form a regular ladder (track 8 beside track 9, track 13 beside track 14)."
)
LAMP_NOTES = {
	9: TRACK_SWAP, 17: TRACK_SWAP,
	21: "Section 2 prints Shoot Again; LA-2 names it SKATE AGAIN.",
	23: "Ball popper insert. Section 2 prints Roll. Motion Ball Popper.",
	39: "Ball popper insert. Section 2 and the location list print Scoring Cycle; LA-2 names it WILLIAMS BONUS.",
	40: "The Section 1 matrix marks it as multiple lamps and the location list reads L & R Rtn Lanes: one insert at each return lane.",
	41: "LA-2 names lamp 41 STANDUP '3', as does the Section 1 matrix; Section 2 and the location list read 1 (Upr Standup). The VPX puts Light43 at the rear of the three.",
	43: "LA-2 names lamp 43 STANDUP '1', as does the Section 1 matrix; Section 2 and the location list read 3 (Upr Standup).",
	45: "The matrix marks it as multiple lamps and the location list reads L & R Outlanes: one insert at each outlane. The VPX binds only the right outlane insert (Light45).",
	52: "Ramp entry insert. LA-2 names it JACKPOT.",
	53: "Ramp entry insert. LA-2 names it LOCK.",
	54: "Ramp entry insert. LA-2 names it MILLION.",
	55: "Two inserts. The Section 1 matrix prints Magnet with the multiple-lamps mark, and LA-2 names it DEEP FRZE./MAGNET. IPDB 34189 and 38881 show a DEEP FREEZE insert beside the magnet in front of the upper right flipper, besides the insert at the ball popper. Section 2 prints Deep Freeze Ball Popper and the location list DEEP FREEZE (B Popper), both without the mark, and the lamp drawing numbers only the ball popper insert: it draws the magnet insert as an unshaded, unnumbered rectangle. The VPX binds only the ball popper insert (Light55); its Light67 overlay at the magnet insert is not bound to any lamp.",
	56: "The location list prints AUTOMATIC WHIP (L Outlane); LA-2 names it ATOMIC WHIP.",
}
for _address in range(25, 30):
	LAMP_NOTES[_address] = SKATE
for _address in range(1, 9):
	LAMP_NOTES[_address] = "Backbox speaker panel letter on the C-13537 \"8-D\" lamp board of the D-13536 speaker/display/lamp panel. LA-2 names lamps 1-8 SPEAKER 'W' through SPEAKER 'S'. The VPX comments out lamps 1-8."
LAMP_QUANTITY = {40: 2, 45: 2, 55: 2}

DRIVERS = {
	"rollr_l2": ("identical", "Williams LA-2 production program and the baseline for this definition. Its Coil Test, Single Lamps and Switch Levels tests name every address."),
	"rollr_l2c": ("identical", "LA-2C competition modification of the LA-2 U26 and U27 program ROMs for the original machine. Not held locally."),
	"rollr_ta2": ("identical", "Tournament edition of the LA-2C modification. Its Coil Test, Single Lamps and Switch Levels tests match LA-2 address by address."),
	"rollr_ex": ("compatible", "Williams EA-3 experimental program, identifying itself as EXPERIMENTAL 3, 1/23/91. PinMAME runs it on the same board set with the production sound ROMs. It boots to a blinking U26 ROM FAILURE report and its Advance walk enters the audits, so no service test shows its names."),
	"rollr_l1": ("compatible", "Williams LA-1 early program with the production sound ROMs. It runs on the production machine; the memo of 23 May 1990 says software before LA-2 can report switch 15, which served the pre-production drop-target games and is not fitted, as defective. Not held locally."),
	"rollr_e1": ("compatible", "PU-1 Europe prototype program with its own sound ROMs. Its service tests pair every address as LA-2 does with prototype wording. They still name switch 15 UPPER KICKBACK 2, which the production machine does not fit; the memo of 23 May 1990 says such early software can report that switch as defective."),
	"rollr_p2": ("identical", "PA-2 prototype program with PA-1 sound. Its three service tests match LA-2 address by address."),
	"rollr_l3": ("identical", "LU-3 Europe program. Its three service tests match LA-2 address by address."),
	"rollr_g3": ("identical", "LG-3 German program, with L-2's U27 and sound ROMs. Its three service tests, under German titles, pair every address as LA-2 does; a few names are shortened."),
	"rollr_f2": ("identical", "LF-2 French program. PinMAME's ROM set shares L-2's U27, where the test names lie, and the sound ROMs, and differs only in the 16 KB U26, as LU-3 and LG-3 do, whose tests match LA-2. Not held locally."),
	"rollr_f3": ("identical", "LF-3 French program. PinMAME's ROM set shares L-2's U27, where the test names lie, and the sound ROMs, and differs only in the 16 KB U26, as LU-3 and LG-3 do, whose tests match LA-2. Not held locally."),
}
# Placements that stay observed, each with what is known and what would settle it.
OPEN_PLACES = {
	"device.flash-1.placement-4": "Flash 1's fourth socket: two wired boards show it .029 apart, and no bare board has an opening there. A flat photograph of a third underside, with the bracket screws of the ball popper as controls, would settle it.",
	"switch.ball-trough-3-right.placement-1": "Trough switch 13: the wired and the stripped underside show it .027 apart, because the trough plate stands off the board at the front edge. A photograph straight over the trough of a mounted plate would settle it.",
	"switch.ramp-diverter-1.placement-1": "Ramp switch 38: only one photograph of the ramps from above shows its gate, .063 from the table's object. A second photograph from above, of another machine's ramps, would settle it.",
	"switch.ramp-diverter-2.placement-1": "Ramp switch 39: the same single photograph puts its gate within .006 of the table's object, but the manual prints no callout for it and the photograph is tied to that table. A second photograph from above would settle it.",
	"switch.ramp-lock-entry.placement-1": "Ramp switch 52: the table's object is a stand-in .14 away; only the single ramp photograph shows the gate. A second photograph from above would settle it.",
	"switch.ball-lock-1.placement-1": "Lock switch 53: only the manual's solenoid drawing shows the switch body, at the edge of the drawing's controls. A flat photograph of the lock at the right side rail would settle it.",
	"switch.ball-lock-2.placement-1": "Lock switch 54: as switch 53.",
	"device.lock-diverter.placement-1": "Lock diverter coil 8: the table's diverter object alone; the manual's drawing prints no callout 8. A photograph of the diverter on the board would settle it.",
	"device.lock-kickback.placement-1": "Lock kickback coil 14: the drawn coil lies .11 in front of the table's kicker and no photograph confirms either. A flat photograph of the lock at the right side rail would settle it.",
	"device.ramp-diverter.placement-1": "Ramp diverter coil 18: the manual's drawing shows it at the rear edge, on the border of the drawing's controls. A second photograph of the ramps from above with the coil fitted would settle it.",
	"device.left-outlane-kickback.placement-1": "Left outlane kickback coil 20: the table's kicker lies .078 from the end of the drawing's callout, more than the .07 allowed. A bare board with the bracket's screw holes, traced as those of the other coils, would settle it.",
}
# The AD-2 program needs the five-target drop bank the production playfield lacks, so it has its own record.
EDITION_DRIVERS = {
	"rollr_d2": ("identical", "Williams AD-2 (American Drops) program for the five-target drop bank in the SKATE positions; IPDB's Files Section holds it from Williams as Rollergames_AD2_AMERICAN_DROPS_2.zip. PinMAME declares it a clone of rollr_l2 with the same init, so it runs on the same System 11C board set. Not held locally and not run."),
}


def excerpt(name: str, locator: str, ident: str | None = None) -> dict:
	path = EXCERPTS / f"{name}.md"
	return {
		"id": f"excerpt.rollr.{ident or name}", "path": path.as_posix(), "locator": locator,
		"sha256": file_sha256(ROOT / path), "method": "manual",
		"transcribed_by": "curator", "reviewed": True,
	}


def document(source_id: str, kind: str, name: str, revision: str, locator: str, *excerpts: dict) -> dict:
	original, digest = DOCUMENTS[name]
	record = {
		"id": source_id, "kind": kind, "uri": f"{IPDB_FILES}/{original}", "revision": revision, "sha256": digest,
		"license": "NOASSERTION", "attribution": "Williams Electronics Games, Inc.", "source_id": "2006",
		"original_filename": original, "acquired_at": ACQUIRED, "locator": locator,
	}
	if excerpts:
		record["excerpts"] = list(excerpts)
	return record


def runtime_path(name: str) -> Path:
	return RUNTIME_DIRECTORY / f"rollergames-{name}-service-tests.json"


def source_records(seed: dict) -> list[dict]:
	records = [
		{
			"id": CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame",
			"revision": REVISION, "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
			"locator": "src/wpc/s11games.c:1302-1400 (rollrGameData INITGAME(rollr,GEN_S11C,s11_dispS11c,12,FLIP_SWNO(58,57),S11_LOWALPHA|S11_DISPINV,S11_MUXSW2) and the twelve rollr ROM sets); src/wpc/s11.c pia0cb2_w, setSSSol, SWITCH_UPDATE(s11), MACHINE_INIT(s11); src/wpc/core.c core_updateSw and core_getSol",
		},
		document(
			MANUAL, "manual", "operations-manual.pdf", "Williams Rollergames Operations Manual",
			"Retained operations manual scan; PDF 35-38, 46, 56-69, 72 and 75-80.",
			excerpt("switch-matrix", "PDF 38 (printed 34) Section 1 switch-matrix table; PDF 77 (printed 73) Section 2 copy"),
			excerpt("lamp-matrix", "PDF 35 (printed 31) Section 1 lamp-matrix table; PDF 78 (printed 74) Section 2 copy"),
			excerpt("solenoid-table", "PDF 36 (printed 32) Solenoid Table and its notes"),
			excerpt("location-lists", "PDF 75, 76 and 79 (printed 71, 72 and 75) solenoid, switch and lamp location lists"),
			excerpt("factory-mechanisms", "PDF 46, 56-69, 72 and 80 assemblies and parts lists; the same file transcribes SS63, SS64 and the 23 May 1990 memo, cited by their own source records"),
		),
		document(
			ADDENDUM, "manual", "RG_ADDENDUMS.pdf", "Williams Rollergames addendum, 1990",
			"One scanned sheet with two printed addenda: playfield and insert-panel changes.",
			excerpt("addendum", "Both addenda on the sheet, and the handwriting below them"),
		),
		document(
			SS63, "service_bulletin", "SS63.pdf", "SS63, 15 May 1990", "Deep Freeze magnet performance adjustments, pages SS 63-1 to SS 63-3.",
			excerpt("factory-mechanisms", "Section \"Service bulletin SS63\": pages SS 63-1 to SS 63-3", "ss63"),
		),
		document(
			SS64, "service_bulletin", "SS64.pdf", "SS64, 15 May 1990", "Upper Diverter Assembly C-13489 improvements, pages SS 64-1 and SS 64-2.",
			excerpt("factory-mechanisms", "Section \"Service bulletin SS64\": pages SS 64-1 and SS 64-2 and the Rev. C parts list", "ss64"),
		),
		document(
			MEMO, "service_bulletin", "RG_DIVERT_SPRING.pdf", "Williams Parts & Service memo, 23 May 1990", "Diverter gate spring breakage and switch 15.",
			excerpt("factory-mechanisms", "Section \"Williams Parts & Service memo of 23 May 1990\": the memo and the Rubber Parts page below it", "divert-spring-memo"),
		),
		{
			**document(
				SW15, "human_review", "Rollerball_Switch_15_Anomaly_in_Early_Game_ROMs.pdf", "IPDB note, January 2015", "E-mail exchange on switch 15 in early ROMs.",
				excerpt("identity", "Section \"Switch 15 note\": both messages", "switch-15-note"),
			),
			"attribution": "Internet Pinball Database",
		},
		{
			"id": TABLE, "kind": "vpx_table",
			"uri": f"external:pinmame-vpx-sources/williams/{SLUG}/{seed['table']}",
			"sha256": seed["table_sha256"], "attribution": "Unattributed VPX table (no author in its metadata)",
			"license": "NOASSERTION", "acquired_at": "2026-11-27T10:19:24Z",
			"locator": f"VPX 10.4 table running rollr_l2. Exact extraction of {seed['file_count']} files, manifest SHA-256 {seed['manifest_sha256']}.",
		},
		{
			"id": SCRIPT, "kind": "vpx_script",
			"uri": f"external:pinmame-vpx-sources/williams/{SLUG}/extracted/script.vbs",
			"sha256": seed["script_sha256"], "attribution": "Unattributed VPX table (no author in its metadata)",
			"license": "NOASSERTION", "acquired_at": "2026-11-27T10:19:24Z",
			"locator": (
				"Extracted with vpxtool git:v0.33.3. Solenoid callbacks, ball stacks, magnet, switch handlers and LampTimer_Timer. "
				"Release 1.2 of a published table that runs rollr_l2; it was not launched for this record, and no play record "
				"exists for it. Apart from the synthetic flipper outputs 46 and 48 (sLRFlipper and sLLFlipper), which no service "
				"test names, every solenoid, lamp and switch address it binds carries the device LA-2's service tests name there. "
				"It is cited alone only for table behaviour such as its G.I. switching, its ball stacks and its object bindings."
			),
			"excerpts": [excerpt("vpx-bindings", "Embedded script lines 49-70, 74, 107-155, 334-335, 380-513 and 534-636")],
		},
		{
			"id": VPM_LIBRARY_SOURCE, "kind": "vpx_script", "uri": VPM_LIBRARY_URI, "original_filename": "s11.vbs", "sha256": VPM_S11_SHA256,
			"locator": (
				"The VPinMAME script library the retained table loads (script.vbs line 40 LoadVPM \"01120100\", \"S11.VBS\", 3.10), "
				f"retained with core.vbs (SHA-256 {VPM_CORE_SHA256}). S11.VBS defines swLRFlip = 82 and swLLFlip = 84 and sets them "
				"from the flipper keys in vpmKeyDown/vpmKeyUp, to which the table's key handlers pass every key."
			),
			"license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers", "rights": "NOASSERTION",
			"excerpts": [excerpt("vpm-script-library-flippers", "s11.vbs lines 37-40, 69-86 and 104-121; script.vbs lines 14, 40, 85, 89, 305-315 and 334-335")],
		},
		{
			"id": IPDB, "kind": "human_review", "uri": IPDB_URL, "sha256": IPDB_HASH, "source_id": "2006",
			"acquired_at": "2026-11-27T10:15:24Z", "license": "NOASSERTION", "attribution": "Internet Pinball Database",
			"locator": "Retained rendered page HTML ipdb-2006.html: model, dates, production, features, notes and Files Section.",
			"excerpts": [excerpt("identity", "IPDB 2006 identity fields, notes, Files Section, the switch 15 note and the photographs used")],
		},
		{
			"id": PHOTO_PLAYFIELD, "kind": "human_review", "uri": "https://www.ipdb.org/images/2006/image-6.jpg",
			"sha256": seed["review_hashes"]["photos/ipdb-2006-image-6.jpg"], "source_id": "2006/28972",
			"acquired_at": "2026-11-27T10:28:09Z", "license": "NOASSERTION", "attribution": "Internet Pinball Database",
			"locator": f"IPDB machine {IPDB_URL}, image 28972 Rollergames Playfield: SKATE inserts S, K, A, T, E from the rear.",
		},
		{
			"id": PHOTO_TARGETS, "kind": "human_review", "uri": "https://www.ipdb.org/images/2006/image-13.jpg",
			"sha256": seed["review_hashes"]["photos/ipdb-2006-image-13.jpg"], "source_id": "2006/38883",
			"acquired_at": "2026-11-27T10:28:12Z", "license": "NOASSERTION", "attribution": "Internet Pinball Database",
			"locator": f"IPDB machine {IPDB_URL}, image 38883 Rollergames Skate Targets: five round standup faces on one bracket.",
		},
		{
			"id": PHOTO_LIT, "kind": "human_review", "uri": "https://www.ipdb.org/images/2006/image-11.jpg",
			"sha256": seed["review_hashes"]["photos/ipdb-2006-image-11.jpg"], "source_id": "2006/34189",
			"acquired_at": "2026-11-27T10:28:11Z", "license": "NOASSERTION", "attribution": "Internet Pinball Database",
			"locator": f"IPDB machine {IPDB_URL}, image 34189 Rollergames Illuminated Playfield (a regular production game): the DEEP FREEZE insert in front of the upper right flipper and the ball popper insert.",
		},
		{
			"id": PHOTO_UPPER, "kind": "human_review", "uri": "https://www.ipdb.org/images/2006/image-15.jpg",
			"sha256": seed["review_hashes"]["photos/ipdb-2006-image-15.jpg"], "source_id": "2006/38881",
			"acquired_at": "2026-11-27T10:28:15Z", "license": "NOASSERTION", "attribution": "Internet Pinball Database",
			"locator": f"IPDB machine {IPDB_URL}, image 38881 Rollergames Upper Playfield: the DEEP FREEZE insert printed beside the magnet at the upper right flipper.",
		},
	]
	records.append({
		"id": PHOTO_BOARDS, "kind": "human_review",
		"uri": f"external:pinmame-review-artifacts/{MACHINE}/photos/manifest.json", "sha256": spatial.FOLDERS["photos"],
		"acquired_at": "2026-12-24T00:00:00Z", "license": "Copyright of the posting owners; retained for research only",
		"attribution": "Pinside posters and Internet Pinball Database contributors",
		"locator": (
			"Owners' photographs of bare, stripped and wired undersides of three production boards, of the flashlamp sockets and their wires and of the "
			"ramps from above; sources.json names the page and the time of every picture."
		),
	})
	for name in RUNTIME_SETS:
		path = runtime_path(name)
		test = "boot and its stopped Advance walk" if name == "ex" else "Coil Test, Single Lamps and Switch Levels"
		records.append({
			"id": RUNTIME[name], "kind": "service_diagnostic", "uri": path.as_posix(),
			"sha256": file_sha256(ROOT / path), "revision": REVISION,
			"locator": f"rollr_{name} {test} on pinned LibPinMAME.",
			"license": "NOASSERTION", "attribution": "pinmame-game-defs contributors",
		})
	return records


def provenance(*refs: str, status: str = "validated") -> dict:
	return {"source_refs": list(refs), "status": status}


def not_applicable(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*refs)}


def ident(label: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def aliases(group: str, address: int, legacy: str | None = None) -> list[dict]:
	kind = {SWITCH: "switch", COIL: "coil", LAMP: "lamp", DIP: "dip"}[group]
	result = [{"namespace": f"pinmame.{kind}", "value": str(address)}]
	if group != DIP:
		values = dict.fromkeys((str(address), f"{address:02}", f"{address:03}")) if address >= 0 else {str(address): None}
		result.extend({"namespace": f"vpe-legacy.{kind}", "value": value} for value in values)
		if legacy:
			result.append({"namespace": f"vpe-legacy.{kind}", "value": legacy})
	return result


def device(group: str, address: int, kind: str, label: str, availability: str, *refs: str) -> dict:
	prefix = {SWITCH: "switch", COIL: "device", LAMP: "lamp", DIP: "dip"}[group]
	legacy = SWITCH_ALIASES.get(address) if group == SWITCH else COIL_ALIASES.get(address) if group == COIL else None
	return {
		"id": f"{prefix}.{ident(label)}", "label": label, "kind": kind,
		"binding": {"group": group, "device": address}, "availability": availability,
		"aliases": aliases(group, address, legacy),
		"provenance": provenance(*refs, status="candidate" if availability == "unknown" else "validated"),
	}


def table_rows(name: str, section: str | None = None) -> list[list[str]]:
	"""Rows of the Markdown tables in one excerpt, or only of the tables under the heading starting with ``section``."""
	lines = (ROOT / EXCERPTS / f"{name}.md").read_text(encoding="utf-8").splitlines()
	if section is not None:
		start = next(index for index, line in enumerate(lines) if line.startswith(f"## {section}"))
		end = next((index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")), len(lines))
		lines = lines[start:end]
	return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines if line.startswith("|")]


def matrix_rows(name: str) -> dict[int, tuple[str, dict]]:
	rows = table_rows(name, "Section 1 copy")
	entries = {}
	for row in rows[2:]:
		ret_wire, ret_pin = row[0].split()[-2:]
		for heading, cell in zip(rows[0][1:], row[1:], strict=True):
			drive_wire, drive_pin = heading.split()[-2:]
			transistor = next(value for value in heading.split() if value.startswith("Q"))
			number, label = cell.split(maxsplit=1)
			wiring = {
				"board": "System 11C CPU board", "driver_transistor": transistor,
				"drive_wire": drive_wire, "drive_connection": drive_pin,
				"return_wire": ret_wire, "return_connection": ret_pin,
			}
			if name == "lamp-matrix":
				wiring["return_component"] = row[0].split()[0]
			entries[int(number)] = (label, wiring)
	if set(entries) != set(range(1, 65)):
		raise ValueError(f"Incomplete factory {name}")
	return entries


def inputs() -> list[dict]:
	result = []
	labels = {-7: "Advance", -6: "Auto-Up / Manual-Down", -5: "CPU Diagnostics", -4: "Sound Diagnostics"}
	for address, label in labels.items():
		if address == -4:
			item = device(SWITCH, address, "switch", label, "unused", CORE)
			item.update(
				physical={"notes": (
					"System 11 sound diagnostic input (S11_SWSOUNDDIAG) on the S11_COMINPORT keyboard port. SWITCH_UPDATE(s11) "
					"passes it to sndbrd_0_diag, but GEN_S11C initializes only sound board 1 (SNDBRD_S11CS), so board 0 has no "
					"interface and sndbrd_diag does nothing: on this machine neither the ROM nor the emulated sound board reads it."
				)},
				spatial=not_applicable("unused", CORE),
			)
			result.append(item)
			continue
		refs = (MANUAL, CORE, L2) if address in {-7, -6} else (MANUAL, CORE)
		item = device(SWITCH, address, "switch", label, "used", *refs)
		item.update(
			physical={
				"location": "coin-door service panel" if address in {-7, -6} else "backbox CPU board",
				"switch_type": "button" if address != -6 else "other",
				"notes": "System 11 diagnostic input on the S11_COMINPORT keyboard port. The retained runs enter and step the tests with -6 and -7." if address in {-7, -6} else "System 11 CPU diagnostic input (S11_SWCPUDIAG) on the S11_COMINPORT keyboard port; SWITCH_UPDATE(s11) drives the CPU NMI line from it.",
			},
			spatial=not_applicable("cabinet_or_service", MANUAL, CORE),
		)
		result.append(item)
	construction = {int(row[0]): row[1] for row in table_rows("location-lists", "Switches") if row[0].isdigit()}
	for address, (_, wiring) in sorted(matrix_rows("switch-matrix").items()):
		if address not in SWITCH_LABELS:
			item = device(SWITCH, address, "switch", f"Unused Switch {address}", "unused", MANUAL, CORE, L2)
			if address in UNUSED_SWITCH_NOTES:
				refs = (MANUAL, CORE, L2, MEMO, SW15, RUNTIME["e1"]) if address == 15 else (MANUAL, CORE, L2)
				item["provenance"] = provenance(*refs)
				item["physical"] = {"notes": UNUSED_SWITCH_NOTES[address]}
			item["wiring"] = wiring
			item["spatial"] = not_applicable("unused", MANUAL, CORE)
			result.append(item)
			continue
		refs = [MANUAL, CORE, L2]
		if address in {9, 11, 12, 13, 14, 53, 54}:
			refs.append(SCRIPT)
		if 25 <= address <= 29:
			refs += [ADDENDUM, SCRIPT, PHOTO_PLAYFIELD, PHOTO_TARGETS]
		if address in {41, 42, 43}:
			refs.append(SCRIPT)
		item = device(SWITCH, address, "switch", SWITCH_LABELS[address], "optional" if address == 5 else "used", *refs)
		location = "playfield"
		if address in {1, 3, 4, 5, 6, 7, 8}:
			location = "cabinet"
		elif address in {2, 57, 58}:
			location = "backbox"
		item["physical"] = {"location": location, "switch_type": SWITCH_TYPES.get(address, "other")}
		printed = construction[address]
		if 25 <= address <= 29:
			item["physical"]["part_number"] = "B-11696-1"
		elif printed.startswith("p/o "):
			item["physical"]["assembly_part_number"] = printed[4:]
		elif address == 8:
			item["physical"]["assembly_part_number"] = printed
		elif address in {53, 54}:
			item["physical"]["part_number"] = printed
			item["physical"]["assembly_part_number"] = "B-13507"
		elif printed not in {"-", "(See Figure 2)", "[blank]", "Not Used (USA)"}:
			item["physical"]["part_number"] = printed
		if address in SWITCH_NOTES:
			item["physical"]["notes"] = SWITCH_NOTES[address]
		item["wiring"] = wiring
		# The S11 matrix is read uninverted and LA-2 Switch Levels names each switch while it is held at 1.
		item["normally_closed"] = False
		if address in INITIAL_ACTIVE:
			item["initial_active"] = True
		if location != "playfield":
			item["spatial"] = not_applicable("cabinet_or_service", MANUAL, CORE)
		result.append(item)

	buttons = flipper_column_inputs(
		flip_swno=(58, 57), flip_swno_text="FLIP_SWNO(58,57)", core_refs=(CORE,),
		button_refs=(MANUAL, SCRIPT, VPM_LIBRARY_SOURCE, L2), button_notes={
			"right": "The location list prints SW-1010A-13 for the right flipper button; it fires both right flippers. LA-2 Switch Levels names 82 RIGHT FLIPPER while it is held.",
			"left": "The location list prints SW-10A-48 for the left flipper button. LA-2 Switch Levels names 84 LEFT FLIPPER while it is held.",
		}, button_normally_closed=False,
		unused_notes=vpm_staged_flipper_notes(), unused_note_refs=(VPM_LIBRARY_SOURCE,),
	)
	for button in buttons:
		number = button["binding"]["device"]
		button["aliases"] = aliases(SWITCH, number, SWITCH_ALIASES.get(number))
	country = device(DIP, 0, "dip_switch", "Country Jumper", "used", CORE)
	country["physical"] = {"location": "System 11C CPU board", "switch_type": "dip", "notes": "PIA2 PA7 reads the USA/Germany country jumper."}
	country["spatial"] = not_applicable("dip_switch", CORE)
	return result + buttons + [country]


def solenoid_kind(address: int, rows: dict) -> str:
	if address not in rows:
		return "virtual"
	if address in {9} or 25 <= address <= 32:
		return "flasher"
	if address in {10, 11}:
		return "gi"
	if address == 12:
		return "relay"
	if address == 22:
		return "magnet"
	return "coil"


def solenoids() -> list[dict]:
	listed = {}
	for item, part, description in table_rows("location-lists", "Solenoids/Flashers")[2:]:
		if item != "-":
			address = int(item.rstrip("AC")) + (24 if item.endswith("C") else 0)
			listed[address] = (part.rstrip("*").strip(), description)
	rows = {}
	for number, _, _, color, cpu, field, transistor, part in table_rows("solenoid-table"):
		printed = number.rstrip("³")
		if not printed[:1].isdigit():
			continue
		address = int(printed.rstrip("AC")) + (24 if printed.endswith("C") else 0)
		rows[address] = printed, color, cpu, field, transistor, part
	result = []
	for address in range(1, 51):
		kind = solenoid_kind(address, rows)
		availability = "used" if address in SOLENOID_LABELS else "unused"
		label = SOLENOID_LABELS.get(address) or UNUSED_SOLENOID_LABELS.get(address, f"Unused Solenoid {address}")
		refs = [CORE]
		if address in rows:
			refs += [MANUAL, L2]
		if address in {18}:
			refs += [SS64, MEMO]
		if address == 22:
			refs.append(SS63)
		if address == 32 or address in BACKGLASS_COUNT:
			refs.append(ADDENDUM)
		if address in BACKGLASS_COUNT:
			refs.append(IPDB)
		if address in FLASHER_PLACES:
			refs.append(PHOTO_BOARDS)
		if address in {1, 2, 4, 6, 8, 9, 11, 13, 14, 18, 20, 22} or 26 <= address <= 31:
			refs.append(SCRIPT)
		item = device(COIL, address, kind, label, availability, *refs)
		if address in rows:
			printed, color, cpu, field, transistor, part = rows[address]
			item["aliases"].append({"namespace": "manual.address", "value": printed})
			item["wiring"] = {"driver_transistor": transistor, "drive_wire": color.replace(" ", ""), "drive_connection": field}
			if cpu.startswith("("):
				item["wiring"]["control_wire"] = cpu.strip("()")
			else:
				item["wiring"]["control_connection"] = cpu
		physical: dict = {}
		if availability == "unused":
			item["spatial"] = not_applicable("virtual" if kind == "virtual" else "unused", CORE)
			if address in OUTPUT_NOTES:
				physical["notes"] = OUTPUT_NOTES[address]
			if address in UNUSED_SOLENOID_LABELS:
				item["roles"] = ["internal.unused-platform-slot"]
		elif kind == "virtual":
			physical["notes"] = OUTPUT_NOTES[address]
			item["spatial"] = not_applicable("virtual", CORE)
		else:
			location = "playfield"
			if address in {7, 10, 12}:
				location = "backbox"
			physical["location"] = location
			if kind == "flasher":
				physical["quantity"] = FLASHER_QUANTITY[address]
				printed_part = rows[address][5]
				physical["part_number"] = printed_part[:printed_part.index("flashlamps") + len("flashlamps")]
				note = f"The Solenoid Table prints {printed_part}"
				if address in BACKGLASS_COUNT:
					note += (
						f"; its {BACKGLASS_COUNT[address]}g backglass lamps were insert-panel flashers that the addendum removes"
						" (IPDB: very early backboxes carried fifteen #906 flashers)"
					)
				if address == 25:
					note += "; the Solenoids/Flashers list prints #906 Flashlamps for 1C, so whether these sockets take #89 or #906 lamps is not settled"
				if address == 32:
					note += "; the addendum also removes one Flash 8 playfield flashlamp"
				note += f". LA-2 Coil Test names it {label.upper()}. {FLASHER_PLACES[address]}"
				if 26 <= address <= 31:
					note += f" The VPX lights its Flasher{address - 23} objects from this address: the table numbers its flashers one ahead of the manual."
				elif address == 9:
					note += " The VPX lights Flasher9 and Flasher9a from this address."
				physical["notes"] = note
			else:
				part = PART_OVERRIDES.get(address) or listed.get(address, ("", ""))[0] or rows[address][5].split()[0]
				physical["part_number"] = part
				if address in OUTPUT_NOTES:
					physical["notes"] = OUTPUT_NOTES[address]
			if location != "playfield":
				item["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		if physical:
			item["physical"] = physical
		result.append(item)
	return result


def lamps() -> list[dict]:
	result = []
	for address, (_, wiring) in sorted(matrix_rows("lamp-matrix").items()):
		refs = [MANUAL, CORE, L2]
		if address >= 9:
			refs.append(SCRIPT)
		if 25 <= address <= 29:
			refs.append(PHOTO_PLAYFIELD)
		if address == 55:
			refs += [PHOTO_LIT, PHOTO_UPPER]
		item = device(LAMP, address, "lamp", LAMP_LABELS[address], "used", *refs)
		item["wiring"] = wiring
		item["physical"] = {"location": "backbox" if address <= 8 else "playfield"}
		if address in LAMP_QUANTITY:
			item["physical"]["quantity"] = LAMP_QUANTITY[address]
		if address in LAMP_NOTES:
			item["physical"]["notes"] = LAMP_NOTES[address]
		if address <= 8:
			item["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		result.append(item)
	return result


def displays() -> list[dict]:
	return [
		{
			"id": f"display.{position}-alphanumeric", "label": f"{position.title()} sixteen-character alphanumeric display",
			"kind": "segment", "controller_index": index, "segment_start": index * 20, "width": 16,
			"physical_location": "cabinet_or_service", "spatial": not_applicable("cabinet_or_service", CORE, MANUAL),
			"provenance": provenance(CORE, MANUAL, L2),
		}
		for index, position in enumerate(("upper", "lower"))
	]


def mechanisms(switches: dict[int, dict], coils: dict[int, dict]) -> list[dict]:
	items = [
		("trough", "Outhole, Trough and Shooter Lane Feeder", "kicker", [1, 2], [9, 11, 12, 13, 20], "B-8039-2", (MANUAL, SCRIPT, L2),
		 "A drained ball closes outhole switch 9. The outhole kicker (1) moves it into the three-ball trough, whose positions close 11 (left), 12 and 13 (right). The shooter lane feeder C-9638 (2) puts the next ball into the shooter lane at 20."),
		("ball-popper", "Ball Popper", "kicker", [4], [16], "D-11335-2", (MANUAL, SS63, SCRIPT, IPDB),
		 "A ball in the popper hole closes 16. The popper (4) fires it up a wireform tube whose exit tab drops it in front of the upper right flipper, rolling about an inch uphill before the ball guide brings it into the magnet region (SS63)."),
		("deep-freeze-magnet", "Deep Freeze Magnet", "other", [22], [], "B-13520", (MANUAL, SS63, SCRIPT, IPDB),
		 "Magnet coil B-13522 (22) on an adjustable core near the tip of the upper right flipper holds the ball; SS63 sets the core about 1/32 inch above the playfield and the flipper so the held ball rests on its rubber, lined up for the upper plastic ramp."),
		("left-outlane-kickback", "Left Outlane Kickback (Atomic Whip, First Stage)", "kicker", [20], [40], "B-11873", (MANUAL, SCRIPT, IPDB, L2),
		 "Special #4 (20) kicks a ball that reaches left outlane switch 40 straight up a small ramp onto the upper left kickback (IPDB)."),
		("upper-left-kickback", "Upper Left Kickback (Atomic Whip, Second Stage)", "kicker", [13], [14], "B-13499", (MANUAL, SCRIPT, IPDB, L2),
		 "Switch 14 sees the ball the first stage delivers; the kickback (13) sends it around the orbit to the upper right flipper. Early ROMs also read a second switch, 15, in this slot."),
		("wall-lock", "Wall Lock and LOCK Kickback", "kicker", [14], [52, 53, 54], "B-13497", (MANUAL, SCRIPT, IPDB, L2),
		 "A lit wall-ramp shot passes ramp lock entry 52 and runs down a wireform to the capture area, where 53 and 54 (B-13507) count the balls. The LOCK kickback (14) ejects the locked balls around a circular wireform over the playfield and back to the capture area; the third lock starts multiball (IPDB)."),
		("lock-diverter", "Lock Diverter", "diverter", [8], [], "B-13496", (MANUAL, SCRIPT, L2),
		 "Coil AE-24-900 (8) turns a diverter paddle on the lock path. The ROM's Coil Test names it LOCK RELEASE; the VPX treats it as a solenoid diverter."),
		("ramp-diverter", "Upper Ramp Diverter", "diverter", [18], [38, 39], "C-13489", (MANUAL, SS64, MEMO, SCRIPT, L2),
		 "Special #2 (18) moves a gate diverter through a drive link at the rear left, with ramp switches 38 and 39. SS64 replaces the original AE-23-800 coil with an AE-26-1200 and changes the solenoid bracket and the plunger, link and spring; the memo changes the coil and the gate spring."),
		("war-drop-targets", "W-A-R Three-Bank Drop Targets", "drop_target_bank", [6], [49, 50, 51], "C-11223-1", (MANUAL, SCRIPT, L2),
		 "Three drop targets report through the C-13205 opto board at 49-51; reset coil AE-26-1200 (6) raises the bank."),
		("left-jet", "Left Jet Bumper", "kicker", [17], [35], "B-9414-1", (MANUAL, SCRIPT, L2),
		 "The skirt closes 35 and special #1 (17) snaps the ring down."),
		("right-jet", "Right Jet Bumper", "kicker", [19], [36], "B-9414-1", (MANUAL, SCRIPT, L2),
		 "The skirt closes 36 and special #3 (19) snaps the ring down."),
		("lower-jet", "Lower Jet Bumper", "kicker", [21], [37], "B-9414-1", (MANUAL, SCRIPT, L2),
		 "The skirt closes 37 and special #5 (21) snaps the ring down."),
		("left-sling", "Left Slingshot", "kicker", [15], [33], "B-12665", (MANUAL, SCRIPT, L2),
		 "Rubber movement closes the paired switch 33 and the kicker arm (15) kicks the rubber outward."),
		("right-sling", "Right Slingshot", "kicker", [16], [34], "B-12665", (MANUAL, SCRIPT, L2),
		 "Rubber movement closes the paired switch 34 and the kicker arm (16) kicks the rubber outward."),
		("lower-left-flipper", "Lower Left Flipper", "other", [], [58], "C-11626-L-3", (MANUAL, CORE),
		 "The left cabinet button fires the flipper's power and hold winding directly; lane-change opto 58 follows it."),
		("lower-right-flipper", "Lower Right Flipper", "other", [], [57], "C-11626-R-3", (MANUAL, CORE),
		 "The right cabinet button fires the flipper's power and hold winding directly; lane-change opto 57 follows it."),
		("upper-right-flipper", "Upper Right Flipper", "other", [], [57], "C-13723", (MANUAL, CORE, SS63),
		 "Wired to the same right cabinet button as the lower right flipper, so 57 and the synthetic 45/46 serve both."),
	]
	return [
		{
			"id": f"mechanism.{identifier}", "label": label, "kind": kind,
			"actuators": [coils[address]["id"] for address in actuators],
			"sensors": [switches[address]["id"] for address in sensors],
			"behavior": behavior, "provenance": provenance(*refs),
			"assembly_part_number": assembly,
		}
		for identifier, label, kind, actuators, sensors, assembly, refs, behavior in items
	]


def authored(seed: dict) -> dict:
	"""The definition with the table's placements, before the measurements are applied."""
	switch_list = inputs()
	coil_list = solenoids()
	output_list = coil_list + lamps()
	devices = {(d["binding"]["group"], d["binding"]["device"]): d for d in switch_list + output_list}
	for coordinate in seed["placements"]:
		item = devices[coordinate["group"], coordinate["address"]]
		if item["availability"] != "used" or item.get("spatial", {}).get("status") == "not_applicable":
			raise ValueError(f"Cannot place {item['id']}")
		spatial = item.setdefault("spatial", {"status": "observed", "placements": []})
		spatial["placements"].append({
			"id": f"{item['id']}.placement-{len(spatial['placements']) + 1}",
			"space": "playfield", "role": coordinate["role"],
			"x": coordinate["x"], "y": coordinate["y"],
			"provenance": provenance(*coordinate["source_refs"], status="observed"),
		})
	switches = {d["binding"]["device"]: d for d in switch_list if d["binding"]["group"] == SWITCH}
	coils = {d["binding"]["device"]: d for d in coil_list}
	relays = [{
		"id": "relationship.ac-relay-switch-2", "kind": "direct",
		"source": coils[12]["id"], "destination": switches[2]["id"], "provenance": provenance(CORE, MANUAL, L2),
	}]
	flippers = flipper_column_relationships(
		flip_swno=(58, 57), matrix_ids={address: switches[address]["id"] for address in (57, 58)}, refs=(CORE, L2),
	)
	driver_index = {record["id"]: record for record in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
	drivers = []
	for driver_id, (compatibility, note) in DRIVERS.items():
		item = {key: driver_index[driver_id][key] for key in ("id", "description", "year", "manufacturer", "flags", "clone_of") if key in driver_index[driver_id]}
		item.update(physical_compatibility=compatibility, variant_notes=note)
		drivers.append(item)
	bounds = seed["bounds"]
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {
			"id": MACHINE, "name": "Rollergames", "manufacturer": "Williams", "year": 1990,
			"kind": "physical_pinball", "model_number": "576", "ipdb_id": 2006, "opdb_id": "Gr1Ko-MnKyx",
			"playfield": {
				"width": bounds["right"] - bounds["left"], "height": bounds["bottom"] - bounds["top"],
				"units": "vpx", "provenance": provenance(TABLE),
			},
		},
		"coverage": {
			"status": "partial", "missing": seed["missing"],
			"dimensions": {
				"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated",
				"physical_wiring": "validated", "mechanisms": "validated", "variant_coverage": "validated",
				"recreation_knowledge": "validated", "spatial_placement": "observed",
			},
		},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x400", "inversion_applied_by_emulator": True},
		"drivers": drivers, "inputs": switch_list, "outputs": output_list, "displays": displays(),
		"mechanisms": mechanisms(switches, coils), "relationships": relays + flippers,
		"sources": source_records(seed), "knowledge": {"path": KNOWLEDGE.as_posix(), "status": "partial"},
	}


def build(seed: dict) -> dict:
	definition = authored(seed)
	rows = spatial.apply(definition, ROOT, {"table": TABLE, "photos": PHOTO_BOARDS, "manual": MANUAL})
	if {name for name, row in rows.items() if row["status"] != "validated"} != set(OPEN_PLACES):
		raise ValueError("Rollergames open placements drift")
	return definition


def build_edition(seed: dict) -> dict:
	"""The drop-target edition: identity, its driver and the sources describing it, nothing more yet."""
	driver_index = {record["id"]: record for record in load_json(ROOT / "catalog/pinmame.json")["drivers"]}
	drivers = []
	for driver_id, (compatibility, note) in EDITION_DRIVERS.items():
		item = {key: driver_index[driver_id][key] for key in ("id", "description", "year", "manufacturer", "flags", "clone_of") if key in driver_index[driver_id]}
		item.update(physical_compatibility=compatibility, variant_notes=note)
		drivers.append(item)
	sources = {record["id"]: record for record in source_records(seed)}
	return {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {
			"id": EDITION, "name": "Rollergames (Drop Target Edition)", "manufacturer": "Williams", "year": 1990,
			"kind": "physical_pinball", "model_number": "576",
		},
		"coverage": {
			"status": "partial",
			"missing": [
				"identity", "input_enumeration", "input_semantics", "output_enumeration", "output_semantics",
				"display_inventory", "mechanism_inventory", "mechanism_behavior", "polarity", "variant_differences",
				"recreation_notes", "provenance", "spatial_placement",
			],
			"dimensions": {
				"catalog_identity": "candidate", "address_enumeration": "unknown", "semantic_naming": "unknown",
				"physical_wiring": "unknown", "mechanisms": "unknown", "variant_coverage": "candidate",
				"recreation_knowledge": "candidate", "spatial_placement": "unknown",
			},
		},
		"controller": {"platform": "pinmame.system-11", "hardware_generation": "0x400", "inversion_applied_by_emulator": True},
		"drivers": drivers, "inputs": [], "outputs": [], "displays": [], "mechanisms": [], "relationships": [],
		"sources": [sources[identifier] for identifier in (CORE, MANUAL, ADDENDUM, MEMO, IPDB)],
		"knowledge": {"path": EDITION_KNOWLEDGE.as_posix(), "status": "partial"},
	}


def spatial_report(definition: dict, seed: dict) -> str:
	table = spatial.table_points(authored(seed))
	found = spatial.summary(table, ROOT)
	rows, seeds = found["rows"], found["seeds"]
	devices = {d["id"]: d for d in definition["inputs"] + definition["outputs"]}
	cell = lambda name: f"`{name}` | {devices[name.rsplit('.', 1)[0]]['binding']['device']}"
	settled = sum(row["status"] == "validated" for row in rows.values())
	lines = [
		"# Rollergames spatial audit", "",
		f"Coverage is partial: {settled} of {len(rows)} placements are validated and {len(OPEN_PLACES)} stay observed. Positions use x=0 at left and y=0 at the rear.",
		"", f"VPX `{seed['table']}` SHA-256 `{seed['table_sha256']}`.",
		f"Embedded script SHA-256 `{seed['script_sha256']}`.",
		f"Operations manual SHA-256 `{DOCUMENTS['operations-manual.pdf'][1]}`.",
		f"vpxtool git:v0.33.3 extracted {seed['file_count']} files and {seed['total_bytes']} bytes.",
		f"Full manifest SHA-256 `{seed['manifest_sha256']}`. The manifest uses case-sensitive relative POSIX paths, file sizes and SHA-256, serialized as compact sorted-key JSON plus a final LF.",
		"", f"VPX bounds are ({seed['bounds']['left']:g}, {seed['bounds']['top']:g}) to ({seed['bounds']['right']:g}, {seed['bounds']['bottom']:g}). The normalization subtracts the left/top bounds and divides by width/height, rounded to six places.",
		"", *(f"- `{name}`: `{digest}` (retained folder under the review-artifacts root, manifest SHA-256)" for name, digest in ((f"{MACHINE}/{key}", value) for key, value in spatial.FOLDERS.items())),
		*(f"- `{path.as_posix()}`: `{digest}`" for path, digest in spatial.SEEDS.values()),
		"", "## Blockers", "", *(f"- `{name}`: {text}" for name, text in OPEN_PLACES.items()),
		"", "## How the places were settled", "", *seed["spatial_notes"],
		"", "## Pages of the photo register", "",
		f"Limit {seeds['register']['limit']}. {seeds['register']['read_by']}", "",
		"| Page | Picture | Controls | Largest residual | Locator |", "| --- | --- | ---: | ---: | --- |",
	]
	for name, page in seeds["register"]["pages"].items():
		fit = found["register"]["pages"][name]
		lines.append(f"| {name} | `{page['image']['path']}` | {fit.get('controls', '-')} | {fit.get('residual_max', '-')} | {page['locator']} |")
	lines += ["", "## Measured placements", "",
		"\"Outside\" gives, for a point outside its controls, how far it lies outside, how far the held-out controls lie from the rest and how well they are predicted.", "",
		"| Placement | Address | Published | Page | Seen on (distance) | From the table's object | Outside |", "| --- | --- | --- | --- | --- | --- | --- |"]
	for name, row in rows.items():
		if "measurement" not in row:
			continue
		item = row["measurement"]
		outside = "; ".join(f"{key}: {page['beyond_hull']} / {page['hold_out_distance']} / {page['worst_held_out_error']}" for key, page in item.get("extrapolation", {}).get("pages", {}).items() if page['beyond_hull'] > 0)
		seen = ", ".join(f"{check['page']} ({check['offset']})" for check in item["checks"])
		lines.append(
			f"| {cell(name)} | {row['x']}, {row['y']} | {item['page']} | {seen} "
			f"| {row.get('table_offset', '-')}{', table kept' if row.get('table_kept') else ''} | {outside or '-'} |"
		)
	lines += ["", "## Callouts of the manual's drawings", "",
		f"Limit {seeds['callouts']['limit']}. {seeds['callouts']['read_by']} Labels that start with DOME are drawn domes, not callouts.", "",
		*(f"- {page['locator']}: {found['callouts']['pages'][name]['controls']} controls, RMS {found['callouts']['pages'][name]['control_rms']}, `{page['image']['path']}`." for name, page in seeds["callouts"]["pages"].items()),
		*(f"- Not used, {item['page']} {item['labels']}: {item['reason']}" for item in seeds["callouts"]["excluded"]), "",
		"| Placement | Address | Published | Page | Label | Offset by the controls | Offset by the callouts | Agrees |", "| --- | --- | --- | --- | --- | ---: | ---: | --- |"]
	for name, row in rows.items():
		if (callout := row.get("callout")) and callout["control_offset"] is not None:
			lines.append(f"| {cell(name)} | {row['x']}, {row['y']} | {callout['page']} | {callout['label']} | {callout['control_offset']} | {callout['callout_offset']} | {'yes' if callout['agrees'] else 'no'} |")
	lines += ["", "## Table objects", "", "The table objects behind the placements. A placement ID is numbered in this order within its device.", "",
		"| Group | Address | VPX item | Raw x, y | Normalized x, y | Evidence role |", "| --- | --- | --- | --- | --- | --- |"]
	lines.extend(
		f"| {p['group']} | {p['address']} | `{p['file']}` | {p['raw_x']}, {p['raw_y']} | {p['x']}, {p['y']} | {p['note']} |"
		for p in seed["placements"]
	)
	lines += ["", "Table lights without a socket, whose placement IDs are retired:", "", *(f"- `{name}`: {text}" for name, text in spatial.REMOVED.items())]
	lines.extend([
		"", f"## Insert overlays, not used as positions ({len(seed['insert_overlays'])})", "",
		"The script binds each matrix lamp to these overlays. They mark the insert, not the bulb under it, so the lamps are measured at the inserts of the playfield picture and of the photographed boards instead.", "",
		"| Group | Address | VPX item | Raw x, y | Normalized x, y | Binding |",
		"| --- | --- | --- | --- | --- | --- |",
	])
	lines.extend(
		f"| {p['group']} | {p['address']} | `{p['file']}` | {p['raw_x']}, {p['raw_y']} | {p['x']}, {p['y']} | {p['note']} |"
		for p in seed["insert_overlays"]
	)
	missing = [d for d in devices.values() if d["availability"] != "unused" and "spatial" not in d]
	if missing:
		raise ValueError(f"Rollergames devices without a position: {[d['id'] for d in missing]}")
	return "\n".join(lines) + "\n"


def verify_placements(seed: dict, extraction: Path) -> None:
	"""Each placement's and insert overlay's object, raw centre and normalized point come from the exact file it names."""
	bounds = seed["bounds"]
	width, height = bounds["right"] - bounds["left"], bounds["bottom"] - bounds["top"]
	for placement in seed["placements"] + seed["insert_overlays"]:
		relative = Path(placement["file"])
		item_type, name, value = _item_record(relative, load_json(extraction / relative))
		if (item_type, name) != (placement["vpx_type"], placement["anchor"]) or value is None:
			raise ValueError(f"Retained Rollergames object identity drift: {placement['file']}")
		x, y, _ = _item_point(item_type, value)
		if (x, y) != (placement["raw_x"], placement["raw_y"]):
			raise ValueError(f"Retained Rollergames raw coordinate drift: {placement['file']}")
		point = (_round_point((x - bounds["left"]) / width), _round_point((y - bounds["top"]) / height))
		if point != (placement["x"], placement["y"]):
			raise ValueError(f"Retained Rollergames normalized coordinate drift: {placement['file']}")


def verify_retained(seed: dict) -> None:
	if directory := os.environ.get("PINMAME_VPX_SOURCES_ROOT"):
		base = Path(directory) / "williams" / SLUG
		table = base / seed["table"]
		extraction = base / "extracted"
		if file_sha256(table) != seed["table_sha256"] or file_sha256(extraction / "script.vbs") != seed["script_sha256"]:
			raise ValueError("Retained Rollergames VPX/script drift")
		if check_manifest(extraction, "rollr_l2") != seed["manifest_sha256"]:
			raise ValueError("Retained Rollergames VPX manifest drift")
		entries = load_json(extraction / "manifest.json")["files"]
		if (len(entries), sum(row["size"] for row in entries)) != (seed["file_count"], seed["total_bytes"]):
			raise ValueError("Retained Rollergames VPX extraction size drift")
		candidates = extract_spatial_candidates(extraction, table, "git:v0.33.3")
		if candidates["bounds"] != seed["bounds"]:
			raise ValueError("Retained Rollergames VPX bounds drift")
		verify_placements(seed, extraction)
		spatial.verify_external(ROOT, Path(directory), None)
	if directory := os.environ.get("PINMAME_MANUALS_ROOT"):
		base = Path(directory) / "by-machine" / MACHINE
		for name, (_, digest) in DOCUMENTS.items():
			if file_sha256(base / name) != digest:
				raise ValueError(f"Retained Rollergames document drift: {name}")
	if directory := os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT"):
		base = Path(directory) / SLUG
		if file_sha256(base / "ipdb-downloads" / "ipdb-2006.html") != IPDB_HASH:
			raise ValueError("Retained Rollergames identity capture drift")
		library = Path(directory) / "vpm-script-libs"
		if (file_sha256(library / "s11.vbs"), file_sha256(library / "core.vbs")) != (VPM_S11_SHA256, VPM_CORE_SHA256):
			raise ValueError("Retained VPinMAME script library drift")
		for relative, digest in seed["review_hashes"].items():
			if file_sha256(base / relative) != digest:
				raise ValueError(f"Retained Rollergames review artifact drift: {relative}")
		spatial.verify_external(ROOT, None, Path(directory))
		for name in RUNTIME_SETS:
			folder, date = RUNTIME_FOLDERS.get(name, (Path(SLUG) / "runtime", "20261127"))
			for run in load_json(ROOT / runtime_path(name))["runtime"]["raw_runs"]:
				if file_sha256(Path(directory) / folder / f"{name}-{run['name']}-{date}.json") != run["sha256"]:
					raise ValueError(f"Retained Rollergames diagnostic drift: {name} {run['name']}")
	for name in RUNTIME_SETS:
		for run in load_json(ROOT / runtime_path(name))["runtime"]["raw_runs"]:
			if file_sha256(ROOT / run["scenario_path"]) != run["scenario_sha256"]:
				raise ValueError(f"Rollergames diagnostic scenario drift: {run['scenario_path']}")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	args = parser.parse_args()
	for name in (DEFINITION.name, EDITION_DEFINITION.name):
		if (ROOT / "machines/author-ready/williams" / name).exists():
			raise ValueError(f"Refusing to overwrite author-ready {name}")
	seed = load_json(SEED / f"{SLUG}-geometry.json")
	verify_retained(seed)
	definition = build(seed)
	outputs = {
		DEFINITION: canonical_bytes(definition),
		KNOWLEDGE: (SEED / f"{SLUG}-knowledge.md").read_bytes(),
		REPORT: spatial_report(definition, seed).encode("utf-8"),
		EDITION_DEFINITION: canonical_bytes(build_edition(seed)),
		EDITION_KNOWLEDGE: (SEED / f"{EDITION_SLUG}-knowledge.md").read_bytes(),
	}
	for relative, payload in outputs.items():
		path = ROOT / relative
		if args.check:
			if not path.is_file() or path.read_bytes() != payload:
				raise ValueError(f"Rollergames curator drift: {relative}")
		else:
			path.parent.mkdir(parents=True, exist_ok=True)
			path.write_bytes(payload)
	places = [p["provenance"]["status"] for d in definition["inputs"] + definition["outputs"] for p in d.get("spatial", {}).get("placements", [])]
	print(f"{MACHINE}: partial, {places.count('validated')} validated and {places.count('observed')} observed placements")


if __name__ == "__main__":
	main()

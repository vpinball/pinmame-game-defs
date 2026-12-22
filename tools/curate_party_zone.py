"""Regenerate The Party Zone (Bally 1991) definition, knowledge note and spatial audit.

    python tools/curate_party_zone.py --regenerate
    python tools/curate_party_zone.py --check
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from pinmame_game_defs.jsonio import canonical_bytes, file_sha256, load_json, write_json
from pinmame_game_defs.spatial import _item_point, _round_point

from build_external_evidence_manifest import check_manifest

MACHINE_ID = "bally.the-party-zone.1991"
SLUG = "the-party-zone-1991"
SWITCH = "pinmame.input.switch"
DIP = "pinmame.input.dip"
COIL = "pinmame.output.solenoid"
LAMP = "pinmame.output.lamp"
GI = "pinmame.output.gi"

REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
CORE_SOURCE = "pinmame.pz.46e1a01a"
CONTROLLER_SOURCE = "controller-profile.pinmame-wpc-fliptronic"
MANUAL_SOURCE = "manual.bally.the-party-zone.1991.ops"
HANDBOOK_SOURCE = "manual.bally.the-party-zone.1991.handbook"
IPDB_SOURCE = "ipdb.bally.the-party-zone.1991"
VPX_TABLE_SOURCE = "vpx-table.pz-sg1bson-mod"
VPX_SCRIPT_SOURCE = "vpx-script.pz-sg1bson-mod"
RUNTIME_EDGES = "runtime.pz.f4-switch-edges"
RUNTIME_SOLENOIDS = "runtime.pz.f4-solenoid-test"
RUNTIME_FLASHERS = "runtime.pz.f4-flasher-test"
RUNTIME_GI = "runtime.pz.f4-gi-test"
RUNTIME_LAMPS = "runtime.pz.f4-single-lamps"
RUNTIME_HEAD = "runtime.pz.f4-head-test"

DEFINITION_PATH = Path("machines/partial/bally") / f"{SLUG}.json"
KNOWLEDGE_PATH = Path("knowledge/bally") / f"{SLUG}.md"
SPATIAL_JSON_PATH = Path("reports/spatial/bally") / f"{SLUG}.json"
SPATIAL_MD_PATH = Path("reports/spatial/bally") / f"{SLUG}.md"
EXCERPT_DIR = Path("evidence/excerpts") / MACHINE_ID
GEOMETRY_SEED_PATH = Path("tools/seeds/bally") / f"{SLUG}-geometry.json"
RUNTIME_DIR = Path("evidence/runtime/wpc-fliptronic")

MANUAL_SHA256 = "2c8820b03eb999f8db66db43b2186f08a8575379ce61b4a33d2bc461d485be96"
HANDBOOK_SHA256 = "9fac895fdf80b283e868210b619ec49fac0a0ea8d344c26b334be0a47bf1f278"
IPDB_SHA256 = "1d9d80bbbf0c75be86946df6b6b710c7772cdd8673ec6289f2cc02d39038e25e"
PZ_C_SHA256 = "ebd8693b75dd771cdfceb074fc0303f2e77f4d9be659351a7565c327b7629034"
VPX_SHA256 = "845c85bdbea1dbe526f992e17770da0d480d5a757a4ed090d16e9771bb67a649"
SCRIPT_SHA256 = "a9038a3385630233e873b8a35914545e3a261714babbd25d5dcf75b680bcff85"
ACQUIRED_MANUAL = "2026-12-16T08:31:41Z"
ACQUIRED_VPX = "2026-12-16T09:49:30Z"

IMAGE_DERIVATIONS = {
	"switch-locations.webp": (
		"5dfb08c78b7a40697229b0b8ad3960392b2bc002a8cad2b9f7d62a6eedd65ee0",
		"Bally_1991_Party_Zone_Manual.pdf page 103, crop box 0.44,0.08,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 549, 2550px across 8.50in), rendered at 277 dpi, capped to 1200px wide, grayscale, 1201x2559 WebP quality 80",
	),
	"solenoid-flasher-locations.webp": (
		"4289f5d19d3413174bea2e0505aa801ce09b19d3972f1028545273cb417a6f6e",
		"Bally_1991_Party_Zone_Manual.pdf page 105, crop box 0.52,0.14,0.96,0.85, scanned page rendered at its native resolution (embedded image xref 559, 2550px across 8.50in), rendered at 300 dpi, grayscale, 1122x2343 WebP quality 80",
	),
	"lamp-locations.webp": (
		"329e090872555e7860de8bb06047693b61157307c4609c15ae41fcaf3b00b1b6",
		"Bally_1991_Party_Zone_Manual.pdf page 101, crop box 0.45,0.08,0.96,0.9, scanned page rendered at its native resolution (embedded image xref 537, 2550px across 8.50in), rendered at 277 dpi, capped to 1200px wide, grayscale, 1201x2498 WebP quality 80",
	),
	"motor-opto-schematic.webp": (
		"1a90fbd9e2135f32301bd09002a3b4318e45231211f87de00f3047a904d388db",
		"Bally_1991_Party_Zone_Manual.pdf page 112, crop box 0.11,0.4,0.75,0.86, scanned page rendered at its native resolution (embedded image xref 596, 2550px across 8.50in), rendered at 202 dpi, capped to 1100px wide, grayscale, 1101x1024 WebP quality 80",
	),
	"high-driver-schematic.webp": (
		"8b48c08ed88958cba7d6731203467c02d247afb15c96b2f0e1a1ebe09541f6a7",
		"Bally_1991_Party_Zone_Manual.pdf page 113, crop box 0.14,0.44,0.95,0.84, scanned page rendered at its native resolution (embedded image xref 601, 2550px across 8.50in), rendered at 160 dpi, capped to 1100px wide, grayscale, 1101x704 WebP quality 80",
	),
}

DEDICATED_SWITCHES = {
	1: ("Left Coin Chute", "Orange-Brown", "J205-1", "U17-5", "s_coin_1", ["cabinet.coin"]),
	2: ("Center Coin Chute", "Orange-Red", "J205-2", "U17-7", "s_coin_2", ["cabinet.coin"]),
	3: ("Right Coin Chute", "Orange-Black", "J205-3", "U17-11", "s_coin_3", ["cabinet.coin"]),
	4: ("4th Coin Chute", "Orange-Yellow", "J205-4", "U17-9", "s_coin_4", ["cabinet.coin"]),
	5: ("Escape / Service Credits", "Orange-Green", "J205-6", "U16-9", "s_escape", ["cabinet.service"]),
	6: ("Down / Volume Down", "Orange-Blue", "J205-7", "U16-11", "s_down", ["cabinet.service"]),
	7: ("Up / Volume Up", "Orange-Violet", "J205-8", "U16-7", "s_up", ["cabinet.service"]),
	8: ("Enter / Begin Test", "Orange-Gray", "J205-9", "U16-5", "s_enter", ["cabinet.service"]),
}

SW_COL_WIRING = {
	1: ("Green-Brown", "J206-1"), 2: ("Green-Red", "J206-2"), 3: ("Green-Orange", "J206-3"), 4: ("Green-Yellow", "J206-4"),
	5: ("Green-Black", "J206-5"), 6: ("Green-Blue", "J206-6"), 7: ("Green-Violet", "J206-7"), 8: ("Green-Gray", "J206-9"),
}
SW_ROW_WIRING = {
	1: ("White-Brown", "J208-1", "U18-11"), 2: ("White-Red", "J208-2", "U18-9"),
	3: ("White-Orange", "J208-3", "U18-5"), 4: ("White-Yellow", "J208-4", "U18-7"),
	5: ("White-Green", "J208-5", "U19-11"), 6: ("White-Blue", "J208-7", "U19-9"),
	7: ("White-Violet", "J208-8", "U19-5"), 8: ("White-Gray", "J208-9", "U19-7"),
}

# (label, switch_type, part_number, assembly_part_number, location, note)
MATRIX_SWITCHES: dict[int, tuple[str, str, str | None, str | None, str, str | None]] = {
	11: ("Right Flipper", "opto", None, None, "Power Driver Board (conventional relay-flipper build)",
		"On the conventional relay-flipper build (L-1..L-3), matrix switch 11 is the Power Driver Board lane-change optocoupler (p. 3-2); Switch Locations (p. 2.41) lists the cabinet flipper button (SW-10A-48 / A-9990-1) on this row. Under pzGameData (FLIP_SWNO(12,11)), PinMAME copies Fliptronic button 112 into switch 11 on every update; a recreation drives 112, not 11."),
	12: ("Left Flipper", "opto", None, None, "Power Driver Board (conventional relay-flipper build)",
		"On the conventional relay-flipper build (L-1..L-3), matrix switch 12 is the Power Driver Board lane-change optocoupler (p. 3-2); Switch Locations (p. 2.41) lists the cabinet flipper button (SW-10A-48 / A-9990-1) on this row. Under pzGameData (FLIP_SWNO(12,11)), PinMAME copies Fliptronic button 114 into switch 12 on every update; a recreation drives 114, not 12."),
	13: ("Start Button", "button", None, "20-9663-1", "cabinet front", "T.1 names it START BUTTON."),
	14: ("Plumb Bob Tilt", "tilt", None, "20-6502-A", "cabinet left interior", "T.1 names it PLUMB BOB TILT. Script binds vpmNudge.TiltSwitch = 14."),
	16: ("HA 1", "leaf", None, "B-12912-24", "upper right playfield standup bank (top)", "T.1 names it HA - 1."),
	17: ("HA 2", "leaf", None, "B-12912-24", "upper right playfield standup bank (middle)", "T.1 names it HA - 2."),
	18: ("HA 3", "leaf", None, "B-12912-24", "upper right playfield standup bank (bottom)", "T.1 names it HA - 3."),
	21: ("Slam Tilt", "tilt", None, "27-1066", "coin door interior", "T.1 names it SLAM TILT; Switch Locations prints Slam Switch."),
	22: ("Coin Door Closed", "microswitch", None, "A-8630", "coin door frame",
		"Closed (public 1) during normal play; open (public 0) when the coin door is opened for service-button navigation."),
	23: ("Ticket Opto", "opto", None, None, "optional ticket dispenser interface",
		"Switch Matrix prints Ticket Opto and T.1 names it TICKET OPTO., while Switch Locations prints Not Used under Switch Assy. Optional on non-redemption machines."),
	24: ("Always Closed", "other", None, "A-8630", "coin door interface board",
		"Permanent closed reference contact used by WPC CPU switch-matrix diagnostics; must be held active (1) at startup."),
	26: ("Bop B", "microswitch", "5647-12693-18", "A-12687", "top rollover lane B (left)", "T.1 names it BOP - B."),
	27: ("Bop O", "microswitch", "5647-12693-18", "A-12687", "top rollover lane O (center)", "T.1 names it BOP - O."),
	28: ("Bop P", "microswitch", "5647-12693-18", "A-12687", "top rollover lane P (right)", "T.1 names it BOP - P."),
	31: ("Back Ramp Switch", "microswitch", "5647-12693-21", "A-14860", "top of left Ozone ramp before Back Ball Popper", "T.1 names it BACK RAMP SWITCH."),
	34: ("EDM Qual. 1", "leaf", None, "B-12912-21", "left 5-target bank (top, Eat-Drink-Be Merry)", "T.1 names it EDM QUAL. - 1."),
	35: ("EDM Qual. 2", "leaf", None, "B-12912-21", "left 5-target bank (2nd)", "T.1 names it EDM QUAL. - 2."),
	36: ("EDM Qual. 3", "leaf", None, "B-12912-21", "left 5-target bank (3rd)", "T.1 names it EDM QUAL. - 3."),
	37: ("EDM Qual. 4", "leaf", None, "B-12912-21", "left 5-target bank (4th)", "T.1 names it EDM QUAL. - 4."),
	38: ("EDM Qual. 5", "leaf", None, "B-12912-21", "left 5-target bank (bottom)", "T.1 names it EDM QUAL. - 5."),
	41: ("Back Ball Popper", "microswitch", "5647-12693-24", "A-14863", "top center back panel ball popper cup", "T.1 names it BACK BALL POPPER."),
	42: ("Right Ball Popper", "microswitch", "SW-1A-167", "A-11657", "upper right ball popper cup", "T.1 names it RT. BALL POPPER."),
	43: ("Left Jet Bumper", "leaf", "SW-1A-187", "B-13267", "upper left jet bumper", "T.1 names it LEFT JET BUMPER and fires solenoid 11 on closure."),
	44: ("Right Jet Bumper", "leaf", "SW-1A-187", "B-13267", "upper right jet bumper", "T.1 names it RIGHT JET BUMPER and fires solenoid 12 on closure."),
	45: ("Bottom Jet Bumper", "leaf", "SW-1A-187", "B-13267", "lower center jet bumper", "T.1 names it BOTTOM JET BUMP and fires solenoid 13 on closure."),
	51: ("Head Opto 1", "opto", "5490-12451-00", "A-14766", "Captain B. Zarr Motor Opto Switch board under playfield",
		"Mounted on A-14766 (p. 3-4); matrix cell is unshaded in p. 2.40. PinMAME invSw[5] = 0x07 inverts 51-53 so public 0 is raw closed (beam clear) and public 1 is raw open (beam blocked). T.1 names HEAD OPTO. - 1 on the 1 -> 0 edge. Projected onto Primitive.pDJHead."),
	52: ("Head Opto 2", "opto", "5490-12451-00", "A-14766", "Captain B. Zarr Motor Opto Switch board under playfield",
		"Mounted on A-14766 (p. 3-4); matrix cell is unshaded in p. 2.40. PinMAME invSw[5] = 0x07 inverts 51-53 so public 0 is raw closed and public 1 is raw open. T.1 names HEAD OPTO. - 2 on the 1 -> 0 edge. Projected onto Primitive.pDJHead."),
	53: ("Head Opto 3", "opto", "5490-12451-00", "A-14766", "Captain B. Zarr Motor Opto Switch board under playfield",
		"Mounted on A-14766 (p. 3-4); matrix cell is unshaded in p. 2.40. PinMAME invSw[5] = 0x07 inverts 51-53 so public 0 is raw closed and public 1 is raw open. T.1 names HEAD OPTO. - 3 on the 1 -> 0 edge. Projected onto Primitive.pDJHead."),
	54: ("Left Return Lane", "microswitch", "5647-12693-19", "A-12688-1", "left inlane", "T.1 names it LEFT RETURN LANE."),
	55: ("Left Drain", "microswitch", "5647-12693-19", "A-12688-1", "left outlane", "T.1 names it LEFT DRAIN."),
	56: ("End Zone Target", "leaf", None, "A-14604-20", "mid-left standup target", "T.1 names it END ZONE TARGET."),
	57: ("Right Return Lane", "microswitch", "5647-12693-19", "A-12688-1", "right inlane", "T.1 names it RT. RETURN LANE."),
	58: ("Right Drain", "microswitch", "5647-12693-19", "A-12688-1", "right outlane", "T.1 names it RIGHT DRAIN."),
	61: ("Shooter Lane", "microswitch", "5647-12693-04", "A-11619", "plunger lane", "T.1 names it SHOOTER LANE."),
	62: ("Lane To Top", "microswitch", "5647-12696-19", "A-12688", "upper left loop rollover (Dancin' Dummy lane)",
		"T.1 names it LANE TO TOP. Switch Locations prints 5647-12696-19 (likely a misprint for 5647-12693-19)."),
	63: ("Out Of Control", "microswitch", "5647-12693-19", "A-12688", "right orbit/lane rollover behind Way-Out-Of-Control bank", "T.1 names it OUT OF CONTROL."),
	64: ("Top Rebound", "leaf", None, "A-4834-J", "mid-left rubber rebound switch", "T.1 names it TOP REBOUND."),
	65: ("Skill Shot", "microswitch", "5647-12693-19", "A-12688", "upper right skill-shot rollover lane", "T.1 names it SKILL SHOT."),
	66: ("Request", "leaf", None, "A-14793-19", "center-left standup target beside D.J. Eject", "T.1 names it REQUEST."),
	67: ("D.J. Eject", "microswitch", "5647-12133-11", "A-9381-R", "center saucer hole (Request Time)", "T.1 names it D.J. EJECT."),
	68: ("Time", "leaf", None, "A-14793-19", "center-right standup target beside D.J. Eject", "T.1 names it TIME."),
	71: ("Cottage Entrance", "microswitch", "5647-12693-36", "A-14930", "Cosmic Cottage entry switch", "T.1 names it COTTAGE ENTRANCE."),
	72: ("Enter Left Ramp", "microswitch", "5647-12693-36", "A-14860", "entrance of left Ozone ramp", "T.1 names it ENTER LEFT RAMP."),
	73: ("Left Sling", "leaf", "SW-1A-114", "A-4834-H", "left slingshot",
		"Switch Locations (p. 2.41) prints Left Sling and T.1 names it LEFT SLING while firing solenoid 15; Switch Matrix (p. 2.40) misprints Left Ozone."),
	74: ("Right Sling", "leaf", "SW-1A-114", "A-4834-H", "right slingshot",
		"Switch Locations (p. 2.41) prints Right Sling and T.1 names it RIGHT SLING while firing solenoid 16; Switch Matrix (p. 2.40) misprints Right Ozone."),
	75: ("Outhole", "microswitch", "5647-12133-12", "A-10417", "bottom drain outhole", "T.1 names it OUTHOLE."),
	76: ("Trough 1", "microswitch", "5647-12693-08", "A-11680", "ball trough right (ball release end)",
		"T.1 names it TROUGH 1. Modeled inside virtual cvpmBallStack (bsTrough) in the retained VPX, so unplaced."),
	77: ("Trough 2", "microswitch", "5647-09957-00", "B-8925", "ball trough center",
		"T.1 names it TROUGH 2. Modeled inside virtual cvpmBallStack (bsTrough) in the retained VPX, so unplaced."),
	78: ("Trough 3", "microswitch", "5647-09957-00", "B-8925", "ball trough left (outhole end)",
		"T.1 names it TROUGH 3. Modeled inside virtual cvpmBallStack (bsTrough) in the retained VPX, so unplaced."),
	81: ("Way", "leaf", None, "B-12912-20", "right 4-target bank (top)", "T.1 names it WAY."),
	82: ("Out", "leaf", None, "B-12912-21", "right 4-target bank (2nd)", "T.1 names it OUT."),
	83: ("Of", "leaf", None, "B-12912-19", "right 4-target bank (3rd)", "T.1 names it OF."),
	84: ("Control", "leaf", None, "B-12912-22", "right 4-target bank (bottom)", "T.1 names it CONTROL."),
	85: ("2nd Cottage Switch", "microswitch", "5647-12693-19", "A-12688-1", "upper right lane behind Cosmic Cottage", "T.1 names it 2ND COTTAGE SW."),
}
UNUSED_MATRIX_SWITCHES = {15, 25, 32, 33, 46, 47, 48, 86, 87, 88}

# Solenoids 1-28: (label, kind, wire, conn, transistor, part, assy, qty, power_wire, power_conn, voltage, location, note)
SOLENOIDS_1_28: dict[int, tuple[Any, ...]] = {
	1: ("Back Ball Popper", "coil", "Violet-Brown", "J130-1", "Q82", "AE-26-1200", "A-14863", 1, "Violet-Yellow", "J107-3", 50,
		"top center back panel", "T.4 01 BACK BALL POPPER. Operations Manual (pp. 2.28, 2.42, 2.43) prints AE-26-1200; Operator's Handbook (p. 4) prints AE-26-900."),
	2: ("Right Ball Popper", "coil", "Violet-Red", "J130-2", "Q80", "AE-26-1200", "D-11335-4", 1, "Violet-Yellow", "J107-3", 50,
		"upper right playfield", "T.4 02 RT. BALL POPPER. Page 2.22 and 2.43 print D-11335-4; p. 2.4 prints D-11335-2."),
	3: ("D.J. Mouth", "coil", "Violet-Orange", "J130-4", "Q78", "AE-26-1500", "A-15008", 1, "Violet-Yellow", "J107-3", 50,
		"Captain B. Zarr head assembly", "T.4 03 D.J. MOUTH. Page 2.31 lists AE-26-1500 in Head Mechanism Assembly A-15008; p. 2.43 prints A-14757. Projected onto Primitive.pDJHead."),
	4: ("D.J. Eject", "coil", "Violet-Yellow", "J130-5", "Q76", "AE-26-1200", "B-9361-R-1", 1, "Violet-Yellow", "J107-3", 50,
		"center saucer (Request Time)", "T.4 04 D.J. EJECT. Coil & Bracket Assy. B-9362-L-2 on Ball Eject Assembly B-9361-R-1."),
	5: ("Dancin' Dummy", "coil", "Violet-Green", "J130-6", "Q64", "AE-26-1200", "A-14808", 1, "Violet-Yellow", "J107-3", 50,
		"upper left playfield", "T.4 05 DANCIN' DUMMY. Bounces Dancing Dummy Assembly A-14803 via push rod A-14882."),
	6: ("Comic Mouth", "coil", "Violet-Blue", "J130-7", "Q66", "AE-30-2000", "A-14983", 1, "Violet-Yellow", "J107-3", 50,
		"upper right back panel", "T.4 06 COMIC MOUTH. Actuates Robotic Comic Jaw 03-8599 in Mandible Mechanism Assembly A-14983."),
	7: ("Knocker", "coil", "Violet-Black", "J130-8", "Q68", "AE-23-800", "B-10686-1", 1, "Violet-Yellow", "J107-3", 50,
		"backbox upper left", "T.4 07 KNOCKER. Mounted inside backbox (p. 2.3)."),
	8: ("Unused Solenoid 08", "coil", None, None, None, None, None, None, None, None, None,
		"unfitted", "Printed Not Used in Solenoid/Flasher Table (p. 2.42) and Locations (p. 2.43). T.4 sweeps address 8 while displaying NOT USED."),
	9: ("Outhole", "coil", "Brown-Black", "J127-1", "Q58", "AE-27-1200", "A-8039-3", 1, "Violet-Orange", "J107-2", 50,
		"bottom drain outhole", "T.4 09 OUTHOLE."),
	10: ("Ball Release", "coil", "Brown-Red", "J127-3", "Q56", "AE-26-1200", "B-9362-L-2", 1, "Violet-Orange", "J107-2", 50,
		"trough to shooter lane", "T.4 10 BALL RELEASE. Feeds Ball Shooter Assy. C-9638."),
	11: ("Left Jet Bumper", "coil", "Brown-Orange", "J127-4", "Q54", "AE-26-1200", "A-12842-4", 1, "Violet-Orange", "J107-2", 50,
		"upper left jet bumper", "T.4 11 LEFT JET BUMPER. Fired by ROM on switch 43 closure."),
	12: ("Right Jet Bumper", "coil", "Brown-Yellow", "J127-5", "Q52", "AE-26-1200", "A-12842-4", 1, "Violet-Orange", "J107-2", 50,
		"upper right jet bumper", "T.4 12 RIGHT JET BUMPER. Fired by ROM on switch 44 closure."),
	13: ("Bottom Jet Bumper", "coil", "Brown-Green", "J127-6", "Q50", "AE-26-1200", "A-12842-4", 1, "Violet-Orange", "J107-2", 50,
		"lower center jet bumper", "T.4 13 BOTTOM JET BUMP. Fired by ROM on switch 45 closure."),
	14: ("Unused Solenoid 14", "coil", None, None, None, None, None, None, None, None, None,
		"unfitted", "Printed Not Used in Solenoid/Flasher Table (p. 2.42) and Locations (p. 2.43). T.4 sweeps address 14 while displaying NOT USED."),
	15: ("Left Sling", "coil", "Brown-Violet", "J127-8", "Q46", "AE-26-1500", "B-11203-R-1", 1, "Violet-Orange", "J107-2", 50,
		"left slingshot", "T.4 15 LEFT SLING. Fired by ROM on switch 73 closure."),
	16: ("Right Sling", "coil", "Brown-Gray", "J127-9", "Q44", "AE-26-1500", "B-11203-L-1", 1, "Violet-Orange", "J107-2", 50,
		"right slingshot", "T.4 16 RIGHT SLING. Fired by ROM on switch 74 closure."),
	17: ("Cottage Flasher", "flasher", "Black-Brown", "J125-1, J126-1", "Q42", "24-8802 (#906)", "A-14495", 2, "Red-White", "J107-6", 20,
		"Cosmic Cottage playfield (1) and backbox insert (1)",
		"T.5 17 COTTAGE FLSH. - 2. Interboard Wiring (p. 3-8) routes J125-1 to playfield and J126-1 to backbox. Retained VPX uses non-bulb glow lights (f17/f17a/f17b), so unplaced."),
	18: ("Rocket Flashers", "flasher", "Black-Red", "J125-2, J126-2", "Q40", "24-8802 (#906)", "C-13337", 2, "Red-White", "J107-6", 20,
		"left ramp Rocket dome (1) and backbox insert (1)",
		"T.5 18 ROCKET FLSH. - 2. Playfield dome placed at Primitive.Flasherbase2; backbox bulb is counted in quantity (2) only."),
	19: ("Out Of Control Flashers", "flasher", "Black-Orange", "J125-3, J126-3", "Q38", "24-8704 (#89)", "A-8798 / A-9302", 2, "Red-White", "J107-6", 20,
		"right playfield (19a, 19b)",
		"T.5 19 W.O.O.C. FLSH. - 2. Solenoid Locations draws 19a and 19b on the right playfield. Retained VPX models only a single non-bulb glow light (f19), so unplaced."),
	20: ("Comic Flasher", "flasher", "Black-Yellow", "J125-5, J126-4", "Q36", "24-8802 (#906)", "A-12336-1", 2, "Red-White", "J107-6", 20,
		"upper right Comic area (1) and backbox insert (1)",
		"T.5 20 COMIC FLSH. - 2. Interboard Wiring routes J125-5 to playfield and J126-4 to backbox. Retained VPX uses non-bulb glow light (f20), so unplaced."),
	21: ("Ozone Flashers", "flasher", "Blue-Green", "J125-6, J126-5", "Q28", "24-8802 (#906)", "C-13337", 2, "Red-White", "J107-6", 20,
		"top center back panel Ozone dome (1) and backbox insert (1)",
		"T.5 21 OZONE FLSH. - 2. Playfield dome placed at Primitive.Flasherbase1; backbox bulb is counted in quantity (2) only."),
	22: ("Right Side Flashers", "flasher", "Blue-Black", "J125-7, J126-6", "Q30", "24-8704 (#89), 24-8802 (#906)", "A-8798", 3, "Red-White", "J107-6", 20,
		"right playfield (2 x #89) and backbox insert (1 x #906)",
		"T.5 22 RT. SIDE FLSH. - 3. Solenoid Locations shows two playfield callouts (22) plus Backbox Insert #906. Retained VPX uses non-bulb glow lights (f22/f22a), so unplaced."),
	23: ("Head On/Off", "motor", "Blue-Violet", "J126-7", "Q34", "14-7968", "A-14768", 1, "Gray-Yellow", "J118-2", 12,
		"Captain B. Zarr head motor enable (via A-14768 High Driver Board J1-1)",
		"Enables the 12V DC head motor 14-7968 through High Current Driver Board A-14768 (p. 3-5, p. 3-6). Pages 2.42/2.43 misprint AE-26-1500 and A-14766 on this row. Projected onto Primitive.pDJHead."),
	24: ("Head Direction", "control_signal", "Blue-Gray", "J126-8", "Q32", None, "A-14768", None, "Gray-Yellow", "J118-2", 12,
		"High Driver Board A-14768 J1-2 (direction input for head motor 14-7968)",
		"Selects rotation direction of the single 12V DC head motor 14-7968 (counted on Sol 23) via A-14768 J1-2 (1 = left toward pos. 6, 0 = right toward pos. 0 in PinMAME pz_handleMech). Page 2.43 misprints A-14766."),
	25: ("Boppers Flasher", "flasher", "Blue-Brown", "J122-1", "Q26", "24-8704 (#89)", "A-9302", 1, "Red-White", "J107-6", 20,
		"top center above jet bumpers",
		"T.5 25 BOPPERS FLASHER. Single #89 flasher on playfield (J122-1 only). Retained VPX uses non-bulb glow light (f25), so unplaced."),
	26: ("Left Side Flashers", "flasher", "Blue-Red", "J122-2, J123-3", "Q24", "24-8704 (#89), 24-8802 (#906)", "A-8798", 3, "Red-White", "J107-6", 20,
		"left playfield (2 x #89) and backbox insert (1 x #906)",
		"T.5 26 LT. SIDE FLSH. - 3. Solenoid Locations shows two playfield callouts (26) plus Backbox Insert #906. Retained VPX uses non-bulb glow lights (f26/f26a/f26b), so unplaced."),
	27: ("Top Left Flashers", "flasher", "Blue-Orange", "J122-3, J123-4", "Q22", "24-8704 (#89), 24-8802 (#906)", "A-8798", 3, "Red-White", "J107-6", 20,
		"upper/mid-left playfield (2 x #89) and backbox insert (1 x #906)",
		"T.5 27 TOP LT. FLSH. - 3. Solenoid Locations shows two playfield callouts (27) plus Backbox Insert #906. Retained VPX uses non-bulb glow lights (f27/f27a/f27b), so unplaced."),
	28: ("D.J. Flasher", "flasher", "Blue-Yellow", "J122-4, J123-5", "Q20", "24-8802 (#906)", "A-12336-1", 2, "Red-White", "J107-6", 20,
		"Captain B. Zarr head area (1) and backbox insert (1)",
		"T.5 28 D.J. FLSH. - 2. Interboard Wiring routes J122-4 to playfield and J123-5 to backbox. Retained VPX uses non-bulb glow light (f28), so unplaced."),
}

LAMP_COL_WIRING = {
	1: ("Yellow-Brown", "J137-1", "Q98"), 2: ("Yellow-Red", "J137-2", "Q97"),
	3: ("Yellow-Orange", "J137-3", "Q96"), 4: ("Yellow-Black", "J137-4", "Q95"),
	5: ("Yellow-Green", "J137-5", "Q94"), 6: ("Yellow-Blue", "J137-6", "Q93"),
	7: ("Yellow-Violet", "J137-7", "Q92"), 8: ("Yellow-Gray", "J137-9", "Q91"),
}
LAMP_ROW_WIRING = {
	1: ("Red-Brown", "J133-1", "Q90"), 2: ("Red-Black", "J133-2", "Q89"),
	3: ("Red-Orange", "J133-4", "Q88"), 4: ("Red-Yellow", "J133-5", "Q87"),
	5: ("Red-Green", "J133-6", "Q86"), 6: ("Red-Blue", "J133-7", "Q85"),
	7: ("Red-Violet", "J133-8", "Q84"), 8: ("Red-Gray", "J133-9", "Q83"),
}

# (label, bulb_part, assy_part, note)
LAMPS: dict[int, tuple[str, str | None, str | None, str | None]] = {
	11: ("End Zone", "24-6549 (#44)", "A-11271", None),
	12: ("Extra Ball", "24-6549 (#44)", "A-11271", None),
	13: ("Shoot Again", "24-6549 (#44)", "A-11754", None),
	14: ("Ramp Eat", "24-6549 (#44)", "A-11271", None),
	15: ("2X Playfield", "24-6549 (#44)", "A-11271", None),
	16: ("HA 1", "24-8768 (#555)", "A-14781", None),
	17: ("HA 2", "24-8768 (#555)", "A-14781", None),
	18: ("HA 3", "24-8768 (#555)", "A-14781", None),
	21: ("5 Million", "24-8768 (#555)", "A-14778", None),
	22: ("Boppers 1 Million", "24-8768 (#555)", "A-14778", None),
	23: ("10X Playfield", "24-8768 (#555)", "A-14778", None),
	24: ("Special", "24-8768 (#555)", "A-14778", None),
	25: ("Jets Equal Million", "24-6549 (#44)", "A-11271", None),
	26: ("Bop B", "24-6549 (#44)", "A-11271", None),
	27: ("Bop O", "24-6549 (#44)", "A-11271", None),
	28: ("Bop P", "24-6549 (#44)", "A-11271", None),
	31: ("Party Animals", "24-8768 (#555)", "A-14779", None),
	32: ("Party Monsters", "24-8768 (#555)", "A-14779", "Lamp Matrix prints Party Monster; Lamp Locations and T.8 print Party Monsters."),
	33: ("Party Dudes", "24-8768 (#555)", "A-14779", None),
	34: ("EDM Qual. 1", "24-8768 (#555)", "A-14775", None),
	35: ("EDM Qual. 2", "24-8768 (#555)", "A-14775", None),
	36: ("EDM Qual. 3", "24-8768 (#555)", "A-14775", None),
	37: ("EDM Qual. 4", "24-8768 (#555)", "A-14775", None),
	38: ("EDM Qual. 5", "24-8768 (#555)", "A-14775", None),
	41: ("Big Bang", "24-6549 (#44)", "A-11271", None),
	42: ("Fuel 1", "24-8768 (#555)", "A-14774", None),
	43: ("Fuel 2", "24-8768 (#555)", "A-14774", None),
	44: ("Fuel 3", "24-8768 (#555)", "A-14774", None),
	45: ("Fuel 4", "24-8768 (#555)", "A-14774", None),
	46: ("Fuel 5", "24-8768 (#555)", "A-14774", None),
	47: ("Fuel 6", "24-8768 (#555)", "A-14774", None),
	48: ("Fuel 7", "24-8768 (#555)", "A-14774", None),
	51: ("Dance Contest", "24-8768 (#555)", "A-14780", None),
	52: ("Left Fuel 1", "24-8768 (#555)", "A-14780", None),
	53: ("Left Fuel 2", "24-8768 (#555)", "A-14780", None),
	54: ("Left Fuel 3", "24-8768 (#555)", "A-14780", None),
	55: ("Way", "24-8768 (#555)", "A-14777", None),
	56: ("Out", "24-8768 (#555)", "A-14777", None),
	57: ("Of", "24-8768 (#555)", "A-14777", None),
	58: ("Control", "24-8768 (#555)", "A-14777", None),
	61: ("Request", "24-6549 (#44)", "A-11754", None),
	62: ("Time", "24-6549 (#44)", "A-11754", None),
	63: ("Make A Request", "24-6549 (#44)", "A-11271", None),
	64: ("Be Merry", "24-6549 (#44)", "A-11271", None),
	65: ("Bonus 2X", "24-8768 (#555)", "A-14776", "T.8 names it BONUS - 2X and manual Rules (p. A-9) describe 2X/4X/6X/8X; Lamp Matrix/Locations misprint Bonus 5X."),
	66: ("Bonus 4X", "24-8768 (#555)", "A-14776", "T.8 names it BONUS - 4X and manual Rules (p. A-9) describe 2X/4X/6X/8X; Lamp Matrix/Locations misprint Bonus 10X."),
	67: ("Bonus 6X", "24-8768 (#555)", "A-14776", "T.8 names it BONUS - 6X and manual Rules (p. A-9) describe 2X/4X/6X/8X; Lamp Matrix/Locations misprint Bonus 15X."),
	68: ("Bonus 8X", "24-8768 (#555)", "A-14776", "T.8 names it BONUS - 8X and manual Rules (p. A-9) describe 2X/4X/6X/8X; Lamp Matrix/Locations misprint Bonus 20X."),
	71: ("Right Fuel 1", "24-6549 (#44)", "A-11271", None),
	72: ("Right Fuel 2", "24-6549 (#44)", "A-11271", None),
	73: ("Right Fuel 3", "24-6549 (#44)", "A-11271", None),
	74: ("Drink", "24-6549 (#44)", "A-11271", None),
	75: ("Left Bopper", "24-8768 (#555)", "A-14271", "Mounted inside Left Jet Bumper cap; placed at Bumper1."),
	76: ("Right Bopper", "24-8768 (#555)", "A-14271", "Mounted inside Right Jet Bumper cap; placed at Bumper2."),
	77: ("Bottom Bopper", "24-8768 (#555)", "A-14271", "Mounted inside Bottom Jet Bumper cap; placed at Bumper3."),
	78: ("Credit Button", None, "20-9663-1", "Cabinet Start/Credit button lamp fed via cabinet branches J136-2 and J134-9 (p. 3-7)."),
	81: ("Left End Zone", "24-6549 (#44)", "A-11271", None),
	82: ("Right End Zone", "24-6549 (#44)", "A-11271", None),
	83: ("Comic 1", "24-8768 (#555)", "A-14767", "Mounted on 3-Lamp Board A-14767 on Back Panel A-14909 (p. 2.26). Retained VPX binds a parked Flasher sprite (li83), so unplaced."),
	84: ("Comic 2", "24-8768 (#555)", "A-14767", "Mounted on 3-Lamp Board A-14767 on Back Panel A-14909 (p. 2.26). Retained VPX binds a parked Flasher sprite (li84), so unplaced."),
	85: ("Comic 3", "24-8768 (#555)", "A-14767", "Mounted on 3-Lamp Board A-14767 on Back Panel A-14909 (p. 2.26). Retained VPX binds a parked Flasher sprite (li85), so unplaced."),
	86: ("D.J. Eject", "24-6549 (#44)", "A-11754", None),
}

GI_STRINGS = {
	0: ("Red Playfield G.I.", "Brown", "J120-1", "White-Brown", "J120-7", "Q18", "24-6549 (#44)", "A-11905", "playfield (red Big Bang illumination)",
		"ROM T.6 GENERAL ILLUMINATION names public GI 0 RED ILLUM. (WHT-BRN / BRN) and the VPX script binds UpdateGI 0 to aGiRed. Solenoid/Flasher Locations (p. 2.43) swaps strings 01 and 02, printing Left Playfield on 01 and Red Playfield on 02. All 20 lights in aGiRed lack bulb meshes, so GI 0 stays unplaced."),
	1: ("Left Playfield G.I.", "Orange", "J120-2", "White-Orange", "J120-8", "Q10", "24-6549 (#44)", "A-11905", "left playfield",
		"ROM T.6 GENERAL ILLUMINATION names public GI 1 LEFT PFLD ILLUM. (WHT-ORN / ORN) and the VPX script binds UpdateGI 1 to aGiLeft. Solenoid/Flasher Locations (p. 2.43) swaps strings 01 and 02. Placed at the 11 bulb-mesh lights in aGiLeft; bulb count is unvalidated by any factory G.I. drawing."),
	2: ("Right Playfield G.I.", "Yellow", "J120-3", "White-Yellow", "J120-9", "Q14", "24-6549 (#44)", "A-11905", "right playfield",
		"ROM T.6 GENERAL ILLUMINATION names public GI 2 RT. PFLD ILLUM. (WHT-YEL / YEL) and the VPX script binds UpdateGI 2 to aGiRight. Placed at the 11 unique bulb-mesh lights in aGiRight (gi52 appears twice in the collection); bulb count is unvalidated by any factory G.I. drawing."),
	3: ("Lower Backbox Insert G.I.", "Green", "J121-5", "White-Green", "J121-10", "Q16", "24-8768 (#555)", None, "backbox lower insert panel",
		"ROM T.6 GENERAL ILLUMINATION names public GI 3 LOWER BACK. ILLUM. (WHT-GRN / GRN); Interboard Wiring (p. 3-9) routes J121-5/J121-10 To Insert only."),
	4: ("Upper Backbox Insert & Cabinet G.I.", "Violet", "J121-6, J119-3", "White-Violet", "J121-11, J119-1", "Q12", "24-8768 (#555)", None, "backbox upper insert panel and coin door",
		"ROM T.6 GENERAL ILLUMINATION names public GI 4 UPPER BACK. ILLUM. (WHT-VIO / VIO); Interboard Wiring (p. 3-9) routes J121-6 To Insert and J119-3 To Cabinet (return prints J120-11, a misprint for J121-11, plus J119-1 To Cabinet)."),
}

DRIVERS = [
	("pz_d1", "pz_f4", "Party Zone, The (D-1 LED Ghost Fix)", "1991", "Bally", "different",
		"Community LED ghosting patch for conventional relay-flipper L-1; requires non-Fliptronic hardware rather than the Fliptronic I board. Not held locally for harness verification."),
	("pz_d2", "pz_f4", "Party Zone, The (D-2 LED Ghost Fix)", "1991", "Bally", "different",
		"Community LED ghosting patch for conventional relay-flipper L-2; requires non-Fliptronic hardware rather than the Fliptronic I board. Not held locally for harness verification."),
	("pz_d3", "pz_f4", "Party Zone, The (D-3 LED Ghost Fix)", "1991", "Bally", "different",
		"Community LED ghosting patch for conventional relay-flipper L-3; requires non-Fliptronic hardware rather than the Fliptronic I board. Not held locally for harness verification."),
	("pz_f4", None, "Party Zone, The (F-4 Fliptronic)", "1991", "Bally", "identical",
		"Root driver for Fliptronic I solid-state flipper hardware (GEN_WPCFLIPTRON). Verified across T.1, T.4, T.5, T.6, T.8 and T.12 harness runs."),
	("pz_f4pfx", "pz_f4", "Party Zone, The (F-4 Pinball FX)", "2018", "Zen Studios", "identical",
		"Zen Studios Pinball FX F-4 build sharing pzGameData, sound ROMs and display with pz_f4; not held locally for harness verification."),
	("pz_f5", "pz_f4", "Party Zone, The (F-5 LED Ghost Fix)", "1991", "Bally", "identical",
		"Community LED ghosting patch for Fliptronic F-4; not held locally for harness verification."),
	("pz_l1", "pz_f4", "Party Zone, The (L-1)", "1991", "Bally", "different",
		"Factory production ROM for conventional relay-switched WPC-DMD flippers; incompatible with Fliptronic I flipper hardware. Present in authorized ROM library (u6-l1.rom SHA-1 0c14f5902c6c0b3466fb4265a2e1fc6a1050f8d7)."),
	("pz_l2", "pz_f4", "Party Zone, The (L-2)", "1991", "Bally", "different",
		"Factory production ROM for conventional relay-switched WPC-DMD flippers; incompatible with Fliptronic I flipper hardware. Present in authorized ROM library (pz_u6.l2 SHA-1 d0f9a2227c67ddc73111a120a6a19dc5ac218baa)."),
	("pz_l3", "pz_f4", "Party Zone, The (L-3)", "1991", "Bally", "different",
		"Final factory production ROM for conventional relay-switched WPC-DMD flippers; incompatible with Fliptronic I flipper hardware (pz.c explicitly warns not to mix F-4 and L-3). Present in authorized ROM library (pzonel_3.rom SHA-1 73a31deee6b299e5f5479b43210a822009e116d0)."),
]


def _slug(value: str) -> str:
	out = []
	for ch in value.lower():
		if ch.isalnum():
			out.append(ch)
		elif out and out[-1] != "-":
			out.append("-")
	return "".join(out).strip("-")


def _aliases(namespace: str, address: int, extra: list[tuple[str, str]] | None = None) -> list[dict[str, str]]:
	items = [{"namespace": namespace, "value": str(address)}]
	if 0 <= address < 10:
		items.append({"namespace": namespace, "value": f"{address:02d}"})
	if extra:
		for ns, val in extra:
			items.append({"namespace": ns, "value": val})
	return items


def _prov(status: str, *refs: str) -> dict[str, Any]:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def _na(reason: str, *refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": _prov("validated", *refs)}


def _located(pid: str, role: str, xy: list[float], *refs: str) -> dict[str, Any]:
	return {
		"status": "observed",
		"placements": [{
			"id": pid,
			"role": role,
			"space": "playfield",
			"x": xy[0],
			"y": xy[1],
			"provenance": _prov("observed", *refs),
		}],
	}


def _excerpt(root: Path, eid: str, filename: str, locator: str, *, image: str | None = None) -> dict[str, Any]:
	path = EXCERPT_DIR / filename
	rec: dict[str, Any] = {
		"id": eid,
		"locator": locator,
		"path": path.as_posix(),
		"sha256": file_sha256(root / path),
		"method": "manual",
		"transcribed_by": "curate_party_zone",
		"reviewed": True,
	}
	if image is not None:
		img_path = EXCERPT_DIR / image
		expected_sha, derivation = IMAGE_DERIVATIONS[image]
		actual_sha = file_sha256(root / img_path)
		if actual_sha != expected_sha:
			raise ValueError(f"excerpt image drift for {img_path}: {actual_sha} != {expected_sha}")
		rec["image"] = img_path.as_posix()
		rec["image_sha256"] = actual_sha
		rec["image_derivation"] = derivation
	return rec


def _sources(root: Path) -> list[dict[str, Any]]:
	manual_common = {
		"license": "Copyright Midway Manufacturing Company (Bally); factual excerpts only, original retained locally",
		"attribution": "Midway Manufacturing Company (Bally), 1991; archived via IPDB / Wayback Machine",
	}
	runtime_sources = []
	for sid, fname, desc in (
		(RUNTIME_EDGES, "party-zone-pz_f4-switch-edges.json", "T.1 Switch Edges sweep across fitted matrix switches, masked head optos 51-53, and Fliptronic buttons 112/114/116/118"),
		(RUNTIME_SOLENOIDS, "party-zone-pz_f4-solenoid-test.json", "T.4 Solenoid Test sweep across coils 1-16"),
		(RUNTIME_FLASHERS, "party-zone-pz_f4-flasher-test.json", "T.5 Flasher Test sweep across flashers 17-22 and 25-28"),
		(RUNTIME_GI, "party-zone-pz_f4-gi-test.json", "T.6 General Illumination test naming and isolating strings 0-4"),
		(RUNTIME_LAMPS, "party-zone-pz_f4-single-lamps.json", "T.8 Single Lamps walk across all 64 matrix positions 11-88"),
		(RUNTIME_HEAD, "party-zone-pz_f4-head-test.json", "T.12 Head Test stepping through all 7 head positions 0-6 with built-in head mechanics enabled"),
	):
		rpath = RUNTIME_DIR / fname
		runtime_sources.append({
			"id": sid,
			"kind": "runtime_scenario",
			"uri": f"file://{rpath.as_posix()}",
			"revision": REVISION,
			"sha256": file_sha256(root / rpath),
			"locator": f"{rpath.as_posix()} ({desc})",
			"license": "NOASSERTION",
			"attribution": "Local LibPinMAME harness run on user-authorized pz_f4 ROM",
		})
	return [
		{
			"id": CORE_SOURCE,
			"kind": "pinmame_core",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": REVISION,
			"sha256": PZ_C_SHA256,
			"locator": "src/wpc/sims/wpc/full/pz.c:591-693 (drivers, pzGameData, invSw, pz_handleMech); src/wpc/wpc.c:1447-1451 (flasher PWM list)",
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
			"excerpts": [_excerpt(root, "excerpt.party-zone.pinmame-source", "pinmame-source.md", "src/wpc/sims/wpc/full/pz.c and src/wpc/wpc.c")],
		},
		{
			"id": CONTROLLER_SOURCE,
			"kind": "pinmame_core",
			"uri": "file://controllers/pinmame/wpc-fliptronic.json",
			"revision": REVISION,
			"sha256": file_sha256(root / "controllers/pinmame/wpc-fliptronic.json"),
			"locator": "controllers/pinmame/wpc-fliptronic.json (pinmame.wpc-fliptronic address space and normalization)",
			"license": "MIT",
			"attribution": "pinmame-game-defs contributors",
		},
		{
			"id": MANUAL_SOURCE,
			"kind": "manual",
			"uri": "https://web.archive.org/web/20250904113340id_/https://www.ipdb.org/files/1764/Bally_1991_Party_Zone_Manual.pdf",
			"source_id": "1764",
			"revision": "16-20004-101, August 1991",
			"sha256": MANUAL_SHA256,
			"original_filename": "Bally_1991_Party_Zone_Manual.pdf",
			"acquired_at": ACQUIRED_MANUAL,
			"locator": "IPDB 1764 Operations Manual (120 pp., 16-20004-101, Aug 1991)",
			"excerpts": [
				_excerpt(root, "excerpt.party-zone.switch-matrix", "switch-matrix.md", "PDF page 102 (p. 2.40, Switch Matrix)"),
				_excerpt(root, "excerpt.party-zone.switch-locations", "switch-locations.md", "PDF page 103 (p. 2.41, Switch Locations)", image="switch-locations.webp"),
				_excerpt(root, "excerpt.party-zone.solenoid-flasher-table", "solenoid-flasher-table.md", "PDF pages 2 and 104 (p. 2.42, Solenoid/Flasher Table)"),
				_excerpt(root, "excerpt.party-zone.solenoid-flasher-locations", "solenoid-flasher-locations.md", "PDF page 105 (p. 2.43, Solenoid/Flasher Locations)", image="solenoid-flasher-locations.webp"),
				_excerpt(root, "excerpt.party-zone.lamp-matrix", "lamp-matrix.md", "PDF page 100 (p. 2.38, Lamp Matrix)"),
				_excerpt(root, "excerpt.party-zone.lamp-locations", "lamp-locations.md", "PDF page 101 (p. 2.39, Lamp Locations)", image="lamp-locations.webp"),
				_excerpt(root, "excerpt.party-zone.motor-opto-schematic", "motor-opto-and-high-driver.md", "PDF page 112 (p. 3-4, Motor Opto Switch Assy. A-14766)", image="motor-opto-schematic.webp"),
				_excerpt(root, "excerpt.party-zone.high-driver-schematic", "motor-opto-and-high-driver.md", "PDF page 113 (p. 3-5, High Driver Assy. A-14768)", image="high-driver-schematic.webp"),
				_excerpt(root, "excerpt.party-zone.interboard-wiring", "interboard-and-flipper-wiring.md", "PDF pages 110, 114-118 (pp. 3-2, 3-6 to 3-10)"),
				_excerpt(root, "excerpt.party-zone.mechanisms", "mechanisms-and-assemblies.md", "PDF pages 40, 49, 65-67, 78, 83-85, 87-88, 90-94"),
			],
			**manual_common,
		},
		{
			"id": HANDBOOK_SOURCE,
			"kind": "manual",
			"uri": "https://web.archive.org/web/20250908020320id_/https://www.ipdb.org/files/1764/Bally_1991_Party_Zone_Operators_Manual.pdf",
			"source_id": "1764",
			"revision": "16-20004-103A, September 1991",
			"sha256": HANDBOOK_SHA256,
			"original_filename": "Bally_1991_Party_Zone_Operators_Manual.pdf",
			"acquired_at": ACQUIRED_MANUAL,
			"locator": "IPDB 1764 Operator's Handbook (12 pp., 16-20004-103A, Sept 1991)",
			"excerpts": [_excerpt(root, "excerpt.party-zone.handbook-solenoid-table", "solenoid-flasher-table.md", "PDF page 5 (p. 4, Party Zone Solenoid Table)")],
			**manual_common,
		},
		{
			"id": IPDB_SOURCE,
			"kind": "human_review",
			"uri": "https://web.archive.org/web/2024id_/https://www.ipdb.org/machine.cgi?id=1764",
			"source_id": "1764",
			"sha256": IPDB_SHA256,
			"acquired_at": ACQUIRED_MANUAL,
			"locator": "IPDB Machine 1764 (The Party Zone, Bally 1991, Model 20004, 3,862 units)",
			"license": "All rights reserved by IPDB and contributors; factual metadata only",
			"attribution": "Internet Pinball Database (IPDB)",
			"excerpts": [_excerpt(root, "excerpt.party-zone.ipdb-identity", "ipdb-identity.md", "IPDB 1764 machine summary")],
		},
		{
			"id": VPX_TABLE_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/bally/the-party-zone-1991/2090989069_PartyZone(1991)SG1bsoNMod.vpx",
			"sha256": VPX_SHA256,
			"original_filename": "2090989069_PartyZone(1991)SG1bsoNMod.vpx",
			"acquired_at": ACQUIRED_VPX,
			"locator": "2090989069_PartyZone(1991)SG1bsoNMod.vpx (JPSalas v1.0.5 / 32assassin base with SG1bsoN mod; bounds 0..952 x 0..2024)",
			"license": "Community VPX table; retained locally only, not redistributed",
			"attribution": "JPSalas, 32assassin, SG1bsoN",
		},
		{
			"id": VPX_SCRIPT_SOURCE,
			"kind": "vpx_script",
			"uri": "external:pinmame-vpx-sources/bally/the-party-zone-1991/2090989069_PartyZone(1991)SG1bsoNMod/script.vbs",
			"sha256": SCRIPT_SHA256,
			"original_filename": "script.vbs",
			"acquired_at": ACQUIRED_VPX,
			"known_working": False,
			"locator": "Embedded script.vbs from 2090989069_PartyZone(1991)SG1bsoNMod.vpx (cGameName = pz_f4)",
			"license": "Community VPX table script; factual binding excerpts only",
			"attribution": "JPSalas, 32assassin, SG1bsoN",
			"excerpts": [_excerpt(root, "excerpt.party-zone.vpx-script-bindings", "vpx-script-bindings.md", "Embedded script.vbs switch/solenoid/lamp/GI bindings")],
		},
		*runtime_sources,
	]


def _inputs(geom: dict[str, Any]) -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	# Dedicated grounded switches 1-8
	for addr, (label, wire, conn, ic, alias, roles) in sorted(DEDICATED_SWITCHES.items()):
		items.append({
			"id": f"switch.{_slug(label)}",
			"label": label,
			"kind": "switch",
			"binding": {"group": SWITCH, "device": addr},
			"aliases": _aliases("pinmame.switch", addr, [("legacy.vpe", alias)]),
			"normally_closed": False,
			"availability": "used",
			"physical": {"location": "coin door", "switch_type": "button" if addr >= 5 else "microswitch"},
			"wiring": {"board": "WPC CPU Board A-12742-20004", "drive_wire": wire, "drive_connection": conn, "return_component": ic},
			"roles": roles,
			"spatial": _na("cabinet_or_service", MANUAL_SOURCE, CONTROLLER_SOURCE),
			"provenance": _prov("validated", MANUAL_SOURCE, CONTROLLER_SOURCE),
		})
	# Matrix switches 11-88
	for col in range(1, 9):
		col_wire, col_conn = SW_COL_WIRING[col]
		for row in range(1, 9):
			addr = col * 10 + row
			row_wire, row_conn, row_ic = SW_ROW_WIRING[row]
			wiring = {
				"board": "WPC CPU Board A-12742-20004",
				"drive_wire": col_wire,
				"drive_connection": col_conn,
				"return_wire": row_wire,
				"return_connection": row_conn,
				"return_component": row_ic,
			}
			if addr in UNUSED_MATRIX_SWITCHES:
				items.append({
					"id": f"switch.unused-{addr}",
					"label": f"Unused Switch {addr}",
					"kind": "switch",
					"binding": {"group": SWITCH, "device": addr},
					"aliases": _aliases("pinmame.switch", addr),
					"availability": "unused",
					"physical": {"location": "unfitted", "notes": "Printed Not Used in Switch Matrix (p. 2.40) and Switch Locations (p. 2.41)."},
					"wiring": wiring,
					"spatial": _na("unused", MANUAL_SOURCE),
					"provenance": _prov("validated", MANUAL_SOURCE, CORE_SOURCE),
				})
				continue
			label, stype, part, assy, loc, note = MATRIX_SWITCHES[addr]
			phys: dict[str, Any] = {"location": loc, "switch_type": stype}
			if part:
				phys["part_number"] = part
			if assy:
				phys["assembly_part_number"] = assy
			if note:
				phys["notes"] = note
			avail = "optional" if addr == 23 else "used"
			refs = [MANUAL_SOURCE, CORE_SOURCE]
			if addr not in (11, 12, 22, 24):
				refs.append(RUNTIME_EDGES)
			if addr not in (11, 12, 13, 21, 23, 51, 52, 53):
				refs.append(VPX_SCRIPT_SOURCE)
			entry: dict[str, Any] = {
				"id": f"switch.{_slug(label)}",
				"label": label,
				"kind": "constant" if addr == 24 else "switch",
				"binding": {"group": SWITCH, "device": addr},
				"aliases": _aliases("pinmame.switch", addr),
				"normally_closed": True if addr == 24 else False,
				"availability": avail,
				"physical": phys,
				"wiring": wiring,
				"provenance": _prov("validated", *refs),
			}
			if addr == 24:
				entry["constant_active"] = True
				entry["initial_active"] = True
			elif addr == 22:
				entry["initial_active"] = True
			elif addr in (76, 77, 78):
				entry["initial_active"] = True
			if addr in (11, 12, 13, 14, 21, 22, 23):
				entry["spatial"] = _na("cabinet_or_service", MANUAL_SOURCE)
			elif addr == 24:
				entry["spatial"] = _na("constant", MANUAL_SOURCE)
			elif str(addr) in geom["switches"]:
				entry["spatial"] = _located(f"placement.switch.{addr}", "sensor", geom["switches"][str(addr)]["normalized"], VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
			items.append(entry)
	# Fliptronic inputs 111-118
	fliptronic = {
		111: ("Lower Right Flipper EOS", "used", "internal_nonvisual", ("Black-Green", "Black"),
			"Synthesized by PinMAME core_updateSw from core_getSol(sLRFlip) (46, covering both lower-right windings; FLIP_SOL(FLIP_L)). pzGameData.invSw[11] = 0x05 masks bit 0 (111) and bit 2 (113), cancelling wpc.c's WPC_FLIPPERS complement so the ROM sees 111 closed at rest (active in the T.1 grid at public 0, opening while 112 is held; T.1 prints BLK-GRN BLK). Manual p. 2.16 note 2 likewise specifies EOS contacts that open at full flipper stroke, confirming normally_closed = true."),
		112: ("Lower Right Flipper Button", "used", "cabinet_or_service", None, "Cabinet right flipper button. Fires Fliptronic coils 45/46 in T.1 and is copied into matrix switch 11 by PinMAME."),
		113: ("Lower Left Flipper EOS", "used", "internal_nonvisual", ("Black-Blue", "Black"),
			"Synthesized by PinMAME core_updateSw from core_getSol(sLLFlip) (48, covering both lower-left windings; FLIP_SOL(FLIP_L)). pzGameData.invSw[11] = 0x05 masks bit 0 (111) and bit 2 (113), cancelling wpc.c's WPC_FLIPPERS complement so the ROM sees 113 closed at rest (active in the T.1 grid at public 0, opening while 114 is held; T.1 prints BLK-BLU BLK). Manual p. 2.16 note 2 likewise specifies EOS contacts that open at full flipper stroke, confirming normally_closed = true."),
		114: ("Lower Left Flipper Button", "used", "cabinet_or_service", None, "Cabinet left flipper button. Fires Fliptronic coils 47/48 in T.1 and is copied into matrix switch 12 by PinMAME."),
		115: ("Unused Upper Right Flipper EOS", "unused", "unused", None, "The Party Zone has lower flippers only; upper right Fliptronic EOS is unfitted."),
		116: ("Unused Upper Right Flipper Button", "unused", "unused", None, "The Party Zone has lower flippers only; T.1 names no switch and fires no coil when 116 is driven to 1."),
		117: ("Unused Upper Left Flipper EOS", "unused", "unused", None, "The Party Zone has lower flippers only; upper left Fliptronic EOS is unfitted."),
		118: ("Unused Upper Left Flipper Button", "unused", "unused", None, "The Party Zone has lower flippers only; T.1 names no switch and fires no coil when 118 is driven to 1."),
	}
	for addr, (label, avail, reason, wires, note) in sorted(fliptronic.items()):
		entry = {
			"id": f"switch.fliptronic-{addr}",
			"label": label,
			"kind": "switch",
			"binding": {"group": SWITCH, "device": addr},
			"aliases": _aliases("pinmame.switch", addr),
			"availability": avail,
			"physical": {"location": "Fliptronic I flipper interface" if avail == "used" else "unfitted", "switch_type": "button" if addr in (112, 114) else "other", "notes": note},
			"spatial": _na(reason, CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_EDGES),
			"provenance": _prov("validated", CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_EDGES),
		}
		if wires is not None:
			entry["wiring"] = {"board": "WPC Fliptronic I Board", "drive_wire": wires[0], "return_wire": wires[1]}
		if addr in (111, 113):
			entry["normally_closed"] = True
		elif addr in (112, 114):
			entry["normally_closed"] = False
		items.append(entry)
	# DIP switches 1-8
	for bit in range(1, 9):
		items.append({
			"id": f"dip.wpc-{bit}",
			"label": f"CPU Jumper / Country DIP {bit}",
			"kind": "dip_switch",
			"binding": {"group": DIP, "device": bit},
			"aliases": _aliases("pinmame.dip", bit),
			"availability": "used",
			"physical": {"location": "WPC CPU Board A-12742-20004 (W14-W18 country jumpers)", "switch_type": "dip"},
			"spatial": _na("dip_switch", MANUAL_SOURCE, CONTROLLER_SOURCE),
			"provenance": _prov("validated", MANUAL_SOURCE, CONTROLLER_SOURCE),
		})
	return items


def _outputs(geom: dict[str, Any]) -> list[dict[str, Any]]:
	items: list[dict[str, Any]] = []
	# Solenoids & flashers 1-28
	for addr in range(1, 29):
		label, kind, wire, conn, trn, part, assy, qty, pwire, pconn, volt, loc, note = SOLENOIDS_1_28[addr]
		if addr in (8, 14):
			items.append({
				"id": f"solenoid.unused-{addr:02d}",
				"label": label,
				"kind": kind,
				"binding": {"group": COIL, "device": addr},
				"aliases": _aliases("pinmame.solenoid", addr),
				"availability": "unused",
				"physical": {"location": loc, "notes": note},
				"spatial": _na("unused", MANUAL_SOURCE, RUNTIME_SOLENOIDS),
				"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_SOLENOIDS),
			})
			continue
		phys: dict[str, Any] = {"location": loc, "notes": note}
		if qty is not None:
			phys["quantity"] = qty
		if part:
			phys["part_number"] = part
		if assy:
			phys["assembly_part_number"] = assy
		wiring: dict[str, Any] = {
			"board": "WPC Power Driver Board A-12697-1",
			"driver_transistor": trn,
			"drive_wire": wire,
			"drive_connection": conn,
			"power_wire": pwire,
			"power_connection": pconn,
			"nominal_voltage_v": volt,
			"voltage_type": "dc",
		}
		refs = [MANUAL_SOURCE, CORE_SOURCE]
		if addr == 1:
			refs.append(HANDBOOK_SOURCE)
		if addr <= 16:
			refs.append(RUNTIME_SOLENOIDS)
		elif addr in (23, 24):
			pass
		else:
			refs.append(RUNTIME_FLASHERS)
		if addr != 24:
			refs.append(VPX_SCRIPT_SOURCE)
		entry: dict[str, Any] = {
			"id": f"solenoid.{_slug(label)}",
			"label": label,
			"kind": kind,
			"binding": {"group": COIL, "device": addr},
			"aliases": _aliases("pinmame.solenoid", addr),
			"availability": "used",
			"physical": phys,
			"wiring": wiring,
			"provenance": _prov("validated", *refs),
		}
		if addr == 7:
			entry["spatial"] = _na("cabinet_or_service", MANUAL_SOURCE)
		elif addr == 24:
			entry["spatial"] = _na("internal_nonvisual", MANUAL_SOURCE, CORE_SOURCE)
		elif str(addr) in geom["solenoids"]:
			role = "emitter" if kind == "flasher" else "effect"
			entry["spatial"] = _located(f"placement.solenoid.{addr}", role, geom["solenoids"][str(addr)]["normalized"], VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
		items.append(entry)
	# State outputs 29-32
	for addr, label, avail, note, roles in (
		(29, "J111 GPIO Bit 5", "used", "Mirrors WPC_GILAMPS bit 5 (J111 GPIO) in PinMAME.", ["internal.wpc-state"]),
		(30, "J111 GPIO Bit 6", "used", "Mirrors WPC_GILAMPS bit 6 (J111 GPIO) in PinMAME.", ["internal.wpc-state"]),
		(31, "WPC Game-On / Flipper Enable", "used", "Mirrors WPC_GILAMPS bit 7 (or fast-flip flag) in PinMAME.", ["internal.wpc-state"]),
		(32, "Unused WPC State Output 32", "unused", "Always zero on WPC-Fliptronic in PinMAME.", ["internal.unused.wpc-output"]),
	):
		items.append({
			"id": f"solenoid.state-{addr}",
			"label": label,
			"kind": "virtual",
			"binding": {"group": COIL, "device": addr},
			"aliases": _aliases("pinmame.solenoid", addr),
			"availability": avail,
			"physical": {"location": "emulator virtual state", "notes": note},
			"roles": roles,
			"spatial": _na("virtual", CONTROLLER_SOURCE, CORE_SOURCE),
			"provenance": _prov("validated", CONTROLLER_SOURCE, CORE_SOURCE),
		})
	# Fliptronic upper flippers 33-36 (unused) and lower flippers 45-48 (used)
	for addr, label in (
		(33, "Unused Upper Right Flipper Power"),
		(34, "Unused Upper Right Flipper Hold"),
		(35, "Unused Upper Left Flipper Power"),
		(36, "Unused Upper Left Flipper Hold"),
	):
		items.append({
			"id": f"solenoid.fliptronic-{addr}",
			"label": label,
			"kind": "coil",
			"binding": {"group": COIL, "device": addr},
			"aliases": _aliases("pinmame.solenoid", addr),
			"availability": "unused",
			"physical": {"location": "unfitted", "notes": "The Party Zone has lower flippers only."},
			"spatial": _na("unused", MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
			"provenance": _prov("validated", MANUAL_SOURCE, CORE_SOURCE, CONTROLLER_SOURCE),
		})
	for addr in range(37, 45):
		items.append({
			"id": f"solenoid.unused-{addr}",
			"label": f"Unused WPC Output {addr}",
			"kind": "virtual",
			"binding": {"group": COIL, "device": addr},
			"aliases": _aliases("pinmame.solenoid", addr),
			"availability": "unused",
			"physical": {"location": "unfitted", "notes": "WPC-Fliptronic has no LPDC range at 37-44 (core_getSol returns 0)."},
			"roles": ["internal.unused.wpc-output"],
			"spatial": _na("unused", CONTROLLER_SOURCE, CORE_SOURCE),
			"provenance": _prov("validated", CONTROLLER_SOURCE, CORE_SOURCE),
		})
	for addr, label, side in (
		(45, "Lower Right Flipper Power", "right"),
		(46, "Lower Right Flipper Hold", "right"),
		(47, "Lower Left Flipper Power", "left"),
		(48, "Lower Left Flipper Hold", "left"),
	):
		items.append({
			"id": f"solenoid.{_slug(label)}",
			"label": label,
			"kind": "coil",
			"binding": {"group": COIL, "device": addr},
			"aliases": _aliases("pinmame.solenoid", addr),
			"availability": "used",
			"physical": {
				"location": f"lower {side} playfield flipper",
				"quantity": 1,
				"notes": (
					f"Fliptronic I lower {side} flipper winding pulsed by pz_f4 in T.1 when button {112 if side == 'right' else 114} is pressed. "
					"The retained August 1991 manual documents the earlier conventional relay-flipper build (FL-11630 on C-13174-R/L via J109-7/J109-5), "
					"not Fliptronic I board connector pins or Fliptronic coil part numbers, so board wiring is omitted here."
				),
			},
			"spatial": _located(f"placement.solenoid.{addr}", "effect", geom["solenoids"][str(addr)]["normalized"], VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
			"provenance": _prov("validated", CORE_SOURCE, CONTROLLER_SOURCE, RUNTIME_EDGES, VPX_SCRIPT_SOURCE),
		})
	for addr, label, note in (
		(49, "Unused Simulator Shooter Channel 49", "PinMAME simulator-only ball-shooter channel; not a physical output."),
		(50, "Unused Reserved WPC Output 50", "Reserved gap before CORE_FIRSTCUSTSOL (51); always zero."),
	):
		items.append({
			"id": f"solenoid.unused-{addr}",
			"label": label,
			"kind": "virtual",
			"binding": {"group": COIL, "device": addr},
			"aliases": _aliases("pinmame.solenoid", addr),
			"availability": "unused",
			"physical": {"location": "unfitted", "notes": note},
			"roles": ["internal.unused.wpc-output"],
			"spatial": _na("unused", CONTROLLER_SOURCE, CORE_SOURCE),
			"provenance": _prov("validated", CONTROLLER_SOURCE, CORE_SOURCE),
		})
	# Matrix lamps 11-88
	for col in range(1, 9):
		cwire, cconn, ctrn = LAMP_COL_WIRING[col]
		for row in range(1, 9):
			addr = col * 10 + row
			rwire, rconn, rtrn = LAMP_ROW_WIRING[row]
			wiring = {
				"board": "WPC Power Driver Board A-12697-1",
				"driver_transistor": f"{ctrn} / {rtrn}",
				"drive_wire": cwire,
				"drive_connection": cconn if addr != 78 else f"{cconn}, J136-2",
				"return_wire": rwire,
				"return_connection": rconn if addr != 78 else f"{rconn}, J134-9",
				"nominal_voltage_v": 18,
				"voltage_type": "dc",
			}
			if addr in (87, 88):
				items.append({
					"id": f"lamp.unused-{addr}",
					"label": f"Unused Lamp {addr}",
					"kind": "lamp",
					"binding": {"group": LAMP, "device": addr},
					"aliases": _aliases("pinmame.lamp", addr),
					"availability": "unused",
					"physical": {"location": "unfitted", "notes": "Printed Not Used in Lamp Matrix/Locations and named NOT USED in T.8 Single Lamps."},
					"wiring": wiring,
					"spatial": _na("unused", MANUAL_SOURCE, RUNTIME_LAMPS),
					"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_LAMPS),
				})
				continue
			label, bulb, assy, note = LAMPS[addr]
			phys = {"location": "cabinet Start/Credit button" if addr == 78 else ("back panel Robotic Comic 3-lamp board" if addr in (83, 84, 85) else "playfield"), "quantity": 1}
			if bulb:
				phys["part_number"] = bulb
			if assy:
				phys["assembly_part_number"] = assy
			if note:
				phys["notes"] = note
			entry = {
				"id": f"lamp.{_slug(label)}",
				"label": label,
				"kind": "lamp",
				"binding": {"group": LAMP, "device": addr},
				"aliases": _aliases("pinmame.lamp", addr),
				"availability": "used",
				"physical": phys,
				"wiring": wiring,
				"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_LAMPS, VPX_SCRIPT_SOURCE),
			}
			if addr == 78:
				entry["spatial"] = _na("cabinet_or_service", MANUAL_SOURCE, RUNTIME_LAMPS)
			elif str(addr) in geom["lamps"]:
				entry["spatial"] = _located(f"placement.lamp.{addr}", "emitter", geom["lamps"][str(addr)]["normalized"], VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE)
			items.append(entry)
	# General Illumination strings 0-4
	for addr, (label, wire, conn, rwire, rconn, triac, bulb, assy, loc, note) in sorted(GI_STRINGS.items()):
		phys = {"location": loc, "part_number": bulb, "notes": note}
		if assy:
			phys["assembly_part_number"] = assy
		entry = {
			"id": f"gi.{_slug(label)}",
			"label": label,
			"kind": "gi",
			"binding": {"group": GI, "device": addr},
			"aliases": _aliases("pinmame.gi", addr, [("manual.address", f"0{addr + 1}")]),
			"availability": "used",
			"physical": phys,
			"wiring": {
				"board": "WPC Power Driver Board A-12697-1",
				"driver_transistor": triac,
				"drive_wire": wire,
				"drive_connection": conn,
				"return_wire": rwire,
				"return_connection": rconn,
				"nominal_voltage_v": 6.3,
				"voltage_type": "ac",
			},
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_GI, VPX_SCRIPT_SOURCE),
		}
		if addr in (3, 4):
			entry["spatial"] = _na("cabinet_or_service", MANUAL_SOURCE, RUNTIME_GI)
		elif str(addr) in geom["gi"]:
			placements = []
			for idx, b in enumerate(geom["gi"][str(addr)], start=1):
				placements.append({
					"id": f"placement.gi.{addr}.{idx:02d}",
					"role": "emitter",
					"space": "playfield",
					"x": b["normalized"][0],
					"y": b["normalized"][1],
					"provenance": _prov("observed", VPX_TABLE_SOURCE, VPX_SCRIPT_SOURCE),
				})
			entry["spatial"] = {"status": "observed", "placements": placements}
		items.append(entry)
	return items


def _displays() -> list[dict[str, Any]]:
	return [{
		"id": "display.dmd",
		"label": "128x32 Dot Matrix Display",
		"kind": "dmd",
		"controller_index": 0,
		"width": 128,
		"height": 32,
		"physical_location": "cabinet_or_service",
		"spatial": _na("cabinet_or_service", MANUAL_SOURCE, CORE_SOURCE),
		"provenance": _prov("validated", MANUAL_SOURCE, CORE_SOURCE, RUNTIME_EDGES),
	}]


def _mechanisms() -> list[dict[str, Any]]:
	return [
		{
			"id": "mech.ball-trough",
			"label": "3-Ball Outhole and Trough",
			"kind": "kicker",
			"assembly_part_number": "A-8039-3 / B-8925 / C-9638",
			"actuators": ["solenoid.outhole", "solenoid.ball-release"],
			"sensors": ["switch.outhole", "switch.trough-1", "switch.trough-2", "switch.trough-3", "switch.shooter-lane"],
			"behavior": "3-ball game. A drained ball closes Outhole (75) and is kicked by Sol 9 into the trough, rolling down past Trough 3 (78), Trough 2 (77) and Trough 1 (76). Sol 10 (Ball Release) serves the rightmost ball onto Shooter Lane (61) for manual plunging.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.lower-flippers",
			"label": "Lower Left and Right Flippers",
			"kind": "other",
			"assembly_part_number": "C-13174-L / C-13174-R",
			"actuators": ["solenoid.lower-left-flipper-power", "solenoid.lower-left-flipper-hold", "solenoid.lower-right-flipper-power", "solenoid.lower-right-flipper-hold"],
			"sensors": ["switch.fliptronic-114", "switch.fliptronic-113", "switch.fliptronic-112", "switch.fliptronic-111", "switch.left-flipper", "switch.right-flipper"],
			"behavior": "Dual-wound FL-11630 lower flippers. Late-production F-4 units use Fliptronic I solid-state control (buttons 114/112, EOS 113/111, coils 47/48 and 45/46); early L-1..L-3 units use relay-switched 50V flipper power with Power Driver Board opto lane-change switches at 12/11.",
			"provenance": _prov("validated", MANUAL_SOURCE, CORE_SOURCE, RUNTIME_EDGES, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.jet-bumpers",
			"label": "Three Jet Bumpers (Boppers)",
			"kind": "kicker",
			"assembly_part_number": "A-12842-4",
			"actuators": ["solenoid.left-jet-bumper", "solenoid.right-jet-bumper", "solenoid.bottom-jet-bumper"],
			"sensors": ["switch.left-jet-bumper", "switch.right-jet-bumper", "switch.bottom-jet-bumper"],
			"behavior": "Three pop bumpers (Left 43->11, Right 44->12, Bottom 45->13) each illuminated by a #555 cap lamp (75, 76, 77). The ROM fires each bumper coil directly on switch closure, even inside T.1 Switch Edges.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.slingshots",
			"label": "Left and Right Slingshots",
			"kind": "kicker",
			"assembly_part_number": "B-12665",
			"actuators": ["solenoid.left-sling", "solenoid.right-sling"],
			"sensors": ["switch.left-sling", "switch.right-sling"],
			"behavior": "Conventional lower slingshot kickers (Left 73->15, Right 74->16) with AE-26-1500 coils. The ROM fires each coil directly on switch closure.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.back-ball-popper",
			"label": "Back Ball Popper (Ozone Ramp Exit)",
			"kind": "kicker",
			"assembly_part_number": "A-14863",
			"actuators": ["solenoid.back-ball-popper"],
			"sensors": ["switch.enter-left-ramp", "switch.back-ramp-switch", "switch.back-ball-popper"],
			"behavior": "Balls shot up the left Ozone ramp (72) pass Back Ramp Switch (31) and drop into the Back Ball Popper cup (41) on Back Panel A-14909. Sol 1 launches the ball onto wire ramp 12-6984 returning to the left inlane.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.right-ball-popper",
			"label": "Right Ball Popper (Cosmic Cottage / Comic)",
			"kind": "kicker",
			"assembly_part_number": "D-11335-4",
			"actuators": ["solenoid.right-ball-popper"],
			"sensors": ["switch.cottage-entrance", "switch.2nd-cottage-switch", "switch.right-ball-popper"],
			"behavior": "Balls entering Cosmic Cottage (71, 85) or the Supersonic Robotic Comic shot drop into Right Ball Popper (42). Sol 2 kicks the ball upward onto the right wireform returning to the right inlane.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.dj-eject",
			"label": "D.J. Eject Saucer (Request Time)",
			"kind": "kicker",
			"assembly_part_number": "B-9361-R-1",
			"actuators": ["solenoid.d-j-eject"],
			"sensors": ["switch.d-j-eject"],
			"behavior": "Center playfield saucer beneath Captain B. Zarr flanked by Request (66) and Time (68) standups. A captured ball closes 67 and is kicked out toward the left-center playfield by Sol 4.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.captain-b-zarr-head",
			"label": "Captain B. Zarr Rotating Head and Jaw",
			"kind": "motorized",
			"assembly_part_number": "A-14756",
			"actuators": ["solenoid.head-on-off", "solenoid.head-direction", "solenoid.d-j-mouth"],
			"sensors": ["switch.head-opto-1", "switch.head-opto-2", "switch.head-opto-3"],
			"behavior": "12V DC bidirectional motor (14-7968) driven through High Driver Board A-14768 by Sol 23 (Enable/On-Off) and Sol 24 (Direction) rotates Captain B. Zarr's head across 7 positions (0 far right, 3 front, 6 far left) encoded by 3-opto board A-14766 (Sw 51-53, inverted in PinMAME invSw[5] = 0x07). Between Positions 1 and 2, PinMAME pz_handleMech also steps through an eighth transitional band (trick 24..35: raw 010, public (51,52,53) = (1,0,1)) that is not a named T.12 position. Sol 3 (AE-26-1500 in A-15008) opens the spring-return jaw synchronized to speech.",
			"positions": [
				{"id": "pos.right-0", "label": "Position 0 (Far Right)", "sensors": ["switch.head-opto-1", "switch.head-opto-2"], "description": "T.12 HEAD TEST step 7: ROM OPTOS 100 in raw (Opto 3, Opto 2, Opto 1) order; public (51,52,53) = (1,1,0) due to invSw[5]=0x07."},
				{"id": "pos.right-1", "label": "Position 1", "sensors": ["switch.head-opto-1", "switch.head-opto-2", "switch.head-opto-3"], "description": "T.12 HEAD TEST step 1: ROM OPTOS 000 (all three raw open/blocked); public (51,52,53) = (1,1,1)."},
				{"id": "pos.right-2", "label": "Position 2", "sensors": ["switch.head-opto-1"], "description": "T.12 HEAD TEST step 2: ROM OPTOS 110 in raw (Opto 3, Opto 2, Opto 1) order; public (51,52,53) = (1,0,0)."},
				{"id": "pos.front-3", "label": "Position 3 (Front / Center)", "sensors": [], "description": "T.12 HEAD TEST step 3: ROM OPTOS 111 (all three raw closed/clear); public (51,52,53) = (0,0,0)."},
				{"id": "pos.left-4", "label": "Position 4", "sensors": ["switch.head-opto-3"], "description": "T.12 HEAD TEST step 4: ROM OPTOS 011 in raw (Opto 3, Opto 2, Opto 1) order; public (51,52,53) = (0,0,1). T.12 also pulses Sol 3 (MOUTH OPEN) here."},
				{"id": "pos.left-5", "label": "Position 5", "sensors": ["switch.head-opto-2", "switch.head-opto-3"], "description": "T.12 HEAD TEST step 5: ROM OPTOS 001 in raw (Opto 3, Opto 2, Opto 1) order; public (51,52,53) = (0,1,1)."},
				{"id": "pos.left-6", "label": "Position 6 (Far Left)", "sensors": ["switch.head-opto-2"], "description": "T.12 HEAD TEST step 6: ROM OPTOS 101 in raw (Opto 3, Opto 2, Opto 1) order; public (51,52,53) = (0,1,0)."},
			],
			"provenance": _prov("validated", MANUAL_SOURCE, CORE_SOURCE, RUNTIME_EDGES, RUNTIME_SOLENOIDS, RUNTIME_HEAD, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.comic-mouth",
			"label": "Supersonic Robotic Comic Mouth",
			"kind": "toy",
			"assembly_part_number": "A-14983",
			"actuators": ["solenoid.comic-mouth"],
			"sensors": [],
			"behavior": "Back-panel animated jaw (03-8599) driven by AE-30-2000 coil Sol 6 in Mandible Mechanism Assembly A-14983, synchronized to Robotic Comic jokes. Illuminated by Comic 1-3 lamps (83-85) on 3-Lamp Board A-14767. No switch feedback.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
		{
			"id": "mech.dancing-dummy",
			"label": "Dancing Dummy",
			"kind": "toy",
			"assembly_part_number": "A-14808 / A-14803",
			"actuators": ["solenoid.dancin-dummy"],
			"sensors": [],
			"behavior": "AE-26-1200 coil Sol 5 drives vertical push rod A-14882 to bounce articulated crash-test dummy A-14803 (pivoting arms and legs) above the upper-left lane. No switch feedback.",
			"provenance": _prov("validated", MANUAL_SOURCE, RUNTIME_SOLENOIDS, VPX_SCRIPT_SOURCE),
		},
	]


def _relationships() -> list[dict[str, Any]]:
	pairs = [
		("rel.left-jet", "pulse", "switch.left-jet-bumper", "solenoid.left-jet-bumper", (MANUAL_SOURCE, RUNTIME_EDGES)),
		("rel.right-jet", "pulse", "switch.right-jet-bumper", "solenoid.right-jet-bumper", (MANUAL_SOURCE, RUNTIME_EDGES)),
		("rel.bottom-jet", "pulse", "switch.bottom-jet-bumper", "solenoid.bottom-jet-bumper", (MANUAL_SOURCE, RUNTIME_EDGES)),
		("rel.left-sling", "pulse", "switch.left-sling", "solenoid.left-sling", (MANUAL_SOURCE, RUNTIME_EDGES)),
		("rel.right-sling", "pulse", "switch.right-sling", "solenoid.right-sling", (MANUAL_SOURCE, RUNTIME_EDGES)),
		("rel.lower-right-flipper-power", "direct", "switch.fliptronic-112", "solenoid.lower-right-flipper-power", (CORE_SOURCE, RUNTIME_EDGES)),
		("rel.lower-right-flipper-hold", "direct", "switch.fliptronic-112", "solenoid.lower-right-flipper-hold", (CORE_SOURCE, RUNTIME_EDGES)),
		("rel.lower-left-flipper-power", "direct", "switch.fliptronic-114", "solenoid.lower-left-flipper-power", (CORE_SOURCE, RUNTIME_EDGES)),
		("rel.lower-left-flipper-hold", "direct", "switch.fliptronic-114", "solenoid.lower-left-flipper-hold", (CORE_SOURCE, RUNTIME_EDGES)),
		("rel.flipper-copy-right", "direct", "switch.fliptronic-112", "switch.right-flipper", (CORE_SOURCE, CONTROLLER_SOURCE)),
		("rel.flipper-copy-left", "direct", "switch.fliptronic-114", "switch.left-flipper", (CORE_SOURCE, CONTROLLER_SOURCE)),
	]
	return [
		{"id": rid, "kind": kind, "source": src, "destination": dst, "provenance": _prov("validated", *refs)}
		for rid, kind, src, dst, refs in pairs
	]


def _drivers() -> list[dict[str, Any]]:
	items = []
	for did, clone_of, desc, year, mfr, compat, notes in DRIVERS:
		item: dict[str, Any] = {
			"id": did,
			"description": desc,
			"year": year,
			"manufacturer": mfr,
			"flags": 0,
			"physical_compatibility": compat,
			"variant_notes": notes,
		}
		if clone_of:
			item["clone_of"] = clone_of
		items.append(item)
	return items


def build_definition(root: Path = ROOT) -> dict[str, Any]:
	geom = load_json(root / GEOMETRY_SEED_PATH)
	return {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID,
			"name": "The Party Zone",
			"manufacturer": "Bally",
			"year": 1991,
			"kind": "physical_pinball",
			"model_number": "20004",
			"ipdb_id": 1764,
			"opdb_id": "G5oBw-ML3Kw",
			"playfield": {
				"width": geom["bounds"]["right"] - geom["bounds"]["left"],
				"height": geom["bounds"]["bottom"] - geom["bounds"]["top"],
				"units": "vpx",
				"provenance": _prov("observed", VPX_TABLE_SOURCE),
			},
		},
		"coverage": {
			"status": "partial",
			"missing": ["driver_mapping", "spatial_placement", "variant_differences"],
			"dimensions": {
				"catalog_identity": "validated",
				"address_enumeration": "validated",
				"semantic_naming": "validated",
				"physical_wiring": "validated",
				"mechanisms": "validated",
				"variant_coverage": "observed",
				"recreation_knowledge": "validated",
				"spatial_placement": "observed",
			},
		},
		"controller": {
			"platform": "pinmame.wpc-fliptronic",
			"hardware_generation": "0x8",
			"inversion_applied_by_emulator": True,
		},
		"drivers": _drivers(),
		"inputs": _inputs(geom),
		"outputs": _outputs(geom),
		"displays": _displays(),
		"mechanisms": _mechanisms(),
		"relationships": _relationships(),
		"sources": _sources(root),
		"knowledge": {"path": KNOWLEDGE_PATH.as_posix(), "status": "complete"},
		"conflicts": [],
	}


def build_spatial_report(root: Path, definition: dict[str, Any]) -> dict[str, Any]:
	geom = load_json(root / GEOMETRY_SEED_PATH)
	placed_switches = sum(1 for d in definition["inputs"] if (d.get("spatial") or {}).get("status") == "observed")
	placed_solenoids = sum(1 for d in definition["outputs"] if d["binding"]["group"] == COIL and (d.get("spatial") or {}).get("status") == "observed")
	placed_lamps = sum(1 for d in definition["outputs"] if d["binding"]["group"] == LAMP and (d.get("spatial") or {}).get("status") == "observed")
	placed_gi = sum(len((d.get("spatial") or {}).get("placements") or []) for d in definition["outputs"] if d["binding"]["group"] == GI and (d.get("spatial") or {}).get("status") == "observed")
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": MACHINE_ID,
		"source_table": {
			"filename": geom["vpx_filename"],
			"sha256": geom["vpx_sha256"],
			"script_sha256": geom["script_sha256"],
			"extraction_relative_path": geom["extraction_relative_path"],
			"extraction_file_count": geom["extraction_file_count"],
			"extraction_total_bytes": geom["extraction_total_bytes"],
			"extraction_manifest_sha256": geom["extraction_manifest_sha256"],
			"bounds": geom["bounds"],
		},
		"counts": {
			"switches_placed": placed_switches,
			"solenoids_and_flashers_placed": placed_solenoids,
			"lamps_placed": placed_lamps,
			"gi_bulbs_placed": placed_gi,
			"total_playfield_placements": placed_switches + placed_solenoids + placed_lamps + placed_gi,
			"insert_overlays_not_published": len(geom["insert_overlays"]),
		},
		"projections": {
			"captain_b_zarr_head": ["switch.head-opto-1", "switch.head-opto-2", "switch.head-opto-3", "solenoid.d-j-mouth", "solenoid.head-on-off"],
		},
		"blockers": [
			"Trough switches 76-78 are modeled inside a virtual cvpmBallStack (bsTrough) with no individual VPX switch objects.",
			"55 playfield matrix lamps (11-74, 81-82, 86) are insert overlays without bulb meshes in the retained VPX; Comic lamps 83-85 use parked Flasher sprites.",
			"8 playfield flasher circuits (17, 19, 20, 22, 25, 26, 27, 28) use non-bulb-mesh glow Light objects only.",
			"Red Playfield G.I. (string 0, aGiRed) has no bulb-mesh lights, and playfield G.I. strings 1-2 have no factory G.I. location drawing to validate socket counts.",
			"All table placements remain observed pending a factory-drawing callout validation pass.",
		],
		"promotion_decision": "keep_partial",
	}


def render_spatial_markdown(root: Path, report: dict[str, Any]) -> str:
	geom = load_json(root / GEOMETRY_SEED_PATH)
	t = report["source_table"]
	c = report["counts"]
	lines = [
		"# Spatial Audit — The Party Zone (Bally 1991)",
		"",
		f"- Machine ID: `{MACHINE_ID}`",
		f"- Promotion decision: **{report['promotion_decision']}** (`coverage.status = partial`)",
		f"- Source VPX: `{t['filename']}` (SHA-256 `{t['sha256']}`)",
		f"- Embedded script SHA-256: `{t['script_sha256']}`",
		f"- Extraction: `{t['extraction_relative_path']}` ({t['extraction_file_count']} files, {t['extraction_total_bytes']} bytes, manifest SHA-256 `{t['extraction_manifest_sha256']}`)",
		f"- Playfield bounds: `left={t['bounds']['left']} top={t['bounds']['top']} right={t['bounds']['right']} bottom={t['bounds']['bottom']}`",
		"",
		"## Placement Summary",
		"",
		f"- Switches placed: **{c['switches_placed']}** (including projected Head Optos 51-53 at `Primitive.pDJHead`)",
		f"- Solenoids and flashers placed: **{c['solenoids_and_flashers_placed']}** (including Flupper dome bases `Flasherbase2` for Sol 18 and `Flasherbase1` for Sol 21)",
		f"- Matrix lamps placed: **{c['lamps_placed']}** (jet bumper cap lamps 75-77)",
		f"- G.I. bulb-mesh placements: **{c['gi_bulbs_placed']}** (11 on Left Playfield G.I. string 1, 11 unique on Right Playfield G.I. string 2)",
		f"- Total playfield placements: **{c['total_playfield_placements']}** (all `observed`)",
		f"- Insert overlays documented for reference (not published as placements): **{c['insert_overlays_not_published']}**",
		"",
		"## Remaining Spatial Blockers",
		"",
	]
	for b in report["blockers"]:
		lines.append(f"- {b}")
	lines.extend([
		"",
		"## Insert Overlays (Reference Only, Not Published)",
		"",
		"| Lamp | Object | Raw x, y | Normalized x, y |",
		"| --- | --- | --- | --- |",
	])
	for addr in sorted(geom["insert_overlays"], key=int):
		o = geom["insert_overlays"][addr]
		lines.append(f"| {addr} | `{o['file']}` | {o['raw'][0]:.2f}, {o['raw'][1]:.2f} | {o['normalized'][0]}, {o['normalized'][1]} |")
	lines.append("")
	return "\n".join(lines)


def render_knowledge() -> str:
	return """# The Party Zone (Bally 1991)

Coverage: **partial** — full controller, switch, solenoid, flasher, lamp, G.I., display,
wiring, polarity, and mechanism definition curated from the Bally Operations Manual
(`16-20004-101`, August 1991), Operator's Handbook (`16-20004-103A`, September 1991), IPDB 1764,
pinned PinMAME (`46e1a01a`), six `pz_f4` LibPinMAME service-test harness runs, and the retained
VPX table (`2090989069_PartyZone(1991)SG1bsoNMod.vpx`).

## Identity and Hardware Editions

- **Machine**: The Party Zone, Bally (Midway Manufacturing Co., subsidiary of WMS Industries Inc.),
  Model `20004`, August 1991 (production Aug 12, 1991 – Feb 28, 1992; 3,862 confirmed units per
  IPDB 1764 / OPDB `G5oBw-ML3Kw`).
- **Two flipper hardware builds**: Most Party Zone machines shipped with conventional WPC-DMD
  relay-switched flippers (ROMs `L-1`, `L-2`, `L-3`, and community LED-ghost patches `D-1`, `D-2`,
  `D-3`), matching the August 1991 manual's Flipper and Lane Change Circuit (p. 3-2). IPDB notes
  that *"Some 'Party Zone' games are WPC Fliptronics generation of MPU"*, and `pz.c` warns that
  `F-4` is intended for the Fliptronic solid-state flipper system and must not be used on
  conventional-flipper games (`L-3` instead). Although `wpc.h` aliases both `wpc_mDMDS` and
  `wpc_mFliptronS` to `wpc_dmdS` and all nine PinMAME drivers share `pzGameData`, the six `L-x`/`D-x`
  drivers are marked `physical_compatibility: "different"` under this Fliptronic root record (and
  relay-manual `J109-5`/`J109-7` wiring is not asserted on Fliptronic coils `45-48`). These six
  `different` drivers block `author_ready` promotion until the conventional-flipper build is split
  into its own record (`driver_mapping` in `coverage.missing`).
- **PinMAME contract (`pz.c`)**: All nine drivers share `pzGameData` (`GEN_WPCFLIPTRON`, `0x8`,
  `FLIP_SWNO(12,11) | FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L)`). Consumers drive Fliptronic button
  addresses `112` (lower right) and `114` (lower left); PinMAME copies them into matrix switches
  `11` and `12` and synthesizes EOS bits `111`/`113` from `core_getSol(sLRFlip/sLLFlip)` (46/48).
  `pzGameData.invSw[11] = 0x05` masks bits 0 and 2 (`111` and `113`), cancelling `wpc.c`'s
  `WPC_FLIPPERS` complement so the ROM sees `111`/`113` closed at rest (active in the T.1 grid at
  public `0`, opening while the flipper is held; T.1 prints `BLK-GRN BLK` and `BLK-BLU BLK`); manual
  p. 2.16 note 2 likewise specifies EOS contacts that open at full flipper stroke (`normally_closed = true`). Upper
  flipper positions `115-118` and `33-36` are unfitted.

## Settled Manual Discrepancies (Device Notes, Not Conflicts)

- **G.I. strings 0 and 1 swapped in manual**: Solenoid/Flasher Locations (p. 2.43) prints `01 Left
  Playfield` and `02 Red Playfield`. Both `pz_f4` T.6 General Illumination (`GI 0 = RED ILLUM.
  WHT-BRN/BRN`, `GI 1 = LEFT PFLD ILLUM. WHT-ORN/ORN`, `GI 2 = RT. PFLD ILLUM. WHT-YEL/YEL`,
  `GI 3 = LOWER BACK. ILLUM. WHT-GRN/GRN`, `GI 4 = UPPER BACK. ILLUM. WHT-VIO/VIO`) and the VPX
  script (`UpdateGI 0 = aGiRed`, `1 = aGiLeft`, `2 = aGiRight`) prove that public GI `0` (Brown,
  `J120-1`, `Q18`) is the Red Playfield string (pulsed during Big Bang) and GI `1` (Orange,
  `J120-2`, `Q10`) is Left Playfield.
- **Bonus multiplier lamps 65-68**: Lamp Matrix (p. 2.38) and Lamp Locations (p. 2.39) print
  `Bonus 5X / 10X / 15X / 20X`, whereas the manual's own Rules (p. A-9) and `pz_f4` T.8 Single
  Lamps (`BONUS - 2X`, `BONUS - 4X`, `BONUS - 6X`, `BONUS - 8X`) prove they are 2X, 4X, 6X, 8X.
- **Slingshot switches 73-74**: Switch Matrix (p. 2.40) misprints `Left Ozone` / `Right Ozone`;
  Switch Locations (p. 2.41), T.1 Switch Edges (`LEFT SLING` / `RIGHT SLING`, firing coils 15/16),
  and the VPX script prove they are Left and Right Slingshots.
- **Back Ball Popper coil (Sol 01)**: Operations Manual (pp. 2.28, 2.42, 2.43) prints `AE-26-1200`;
  Operator's Handbook (p. 4) prints `AE-26-900`.
- **Head Motor outputs (Sol 23-24)**: Pages 2.42/2.43 misprint `AE-26-1500` on Sol 23 and `A-14766`
  on Sol 23-24. Schematics `A-14768` (p. 3-5) and Solenoid Wiring (p. 3-6) prove both `J126-7`
  (Sol 23 Enable) and `J126-8` (Sol 24 Direction) drive the `A-14768` High Current Driver Board
  controlling the single `14-7968` 12V DC head motor.

## Mechanisms and Recreation Behavior

- **Captain B. Zarr Rotating Head & Jaw (`A-14756`)**: A 12V DC bidirectional motor (`14-7968`)
  driven by `A-14768` (Sol 23 On/Off, Sol 24 Direction) turns Captain B. Zarr's head to track the
  ball across 7 discrete positions (`0` far right, `3` center/front, `6` far left) read by three
  slotted optos (`5490-12451-00`) on `A-14766` (Sw `51-53`). PinMAME's `invSw[5] = 0x07` inverts
  `51-53` so public `0` is raw closed and triggers T.1 Switch Edges (`HEAD OPTO. - 1..3` on `1 -> 0`).
  `pz_f4` T.12 Head Test (`party-zone-pz_f4-head-test.json`) verifies all seven positions in raw
  `(Opto 3, Opto 2, Opto 1)` order and public `(51, 52, 53)` switch levels:
  `0 = 100 / (1,1,0)`, `1 = 000 / (1,1,1)`, `2 = 110 / (1,0,0)`, `3 = 111 / (0,0,0)`,
  `4 = 011 / (0,0,1)` (with `MOUTH OPEN`), `5 = 001 / (0,1,1)`, `6 = 101 / (0,1,0)`. Between
  Positions 1 and 2, PinMAME's `pz_handleMech` also traverses an eighth transitional band
  (`trick 24..35`: raw `010`, public `(51,52,53) = (1,0,1)`).
  Sol 3 (`AE-26-1500` in `A-15008`) pulls the jaw actuator rod to animate Captain B. Zarr's mouth.
- **Ball Trough & Outhole**: 3-ball trough (`75` Outhole -> Sol `9` -> `78`/`77`/`76` -> Sol `10`
  Ball Release -> `61` Shooter Lane).
- **Back Ball Popper (`A-14863`)**: Left Ozone ramp (`72`, `31`) feeds `41` -> Sol `1` launches onto
  wire ramp `12-6984` to the left inlane.
- **Right Ball Popper (`D-11335-4`)**: Cosmic Cottage (`71`, `85`) and Comic shots feed `42` -> Sol
  `2` launches onto the right wireform to the right inlane.
- **D.J. Eject (`B-9361-R-1`)**: Center Request Time saucer (`67`) -> Sol `4`.
- **Supersonic Robotic Comic Mouth (`A-14983`)**: Back-panel jaw driven by Sol `6` (`AE-30-2000`),
  lit by Comic 1-3 (`83-85`) on `A-14767`.
- **Dancing Dummy (`A-14808` / `A-14803`)**: Upper-left articulated dummy bounced by Sol `5`
  (`AE-26-1200`).
- **Jet Bumpers (3) & Slingshots (2)**: `43->11`, `44->12`, `45->13` (with cap lamps `75-77`);
  `73->15`, `74->16`.

## Remaining Blockers (`coverage.missing`)

1. `driver_mapping`: The six conventional relay-flipper drivers (`pz_l1`..`pz_l3`, `pz_d1`..`pz_d3`)
   are marked `physical_compatibility: "different"` under the `pz_f4` Fliptronic root and must be
   split into a separate non-Fliptronic physical record before this record can be promoted to
   `author_ready`.
2. `spatial_placement`: Trough switches 76-78 (`cvpmBallStack`), 55 playfield matrix lamps (insert
   overlays without bulbs), Comic lamps 83-85 (parked `Flasher` sprites), 8 playfield flashers
   (non-bulb glow lights), and Red Playfield G.I. string 0 (no bulb meshes) remain unplaced, and
   existing table placements are `observed` pending a factory-drawing callout check.
3. `variant_differences`: Full service-test runs cover `pz_f4`; the remaining ROM variants
   (`pz_f4pfx`, `pz_f5`, `pz_l1`..`pz_l3`, `pz_d1`..`pz_d3`) have not yet been compared
   address-by-address.
"""


def verify_external_evidence(root: Path) -> None:
	geom = load_json(root / GEOMETRY_SEED_PATH)
	vpx_root = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if vpx_root:
		vpx_dir = Path(vpx_root) / "bally/the-party-zone-1991"
		vpx_file = vpx_dir / geom["vpx_filename"]
		if not vpx_file.is_file() or file_sha256(vpx_file) != geom["vpx_sha256"]:
			raise ValueError(f"VPX file missing or hash mismatch: {vpx_file}")
		ext_dir = Path(vpx_root) / geom["extraction_relative_path"]
		if check_manifest(ext_dir, "pz_f4") != geom["extraction_manifest_sha256"]:
			raise ValueError(f"VPX extraction manifest mismatch: {ext_dir}")
		gd = load_json(ext_dir / "gamedata.json")
		left, top, right, bottom = float(gd["left"]), float(gd["top"]), float(gd["right"]), float(gd["bottom"])
		w, h = right - left, bottom - top
		def _check_entry(tag: str, entry: dict[str, Any]) -> None:
			raw = load_json(ext_dir / entry["file"])
			kind, obj = next(iter(raw.items()))
			if kind == "Primitive":
				px, py = float(obj["position"]["x"]), float(obj["position"]["y"])
			else:
				pt = _item_point(kind, obj)
				if pt is None:
					raise ValueError(f"no point extracted for {tag}: {entry['file']}")
				px, py = float(pt[0]), float(pt[1])
			expected = [_round_point((px - left) / w), _round_point((py - top) / h)]
			if expected != entry["normalized"]:
				raise ValueError(f"geometry mismatch for {tag}: {expected} != {entry['normalized']}")
		for group in ("switches", "solenoids", "lamps"):
			for key, entry in geom[group].items():
				_check_entry(f"{group}[{key}]", entry)
		for key, entries in geom["gi"].items():
			for idx, entry in enumerate(entries):
				_check_entry(f"gi[{key}][{idx}]", entry)
	manuals_root = os.environ.get("PINMAME_MANUALS_ROOT")
	if manuals_root:
		mdir = Path(manuals_root) / "by-machine" / MACHINE_ID
		for fname, expected in (
			("Bally_1991_Party_Zone_Manual.pdf", MANUAL_SHA256),
			("Bally_1991_Party_Zone_Operators_Manual.pdf", HANDBOOK_SHA256),
			("ipdb-1764.html", IPDB_SHA256),
		):
			fpath = mdir / fname
			if not fpath.is_file() or file_sha256(fpath) != expected:
				raise ValueError(f"manual artifact missing or hash mismatch: {fpath}")
	review_root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
	if review_root:
		import party_zone_runtime_evidence as pz_rt
		pz_rt.check(Path(review_root))


def regenerate(root: Path = ROOT) -> None:
	author_ready = root / "machines/author-ready/bally" / f"{SLUG}.json"
	if author_ready.exists():
		raise ValueError(f"refusing to overwrite existing author-ready artifact: {author_ready}")
	definition = build_definition(root)
	report = build_spatial_report(root, definition)
	write_json(root / DEFINITION_PATH, definition)
	(root / KNOWLEDGE_PATH).write_text(render_knowledge(), encoding="utf-8", newline="\n")
	write_json(root / SPATIAL_JSON_PATH, report)
	(root / SPATIAL_MD_PATH).write_text(render_spatial_markdown(root, report), encoding="utf-8", newline="\n")


def check(root: Path = ROOT) -> None:
	definition = build_definition(root)
	report = build_spatial_report(root, definition)
	expected_files = [
		(root / DEFINITION_PATH, canonical_bytes(definition)),
		(root / KNOWLEDGE_PATH, render_knowledge().encode("utf-8")),
		(root / SPATIAL_JSON_PATH, canonical_bytes(report)),
		(root / SPATIAL_MD_PATH, render_spatial_markdown(root, report).encode("utf-8")),
	]
	for path, expected in expected_files:
		if not path.is_file() or path.read_bytes() != expected:
			raise ValueError(f"Party Zone artifact drift: {path}")
	verify_external_evidence(root)


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--regenerate", action="store_true")
	mode.add_argument("--check", action="store_true")
	args = parser.parse_args()
	if args.regenerate:
		regenerate(ROOT)
		print("Regenerated The Party Zone (Bally 1991) definition, knowledge note and spatial report.")
	else:
		check(ROOT)
		print("The Party Zone (Bally 1991) artifacts match the deterministic curator.")


if __name__ == "__main__":
	main()

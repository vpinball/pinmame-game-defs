"""Curate the physical Stern Pirates of the Caribbean (2006) machine definition.

The builder is side-effect free and deterministic: every reviewed label, wiring
detail, and table coordinate is embedded as a literal, and the measured places come
from the committed register, camera and callout seeds, so regeneration reproduces
the canonical artifact byte-for-byte without reading the external evidence roots.
``--check`` refuses drift, and ``--regenerate`` is the only path that writes the
canonical definition and its pinned seed.

Identity note.  PinMAME's clone-tree parent is ``potc_600af``, the 2008 V6.0
firmware, and the superseded generated stub therefore recorded the machine year
as 2008.  The physical machine is a 2006 Stern production game: the retained
manual's own printed page 3 carries ``(c)2006  820-6384-00 Rev A``, and pinned
PinMAME's own catalog dates the earliest firmware in this clone tree
(``potc_108as`` through ``potc_115gf``) 2006.  Under this project's identity rule
a later firmware revision does not create a new physical game, so the physical
record is ``stern.pirates-of-the-caribbean.2006`` and the parent driver's own
2008 year is carried only on that driver's record.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
for _path in (ROOT / "src", ROOT / "tools"):
	if str(_path) not in sys.path:
		sys.path.insert(0, str(_path))

import drawing_callouts  # noqa: E402
import pirates_of_the_caribbean_register as register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, load_json, write_json, write_text  # noqa: E402


DEFINITION_PATH = ROOT / "machines/partial/stern/pirates-of-the-caribbean-2006.json"
STALE_AUTHOR_READY_PATH = ROOT / "machines/author-ready/stern/pirates-of-the-caribbean-2006.json"
SEED_PATH = ROOT / "tools/seeds/stern/pirates-of-the-caribbean-2006.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/stern/pirates-of-the-caribbean-2006.json"
SPATIAL_REPORT_MARKDOWN_PATH = ROOT / "reports/spatial/stern/pirates-of-the-caribbean-2006.md"
CALLOUT_PATH = ROOT / "tools/seeds/stern/pirates-of-the-caribbean-2006-callouts.json"
RUNTIME_ROOT = ROOT / "evidence/runtime/sam"

MACHINE_ID = "stern.pirates-of-the-caribbean.2006"
KNOWLEDGE_PATH = "knowledge/stern/pirates-of-the-caribbean-2006.md"

PINMAME_REVISION = "4ec52ff0ac133ac251681518aed2249e19fe26eb"
CATALOG_SOURCE = f"pinmame.catalog.{PINMAME_REVISION[:12]}"
CORE_SOURCE = f"pinmame.core.{PINMAME_REVISION[:12]}"
CONTROLLER_SOURCE = "controller-profile.pinmame-sam"
MANUAL_SOURCE = "manual.stern.pirates-of-the-caribbean.2006"
MANUAL_SUPPORT_SOURCE = "manual-support.stern.pirates-of-the-caribbean.2006"
VPX_TABLE_SOURCE = "vpx-table.potc-stern-2006"
VPX_SCRIPT_SOURCE = "vpx-script.potc-stern-2006"
VPX_EXTRACTION_SOURCE = "vpx-extraction.potc-stern-2006"
CALLOUT_SOURCE = "review.potc-drawing-callouts-2026-12-25"
RT_SWITCH = "runtime.pirates-of-the-caribbean.potc-600af.switch-test-sweep"
RT_COIL = "runtime.pirates-of-the-caribbean.potc-600af.coil-test-sweep"
RT_LAMP = "runtime.pirates-of-the-caribbean.potc-600af.lamp-test-sweep"
RT_SHIP = "runtime.pirates-of-the-caribbean.potc-600af.ship-test"
RT_PLAY = "runtime.pirates-of-the-caribbean.potc-600af.gameplay-probe"

TABLE_SHA256 = "d69fea24ad8d1dd4fc49c84214e71b448d6a602b6ef768a329a55a94f15aad59"
SCRIPT_SHA256 = "fb6cec754fc907f1fbb41f1f71273d6585db73365073b3a18cfe2c12d90c39e3"
MANUAL_SHA256 = "faa493698371d4e6d2d821c9f6489ce780d50cfd92c5a0ed71c50a99df1875be"
MANUAL_TRANSCRIPTION_SHA256 = "e440218cd68c47b1a21a1643f53cb82a7a2f5bb3530b59035045d9a0eb199314"
VPX_GEOMETRY_SHA256 = "12f88a9f9a2a76a13a6c71cf3491bf96d4480842663bdf5dc8b388733d6c3dfe"

EXTRACTION_RELATIVE_PATH = Path("stern/pirates-of-the-caribbean-2006/extracted-vpxtool")
EXTRACTION_MANIFEST_RELATIVE_PATH = Path("stern/pirates-of-the-caribbean-2006/extracted-vpxtool.manifest.json")
EXTRACTION_MANIFEST_SHA256 = "b462146e7b641f57fdb08a032c9298ce921675e63798ba245bcca0e3904fe799"
EXTRACTION_FILE_COUNT = 1229
EXTRACTION_TOTAL_BYTES = 85415058

TABLE_BOUNDS = "left=0 top=0 right=952 bottom=2155"
PLAYFIELD_WIDTH = 952.0
PLAYFIELD_HEIGHT = 2155.0

EXCERPT_ROOT = "evidence/excerpts/stern.pirates-of-the-caribbean.2006"

# --- Drivers -------------------------------------------------------------------------------------
# 28 drivers: CORE_GAMEDEF(potc, 600af, ...) plus 27 CORE_CLONEDEF(potc, ...) rows, counted from
# src/wpc/sam.c at the pinned revision (`grep -c "CORE_CLONEDEF(potc," src/wpc/sam.c` -> 27).
DRIVER_IDS = (
	"potc_600af",
	"potc_108as",
	"potc_109ai",
	"potc_109as",
	"potc_109gf",
	"potc_110af",
	"potc_110ai",
	"potc_110gf",
	"potc_111as",
	"potc_113af",
	"potc_113ai",
	"potc_113as",
	"potc_113gf",
	"potc_115af",
	"potc_115ai",
	"potc_115as",
	"potc_115gf",
	"potc_300af",
	"potc_300ai",
	"potc_300al",
	"potc_300gf",
	"potc_400af",
	"potc_400ai",
	"potc_400al",
	"potc_400gf",
	"potc_600ai",
	"potc_600as",
	"potc_600gf",
)

DRIVER_NOTE_PARENT = (
	"PinMAME's clone-tree parent and this definition's reference driver for address semantics. It "
	"is the 2008 V6.0 English/French firmware, not the 2006 production firmware; every potc_* "
	"driver shares the one static potcGameData struct produced by sam.c's INITGAME macro, so the "
	"choice of parent carries no controller-address, polarity, or playfield consequence. This is "
	"also the driver the retained known-working table binds (Const cGameName=\"potc_600af\") and "
	"the only one for which sam.c sets a fast-flip watch address (samlocals.fastflipaddr = "
	"0x0105a7fe for any driver whose short name starts potc_600)."
)


def _firmware_note(version: str, languages: str, year: str) -> str:
	return (
		f"Stern {version} {languages} game ROM for the same physical machine, dated {year} in the "
		"pinned catalog. It shares the one static potcGameData struct with every other potc_* "
		"driver, so no controller address, switch polarity, lamp, solenoid, or playfield fact "
		"differs from the reference driver."
	)


DRIVER_COMPATIBILITY: dict[str, tuple[str, str]] = {"potc_600af": ("identical", DRIVER_NOTE_PARENT)}
for _driver_id, _version, _languages, _year in (
	("potc_108as", "V1.08", "English/Spanish", "2006"),
	("potc_109ai", "V1.09", "English/Italian", "2006"),
	("potc_109as", "V1.09", "English/Spanish", "2006"),
	("potc_109gf", "V1.09", "German/French", "2006"),
	("potc_110af", "V1.10", "English/French", "2006"),
	("potc_110ai", "V1.10", "English/Italian", "2006"),
	("potc_110gf", "V1.10", "German/French", "2006"),
	("potc_111as", "V1.11", "English/Spanish", "2006"),
	("potc_113af", "V1.13", "English/French", "2006"),
	("potc_113ai", "V1.13", "English/Italian", "2006"),
	("potc_113as", "V1.13", "English/Spanish", "2006"),
	("potc_113gf", "V1.13", "German/French", "2006"),
	("potc_115af", "V1.15", "English/French", "2006"),
	("potc_115ai", "V1.15", "English/Italian", "2006"),
	("potc_115as", "V1.15", "English/Spanish", "2006"),
	("potc_115gf", "V1.15", "German/French", "2006"),
	("potc_300af", "V3.00", "English/French", "2007"),
	("potc_300ai", "V3.00", "English/Italian", "2007"),
	("potc_300al", "V3.00", "English/Spanish", "2007"),
	("potc_300gf", "V3.00", "German/French", "2007"),
	("potc_400af", "V4.00", "English/French", "2007"),
	("potc_400ai", "V4.00", "English/Italian", "2007"),
	("potc_400al", "V4.00", "English/Spanish", "2007"),
	("potc_400gf", "V4.00", "German/French", "2007"),
	("potc_600ai", "V6.0", "English/Italian", "2008"),
	("potc_600as", "V6.0", "English/Spanish", "2008"),
	("potc_600gf", "V6.0", "German/French", "2008"),
):
	DRIVER_COMPATIBILITY[_driver_id] = ("identical", _firmware_note(_version, _languages, _year))

# --- Printed switch matrix -----------------------------------------------------------------------
# Transcribed from PDF page 6 (printed "DR. 4"), SWITCH MATRIX GRID (#1-#64).
# address -> (in-cell annotation, label, part number, printed location)
NOT_USED = ("", "", "", "")
SWITCH_MATRIX: dict[int, tuple[str, str, str, str]] = {
	1: ("", "Left Lane", "500-6227-04", "below playfield"),
	2: ("", "Right Lane", "500-6227-04", "below playfield"),
	3: ("(OPTO PAIR)", "Hit Chest", "500-6775-00", "above playfield"),
	4: ("(OPTO PAIR)", "Plunder Exit", "500-6775-00", "above playfield"),
	5: NOT_USED,
	6: ("", "Chest Lock", "180-5119-02", "above playfield"),
	7: NOT_USED,
	8: ("", "Left Orbit", "180-5087-00", "above playfield"),
	9: ("« D.O.T.S. »", "Top Center VUK", "180-5209-00", "below playfield"),
	10: ("", "Left Ramp Enter", "180-5087-00", "above playfield"),
	11: ("(OPTO PAIR)", "Plunder Enter", "500-6775-00", "above playfield"),
	12: ("", "Left Top Lane", "180-5183-00", "above playfield"),
	13: ("", "Middle Top Lane", "180-5087-00", "above playfield"),
	14: ("", "Right Top Lane", "180-5183-00", "above playfield"),
	15: ("CABINET", "Tournament Start", "180-5119-03", "Front Molding"),
	16: ("CABINET", "Start Button", "180-5174-00", "In Cabinet"),
	17: NOT_USED,
	18: ("(4-BALL)", "Trough #4 (L)", "180-5119-02", "below playfield"),
	19: ("(4-BALL)", "Trough #3", "180-5119-02", "below playfield"),
	20: ("(4-BALL)", "Trough #2", "180-5119-02", "below playfield"),
	# The manual leaves the location cell blank on these two rows: the transmitter and receiver part
	# numbers occupy it. The other three switches of the same trough print "below playfield".
	21: ("(VUK OPTO)", "Trough #1 (R)", "515-0173-00 (TX) / 515-0174-00 (RX)", ""),
	22: ("(STACK OPTO)", "Trough Jam", "515-0173-00 (TX) / 515-0174-00 (RX)", ""),
	23: ("", "Shooter Lane", "180-5157-00", "above playfield"),
	24: ("", "Left Outlane", "500-6227-04", "below playfield"),
	25: ("", "Left Inlane", "500-6227-04", "below playfield"),
	26: ("", "Left Sling", "180-5054-00", "2 per Asm."),
	27: ("", "Right Sling", "180-5054-00", "2 per Asm."),
	28: ("", "Right Inlane", "500-6227-04", "below playfield"),
	29: ("", "Right Outlane", "500-6227-04", "below playfield"),
	30: ("", "Left Bumper", "180-5015-04", "below playfield"),
	31: ("", "Right Bumper", "180-5015-04", "below playfield"),
	32: ("", "Bottom Bumper", "180-5015-04", "below playfield"),
	33: NOT_USED,
	34: NOT_USED,
	35: NOT_USED,
	36: NOT_USED,
	37: ('YEL 1-1/2" S/U', "L. Bonus Treasure", "515-6027-06", "below playfield"),
	38: NOT_USED,
	39: ('YEL 1-1/2" S/U', "R. Bonus Treasure", "515-6027-06", "below playfield"),
	40: NOT_USED,
	41: NOT_USED,
	42: ("", "Plunder 1", "180-5133-02", "above playfield"),
	43: ("", "Plunder 2", "180-5133-02", "above playfield"),
	44: ("", "Plunder 3", "180-5133-02", "above playfield"),
	45: ("", "Plunder 4", "180-5133-02", "above playfield"),
	46: ("", "Plunder 5", "180-5133-02", "above playfield"),
	47: ("", "Plunder 6", "180-5133-02", "above playfield"),
	48: NOT_USED,
	49: NOT_USED,
	50: ('GRN 1/2" S/U', "Pirate 1 (Left)", "515-7581-04", "below playfield"),
	51: ('GRN 1/2" S/U', "Pirate 2", "515-7581-04", "below playfield"),
	52: ('GRN 1/2" S/U', "Pirate 3", "515-7581-04", "below playfield"),
	53: ('GRN 1/2" S/U', "Pirate 4", "515-7581-04", "below playfield"),
	54: ('GRN 1/2" S/U', "Pirate 5", "515-7581-04", "below playfield"),
	55: ('GRN 1/2" S/U', "Pirate 6 (Right)", "515-7581-04", "below playfield"),
	56: ("", "Pop Eject", "180-5186-01", "below playfield"),
	57: ("", "Jack Scoop Exit", "180-5210-00", "above playfield"),
	58: ("", "Right Orbit", "180-5087-00", "above playfield"),
	59: NOT_USED,
	60: ("(OPTO PAIR)", "Skill Hole Made", "500-6775-00", "above playfield"),
	61: ("(OPTO PAIR)", "Ship Made", "500-6775-00", "above playfield"),
	62: ("", "Ship Fully Sunk", "180-5189-00", "below playfield"),
	63: ("", "Ship Home", "180-5189-00", "below playfield"),
	64: NOT_USED,
}

# Switch construction is recorded only where the manual states it. The seven addresses below are
# the exhaustive result of sweeping all 64 printed cells for both of this page's own opto cues --
# an in-cell "(OPTO PAIR)"/"(VUK OPTO)"/"(STACK OPTO)" annotation, and a transmitter/receiver part
# number pair in place of a mechanical switch part. This page carries no shaded-cell legend at all,
# and no cell on it is shaded.
OPTO_SWITCHES = (3, 4, 11, 21, 22, 60, 61)

# Return (row) lines, CPU/Sound Board: return index 1-16 -> (IC, wire, connector).
SWITCH_RETURNS = {
	1: ("IC-U22A", "White-Brown", "J6-P9"),
	2: ("IC-U22B", "White-Red", "J6-P8"),
	3: ("IC-U22C", "White-Orange", "J6-P7"),
	4: ("IC-U22D", "White-Yellow", "J6-P6"),
	5: ("IC-U15A", "White-Green", "J6-P5"),
	6: ("IC-U15B", "White-Blue", "J6-P3"),
	7: ("IC-U15C", "White-Violet", "J6-P2"),
	8: ("IC-U15D", "White-Gray", "J6-P1"),
	9: ("IC-U35A", "Tan-Black", "J12-P9"),
	10: ("IC-U35B", "Tan-Red", "J12-P8"),
	11: ("IC-U35C", "Tan-Orange", "J12-P7"),
	12: ("IC-U35D", "Tan-Yellow", "J12-P6"),
	13: ("IC-U40A", "Tan-Green", "J12-P4"),
	14: ("IC-U40B", "Tan-Blue", "J12-P3"),
	15: ("IC-U40C", "Tan-Violet", "J12-P2"),
	16: ("IC-U40D", "Tan-White", "J12-P1"),
}

# Drive (column) lines: drive index 1-4 -> (transistor, wire, connector).
SWITCH_DRIVES = {
	1: ("Q1", "Green-Brown", "J1-P1"),
	2: ("Q2", "Green-Red", "J1-P3"),
	3: ("Q3", "Green-Orange", "J1-P4"),
	4: ("Q4", "Green-Yellow", "J1-P5"),
}

# --- Printed dedicated switches ------------------------------------------------------------------
# public address -> (printed D-number, label, part number, printed location, IC, wire, connector,
#                    availability, switch_type or "", roles)
DEDICATED_SWITCHES: dict[int, tuple[str, str, str, str, str, str, str, str, str, tuple[str, ...]]] = {
	-7: ("D-17", "Tilt Pendulum (Plumb Bob)", "", "See Sec. 4, Chp. 1, Pg. 47 for cab. parts", "IC-41", "Light Green-Brown", "J13-P1", "used", "tilt", ("cabinet.tilt",)),
	-6: ("D-18", "Slam Tilt", "502-5032-00", "Optional Kit", "IC-41", "Light Green-Red", "J13-P3", "optional", "tilt", ("cabinet.slam-tilt",)),
	-5: ("D-19", "Ticket Notch", "180-5119-02", "Below P/F", "IC-41", "Light Green-Orange", "J13-P4", "optional", "", ("cabinet.ticket-notch",)),
	-4: ("D-20", "Not Used", "", "", "IC-41", "Light Green-Yellow", "J13-P5", "unused", "", ()),
	-3: ("D-21", "Back (Green Button)", "180-5192-04", "Coin Door", "IC-41", "Light Green-Black", "J13-P6", "used", "button", ("cabinet.service.back",)),
	-2: ("D-22", "Minus (Red Button)", "180-5192-02", "Coin Door", "IC-41", "Light Green-Blue", "J13-P7", "used", "button", ("cabinet.service.minus",)),
	-1: ("D-23", "Plus (Red Button)", "180-5192-02", "Coin Door", "IC-41", "Light Green-Violet", "J13-P8", "used", "button", ("cabinet.service.plus",)),
	0: ("D-24", "Select (Black Button)", "180-5192-00", "Coin Door", "IC-41", "Light Green-Gray", "J13-P9", "used", "button", ("cabinet.service.select",)),
	65: ("D-1", "Left Coin Slot", "180-5204-00", "Coin Door", "IC-U02", "Pink-Brown", "J2-P2", "used", "", ("cabinet.coin.1",)),
	66: ("D-2", "Center Coin Slot/DBA", "180-5204-00", "Coin Door", "IC-U02", "Pink-Red", "J2-P3", "used", "", ("cabinet.coin.2",)),
	67: ("D-3", "Right Coin Slot", "180-5204-00", "Coin Door", "IC-U02", "Pink-Orange", "J2-P4", "used", "", ("cabinet.coin.3",)),
	68: ("D-4", "Fourth Coin Slot", "180-5204-00", "Coin Door", "IC-U02", "Pink-Yellow", "J2-P6", "used", "", ("cabinet.coin.4",)),
	69: ("D-5", "Fifth Coin Slot", "", 'printed "IF USED" with no part number', "IC-U02", "Pink-Green", "J2-P7", "optional", "", ("cabinet.coin.5",)),
	70: ("D-6", "Not Used", "", "", "IC-U02", "Pink-Blue", "J2-P8", "unused", "", ()),
	71: ("D-7", "L. Post Save (UK Only)", "180-5160-01", "Cabinet Side", "IC-U02", "Pink-Violet", "J2-P9", "optional", "button", ("cabinet.post-save.left-uk",)),
	72: ("D-8", "R. Post Save (UK Only)", "180-5160-01", "Cabinet Side", "IC-U02", "Pink-Gray", "J2-P10", "optional", "button", ("cabinet.post-save.right-uk",)),
	81: ("D-12", "Right Flipper E.O.S.", "180-5149-00", "Flipper Asm.", "IC-U04", "Gray-Yellow", "J3-P5", "used", "", ("cabinet.flipper.right-eos",)),
	82: ("D-11", "R. Flipper Button", "180-5160-01", "Cabinet Side", "IC-U04", "Gray-Orange", "J3-P4", "used", "button", ("cabinet.flipper.right-button",)),
	83: ("D-10", "Left Flipper E.O.S.", "180-5149-00", "Flipper Asm.", "IC-U04", "Gray-Red", "J3-P2", "used", "", ("cabinet.flipper.left-eos",)),
	84: ("D-9", "Left Flipper Button", "180-5160-01", "Cabinet Side", "IC-U04", "Gray-Brown", "J3-P1", "used", "button", ("cabinet.flipper.left-button",)),
	85: ("D-16", "Not Used", "", "", "IC-U04", "Gray-Black", "J3-P9", "unused", "", ()),
	86: ("D-15", "Not Used", "", "", "IC-U04", "Gray-Violet", "J3-P8", "unused", "", ()),
	87: ("D-14", "Not Used", "", "", "IC-U04", "Gray-Blue", "J3-P7", "unused", "", ()),
	88: ("D-13", "Not Used", "", "", "IC-U04", "Gray-Green", "J3-P6", "unused", "", ()),
}

FLIPPER_COLUMN_BITS = {
	81: "CORE_SWLRFLIPEOSBIT (0x01)",
	82: "CORE_SWLRFLIPBUTBIT (0x02)",
	83: "CORE_SWLLFLIPEOSBIT (0x04)",
	84: "CORE_SWLLFLIPBUTBIT (0x08)",
	85: "CORE_SWURFLIPEOSBIT (0x10)",
	86: "CORE_SWURFLIPBUTBIT (0x20)",
	87: "CORE_SWULFLIPEOSBIT (0x40)",
	88: "CORE_SWULFLIPBUTBIT (0x80)",
}

# --- Printed Coils Detailed Chart Table ----------------------------------------------------------
# address -> (label, transistor, power wire, power connection, volts, control wire,
#             control connection, coil/bulb part, output kind, quantity, availability)
SOLENOIDS: dict[int, tuple[str, str, str, str, float, str, str, str, str, int, str]] = {
	1: ("Trough Up-Kicker", "Q1", "Yellow-Violet", "J10-P9/10", 50.0, "Brown-Black", "J8-P1", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	2: ("Auto Launch", "Q2", "Yellow-Violet", "J10-P9/10", 50.0, "Brown-Red", "J8-P3", "23-800 / 090-5001-00-ND", "coil", 1, "used"),
	3: ("Top Center VUK", "Q3", "Yellow-Violet", "J10-P9/10", 50.0, "Brown-Orange", "J8-P4", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	4: ("Chest Lid", "Q4", "Yellow-Violet", "J10-P9/10", 50.0, "Brown-Yellow", "J8-P5", "27-1400 / 511-5031-00", "coil", 1, "used"),
	5: ("Raise Sails", "Q5", "Yellow-Violet", "J10-P9/10", 50.0, "Brown-Green", "J8-P6", "26-1200 / 500-7051-00", "coil", 1, "used"),
	6: ("Plunder Disk Motor", "Q6", "Brown", "J10-P9/10", 20.0, "Brown-Blue", "J8-P7", "Motor 12V / 511-5024-04", "motor", 1, "used"),
	7: ("Not Used", "Q7", "", "J10-P9/10", 0.0, "Brown-Violet", "J8-P8", "", "coil", 1, "unused"),
	8: ("Not Used", "Q8", "", "J10-P9/10", 0.0, "Brown-Gray", "J8-P9", "", "coil", 1, "unused"),
	9: ("Left Bumper", "Q9", "Yellow-Violet", "J10-P9/10", 50.0, "Blue-Brown", "J9-P1", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	10: ("Right Bumper", "Q10", "Yellow-Violet", "J10-P9/10", 50.0, "Blue-Red", "J9-P2", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	11: ("Bottom Bumper", "Q11", "Yellow-Violet", "J10-P9/10", 50.0, "Blue-Orange", "J9-P4", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	12: ("Not Used", "Q12", "", "J10-P9/10", 0.0, "Blue-Yellow", "J9-P5", "", "coil", 1, "unused"),
	13: ("Not Used", "Q13", "", "J10-P9/10", 0.0, "Blue-Green", "J9-P6", "", "coil", 1, "unused"),
	14: ("Not Used", "Q14", "", "J10-P6/7", 0.0, "Blue-Black", "J9-P7", "", "coil", 1, "unused"),
	15: ("Left Flipper", "Q15", "Gray-Yellow to 3A Fuse to Red-Yellow", "J10-P6/7", 50.0, "Orange-Gray", "J9-P8", "23-1100 / 090-5030-00-ND", "coil", 1, "used"),
	16: ("Right Flipper", "Q16", "Blue-Yellow to 3A Fuse to Red-Yellow", "J10-P6/7", 50.0, "Orange-Violet", "J9-P9", "23-1100 / 090-5030-00-ND", "coil", 1, "used"),
	17: ("Not Used", "Q17", "", "J7-P1", 0.0, "Violet-Brown", "J7-P2", "", "coil", 1, "unused"),
	18: ("Pop Bumper Eject", "Q18", "Brown", "J7-P1", 20.0, "Violet-Red", "J7-P3", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	19: ("Chest Kicker", "Q19", "Brown", "J7-P1", 20.0, "Violet-Orange", "J7-P4", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	20: ("Flash: Chest", "Q20", "Orange", "J7-P1", 20.0, "Violet-White", "J7-P6", "#89 Bulb / 165-5000-89", "flasher", 1, "used"),
	21: ("Ship Motor", "Q21", "Brown", "J7-P1", 20.0, "Violet-Green", "J7-P7", "Motor 24V / 041-5101-00", "motor", 1, "used"),
	22: ("Flash: Rear Center", "Q22", "Orange", "J7-P1", 20.0, "Violet-Blue", "J7-P8", "#89 Bulb / 165-5000-89", "flasher", 2, "used"),
	23: ("Plunder Pin", "Q23", "Brown", "J7-P1", 20.0, "Violet-Black", "J7-P9", "22-900 / 090-5020-20-ND", "coil", 1, "used"),
	24: ("Optional Coil", "Q24", "Red", "J16-P4>8", 5.0, "Violet-Gray", "J7-P10", "Opt. 5v", "coil", 1, "optional"),
	25: ("Left Slingshot", "Q25", "Brown", "J6-P10", 20.0, "Black-Brown", "J6-P1", "23-800 / 090-5001-00-ND", "coil", 1, "used"),
	26: ("Right Slingshot", "Q26", "Brown", "J6-P10", 20.0, "Black-Red", "J6-P2", "23-800 / 090-5001-00-ND", "coil", 1, "used"),
	27: ("Ship Motor Relay", "Q27", "Brown", "J6-P10", 20.0, "Black-Orange", "J6-P3", "Relay PCB / 511-5024-03", "relay", 1, "used"),
	28: ("Lower Sails Latch", "Q28", "Brown", "J6-P10", 20.0, "Black-Yellow", "J6-P4", "29-1400 / 500-7052-00", "coil", 1, "used"),
	29: ("Ship Pin (Up Post)", "Q29", "Brown", "J6-P10", 20.0, "Black-Green", "J6-P5", "26-1200 / 090-5044-00-ND", "coil", 1, "used"),
	30: ("Flash: Back Right", "Q30", "Orange", "J6-P10", 20.0, "Black-Blue", "J6-P6", "#89 Bulb / 165-5000-89", "flasher", 3, "used"),
	31: ("Flash: Back Left", "Q31", "Orange", "J6-P10", 20.0, "Black-Violet", "J6-P7", "#89 Bulb / 165-5000-89", "flasher", 1, "used"),
	32: ("Flash: Ship", "Q32", "Orange", "J6-P10", 20.0, "Black-Gray", "J6-P8", "#89 Bulb / 165-5000-89", "flasher", 1, "used"),
}

# The manual's own "Test Flash Lamps" note names this game's flashers explicitly:
# "Flashers tested are all Flash Lamps located between Q1-Q32 (This Game: Q20, Q22, Q30, Q31 &
# Q32)". Pinned sam.c's own potc block declares exactly the same five addresses as #89 bulbs
# (CORE_MODOUT_BULB_89_20V_DC_WPC at SOL0+20-1, SOL0+22-1 and SOL0+30-1 for a run of 3).
FLASHER_ADDRESSES = (20, 22, 30, 31, 32)

# --- Printed Lamp Matrix Grid --------------------------------------------------------------------
# address -> (label, printed bulb type, part number)
LAMPS: dict[int, tuple[str, str, str]] = {
	1: ("Start Button", "#555 Clear", "165-5002-00"),
	2: ("Tournament Start Button", "#CM86 Clr.", "165-5103-00"),
	3: ("Shoot Again", "#555 Clear", "165-5002-00"),
	4: ("Left Outlane", "#555 Clear", "165-5002-00"),
	5: ("Left Inlane", "#555 Clear", "165-5002-00"),
	6: ("Right Inlane", "#555 Clear", "165-5002-00"),
	7: ("Right Outlane", "#555 Clear", "165-5002-00"),
	8: ("Four Winds", "#555 Clear", "165-5002-00"),
	9: ("Compass - North", "#555 Clear", "165-5002-00"),
	10: ("Compass - Sword Fight", "#555 Clear", "165-5002-00"),
	11: ("Compass - Davy Jones", "#555 Clear", "165-5002-00"),
	12: ("Compass - East", "#555 Clear", "165-5002-00"),
	13: ("Compass - Heart SJP", "#555 Clear", "165-5002-00"),
	14: ("Compass - All Pirates", "#555 Clear", "165-5002-00"),
	15: ("Compass - South", "#555 Clear", "165-5002-00"),
	16: ("Compass - Port Royal", "#555 Clear", "165-5002-00"),
	17: ("Compass - Kraken", "#555 Clear", "165-5002-00"),
	18: ("Compass - West", "#555 Clear", "165-5002-00"),
	19: ("Compass - Jack/Monkey", "#555 Clear", "165-5002-00"),
	20: ("Compass - Ship Sunk", "#555 Clear", "165-5002-00"),
	21: ("Right Bonus Treasure", "#555 Clear", "165-5002-00"),
	22: ("Left Side Lane Arrow", "#555 Clear", "165-5002-00"),
	23: ("Ship Jackpot", "#555 Clear", "165-5002-00"),
	24: ("(H)eart", "LED on PCB", "520-5258-00"),
	25: ("Davy Jones", "#555 Clear", "165-5002-00"),
	26: ("Timed Ball Lock", "#555 Clear", "165-5002-00"),
	27: ("Pop Bumper", "#555 LED", "112-5024-08"),
	28: ("Left Orbit Arrow", "#555 Clear", "165-5002-00"),
	29: ("Left Orbit Jackpot", "#555 Clear", "165-5002-00"),
	30: ("Right Orbit Jackpot", "#555 Clear", "165-5002-00"),
	31: ("Right Special", "#555 Clear", "165-5002-00"),
	32: ("H(e)art", "LED on PCB", "520-5258-00"),
	33: ("Backpanel #1 (L)", "#44 Red", "165-5053-02-HF"),
	34: ("Backpanel #2", "#44 Red", "165-5053-02-HF"),
	35: ("Backpanel #3", "#44 Red", "165-5053-02-HF"),
	36: ("Backpanel #4", "#44 Red", "165-5053-02-HF"),
	37: ("Backpanel #5", "#44 Red", "165-5053-02-HF"),
	38: ("Backpanel #6", "#44 Red", "165-5053-02-HF"),
	39: ("Backpanel #7 (R)", "#44 Red", "165-5053-02-HF"),
	40: ("He(a)rt", "LED on PCB", "520-5258-00"),
	41: ("Pirate 6", "#555 Clear", "165-5002-00"),
	42: ("Left Special", "#555 Clear", "165-5002-00"),
	43: ("Left Bonus Treasure", "#555 Clear", "165-5002-00"),
	44: ("Chest Arrow", "#555 Clear", "165-5002-00"),
	45: ("Left Ramp Arrow", "#555 Clear", "165-5002-00"),
	46: ("Port Royal", "#555 Clear", "165-5002-00"),
	47: ("Tortuga", "#555 Clear", "165-5002-00"),
	48: ("Hea(r)t", "LED on PCB", "520-5258-00"),
	49: ("Pirate 1", "#555 Clear", "165-5002-00"),
	50: ("Pirate 2", "#555 Clear", "165-5002-00"),
	51: ("Pirate 3", "#555 Clear", "165-5002-00"),
	52: ("Pirate 4", "#555 Clear", "165-5002-00"),
	53: ("Pirate 5", "#555 Clear", "165-5002-00"),
	54: ("Heart Multiball", "#555 Clear", "165-5002-00"),
	55: ("Ke(y)", "#555 Clear", "165-5002-00"),
	56: ("Hear(t)", "LED on PCB", "520-5258-00"),
	57: ("Scoop Arrow", "#555 Clear", "165-5002-00"),
	58: ("(J)ack", "#555 Clear", "165-5002-00"),
	59: ("J(a)ck", "#555 Clear", "165-5002-00"),
	60: ("Ja(c)k", "#555 Clear", "165-5002-00"),
	61: ("Jac(k)", "#555 Clear", "165-5002-00"),
	62: ("(K)ey", "Lamp Note 1 (White LED Module, wedge base #555 style)", "112-5024-08"),
	63: ("K(e)y", "#555 Clear", "165-5002-00"),
	64: ("Heart 1 (double-dot)", "LEDs / PCB", "520-5258-00"),
	65: ("Ship Arrow", "#555 Clear", "165-5002-00"),
	66: ("Interceptor", "#555 Clear", "165-5002-00"),
	67: ("Dauntless", "#44 Blue", "165-5053-05-HF"),
	68: ("Edinburgh Trader", "#44 Blue", "165-5053-05-HF"),
	69: ("Terpsichore", "#555 Clear", "165-5002-00"),
	70: ("Award Compass", "Lamp Note 1 (White LED Module, wedge base #555 style)", "112-5024-08"),
	71: ("Right Orbit Arrow", "#555 Clear", "165-5002-00"),
	72: ("Heart 2 (double-dot)", "LEDs / PCB", "520-5258-00"),
	73: ("Kraken Mouth", "#44 Red", "165-5053-02-HF"),
	74: ("Center Arrow", "#555 Clear", "165-5002-00"),
	75: ("Center Jackpot", "#44 Blue", "165-5053-05-HF"),
	76: ("Extra Ball", "#44 Blue", "165-5053-05-HF"),
	77: ("Liars Dice", "#555 Clear", "165-5053-05-HF"),
	78: ("Left Top Lane", "#44 Green", "165-5053-04-HF"),
	79: ("Middle Top Lane", "#44 Green", "165-5053-04-HF"),
	80: ("Right Top Lane", "#44 Green", "165-5053-04-HF"),
}

# Printed bulb quantities where the matrix cell states one: "FOUR WINDS (X2)", "POP BUMPER (X3)".
LAMP_QUANTITIES = {8: 2, 27: 3}

# Back-panel lamps, per printed page 91 (Back Panel Assembly): seven #44 Red sockets labelled
# LP. 33 - LP. 39 (ITEM 3, QTY. 7) and three #44 Green sockets labelled LAMP 78 - LAMP 80
# (ITEM 4, QTY. 3), which is also the "10 LAMPS (7 RED / 3 GREEN) LOCATED ON THE BACK PANEL"
# the Lamp Locations page counts in its own back-panel inset.
BACK_PANEL_LAMPS = (33, 34, 35, 36, 37, 38, 39, 78, 79, 80)

# Cabinet button lamps: neither is drawn on the Lamp Locations playfield plan.
CABINET_LAMPS = (1, 2)

# Column (drive) lines of the lamp matrix: 1-8 -> (IC, wire, connector).
LAMP_COLUMNS = {
	1: ("IC-U17", "Yellow-Brown", "J13-P9"),
	2: ("IC-U16", "Yellow-Red", "J13-P8"),
	3: ("IC-U15", "Yellow-Orange", "J13-P7"),
	4: ("IC-U14", "Yellow-Black", "J13-P6"),
	5: ("IC-U13", "Yellow-Green", "J13-P5"),
	6: ("IC-U12", "Yellow-Blue", "J13-P4"),
	7: ("IC-U11", "Yellow-Violet", "J13-P3"),
	8: ("IC-U10", "Yellow-Gray", "J13-P1"),
}

# Row (ground) lines of the lamp matrix: 1-10 -> (transistor, wire, connector).
LAMP_ROWS = {
	1: ("Q33", "Ground Red-Brown", "J12-P1"),
	2: ("Q34", "Ground Red-Black", "J12-P2"),
	3: ("Q35", "Ground Red-Orange", "J12-P3"),
	4: ("Q36", "Ground Red-Yellow", "J12-P4"),
	5: ("Q37", "Ground Red-Green", "J12-P5"),
	6: ("Q38", "Ground Red-Blue", "J12-P6"),
	7: ("Q39", "Ground Red-Violet", "J12-P8"),
	8: ("Q40", "Ground Red-Gray", "J12-P9"),
	9: ("Q41", "Ground Red-White", "J12-P10"),
	10: ("Q42", "Ground Red", "J12-P11"),
}

# --- Normalized positions from the retained table -----------------------------------------------
# Every value below is object_centre / bounds, rounded to six places, taken from the retained
# extraction and reproduced in
# external:pinmame-review-artifacts/pirates-of-the-caribbean-2006/vpx-geometry.txt.
SWITCH_POSITIONS: dict[int, tuple[float, float]] = {
	1: (0.060155, 0.532107),
	2: (0.936788, 0.558887),
	3: (0.680835, 0.452586),
	4: (0.195862, 0.158359),
	6: (0.852067, 0.343775),
	8: (0.073155, 0.369644),
	9: (0.481739, 0.041539),
	10: (0.141321, 0.288959),
	11: (0.064984, 0.093045),
	12: (0.652119, 0.162314),
	13: (0.737736, 0.146153),
	14: (0.821797, 0.162531),
	18: (0.878522, 0.867797),
	19: (0.878522, 0.867797),
	20: (0.878522, 0.867797),
	21: (0.878522, 0.867797),
	22: (0.878522, 0.867797),
	23: (0.938619, 0.894553),
	24: (0.057971, 0.70361),
	25: (0.133489, 0.744156),
	26: (0.2243, 0.736206),
	27: (0.686166, 0.735225),
	28: (0.77457, 0.743852),
	29: (0.847818, 0.751321),
	30: (0.634287, 0.218747),
	31: (0.843513, 0.205462),
	32: (0.764428, 0.289786),
	37: (0.11911, 0.539315),
	39: (0.845732, 0.556299),
	42: (0.037871, 0.095256),
	43: (0.032115, 0.052009),
	44: (0.088183, 0.018027),
	45: (0.183567, 0.008208),
	46: (0.270231, 0.027079),
	47: (0.307537, 0.066323),
	50: (0.146317, 0.37685),
	51: (0.270067, 0.347999),
	52: (0.40261, 0.318395),
	53: (0.504065, 0.387239),
	54: (0.626928, 0.44996),
	55: (0.749608, 0.46683),
	56: (0.557229, 0.277936),
	57: (0.560722, 0.392456),
	58: (0.891305, 0.421608),
	60: (0.736947, 0.080391),
	61: (0.295276, 0.261411),
	62: (0.358456, 0.192749),
	63: (0.358456, 0.192749),
	81: (0.620861, 0.844229),
	83: (0.28719, 0.844229),
}

# The retained table's object for each switch. The register (``register.PLAN``) replaces the ones that
# model no contact of their own, and the callout check confirms the others.
SWITCH_OBJECTS = {
	1: "sw1 (Trigger)",
	2: "sw2 (Trigger)",
	3: "sw3 (Trigger)",
	4: "sw4 (Trigger)",
	6: "sw6 (Trigger)",
	8: "sw8 (Gate)",
	9: "sw9 (Kicker)",
	10: "sw10 (Gate)",
	11: "sw11 (Gate)",
	12: "sw12 (Trigger)",
	13: "sw13 (Gate)",
	14: "sw14 (Trigger)",
	18: "BallRelease (Kicker)",
	19: "BallRelease (Kicker)",
	20: "BallRelease (Kicker)",
	21: "BallRelease (Kicker)",
	22: "BallRelease (Kicker)",
	23: "sw23 (Trigger)",
	24: "sw24 (Trigger)",
	25: "sw25 (Trigger)",
	26: "LeftSlingShot (Wall)",
	27: "RightSlingShot (Wall)",
	28: "sw28 (Trigger)",
	29: "sw29 (Trigger)",
	30: "Bumper2 (Bumper)",
	31: "Bumper3 (Bumper)",
	32: "Bumper1 (Bumper)",
	37: "sw37 (HitTarget)",
	39: "sw39 (HitTarget)",
	42: "sw42 (HitTarget)",
	43: "sw43 (HitTarget)",
	44: "sw44 (HitTarget)",
	45: "sw45 (HitTarget)",
	46: "sw46 (HitTarget)",
	47: "sw47 (HitTarget)",
	50: "sw50 (HitTarget)",
	51: "sw51 (HitTarget)",
	52: "sw52 (HitTarget)",
	53: "sw53 (HitTarget)",
	54: "sw54 (HitTarget)",
	55: "sw55 (HitTarget)",
	56: "sw56 (Kicker)",
	57: "SW57 (Trigger)",
	58: "sw58 (Gate)",
	60: "sw60 (Trigger)",
	61: "sw61 (Trigger)",
	62: "ship (Primitive)",
	63: "ship (Primitive)",
	81: "RightFlipper (Flipper)",
	83: "LeftFlipper (Flipper)",
}

SOLENOID_POSITIONS: dict[int, tuple[float, float]] = {
	1: (0.878522, 0.867797),
	2: (0.940617, 0.982041),
	3: (0.481739, 0.041539),
	4: (0.783613, 0.343387),
	5: (0.352074, 0.210725),
	6: (0.168845, 0.070088),
	9: (0.634287, 0.218747),
	10: (0.843513, 0.205462),
	11: (0.764428, 0.289786),
	15: (0.28719, 0.844229),
	16: (0.620861, 0.844229),
	18: (0.557229, 0.277936),
	19: (0.885683, 0.357643),
	20: (0.636135, 0.324872),
	21: (0.358456, 0.192749),
	23: (0.185452, 0.133558),
	25: (0.2243, 0.736206),
	26: (0.686166, 0.735225),
	27: (0.358456, 0.192749),
	28: (0.352074, 0.210725),
	29: (0.28441, 0.30521),
	31: (0.060078, 0.166915),
	32: (0.177401, 0.215803),
}

SOLENOID_OBJECTS = {
	1: "BallRelease (Kicker)",
	2: "Plunger (Plunger)",
	3: "sw9 (Kicker)",
	4: "chest (Primitive)",
	5: "SailsUp (Wall)",
	6: "Plunder (Trigger, the turntable cvpmTurnTable drives)",
	9: "Bumper2 (Bumper)",
	10: "Bumper3 (Bumper)",
	11: "Bumper1 (Bumper)",
	15: "LeftFlipper (Flipper)",
	16: "RightFlipper (Flipper)",
	18: "sw56 (Kicker)",
	19: "ChestPin (Wall)",
	20: "F20 (Light)",
	21: "ship (Primitive)",
	23: "TortugaPost (Wall)",
	25: "LeftSlingShot (Wall)",
	26: "RightSlingShot (Wall)",
	27: "ship (Primitive)",
	28: "SailsDown (Wall)",
	29: "ShipPin (Wall)",
	31: "F31 (Light)",
	32: "F32 (Light)",
}

# Lamp placements. Every entry is the deduplicated set of distinct emitter positions; where the
# retained table models one physical bulb twice as co-located render doubles, only one is kept, and
# the count of kept placements equals the manual's printed bulb quantity.
LAMP_POSITIONS: dict[int, tuple[tuple[float, float], ...]] = {
	3: ((0.455424, 0.883256),),
	4: ((0.071352, 0.662451),),
	5: ((0.133853, 0.680572),),
	6: ((0.77513, 0.679964),),
	7: ((0.835364, 0.662223),),
	8: ((0.469051, 0.690183), (0.442966, 0.691274)),
	9: ((0.45375, 0.627379),),
	10: ((0.515693, 0.644314),),
	11: ((0.562968, 0.665303),),
	12: ((0.598385, 0.691046),),
	13: ((0.562899, 0.721896),),
	14: ((0.516343, 0.742581),),
	15: ((0.456091, 0.756364),),
	16: ((0.391181, 0.74236),),
	17: ((0.345726, 0.721837),),
	18: ((0.313798, 0.690143),),
	19: ((0.34518, 0.665861),),
	20: ((0.391912, 0.644775),),
	21: ((0.779175, 0.563461),),
	22: ((0.116542, 0.600536),),
	23: ((0.367812, 0.420696),),
	24: ((0.693112, 0.382094),),
	25: ((0.36901, 0.594555),),
	26: ((0.273024, 0.519831),),
	27: ((0.63438, 0.219294), (0.843549, 0.205802), (0.765333, 0.290088)),
	28: ((0.081683, 0.376663),),
	29: ((0.126197, 0.426192),),
	30: ((0.855243, 0.443051),),
	31: ((0.896151, 0.509567),),
	32: ((0.714882, 0.384867),),
	40: ((0.739612, 0.388583),),
	41: ((0.728, 0.495011),),
	42: ((0.092708, 0.486247),),
	43: ((0.187513, 0.540853),),
	44: ((0.662145, 0.493739),),
	45: ((0.232204, 0.405993),),
	46: ((0.271623, 0.454954),),
	47: ((0.273725, 0.487214),),
	48: ((0.767152, 0.392514),),
	49: ((0.173686, 0.401491),),
	50: ((0.290923, 0.376472),),
	51: ((0.416209, 0.346295),),
	52: ((0.505682, 0.420225),),
	53: ((0.605549, 0.477826),),
	54: ((0.596859, 0.584698),),
	55: ((0.688298, 0.538174),),
	56: ((0.791692, 0.394839),),
	57: ((0.548388, 0.432206),),
	58: ((0.540978, 0.474152),),
	59: ((0.534193, 0.497785),),
	60: ((0.527871, 0.521232),),
	61: ((0.521664, 0.545996),),
	62: ((0.587537, 0.522839),),
	63: ((0.638745, 0.530752),),
	64: ((0.742505, 0.367196),),
	65: ((0.35366, 0.368068),),
	66: ((0.368208, 0.451973),),
	67: ((0.36934, 0.484611),),
	68: ((0.368439, 0.516446),),
	69: ((0.36877, 0.54765),),
	70: ((0.440373, 0.497622),),
	71: ((0.912179, 0.395015),),
	72: ((0.780789, 0.375903),),
	73: ((0.259149, 0.19539),),
	74: ((0.468807, 0.347961),),
	75: ((0.439639, 0.402098),),
	76: ((0.440141, 0.434602),),
	77: ((0.440437, 0.465663),),
}

# Retained lamp objects that were excluded as co-located render doubles of a bulb already placed.
EXCLUDED_LAMP_OBJECTS = (
	"l27D, l27e, l27f -- second Light object at each of the three pop-bumper positions already "
	"placed from l27c, l27b and l27a; the manual prints POP BUMPER (X3), so three placements, not "
	"six.",
	"l24B, l32b, l40b, l48b, l56b -- Flasher objects the retained script drives from the matching "
	"Light's own state (MiscTimer_Timer sets l24B.visible = L24.state and so on). Render doubles of "
	"the 520-5258-00 HEART LED PCB, not additional bulbs.",
	"GISpot1b, GISpot2b, GISpot3b -- Flasher render doubles the same timer drives from GISpot1-3's "
	"own state; general-illumination effects, not matrix lamps.",
	"GISpot1b3 -- a fourth spot-flasher parked at raw (-1295.169, 3806.534), far outside the "
	"playfield bounds; a table modelling leftover, excluded rather than clamped.",
)

# --- Helpers -------------------------------------------------------------------------------------


def _file_sha256(path: Path) -> str:
	digest = hashlib.sha256()
	with path.open("rb") as stream:
		while chunk := stream.read(1024 * 1024):
			digest.update(chunk)
	return digest.hexdigest()


def build_extraction_manifest(extraction_root: Path) -> dict[str, Any]:
	if not extraction_root.is_dir():
		raise RuntimeError(f"Pirates of the Caribbean retained extraction is missing: {extraction_root}")
	paths = sorted(
		(path for path in extraction_root.rglob("*") if path.is_file()),
		key=lambda path: path.relative_to(extraction_root).as_posix(),
	)
	return {
		"format": "pinmame-vpx-extraction-manifest",
		"version": 1,
		"files": [
			{
				"path": path.relative_to(extraction_root).as_posix(),
				"size": path.stat().st_size,
				"sha256": _file_sha256(path),
			}
			for path in paths
		],
	}


def configured_vpx_sources_root(*, required: bool) -> Path | None:
	value = os.environ.get("PINMAME_VPX_SOURCES_ROOT")
	if not value:
		if required:
			raise RuntimeError("PINMAME_VPX_SOURCES_ROOT is required to verify the retained Pirates of the Caribbean extraction")
		return None
	return Path(value).expanduser().resolve()


def verify_extraction_manifest(source_root: Path) -> dict[str, Any]:
	extraction_root = source_root / EXTRACTION_RELATIVE_PATH
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	if not manifest_path.is_file():
		raise RuntimeError(f"Pirates of the Caribbean retained extraction manifest is missing: {manifest_path}")
	actual = load_json(manifest_path)
	expected = build_extraction_manifest(extraction_root)
	if canonical_bytes(actual) != canonical_bytes(expected):
		raise RuntimeError(f"Pirates of the Caribbean retained extraction manifest does not match all files under {extraction_root}")
	files = actual["files"]
	file_count = len(files)
	total_bytes = sum(int(item["size"]) for item in files)
	manifest_sha256 = hashlib.sha256(canonical_bytes(actual)).hexdigest()
	if (file_count, total_bytes, manifest_sha256) != (EXTRACTION_FILE_COUNT, EXTRACTION_TOTAL_BYTES, EXTRACTION_MANIFEST_SHA256):
		raise RuntimeError(
			"Pirates of the Caribbean retained extraction identity mismatch: "
			f"files={file_count}, bytes={total_bytes}, manifest_sha256={manifest_sha256}"
		)
	return actual


def write_extraction_manifest(source_root: Path) -> Path:
	extraction_root = source_root / EXTRACTION_RELATIVE_PATH
	manifest_path = source_root / EXTRACTION_MANIFEST_RELATIVE_PATH
	write_json(manifest_path, build_extraction_manifest(extraction_root))
	return manifest_path


def provenance(*source_refs: str, status: str = "validated") -> dict[str, Any]:
	return {"status": status, "source_refs": list(source_refs)}


def located(identifier: str, role: str, positions: tuple[tuple[float, float], ...], *source_refs: str) -> dict[str, Any]:
	"""Placements at table objects: ``observed`` until the callout check of ``build`` confirms each."""
	placements = []
	for index, (x, y) in enumerate(positions, start=1):
		suffix = f".{index}" if len(positions) > 1 else ""
		placements.append(
			{
				"id": f"{identifier}.{role}{suffix}",
				"role": role,
				"space": "playfield",
				"x": x,
				"y": y,
				"provenance": provenance(*source_refs, status="observed"),
			}
		)
	return {"status": "observed", "placements": placements}


def measured_elsewhere(category: str, address: int) -> bool:
	"""Whether the register places this device."""
	return (category, address) in register.PLAN or (category == "solenoid" and address in register.SHARED)


def table_objects() -> dict[str, tuple[float, float]]:
	"""The retained table's object of each device under its placement ID, for the register's controls."""
	found = {f"switch.{'flipper' if address > 80 else 'matrix'}-{address}.sensor": point for address, point in SWITCH_POSITIONS.items()}
	found.update({f"solenoid.{address}.{'emitter' if address in FLASHER_ADDRESSES else 'effect'}": point for address, point in SOLENOID_POSITIONS.items()})
	for address, points in LAMP_POSITIONS.items():
		found.update({f"lamp.{address}.emitter" + (f".{index}" if len(points) > 1 else ""): point for index, point in enumerate(points, start=1)})
	return found


def excerpt(identifier: str, filename: str, locator: str, transcribed_by: str = "curator, 2026-12-25") -> dict[str, Any]:
	path = f"{EXCERPT_ROOT}/{filename}"
	return {"id": identifier, "locator": locator, "path": path, "sha256": _file_sha256(ROOT / path), "method": "manual", "transcribed_by": transcribed_by, "reviewed": False}


def not_applicable(reason: str, *source_refs: str) -> dict[str, Any]:
	return {"status": "not_applicable", "reason": reason, "provenance": provenance(*source_refs)}


# --- Sources -------------------------------------------------------------------------------------


def source_records() -> list[dict[str, Any]]:
	return [
		{
			"id": CATALOG_SOURCE,
			"kind": "pinmame_catalog",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"locator": "Pinned catalog driver records for the potc_* clone tree: CORE_GAMEDEF(potc, 600af, ...) plus 27 CORE_CLONEDEF(potc, ...) rows in src/wpc/sam.c",
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": CORE_SOURCE,
			"kind": "pinmame_core",
			"uri": "https://github.com/vpinball/pinmame",
			"revision": PINMAME_REVISION,
			"locator": (
				"src/wpc/sam.c INITGAME(potc, GEN_SAM, sam_dmd128x32, SAM_2COL, SAM_NO_AUX), whose macro "
				"expands to potcGameData = {GEN_SAM, sam_dmd128x32, {FLIP_SW(FLIP_L)|FLIP_SOL(FLIP_L), 0, "
				"2, 16, 0, 0, 0, 0, sam_getSol}} and leaves the trailing wpc/simData/sxx members at their C "
				"zero-initialization default, so wpc.invSw is all zero; grep for invSw across src/wpc/sam.c "
				"returns no assignment anywhere in the file. src/wpc/sam.c's own per-game potc_ block sets "
				"lamp 27 and lamps 24/32/40/48/56/64/72 to CORE_MODOUT_LED_STROBE_1_10MS with the comments "
				"'Bumper 3 LEDs' and 'Board 520-5258-00: H/E/A/R/T LED' plus two 'Heart Chest double LED' "
				"entries, and solenoids 20, 22 and 30-32 to CORE_MODOUT_BULB_89_20V_DC_WPC. sam.c's I/O "
				"decode maps SOL_B (0x02400021) to public solenoids 1-8, SOL_A (0x02400020) to 9-16, SOL_C "
				"(0x02400022) to 17-24 and FLSH_LMP (0x02400023) to 25-32, and its own address-decode comment "
				"documents ten lamp rows by eight lamp columns with rows 8 and 9 coming from the Aux Lamp "
				"strobe. src/wpc/core.c MDRV_SWITCH_CONV/MDRV_LAMP_CONV(core_swSeq2m, core_m2swSeq) with "
				"core_swSeq2m(no) = no+7, CORE_FLIPPERSWCOL = 11, CORE_SWLRFLIPEOSBIT 0x01 through "
				"CORE_SWULFLIPBUTBIT 0x80, the locals.flipMask construction that yields 0x0f for this game's "
				"hw.flippers, core_getSol's GEN_SAM branches, core_getAllSol/core_getAllPhysicSols, and "
				"coreGlobals.nSolenoids = CORE_FIRSTCUSTSOL-1+hw.custSol = 66 with nLamps = 64+2*8 = 80 and "
				"nGI = 1; src/wpc/vpintf.c vp_getLamp/vp_getChangedSolenoids/vp_getChangedGI; "
				"src/libpinmame/libpinmame.h PINMAME_HARDWARE_GEN_SAM = 0x0100000000000"
			),
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": CONTROLLER_SOURCE,
			"kind": "human_review",
			"uri": "internal:controllers/pinmame/sam.json",
			"revision": "repository",
			"locator": (
				"Stern S.A.M. public switch, DIP, solenoid, lamp and single-GI address rules. Every rule the "
				"profile states was re-derived from pinned source for this curation and matched: sequential "
				"switch numbering with matrix 1-64, dedicated D-1 to D-8 at 65-72, dedicated D-17 to D-24 at "
				"-7 to 0, the flipper column at 81-88, solenoids 1-66 with 33 as the synthetic game-on state, "
				"and one aggregate GI channel at address 0. Two of the profile's prose notes are imprecise "
				"without affecting any address rule and were left unchanged rather than edited from inside a "
				"single game's curation: hw.custSol is hardcoded 16 by sam.c's INITGAME macro for every SAM "
				"game rather than configured per game, and the platform-level inversion_applied_by_emulator "
				"flag is true while pinned SAM source populates no inverted-switch mask at all; the profile's "
				"own Polarity note says the flag only forbids re-inverting the public state."
			),
			"license": "BSD-3-Clause",
			"attribution": "PinMAME contributors",
		},
		{
			"id": MANUAL_SOURCE,
			"kind": "manual",
			"uri": "external:pinmame-manuals/by-machine/stern.pirates-of-the-caribbean.2006/ipdb/Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf",
			"original_filename": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf",
			"sha256": MANUAL_SHA256,
			"locator": (
				"207-page OCR'd (Adobe Acrobat Pro Paper Capture) scan of the Stern Disney's Pirates of the "
				"Caribbean service and game manual, part 820-6384-00 Rev A, (c)2006 on printed page 3. PDF "
				"page 6 carries the Switch Matrix Grid (#1-#64), the Dedicated Switches D-1 to D-24 block and "
				"the CPU/Sound Bd. SW1 DIP block; PDF page 7 the Switch Locations plan and wiring schematics; "
				"PDF page 8 the Lamp Matrix Grid (01-80); PDF page 9 the Lamp Locations plan with its "
				"back-panel inset; PDF page 10 the Coils Detailed Chart Table; PDF page 11 the Coil & Flash "
				"Lamp Locations plan with its own back-panel inset; PDF page 115 (printed page 91) the Back "
				"Panel Assembly parts page the lamp-matrix footnote points at. The text layer is substantial "
				"but its front-matter pages decode as an unreadable custom encoding and its multi-column "
				"tables scramble, so every table used here was read from a rendered page."
			),
			"license": "NOASSERTION",
			"attribution": "Stern Pinball, Inc. / Disney",
			"rights": "NOASSERTION",
			"excerpts": [
				{
					"id": "excerpt.potc.switch-matrix",
					"locator": "PDF page 6, printed DR. 4, SWITCH MATRIX GRID (#1-#64)",
					"path": f"{EXCERPT_ROOT}/switch-matrix.md",
					"sha256": "b7ccfb326f62def2a3bb1a64dc13f47fbbfed0f00787e5de4d4eab40db7a08b9",
					"image": f"{EXCERPT_ROOT}/switch-matrix.webp",
					"image_sha256": "0683c143070e8a17d4a786ee594aec5f3f3d4fb28c0b269af48b382a9a59eb74",
					"image_derivation": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf page 6, crop box 0.45,0.02,0.94,0.8, born-digital page rendered for legibility (smallest type in region 6.0pt, targeting 11px glyphs), rendered at 132 dpi, grayscale, rotated 90 degrees counter-clockwise, 1133x551 WebP quality 35",
					"method": "manual",
					"transcribed_by": "curator, read from the 300 dpi rendered page",
					"reviewed": True,
				},
				{
					"id": "excerpt.potc.dedicated-switches",
					"locator": "PDF page 6, printed DR. 4, Dedicated Switches (D-1 - D-24) and CPU/SOUND BD. SW1 DIP SWITCH blocks",
					"path": f"{EXCERPT_ROOT}/dedicated-switches.md",
					"sha256": "18e5fc7deae0d50d0b697f7151d765dea887ece90ccb70a5555d420e900b9b08",
					"image": f"{EXCERPT_ROOT}/dedicated-switches.webp",
					"image_sha256": "790c2452b869d698680d880b0652b57f57547a35708c3b2b46f1940f6f040e4e",
					"image_derivation": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf page 6, crop box 0.04,0.02,0.35,0.8, born-digital page rendered for legibility (smallest type in region 6.0pt, targeting 11px glyphs), rendered at 113 dpi, grayscale, rotated 90 degrees counter-clockwise, 972x299 WebP quality 50",
					"method": "manual",
					"transcribed_by": "curator, read from the 300 dpi rendered page",
					"reviewed": True,
				},
				{
					"id": "excerpt.potc.lamp-matrix",
					"locator": "PDF page 8, printed DR. 6, LAMP MATRIX GRID (01-80)",
					"path": f"{EXCERPT_ROOT}/lamp-matrix.md",
					"sha256": "e72e6877612477ba12c913a0dc7e9c894acbab57aba3fbf17a1a501bd86f8d2b",
					"image": f"{EXCERPT_ROOT}/lamp-matrix.webp",
					"image_sha256": "39e3ee090d144e97a3134eb18c3501f9a3e6e13d36a23c5c030754b4b2131661",
					"image_derivation": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf page 8, crop box 0.4,0.02,0.94,0.78, born-digital page rendered for legibility (smallest type in region 7.0pt, targeting 11px glyphs), rendered at 113 dpi, grayscale, rotated 90 degrees counter-clockwise, 947x521 WebP quality 50",
					"method": "manual",
					"transcribed_by": "curator, read from the 300 dpi rendered page",
					"reviewed": True,
				},
				{
					"id": "excerpt.potc.coils-detailed-chart",
					"locator": "PDF page 10, printed DR. 8, COILS DETAILED CHART TABLE",
					"path": f"{EXCERPT_ROOT}/coils-detailed-chart.md",
					"sha256": "c4075cb99e268ef09f9dca2e1c329ce9d898043a03534208cb2681f196a21acb",
					"image": f"{EXCERPT_ROOT}/coils-detailed-chart.webp",
					"image_sha256": "c0026c7a60107fafa903451f1f4c48de196af542d1b3a23600c1cfd2a78b8ea0",
					"image_derivation": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf page 10, crop box 0.08,0.08,0.9,0.74, born-digital page rendered for legibility (smallest type in region 6.0pt, targeting 11px glyphs), rendered at 129 dpi, capped to 900px wide, grayscale, 901x939 WebP quality 40",
					"method": "manual",
					"transcribed_by": "curator, read from the 300 dpi rendered page",
					"reviewed": True,
				},
				{
					"id": "excerpt.potc.back-panel-lamp-locations",
					"locator": "PDF pages 9 and 11, printed DR. 7 Lamp Locations and DR. 9 Coil & Flash Lamp Locations, including both back-panel insets",
					"path": f"{EXCERPT_ROOT}/lamp-and-coil-locations.md",
					"sha256": "8ee8f828d8b81e9e7147354c035685a4cd0c1bfabd50f97b8afca165355e5633",
					"image": f"{EXCERPT_ROOT}/back-panel-lamp-locations.webp",
					"image_sha256": "884825be954551f716271a0ed92b2933da9ea793fb5b9022bfaca649b2d6d2ec",
					"image_derivation": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf page 9, crop box 0.1369,0.0848,0.5290,0.2424 of the page, rendered at 300 dpi with pdftoppm, reduced to 1000px wide grayscale, quality 75 WebP. The crop is included because the fact it fixes -- that lamps 33-39 and 78-80 are back-panel devices -- is carried by the drawing and its two in-drawing notes, not by prose.",
					"method": "manual",
					"transcribed_by": "curator, read from the 300 dpi rendered pages",
					"reviewed": True,
				},
				{
					"id": "excerpt.potc.back-panel-assembly",
					"locator": "PDF page 115, printed page 91, Back Panel Assembly, Individual Parts Only (Items 1-9 + Misc.)",
					"path": f"{EXCERPT_ROOT}/back-panel-assembly.md",
					"sha256": "f01e7e7e9d5d086525a1138a2c65bad53ccc0d30d25a6681830ece618d196fd0",
					"image": f"{EXCERPT_ROOT}/back-panel-flashers.webp",
					"image_sha256": "b2841303ed853c048ec74ed69788172baddc53d75945dc06261201250775d77d",
					"image_derivation": "Stern_2006_Pirates_of_the_Caribbean_Pinball_Service_Game_Manual.pdf page 115, crop box 0.30,0.22,0.94,0.47 of the page, rendered at 300 dpi with pdftoppm, reduced to 1000px wide grayscale, quality 75 WebP. The crop is included because the socket callouts are part of the drawing: it is what shows both of the two #89 sockets on the back panel labelled Q22 FLASH and no Q30 socket anywhere.",
					"method": "manual",
					"transcribed_by": "curator, read from the 250 dpi rendered page",
					"reviewed": True,
				},
				excerpt("excerpt.potc.gi-flipper-and-cabinet-wiring", "gi-flipper-and-cabinet-wiring.md", "PDF pages 121, 123, 127, 130 and 131: the four G.I. circuits, the ship motor relay, the flipper circuit and the cabinet and coin-door switches"),
				excerpt("excerpt.potc.assemblies", "assemblies.md", "PDF pages 91-117: the playfield assemblies with their coils, switches and printed function"),
				excerpt("excerpt.potc.service-tests-and-ticket-wiring", "service-tests-and-ticket-wiring.md", "PDF pages 41, 43, 165 and 166: the ship, ball trough and knocker tests, and the coin meter and ticket dispenser wiring"),
			],
		},
		{
			"id": MANUAL_SUPPORT_SOURCE,
			"kind": "human_review",
			"uri": "external:pinmame-review-artifacts/pirates-of-the-caribbean-2006/manual-transcription.md",
			"revision": "2026-08-08",
			"sha256": MANUAL_TRANSCRIPTION_SHA256,
			"locator": (
				"Retained curation record of which manual pages were rendered and read, which pages were "
				"checked and found not to carry a needed table, and how the physical year and machine "
				"identity were established. The committed digest-verified transcriptions themselves live "
				f"under {EXCERPT_ROOT}/ and are the canonical copies. This record also documents that IPDB "
				"was unreachable during this pass (HTTP 403 behind Cloudflare to a plain fetch, no headful "
				"browser session available). The later OPDB crosswalk import supplies machine.ipdb_id from a pinned OPDB snapshot."
			),
			"license": "NOASSERTION",
			"attribution": "pinmame-game-defs curation",
		},
		{
			"id": VPX_TABLE_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/stern/pirates-of-the-caribbean-2006/source/Pirates%20of%20the%20Caribbean%20%28Stern%202006%29.vpx",
			"original_filename": "Pirates of the Caribbean (Stern 2006).vpx",
			"sha256": TABLE_SHA256,
			"locator": (
				"Retained known-working community recreation of the physical machine. Exact playfield bounds "
				f"from its own gamedata.json are {TABLE_BOUNDS}; normalized coordinates are "
				f"x/{PLAYFIELD_WIDTH} and y/{PLAYFIELD_HEIGHT}. Geometry authority only for named table "
				"objects; the full per-object dump is retained at "
				"external:pinmame-review-artifacts/pirates-of-the-caribbean-2006/vpx-geometry.txt, SHA-256 "
				f"{VPX_GEOMETRY_SHA256}. This is a thin build by this project's standards -- 1,229 extracted "
				"files and a 32,543-byte script against the 240-290 kB VPW-authored scripts several other "
				"games in this run used -- and it is judged accordingly: its object set is good enough to "
				"place most addresses but it is not treated as authority for any address it does not model."
			),
			"license": "NOASSERTION",
			"attribution": "community table authors (no author credit is present in the retained file's own table info)",
			"rights": "NOASSERTION",
		},
		{
			"id": VPX_SCRIPT_SOURCE,
			"kind": "vpx_script",
			"uri": "external:pinmame-vpx-sources/stern/pirates-of-the-caribbean-2006/extracted-vpxtool/script.vbs",
			"original_filename": "script.vbs",
			"sha256": SCRIPT_SHA256,
			"known_working": True,
			"locator": (
				"Retained embedded script, 32,543 bytes, 919 lines. Runtime and mechanism-causality "
				'authority: Const cGameName = "potc_600af", Const UseSolenoids = 1, Const UseLamps = True, '
				"Const UseGI = 0 with a GICallback set anyway, Const UseVPMModSol = 1, LoadVPM with sam.VBS "
				"and InitVpmFFlipsSAM; SolCallBack entries for 1, 2, 3, 4, 5, 6, 15, 16, 18, 19, 21, 23, 27, "
				"28 and 29 with SolModCallBack entries for the five flashers 20, 22, 30, 31 and 32; "
				"vpmMapLights AllLamps binding 78 lamp addresses by each Light's own TimerInterval; "
				"vpmNudge.TiltSwitch = -7; cvpmBallStack instances bsTROUGH (InitSw 0,21,20,19,18,0,0,0 and "
				"InitKick BallRelease), bsPOP (InitSaucer sw56,56) and bsL (InitSw 0,9,... and InitKick sw9); "
				"cvpmTurnTable mDISC (InitTurnTable Plunder,20) driven by SolSpinner off solenoid 6; the "
				"ShipTimer_Timer software position counter that derives switches 62 and 63; and "
				"Controller.Switch(63) = 1 in Table1_Init."
			),
			"license": "NOASSERTION",
			"attribution": "community table authors",
			"rights": "NOASSERTION",
		},
		{
			"id": VPX_EXTRACTION_SOURCE,
			"kind": "vpx_table",
			"uri": "external:pinmame-vpx-sources/stern/pirates-of-the-caribbean-2006/extracted-vpxtool.manifest.json",
			"locator": (
				"Canonical manifest covering every sorted relative POSIX path, byte size and SHA-256 under "
				f"extracted-vpxtool; manifest SHA-256 {EXTRACTION_MANIFEST_SHA256}; {EXTRACTION_FILE_COUNT} "
				f"files, {EXTRACTION_TOTAL_BYTES} bytes, produced with vpxtool from the retained table. "
				f"Bounds are {TABLE_BOUNDS}."
			),
			"license": "NOASSERTION",
			"attribution": "vpxtool extraction",
		},
	] + [
		{
			"id": source_id,
			"kind": "runtime_scenario",
			"uri": f"internal:evidence/runtime/sam/{path}",
			"revision": RUNTIME_PINMAME_REVISION,
			"locator": locator,
			"license": "NOASSERTION",
			"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
		}
		for source_id, path, locator in (
			*(
				(
					source_id,
					f"pirates-of-the-caribbean-{game}-switch-test-optos.json",
					f"One hash-pinned LibPinMAME harness run of {game} from empty NVRAM (scenario "
					"tools/harness-scenarios/stern/potc-switch-test-optos.json) that enters the S.A.M. switch test "
					"and holds public 1 (Left Lane), then the optos 3, 4, 11, 21, 22, 60 and 61, then 3 and 1 again, "
					"for 3 s each. The ROM names each one and marks it in its grid only while it is held at 1, and "
					"pulses the trough eject (solenoid 1) twice while 22 is held.",
				)
				for game, source_id in SWITCH_TEST_SOURCES.items()
			),
			(
				SWITCH_TEST_CONTROL_SOURCE,
				"avengers-limited-edition-switch-test-loki-control.json",
				"A control run of the Avengers Limited Edition ROM avs_170h from empty NVRAM (scenario "
				"tools/harness-scenarios/stern/avs-switch-test-loki-control.json). Its known-working script drives "
				"the Loki lock optos 49-51 active-low, and its switch test shows them in the grid at public 0, "
				"prints NONE while 49 is held at 1 and LOKI LOCK 1 (BOT) when it returns to 0: the S.A.M. switch "
				"test reports the ROM's logical reading, not the raw public level.",
			),
		)
	] + [
		{
			"id": register.REGISTER_SOURCE,
			"kind": "human_review",
			"uri": f"internal:{register.REGISTER_SEED}",
			"sha256": _file_sha256(ROOT / register.REGISTER_SEED),
			"locator": (
				"2026-12-25 register of the playfield: the table's picture of the drilled playfield, the drawings of PDF pages 7, 91, 113, 123 and 126, the back panel drawing of "
				"PDF page 115 and a photograph of the underside of one offered machine. "
				f"{register.CAMERA_SEED} (SHA-256 {_file_sha256(ROOT / register.CAMERA_SEED)}) adds photographs of machines from above, which place the lamps above the playfield "
				"and check the parts on the back panel. tools/pirates_of_the_caribbean_register.py fits every page and refuses a position that no page of other art, table object or "
				"photograph confirms. The pictures and the raw reads are retained under review-artifacts/stern/pirates-of-the-caribbean-2006/placement-2026-12-25 and "
				"lamp-offsets-2026-12-25, each with a pinned manifest."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
		{
			"id": register.PHOTO_SOURCE,
			"kind": "human_review",
			"uri": "https://pinside.com/pinball/machine/pirates-of-the-caribbean",
			"acquired_at": "2026-12-24T00:00:00Z",
			"locator": (
				"Photographs of offered machines and of single parts from the Pinside market and forum, retained under "
				"review-artifacts/stern/pirates-of-the-caribbean-2006/placement-2026-12-25/pictures/ and lamp-offsets-2026-12-25/pictures/; sources.json in each directory gives the "
				"page and address of every picture and manifest.json its SHA-256."
			),
			"license": "NOASSERTION",
			"attribution": "The sellers and members who posted the pictures on Pinside",
		},
		{
			"id": CALLOUT_SOURCE,
			"kind": "human_review",
			"uri": "internal:" + CALLOUT_PATH.relative_to(ROOT).as_posix(),
			"sha256": _file_sha256(CALLOUT_PATH),
			"locator": (
				"2026-12-25 factory location-drawing callout check of DR. 5 (switches), DR. 7 (lamps) and DR. 9 (coils and flash lamps), PDF pages 7, 9 and 11: every numbered box "
				"was read independently on enlarged tiles, each page is fitted on its own controls, and a table object whose own box lands within the limit under both fits is "
				"validated (tools/drawing_callouts.py). The renders and reads are retained under review-artifacts with a pinned manifest."
			),
			"license": "NOASSERTION",
			"attribution": "PinMAME game definitions contributors",
		},
	] + [runtime_source(source_id, filename, locator) for source_id, (filename, locator) in RUNTIME_SOURCES.items()]


def runtime_source(source_id: str, filename: str, locator: str) -> dict[str, Any]:
	source = {
		"id": source_id,
		"kind": "runtime_scenario",
		"uri": f"internal:evidence/runtime/sam/{filename}",
		"revision": SWEEP_PINMAME_REVISION,
		"sha256": load_json(RUNTIME_ROOT / filename)["runtime"]["raw_runs"][0]["sha256"],
		"locator": locator,
		"license": "NOASSERTION",
		"attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
	}
	if source_id == RT_SWITCH:
		source["excerpts"] = [excerpt("excerpt.potc.rom-service-tests", "rom-service-tests.md", "The names, numbers and wire colours that the ROM's switch, coil and lamp tests print, and the frames of its ship test")]
	return source


SWEEP_PINMAME_REVISION = "46e1a01a0f73dc5ce163d98db1ae435883ecc450"
# source ID -> (summary file, what the run did)
RUNTIME_SOURCES = {
	RT_SWITCH: (
		"pirates-of-the-caribbean-potc_600af-switch-test-sweep.json",
		"Fresh-NVRAM potc_600af switch test: every matrix switch 1-64, the dedicated switches 65-72 and 81-88 and -7 to -4 held at 1 in turn. The ROM prints its own name, number and wire "
		"colours for the address it reads closed. The names are transcribed in the ROM service-test excerpt.",
	),
	RT_COIL: (
		"pirates-of-the-caribbean-potc_600af-coil-test-sweep.json",
		"Fresh-NVRAM potc_600af Single Coil Test: 40 selector positions, with SELECT pressed at each. Every position fires the public solenoid whose number it shows and no other; the three "
		"auxiliary positions #33-#35 change no public solenoid.",
	),
	RT_LAMP: (
		"pirates-of-the-caribbean-potc_600af-lamp-test-sweep.json",
		"Fresh-NVRAM potc_600af Single Lamp Test: 82 selector positions, each paired with the public lamp that turns on.",
	),
	RT_SHIP: (
		"pirates-of-the-caribbean-potc_600af-ship-test.json",
		"Fresh-NVRAM potc_600af ship test, two full cycles: SELECT, the host setting the limit switches 62 and 63 as the ship would, and the coils 5, 21, 27 and 28 the ROM drives at each step.",
	),
	RT_PLAY: (
		"pirates-of-the-caribbean-potc_600af-gameplay-probe.json",
		"Fresh-NVRAM potc_600af game with four balls in the trough: coins, Start, bumpers, slingshots, flipper buttons, the eject hole, the up-kicker, the ramp and disc, the chest and the ship, "
		"each with the coils that answer.",
	),
}

# The ROM's own switch test settles the seven optos' polarity. It names a switch and marks it in its grid
# only while the ROM reads it as active, and the Avengers LE control run shows that this is the ROM's
# logical reading: its active-low Loki optos are named at public 0. Here every opto is named at public 1.
SWITCH_TEST_SOURCES = {
	"potc_600af": "runtime.pirates-of-the-caribbean.potc-600af.switch-test-optos",
	"potc_110af": "runtime.pirates-of-the-caribbean.potc-110af.switch-test-optos",
}
SWITCH_TEST_CONTROL_SOURCE = "runtime.avengers-limited-edition.avs-170h.switch-test-loki-control"
RUNTIME_PINMAME_REVISION = "8371478a7640f1896dcdf565aed340dc5df989ba"
OPTO_RUNTIME_REFS = (*SWITCH_TEST_SOURCES.values(), SWITCH_TEST_CONTROL_SOURCE)

# --- Devices -------------------------------------------------------------------------------------

MANUAL_REFS = (MANUAL_SOURCE, CORE_SOURCE)
SCRIPT_REFS = (MANUAL_SOURCE, CORE_SOURCE, VPX_SCRIPT_SOURCE)
GEOMETRY_REFS = (VPX_TABLE_SOURCE, MANUAL_SOURCE)

OPEN_CONTACT_NOTE = (
	"normally_closed is false: the ROM's switch test names this switch only while its public address is held at 1, and sam.c's inputs read a closed contact as public 1, so the contact "
	"rests open."
)
# public address -> (switch type, what says so)
SWITCH_TYPES = {
	**{address: ("microswitch", f"The assembly page (PDF {page}) shows a micro switch 180-{part}.") for address, page, part in (
		(6, 116, "5119-02"), (8, 116, "5087-00"), (10, "110, 116", "5087-00"), (13, "113, 116", "5087-00"), (18, 91, "5119-02"), (19, 91, "5119-02"), (20, 91, "5119-02"),
		(56, 99, "5186-01"), (57, 111, "5210-00"), (58, 116, "5087-00"), (62, 105, "5189-00"), (63, 105, "5189-00"),
	)},
	**{address: ("leaf", f"The assembly page (PDF {page}) calls it a stack (blade) switch.") for address, page in ((26, 94), (27, 94), (30, 95), (31, 95), (32, 95))},
}

OPTO_POLARITY_NOTE = (
	"Identified as opto construction by this manual's own in-cell annotation; the switch-matrix page "
	"carries no shaded-cell opto legend and shades nothing. Pinned PinMAME applies no switch inversion "
	"for this driver (sam.c's INITGAME leaves core_gameData->wpc.invSw zero, and no S.A.M. game sets it), "
	"so the public state is what the CPU reads. The ROM's own switch test settles the level: in "
	"hash-pinned runs of potc_600af and potc_110af it names this switch and marks it in its grid while "
	"public 1 is held, and prints NONE once it returns to 0, exactly as for the ordinary Left Lane switch "
	"1. The Avengers LE control run shows that the S.A.M. switch test reports the ROM's logical reading: "
	"there the active-low Loki optos are named at public 0. So the ROM reads public 1 as active, the "
	"known-working script drives it that way, and a recreation never inverts it. normally_closed is "
	"false: sam.c's matrix read returns the complement of coreGlobals.swMatrix, because the S.A.M. "
	"inputs read a closed contact low, so public 1 is the CPU's closed-contact reading. The contact is "
	"therefore closed exactly when the ROM reads the switch active, and rests open."
)


def _switch_wiring(address: int) -> dict[str, Any]:
	drive_index = (address - 1) // 16 + 1
	return_index = (address - 1) % 16 + 1
	transistor, drive_wire, drive_connection = SWITCH_DRIVES[drive_index]
	ic, return_wire, return_connection = SWITCH_RETURNS[return_index]
	return {
		"board": "S.A.M. CPU/Sound board",
		"driver_transistor": transistor,
		"drive_wire": drive_wire,
		"drive_connection": drive_connection,
		"return_component": ic,
		"return_wire": return_wire,
		"return_connection": return_connection,
	}


def _matrix_switch(address: int) -> dict[str, Any]:
	annotation, label, part_number, location = SWITCH_MATRIX[address]
	drive_index = (address - 1) // 16 + 1
	return_index = (address - 1) % 16 + 1
	device: dict[str, Any] = {
		"id": f"switch.matrix-{address}",
		"label": label or "Not Used",
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": address},
		"aliases": [
			{"namespace": "pinmame.switch", "value": str(address)},
			{"namespace": "manual.address", "value": f"SW. #{address}"},
		],
		"provenance": provenance(*(SCRIPT_REFS if address in SWITCH_POSITIONS else MANUAL_REFS), RT_SWITCH),
	}
	notes = [f"Printed switch-matrix drive row {drive_index} (transistor {SWITCH_DRIVES[drive_index][0]}), return column {return_index}."]
	physical: dict[str, Any] = {}
	if not label:
		device["availability"] = "unused"
		notes.append(
			"Printed NOT USED with no part number and no location. The drive and return lines that reach "
			"this matrix position are the shared column and row harness lines, so nothing on the page is "
			"specific to it."
		)
		if address == 49:
			notes.append("The ROM's switch test still names it KRAKEN MADE; the manual prints NOT USED and no part, and no drawing shows one.")
		device["spatial"] = not_applicable("unused", MANUAL_SOURCE)
	else:
		device["availability"] = "used"
		if part_number:
			physical["part_number"] = part_number
		if location:
			physical["location"] = location
		if address in OPTO_SWITCHES:
			physical["switch_type"] = "opto"
			device["normally_closed"] = False
			device["provenance"] = provenance(*(SCRIPT_REFS if address in SWITCH_POSITIONS else MANUAL_REFS), RT_SWITCH, *OPTO_RUNTIME_REFS)
			notes.append(f"Printed in-cell annotation: {annotation}.")
			notes.append(OPTO_POLARITY_NOTE)
			if address == 22:
				notes.append(
					"While public 22 is held at 1 in the switch test, both ROMs also pulse the trough eject "
					"(solenoid 1) twice, as they do to clear a ball from the jam position."
				)
		elif address in (15, 16):
			physical["switch_type"] = "button"
			notes.append("Printed CABINET; a cabinet button rather than a playfield switch.")
			device["roles"] = ["cabinet.tournament-start" if address == 15 else "cabinet.start"]
		elif annotation:
			notes.append(f"Printed in-cell annotation: {annotation}.")
		if address not in OPTO_SWITCHES:
			device["normally_closed"] = False
			if address in (15, 16):
				notes.append("The cabinet wiring diagram (PDF 130) draws the contact normally open (N.O.).")
			elif address in SWITCH_TYPES:
				physical["switch_type"], text = SWITCH_TYPES[address]
				notes.append(text)
			else:
				notes.append("The manual states no construction type beyond the part number, so switch_type is left out.")
			notes.append(OPEN_CONTACT_NOTE)
		if address in (21, 22):
			notes.append(
				"The manual leaves this row's location cell blank because the transmitter and receiver part "
				"numbers occupy it; the other three switches of the same four-ball trough print \"below "
				"playfield\". No location is asserted here rather than carried across from a neighbouring row."
			)
		if address in LAMP_MATRIX_MIRROR_NOTES:
			notes.append(LAMP_MATRIX_MIRROR_NOTES[address])
		if address == 42:
			notes.append(
				"The retained known-working script does not assert this address: it defines Sub sw43_Hit "
				"twice, once pulsing switch 42 and once pulsing switch 43, and defines no sw42_Hit at all, "
				"so only one of the two definitions can survive and Plunder 1 goes unreported at runtime. "
				"The table does contain a correctly positioned sw42 HitTarget object, which is what this "
				"record's placement uses; the missing handler is a defect in the retained recreation, not "
				"evidence about the physical machine."
			)
		if address == 63:
			device["initial_active"] = True
			notes.append(
				"The retained script sets Controller.Switch(63) = 1 in Table1_Init, so the ship rests at its "
				"home position with this switch made before the game controller starts. In the retained runs the ROM "
				"runs the ship motor at power-up until this switch closes."
			)
		if measured_elsewhere("switch", address):
			pass  # register.apply places it
		elif address in SWITCH_POSITIONS:
			device["spatial"] = located(f"switch.matrix-{address}", "sensor", (SWITCH_POSITIONS[address],), *GEOMETRY_REFS)
		else:
			device["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	physical["notes"] = " ".join(notes)
	device["physical"] = physical
	device["wiring"] = _switch_wiring(address)
	return device


LAMP_MATRIX_MIRROR_NOTES = {
	12: "The matching indicator lamp for this lane, LP. #78 (Left Top Lane), is on the back panel rather than an insert of the playfield; see the lamp record for address 78.",
	13: "The matching indicator lamp for this lane, LP. #79 (Middle Top Lane), is on the back panel rather than an insert of the playfield; see the lamp record for address 79.",
	14: "The matching indicator lamp for this lane, LP. #80 (Right Top Lane), is on the back panel rather than an insert of the playfield; see the lamp record for address 80.",
}


def _dedicated_switch(address: int) -> dict[str, Any]:
	d_number, label, part_number, location, ic, wire, connector, availability, switch_type, roles = DEDICATED_SWITCHES[address]
	if 65 <= address <= 72:
		identifier = f"switch.dedicated-{address}"
		board_note = "Read through sam.c's dedswitch_lower_r, which returns coreGlobals.swMatrix[9] as the low byte of the dedicated-switch word."
	elif 81 <= address <= 88:
		identifier = f"switch.flipper-{address}"
		board_note = (
			f"Read through PinMAME's flipper switch column (CORE_FLIPPERSWCOL = 11), bit {FLIPPER_COLUMN_BITS[address]}. "
			"sam.c's dedswitch_lower_r reverses each nibble of that column to reach the hardware's own "
			"D-9 to D-16 order, which is why the printed D-number and the public address run in opposite "
			"directions within each group of four."
		)
	else:
		identifier = f"switch.service-{d_number.lower().replace('-', '')}"
		board_note = "Read through sam.c's dedswitch_upper_r, which returns coreGlobals.swMatrix[0] as the low byte of the upper dedicated-switch word."
	device: dict[str, Any] = {
		"id": identifier,
		"label": label,
		"kind": "switch",
		"binding": {"group": "pinmame.input.switch", "device": address},
		"aliases": [
			{"namespace": "pinmame.switch", "value": str(address)},
			{"namespace": "manual.address", "value": f"SW. {d_number}"},
		],
		"availability": availability,
		"provenance": provenance(*MANUAL_REFS, *((RT_SWITCH,) if not -3 <= address <= 0 else ())),
	}
	notes = [f"Printed dedicated switch {d_number}.", board_note]
	physical: dict[str, Any] = {}
	if part_number:
		physical["part_number"] = part_number
	if location:
		physical["location"] = location
	if switch_type:
		physical["switch_type"] = switch_type
	if address in (85, 86, 87, 88):
		notes.append(
			"Structurally unreachable for this driver as well as printed NOT USED: potcGameData's "
			"hw.flippers is FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L), so core.c's locals.flipMask evaluates to "
			"0x0f and core_updateSw never writes any of the four upper-flipper bits of the flipper column."
		)
	if address in (81, 83):
		notes.append(
			"An end-of-stroke switch on the flipper assembly. sam.c's switch read synthesizes the EOS state "
			"from its own flipper button bit (data |= (data & (bit8|bit10|bit12|bit14)) << 1, with the "
			"source comment 'SAM is not using standard VPM flipper coils, so the EOS simulation does not "
			"take place, and the ROM reports technician errors'), so a recreation does not need to drive "
			"this address independently even though the physical switch exists."
		)
		notes.append(
			"Normally closed: the manual's flipper circuit page draws the contact N.C. and says it opens about 1/16 in. when the flipper is energized. PinMAME synthesizes this public "
			"bit, so it rests at 0 in the emulator whatever the contact does; never infer the physical rest state from the public level."
		)
	if availability != "unused":
		device["normally_closed"] = address in (81, 83)
		if address in (82, 84, -7, -5):
			notes.append("The cabinet wiring diagram (PDF 130) draws the contact normally open (N.O.).")
		elif address in (65, 66, 67, 68, 69, -6, -3, -2, -1, 0):
			notes.append("The contact rests open: the coin door wiring diagram (PDF 131) draws it so, without printing N.O. or N.C.; public 1 is a closed contact." if address != 66 else "The contact rests open: public 1 is a closed contact, and the ROM's switch test names the slot only while it is held there.")
		elif address in (71, 72):
			notes.append("The contact rests open: public 1 is a closed contact, and the ROM's switch test names the button only while it is held there.")
	if address == -7:
		notes.append(
			"The retained known-working script confirms the public address directly: vpmNudge.TiltSwitch = -7."
		)
	if address == -2 or address == -1:
		notes.append(
			"Pinned sam.c disagrees with itself about which of the two red coin-door adjustment buttons this "
			"is: its descriptive comment block lists D21 as Plus and D22 as Minus, while its own keyboard "
			"input-port table (SAM_COMPORTS) puts Minus on the bit that becomes public -2 and Plus on the "
			"bit that becomes public -1. This manual agrees with the input-port table, so two sources "
			"against one resolve it that way. The comment block is a naming defect in PinMAME source, not a "
			"conflict (conflict.coin-door-adjust-button-order is ignored)."
		)
	if availability == "unused":
		device["spatial"] = not_applicable("unused", MANUAL_SOURCE)
	elif measured_elsewhere("switch", address):
		pass  # register.apply places it
	else:
		device["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	physical["notes"] = " ".join(notes)
	device["physical"] = physical
	device["wiring"] = {
		"board": "S.A.M. CPU/Sound board",
		"return_component": ic,
		"return_wire": wire,
		"return_connection": connector,
	}
	if roles:
		device["roles"] = list(roles)
	return device


def _dip_switch(position: int) -> dict[str, Any]:
	return {
		"id": f"dip.sw1-{position}",
		"label": f"CPU/Sound Board SW1 DIP Position #{position}",
		"kind": "dip_switch",
		"binding": {"group": "pinmame.input.dip", "device": position},
		"aliases": [
			{"namespace": "pinmame.dip", "value": str(position)},
			{"namespace": "manual.address", "value": f"SW. D-{24 + position}"},
		],
		"availability": "used",
		"physical": {
			"location": "CPU/Sound board, SW1, located between connectors J3/J13",
			"notes": (
				f"Printed as SW. D-{24 + position} on the same page as the dedicated switches, with the cell "
				"reading DIP SWITCH POSITION #" + str(position) + " and ON / OFF. sam.c reads the bank "
				"through dedswitch_upper_r as the high byte of the upper dedicated-switch word and exposes it "
				"on PinMAME's own DIP channel, not as a switch address. The low five bits select the country "
				"setting; the manual's own operating pages document positions 6, 7 and 8 as unused by the "
				"country table."
			),
		},
		"spatial": not_applicable("dip_switch", MANUAL_SOURCE),
		"provenance": provenance(*MANUAL_REFS),
	}


def input_devices() -> list[dict[str, Any]]:
	devices = [_dedicated_switch(address) for address in sorted(DEDICATED_SWITCHES) if address <= 0]
	devices += [_matrix_switch(address) for address in sorted(SWITCH_MATRIX)]
	devices += [_dedicated_switch(address) for address in sorted(DEDICATED_SWITCHES) if address > 0]
	devices += [_dip_switch(position) for position in range(1, 9)]
	return devices

# --- Outputs -------------------------------------------------------------------------------------

SOLENOID_ROLES = {
	1: ("trough.eject",),
	2: ("shooter.autolaunch",),
	15: ("flipper.left.coil",),
	16: ("flipper.right.coil",),
	24: ("cabinet.coin-meter",),
}

SOLENOID_EXTRA_NOTES = {
	3: "In the retained gameplay probe the ROM fires it about 1.5 s after switch 9 closes, and again while the switch stays closed.",
	4: "Pulls the hinged lid of the chest open through a link (PDF 100-101). In the retained gameplay probe, after five hits on switch 3, the ROM turns it on about 0.8 s after switch 6 closes and holds it for about 5 s.",
	5: "The coil sits in the ship's hull; its plunger works the sails' reset link (PDF 106). In the ship test the ROM fires it together with the motor before it sinks the ship and again when switch 63 reports the ship home.",
	6: "Drives the spinning Plunder disc, a continuous motor output, not a pulsed coil. In the retained gameplay probe it runs from the moment the left ramp's gate 10 is passed.",
	18: "In the retained gameplay probe the ROM fires it about 2.4 s after switch 56 closes.",
	19: "Pulls down the up/down post that holds a ball under the chest (PDF 98); the spring below the plunger's retaining ring holds the post up at rest. In the retained gameplay probe the ROM fires it about 1 s after switch 6 opens again.",
	20: "One bulb at the chest. The ROM's coil test prints the control wire as VIO-GRN, which is also coil 21's; the manual's chart prints VIO-WHT and the structured wiring follows the chart, a wiring-detail difference.",
	21: "The gear motor (24 V, 12 RPM, PDF 104) that sinks and raises the ship. It only runs; relay 27 sets the direction.",
	22: "Printed FLASH: REAR CENTER (X2), two #89 bulbs: one under the playfield near its rear edge and one on the back panel. The coil location drawing (PDF 11) puts one box 22 on the playfield and one in its back-panel inset, the drilled playfield has the hole, and the G.I. page's drawing shows the socket. The back panel page (PDF 115) labels both of its two #89 sockets Q22 FLASH; the right one is Q30's, as the coil location drawing's inset and the two printed quantities, two and three, say, so the second label is a misprint.",
	23: "The up/down post of the spinning disc (PDF 109). Energized, it keeps the ball in the disc; it drops when the coil goes off and lets the ball out. In the retained gameplay probe it comes on when the entrance optos 11 are crossed and stays on for about 3.3 s.",
	24: "Printed OPTIONAL COIL, the only 5 volt output on the board and the only one wired to J16. The manual's own note reads: 'Coil Q24 is Optional. If either a Coin Meter, Token Dispenser or Knocker (all optional equipment) is required, call Technical Support.' PDF 165 wires a coin meter to it. In the retained gameplay probe the ROM pulses it once per coin. The game's knocker is a sound; no knocker coil is fitted (PDF 43).",
	27: "A relay board, not a coil. It reverses the ship motor: on, the motor sinks the ship, and off, it raises it. The manual's ship test text says the relay is energized in both directions, but in the retained ship test the ROM drives it only while the ship sinks, and the retained script's SolMotorDir reads it the same way.",
	28: "A mini coil on the latch that holds the sails up (PDF 106). In the ship test the ROM fires it while coil 5 is still on and releases it afterwards, so that the sails fold before the ship goes down.",
	29: "A post that rises in the ship lane past the gate and stops the ball there (PDF 97); its spring brings it down again.",
	30: "Printed FLASH: BACK RIGHT [X3], three #89 bulbs: two under the playfield and one on the back panel. The coil location drawing (PDF 11) puts two boxes 30 on the playfield and one in its back-panel inset, the drilled playfield has both holes, and the G.I. page's drawing shows both sockets. The back panel page (PDF 115) labels the panel's right #89 socket Q22 FLASH, a misprint.",
}


# The coils that answered in the retained gameplay probe.
PLAY_COILS = (1, 3, 4, 5, 6, 9, 10, 11, 15, 16, 18, 19, 21, 23, 24, 25, 26, 27, 29)


def _solenoid(address: int) -> dict[str, Any]:
	label, transistor, power_wire, power_connection, volts, control_wire, control_connection, coil_part, kind, quantity, availability = SOLENOIDS[address]
	device: dict[str, Any] = {
		"id": f"solenoid.{address}",
		"label": label,
		"kind": kind,
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": [
			{"namespace": "pinmame.solenoid", "value": str(address)},
			{"namespace": "manual.address", "value": f"#{address}"},
		],
		"availability": availability,
		"provenance": provenance(
			*(SCRIPT_REFS if address in SOLENOID_POSITIONS else MANUAL_REFS), *((RT_COIL,) if availability == "used" else ()),
			*((RT_SHIP,) if address in (5, 21, 27, 28) else ()), *((RT_PLAY,) if address in PLAY_COILS else ()),
		),
	}
	group = "High Current Coils Group 1" if address <= 8 else "High Current Coils Group 2" if address <= 16 else "Low Current Coils Group 1" if address <= 24 else "Low Current Coils Group 2"
	notes = [f"Printed in the Coils Detailed Chart Table under {group}, drive transistor {transistor} on the I/O Power Driver board."]
	physical: dict[str, Any] = {}
	if coil_part:
		physical["part_number"] = coil_part
	if quantity > 1:
		physical["quantity"] = quantity
	if availability == "unused":
		notes.append(
			"Printed NOT USED. The drive transistor and its control-line wire colour and connector pin are "
			"populated, but the power line colour, the power voltage and the coil part are all blank, which "
			"is what shows nothing is fitted."
		)
	if address in FLASHER_ADDRESSES:
		notes.append(
			"One of the five flasher outputs this game fits. The manual's own Test Flash Lamps note names "
			"them explicitly (This Game: Q20, Q22, Q30, Q31 & Q32) and pinned sam.c's own potc block declares "
			"exactly the same five addresses as #89 bulbs, with zero disagreement between the two."
		)
	if address in SOLENOID_EXTRA_NOTES:
		notes.append(SOLENOID_EXTRA_NOTES[address])
	if address in (25, 26):
		notes.append("The assembly page (PDF 94) prints the generic drivers Q17 and Q18 on its drawing; this game's coil chart and the ROM's coil test name Q25 and Q26.")
	if address in (15, 16):
		notes.append(
			"S.A.M. flippers are fully CPU-controlled through a single ordinary numbered solenoid each, not "
			"through PinMAME's legacy lower-flipper addresses: sam.c writes only coreGlobals.solenoids and "
			"the physical output array and never touches coreGlobals.solenoids2, so public 45-48 stay dead "
			"for this platform. The retained known-working script confirms the binding directly with "
			"SolCallBack(15) = SolLFlipper and SolCallBack(16) = SolRFlipper. sam.c drives a 40 ms power "
			"pulse followed by a 1 ms hold pulse every 12 ms (SAM_SOL_FLIPSTART 13 to SAM_SOL_FLIPEND 16 "
			"carry a 14 ms switchDownLatency for this reason), so the single address carries both phases."
		)
	physical["notes"] = " ".join(notes)
	device["physical"] = physical
	wiring: dict[str, Any] = {
		"board": "S.A.M. I/O Power Driver board",
		"driver_transistor": transistor,
		"control_wire": control_wire,
		"control_connection": control_connection,
		"power_connection": power_connection,
	}
	if power_wire:
		wiring["power_wire"] = power_wire
	if volts:
		wiring["nominal_voltage_v"] = volts
		wiring["voltage_type"] = "dc"
	device["wiring"] = wiring
	if address in SOLENOID_ROLES:
		device["roles"] = list(SOLENOID_ROLES[address])
	if measured_elsewhere("solenoid", address):
		pass  # register.apply or register.share places it
	elif availability == "unused":
		device["spatial"] = not_applicable("unused", MANUAL_SOURCE)
	elif address == 24:
		device["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
	elif address in SOLENOID_POSITIONS:
		role = "emitter" if kind == "flasher" else "effect"
		device["spatial"] = located(f"solenoid.{address}", role, (SOLENOID_POSITIONS[address],), *GEOMETRY_REFS)
	else:
		raise RuntimeError(f"solenoid {address} has no spatial disposition")
	return device


VIRTUAL_SOLENOIDS: dict[int, tuple[str, str, str]] = {
	33: (
		"PinMAME SAM game-on state",
		"virtual",
		"PinMAME's synthetic S.A.M. game-on state, not a driver-board transistor. sam.c's VBLANK handler "
		"reads one byte of game RAM at samlocals.fastflipaddr (0x0105a7fe for any driver whose short name "
		"starts potc_600) and publishes the result on public solenoid address 33 (SAM_FASTFLIPSOL), with "
		"core.c's own comment '33 SAM fake GameOn sol for fast flips'. sam.c explicitly declares it "
		"CORE_MODOUT_NONE so it carries no bulb or coil physics. A recreation reads it to know whether "
		"flipper power is enabled; nothing drives it.",
	),
	34: ("Unused (S.A.M. reads the game-on state here)", "virtual", "", ),
	35: ("Unused (S.A.M. reads the game-on state here)", "virtual", ""),
	36: ("Unused (S.A.M. reads the game-on state here)", "virtual", ""),
	37: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	38: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	39: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	40: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	41: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	42: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	43: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	44: ("Unused S.A.M. extra-solenoid address", "virtual", ""),
	45: ("Unused legacy lower-right flipper power address", "virtual", ""),
	46: ("Unused legacy lower-right flipper hold address", "virtual", ""),
	47: ("Unused legacy lower-left flipper power address", "virtual", ""),
	48: ("Unused legacy lower-left flipper hold address", "virtual", ""),
	49: ("PinMAME built-in ball simulator output", "virtual", ""),
	50: ("PinMAME reserved simulated output", "virtual", ""),
}

VIRTUAL_SOLENOID_GROUP_NOTES = {
	"34-36": (
		"Enumerated but carries no state a consumer can use. core_getSol's 33-36 branch returns the same "
		"synthetic game-on bit for every address in the range when the generation is GEN_SAM, but the two "
		"aggregate paths a consumer actually reads through -- core_getAllSol and core_getAllPhysicSols -- "
		"publish the game-on state at address 33 only and leave 34-36 at zero. No driver-board transistor "
		"exists behind any of them."
	),
	"37-44": (
		"Enumerated by PinMAME's S.A.M. extra-solenoid range but never written for this platform. "
		"core_getAllSol and core_getAllPhysicSols mirror internal solenoid indices 41-48 into public 37-44 "
		"for GEN_ALLS11 | GEN_SAM | GEN_SPA, and sam.c writes nothing to those indices; core_getSol's own "
		"37-44 branch does not even list GEN_SAM, so it returns zero. No physical output exists behind them "
		"and this manual prints no coil beyond #32."
	),
	"45-48": (
		"PinMAME's legacy lower-flipper addresses, dead on this platform. They are computed from "
		"coreGlobals.solenoids2, which sam.c only ever writes as the game-on bit 0x10, and "
		"coreGlobals.hasModulatedFlippers is never set for S.A.M. This game's two flipper coils are the "
		"ordinary numbered solenoids 15 and 16."
	),
	"49-50": (
		"PinMAME's own built-in ball simulator outputs (CORE_FIRSTSIMSOL = 49), answered by sim_getSol. The "
		"retained known-working script implements its own ball handling through cvpmBallStack instances and "
		"never references either address."
	),
}

AUX_SOLENOID_NOTE = (
	"Enumerated because sam.c's INITGAME macro hardcodes hw.custSol = 16 for every Stern S.A.M. game, so "
	"coreGlobals.nSolenoids is always CORE_FIRSTCUSTSOL - 1 + 16 = 66 and LibPinMAME's ChangedSolenoids "
	"contract always covers 51-66. PinMAME drives no auxiliary board on this machine: potcGameData "
	"declares SAM_NO_AUX, so none of sam.c's auxiliary-board write paths (SAM_GAME_AUXSOL8_CSTB, "
	"SAM_GAME_AUXSOL8_DSTB, SAM_GAME_AUXSOL6, SAM_GAME_AUXSOL12, SAM_GAME_METALLICA_MAGNET, SAM_GAME_IJ4) "
	"is enabled and nothing ever writes these sixteen outputs. The manual's Coils Detailed Chart Table stops at "
	"#32; its only further outputs are the optional ticket outputs #33-#35, which are kept as physical service outputs."
)


def _virtual_solenoid(address: int) -> dict[str, Any]:
	label, kind, note = VIRTUAL_SOLENOIDS[address]
	if not note:
		for span, text in VIRTUAL_SOLENOID_GROUP_NOTES.items():
			low, high = (int(part) for part in span.split("-"))
			if low <= address <= high:
				note = text
				break
	return {
		"id": f"solenoid.{address}",
		"label": label,
		"kind": kind,
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}],
		"availability": "used" if address == 33 else "unused",
		"physical": {"notes": note},
		"spatial": not_applicable("virtual", CORE_SOURCE),
		"provenance": provenance(CORE_SOURCE),
	}


def _aux_solenoid(address: int) -> dict[str, Any]:
	return {
		"id": f"solenoid.{address}",
		"label": f"Auxiliary driver output {address - 50} (not used by this game)",
		"kind": "coil",
		"binding": {"group": "pinmame.output.solenoid", "device": address},
		"aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}],
		"availability": "unused",
		"physical": {"notes": AUX_SOLENOID_NOTE},
		"spatial": not_applicable("unused", CORE_SOURCE, MANUAL_SOURCE),
		"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE),
	}


TICKET_TAIL = (
	"The board's schematic (PDF 166) takes the drains of Q1, Q2 and Q3 to J2-3 (WHT), J2-4 (RED) and J2-7 (ORG); the colours the ROM's coil test prints for #33, #34 and #35 are the same three, "
	"which pairs the numbers with the transistors. The harness colour follows the wiring diagram (PDF 165). The retained sweep presses SELECT at this position and records no public "
	"solenoid change. This is a physical service identity: PinMAME publishes nothing for it (public solenoid 33 is the synthetic game-on state), so a consumer has no runtime state for it."
)
# number -> (ID suffix, label, kind, transistor, connector pin, wire, note)
TICKET_OUTPUTS = {
	33: ("ticket-advance", "Ticket Advance (optional ticket dispenser)", "control_signal", "Q1", "J2-P3", "White",
	     "The ROM's coil test lists it as AUX 1: TICKET ADVANCE / BRN / WHT. PDF 165 runs J2-3 through the cabinet terminal strip, where a 1K resistor to 5 V is labelled \"(TIX. ENABLE)\", to the \"Drive Signal (Tix. Enable)\" of a Deltronics DL-1275 or compatible dispenser."),
	34: ("ticket-meter", "Ticket Meter (optional ticket meter)", "coil", "Q2", "J2-P4", "Brown",
	     "The ROM's coil test lists it as AUX 2: TICKET METER / BRN / RED. PDF 165 runs J2-4 to the ticket meter, an electromechanical counter."),
	35: ("ticket-enable", "Ticket Enable (optional ticket dispenser)", "control_signal", "Q3", "J2-P7", "Black-White",
	     "The ROM's coil test lists it as AUX 3: TICKET ENABLE / BRN / ORG. PDF 165 runs J2-7 to the dispenser's \"Switched Ground\"."),
}


def _ticket_output(number: int) -> dict[str, Any]:
	suffix, label, kind, transistor, pin, wire, note = TICKET_OUTPUTS[number]
	return {
		"id": f"output.ticket.{number}.{suffix}",
		"label": label,
		"kind": kind,
		"binding": {"group": "physical.output.ticket", "device": number},
		"aliases": [{"namespace": "manual.service-output", "value": str(number)}, {"namespace": "manual.address", "value": f"#{number}"}],
		"availability": "optional",
		"physical": {"notes": f"Output of the auxiliary driver board in the backbox for optional equipment. {note} {TICKET_TAIL}"},
		"wiring": {"board": "Auxiliary (3X transistor) driver PCB 520-5068-01", "driver_transistor": transistor, "control_connection": pin, "control_wire": wire},
		"roles": ["service.ticket"],
		"spatial": not_applicable("cabinet_or_service", MANUAL_SOURCE),
		"provenance": provenance(MANUAL_SOURCE, RT_COIL),
	}


def solenoid_outputs() -> list[dict[str, Any]]:
	devices = [_solenoid(address) for address in sorted(SOLENOIDS)]
	devices += [_virtual_solenoid(address) for address in sorted(VIRTUAL_SOLENOIDS)]
	devices += [_aux_solenoid(address) for address in range(51, 67)]
	devices += [_ticket_output(number) for number in sorted(TICKET_OUTPUTS)]
	return devices


def _lamp(address: int) -> dict[str, Any]:
	label, bulb, part_number = LAMPS[address]
	row = (address - 1) // 8 + 1
	column = (address - 1) % 8 + 1
	transistor, row_wire, row_connection = LAMP_ROWS[row]
	ic, column_wire, column_connection = LAMP_COLUMNS[column]
	device: dict[str, Any] = {
		"id": f"lamp.{address}",
		"label": label,
		"kind": "lamp",
		"binding": {"group": "pinmame.output.lamp", "device": address},
		"aliases": [
			{"namespace": "pinmame.lamp", "value": str(address)},
			{"namespace": "manual.address", "value": f"LP. #{address}"},
		],
		"availability": "used",
		"provenance": provenance(*(SCRIPT_REFS if address in LAMP_POSITIONS else MANUAL_REFS), RT_LAMP),
	}
	notes = [
		f"Printed lamp-matrix row {row} (ground transistor {transistor}), column {column} ({ic}). "
		f"Printed bulb type: {bulb}.",
		"S.A.M. publishes its lamp matrix row-major, so the public address is (row - 1) * 8 + column: "
		"rows 1-8 carry public 1-64 through the eight main strobe lines and rows 9 and 10 carry public "
		"65-80 through the Aux Lamp strobe's two data bits. This is the opposite axis order from the "
		"Whitestar switch matrix and had to be re-derived from this manual's own printed grid; sam.c's own "
		"per-game potc block confirms it independently by naming lamps 24, 32, 40, 48, 56, 64 and 72 as the "
		"H, E, A, R, T and two Heart Chest LEDs of board 520-5258-00, which is column 8 of rows 3 to 9.",
	]
	physical: dict[str, Any] = {"part_number": part_number}
	quantity = LAMP_QUANTITIES.get(address)
	if quantity:
		physical["quantity"] = quantity
	if address in CABINET_LAMPS:
		physical["location"] = "cabinet button"
		notes.append(
			"A cabinet button lamp: it is not drawn anywhere on the Lamp Locations playfield plan, and the "
			"retained table's AllLamps collection contains no object for it."
		)
		device["spatial"] = not_applicable("cabinet_or_service", MANUAL_SOURCE)
		device["roles"] = ["cabinet.start" if address == 1 else "cabinet.tournament"]
	elif address in BACK_PANEL_LAMPS:
		physical["location"] = "back panel"
		notes.append(
			"On the back panel behind the playfield, not an insert. Printed page 91 (Back Panel Assembly) lists it "
			"among ITEM 3 (seven #44 Red sockets labelled LP. 33 to LP. 39) or ITEM 4 (three #44 Green "
			"sockets labelled LAMP 78 to LAMP 80), and the Lamp Locations page counts them in its own note: 'THERE ARE "
			"10 LAMPS (7 RED / 3 GREEN) LOCATED ON THE BACK PANEL.'"
		)
	else:
		if address in (24, 32, 40, 48, 56, 64, 72):
			notes.append(
				"An LED on board 520-5258-00, the Heart Chest LED PCB, rather than a socketed bulb. Pinned "
				"sam.c's potc block names this exact address on that exact board."
			)
		if address in (64, 72):
			notes.append(
				"The matrix cell prints the label with the suffix (double-dot) and pinned sam.c's own comment "
				"for both addresses reads 'Heart Chest double LED', so the LED package on the PCB shows two "
				"dots. Neither the matrix nor any parts page prints a bulb quantity for either address, so "
				"none is asserted and the single position on the PCB carries one placement."
			)
		if quantity:
			notes.append(
				f"The matrix cell prints a quantity of {quantity} bulbs on this one address, so it carries "
				f"{quantity} placements."
			)
		if address == 77:
			notes.append(
				"The matrix cell prints the bulb type #555 Clear but the part number 165-5053-05-HF, which "
				"is the #44 Blue part used by lamps 67, 68, 75 and 76 on the same page. Both are transcribed "
				"verbatim in the excerpt; the disagreement is about a bulb type, not an address, and is not "
				"resolved here."
			)
		if not measured_elsewhere("lamp", address):
			device["spatial"] = located(f"lamp.{address}", "emitter", LAMP_POSITIONS[address], *GEOMETRY_REFS)
	physical["notes"] = " ".join(notes)
	device["physical"] = physical
	device["wiring"] = {
		"board": "S.A.M. I/O Power Driver board",
		"driver_transistor": transistor,
		"drive_wire": column_wire,
		"drive_connection": column_connection,
		"return_component": ic,
		"return_wire": row_wire,
		"return_connection": row_connection,
		"nominal_voltage_v": 18.0,
		"voltage_type": "dc",
	}
	return device


def lamp_outputs() -> list[dict[str, Any]]:
	return [_lamp(address) for address in sorted(LAMPS)]


def gi_outputs() -> list[dict[str, Any]]:
	return [
		{
			"id": "gi.0",
			"label": "General Illumination Relay",
			"kind": "gi",
			"binding": {"group": "pinmame.output.gi", "device": 0},
			"aliases": [{"namespace": "pinmame.gi", "value": "0"}],
			"availability": "used",
			"physical": {
				"quantity": 55,
				"location": "Playfield, right ramp and back panel; two more bulbs in the coin door",
				"notes": (
					"Stern S.A.M. has exactly one general-illumination channel: sam.c sets coreGlobals.nGI = 1 "
					"and drives coreGlobals.gi[0] from bit 0 of the latch at I/O address 0x0240002B with its "
					"own comment 'Bit 0 drives GI relay'. The relay, RLY1 on the I/O power driver board, feeds four fused circuits "
					"of 5.7 V AC (PDF 123), so all of them switch together. "
					"Circuit 1 (F1, J15-P6 BRN-WHT to J15-P1 WHT-BRN): 11 bulbs at the playfield's upper left and the 2 ship spot lights, emitters 1-13. "
					"Circuit 2 (F2, J15-P7 YELLOW to J15-P2 WHT-YEL): 12 bulbs at the right and the chest's spot light, emitters 14-26. "
					"Circuit 3 (F3, J15-P8 GREEN to J15-P3 WHT-GRN): 10 bulbs on the back panel, emitters 27-36, the 3 LED modules of the right ramp, emitters 37-39, and the coin door's "
					"bulbs, two on US doors and three on European ones, which are counted, not placed. "
					"Circuit 4 (F4, J15-P9 VIOLET to J15-P4 WHT-VIO): 16 bulbs at the middle left and the lower playfield, emitters 40-55. "
					"The bulbs are #44; the page says that those above the playfield are #555, and the ramp's are LED modules 112-5026-00 (PDF 112-113)."
				)
			},
			"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE, VPX_SCRIPT_SOURCE),
		}
	]


def displays() -> list[dict[str, Any]]:
	return [
		{
			"id": "display.dmd",
			"label": "128x32 Dot Matrix Display",
			"kind": "dmd",
			"controller_index": 0,
			"width": 128,
			"height": 32,
			"spatial": not_applicable("cabinet_or_service", CORE_SOURCE, MANUAL_SOURCE),
			"provenance": provenance(CORE_SOURCE, MANUAL_SOURCE),
		}
	]

# --- Mechanisms, relationships and conflicts -----------------------------------------------------


def _switches(*addresses: int) -> list[str]:
	return [f"switch.{'flipper' if address > 80 else 'matrix'}-{address}" for address in addresses]


def _coils(*addresses: int) -> list[str]:
	return [f"solenoid.{address}" for address in addresses]


def _mechanism(identifier: str, label: str, kind: str, coils: tuple[int, ...], switches: tuple[int, ...], behavior: str, *sources: str, positions: list[dict[str, Any]] | None = None, assembly: str = "") -> dict[str, Any]:
	item: dict[str, Any] = {
		"id": identifier, "label": label, "kind": kind, "actuators": _coils(*coils), "sensors": _switches(*switches), "behavior": behavior,
		"provenance": provenance(MANUAL_SOURCE, CORE_SOURCE, *sources),
	}
	if positions:
		item["positions"] = positions
	if assembly:
		item["assembly_part_number"] = assembly
	return item


def mechanisms() -> list[dict[str, Any]]:
	optional = _mechanism(
		"mech.optional-devices", "Optional coin meter, ticket dispenser and ticket meter", "other", (24,), (),
		"Coil Q24 (5 V) is wired to an optional coin meter in the coin door (PDF 165); in the retained gameplay probe the ROM pulses it once per coin. The optional ticket dispenser and ticket "
		"meter hang on the auxiliary driver board 520-5068-01 in the backbox: #33 is the dispenser's drive signal, #35 its switched ground and #34 the ticket meter, and the dispenser reports "
		"the notch between two tickets on dedicated switch D-19. PinMAME publishes no state for these three outputs. The game's knocker is a sound; no knocker coil is fitted (PDF 43).",
		RT_COIL, RT_PLAY,
	)
	optional["actuators"] += [f"output.ticket.{number}.{item[0]}" for number, item in sorted(TICKET_OUTPUTS.items())]
	optional["sensors"] = ["switch.service-d19"]
	return [
		_mechanism(
			"mech.ball-trough", "Four-Ball Trough", "kicker", (1,), (18, 19, 20, 21, 22),
			"A trough below the apron holds the game's four balls in a row that slopes down to the right (PDF 91). The three upper balls rest on roller micro switches 18, 19 and 20. The lowest ball "
			"rests in the up-kicker, where the opto pair 21 sees it; the opto pair 22 above it sees a second ball that is stacked there. Coil 1 lifts the lowest ball into the shooter lane, "
			"and the others roll down one place, so that 18 opens. With all four balls home 18, 19, 20 and 21 are closed and 22 is open. The ball works the switches, never the coil. In the switch "
			"test the ROM pulses coil 1 twice while 22 is held closed, as it does to clear a jam. The retained script models the trough as one ball stack and pulses 22 as each ball leaves.",
			VPX_SCRIPT_SOURCE, RT_PLAY, *SWITCH_TEST_SOURCES.values(), assembly="500-6318-14-ND",
			positions=[
				{"id": "trough.ball-4", "label": "Trough #4 (left, furthest from the kicker)", "sensors": ["switch.matrix-18"]},
				{"id": "trough.ball-3", "label": "Trough #3", "sensors": ["switch.matrix-19"]},
				{"id": "trough.ball-2", "label": "Trough #2", "sensors": ["switch.matrix-20"]},
				{"id": "trough.ball-1", "label": "Trough #1 (right, in the up-kicker)", "sensors": ["switch.matrix-21"]},
				{"id": "trough.jam", "label": "Trough Jam (a ball stacked above the up-kicker's)", "sensors": ["switch.matrix-22"]},
			],
		),
		_mechanism(
			"mech.auto-launch", "Auto Launch", "kicker", (2,), (23,),
			"Coil 2 (23-800) strikes the ball that waits on shooter-lane switch 23 and shoots it into play; the player can also plunge it by hand. The ball resting in the lane closes the switch, "
			"and the shot opens it.",
			VPX_SCRIPT_SOURCE,
		),
		_mechanism(
			"mech.top-center-vuk", "Top Center Vertical Up-Kicker", "kicker", (3,), (9,),
			"A hole at the rear centre of the playfield. A ball in it closes switch 9, and coil 3 (26-1200) kicks it up into the tube of a wire ramp (PDF 114). In the retained gameplay probe the ROM "
			"fires the coil about 1.5 s after the switch closes and tries again about 1.7 s later while it stays closed.",
			VPX_SCRIPT_SOURCE, RT_PLAY,
		),
		_mechanism(
			"mech.pop-bumper-eject", "Pop Bumper Eject Hole", "kicker", (18,), (56,),
			"An eject hole beside the pop bumpers: \"Ball is stopped in the Eject Hole and kicked out into the three Bumpers\" (PDF 99). The ball closes switch 56; in the retained gameplay probe the "
			"ROM fires coil 18 (26-1200) about 2.4 s later.",
			VPX_SCRIPT_SOURCE, RT_PLAY, assembly="500-6511-01-ND",
		),
		_mechanism(
			"mech.treasure-chest", "Treasure Chest", "toy", (4, 19, 20), (3, 6),
			"A chest on the right side of the playfield with a hinged lid. The opto pair 3 in its front plastic counts the balls that hit it. A ball can also come to rest under it, where it closes "
			"micro switch 6 and is stopped by an up/down post: \"Ball can be stopped (locked) under ('in') the Treasure Chest awaiting Display Effects\" (PDF 98). A spring below the plunger's "
			"retaining ring holds that post up; coil 19 pulls it down and lets the ball roll out, and the retained script drops its post wall the same way. Coil 4 pulls the lid open through a "
			"link, and the lid falls shut when the coil goes off (PDF 100-101). In the retained gameplay probe, after five hits on 3, the ROM opened the lid about 0.8 s after 6 closed and held "
			"it for about 5 s, and it pulled the post down about 1 s after 6 opened. Coil 20 is the chest's flash lamp, and the seven HEART LEDs (lamps 24, 32, 40, 48, 56, 64 and 72) sit on a "
			"board in the chest behind a light pipe. At rest the lid is shut and the post is up.",
			VPX_SCRIPT_SOURCE, RT_PLAY, assembly="500-7003-00",
			positions=[
				{"id": "chest.closed", "label": "Lid closed (coil 4 off)", "sensors": []},
				{"id": "chest.open", "label": "Lid open (coil 4 on)", "sensors": []},
				{"id": "chest.locked", "label": "Ball held under the chest", "sensors": ["switch.matrix-6"]},
			],
		),
		_mechanism(
			"mech.plunder-disc", "Plunder Spinning Disc", "rotary", (6, 23), (4, 11, 42, 43, 44, 45, 46, 47),
			"A motor-driven disc at the rear left, at the end of the left ramp, with six stand-up targets 42-47 around it (PDF 108). Coil 6 is its 12 V motor and runs it for as long as the output is "
			"on. No switch reports the disc's angle. The ball enters through the opto pair 11 and leaves through the opto pair 4. Post 23 keeps it in: \"the Up/Down Post is energized to prevent the "
			"ball from exiting for a predetermined time period then drops back down to allow the ball to exit\" (PDF 109). In the retained gameplay probe the ROM starts the motor when the left "
			"ramp's gate 10 is passed, raises the post the moment 11 is crossed, holds it for about 3.3 s and pulses the motor meanwhile. At rest the disc stands still and the post is down.",
			VPX_SCRIPT_SOURCE, RT_PLAY,
		),
		_mechanism(
			"mech.black-pearl-ship", "Sinking Ship", "motorized", (5, 21, 27, 28, 29, 32), (61, 62, 63),
			"A model ship at the rear left that a 24 V, 12 RPM gear motor under the playfield lowers into a hole and raises again through a linkage and a clutch (PDF 103-106). Coil 21 runs the motor and "
			"relay 27 sets the direction: on, the ship sinks; off, it rises. The manual's ship test says that the relay is on in both directions, but the ROM's own ship test drives it "
			"only for sinking, twice in the retained run, and the retained script reads it the same way. Micro switch 63 is closed while the ship is up (home) and 62 while it is fully sunk; "
			"between them neither is closed. The ROM stops the motor when the switch of the end it runs to closes. "
			"The two masts fold. Coil 5 in the hull raises the sails, which a latch then holds up, and the small coil 28 releases the latch so that they drop. To sink the ship the ROM fires 5 together "
			"with the motor, which takes the load off the latch, fires 28 while 5 is still on and lets it go after 5, so the sails fold while the ship goes down. Once the ship is home "
			"again and 63 closes, the ROM fires 5 to raise the sails. A ship that sinks with its sails up gets stuck, and the clutch keeps the motor from burning out (PDF 41). "
			"At power-up the ROM runs the motor upwards until 63 closes and then raises the sails. When the ship is sunk a spring post, which is no output, rises in the hole so that the shot at the "
			"Kraken counts (PDF 103). The opto pair 61 sees a ball in the lane under the ship. Post 29 rises in that lane past the gate and stops the ball (PDF 97); its spring brings it down again. "
			"Lamp output 32 flashes at the ship.",
			VPX_SCRIPT_SOURCE, RT_SHIP, RT_PLAY,
			positions=[
				{"id": "ship.home", "label": "Home (up, sails raised)", "sensors": ["switch.matrix-63"], "description": "Rest position. The ROM raises the sails here with coil 5."},
				{"id": "ship.travelling", "label": "Travelling between the ends", "sensors": [], "description": "Neither limit switch is closed. Relay 27 is on while the ship sinks and off while it rises."},
				{"id": "ship.fully-sunk", "label": "Fully sunk (down, sails folded)", "sensors": ["switch.matrix-62"], "description": "The lower end of the travel."},
			],
		),
		_mechanism(
			"mech.flippers", "Two Flippers", "other", (15, 16), (81, 82, 83, 84),
			"Two flippers with one coil each (23-1100). The CPU reads the cabinet buttons 84 (left) and 82 (right) and drives coils 15 and 16 itself; in the retained gameplay probe each coil is on for "
			"as long as its button is held. The end-of-stroke switches 83 and 81 are normally closed and open about 1/16 in. when the flipper is energized (PDF 127). PinMAME derives their public "
			"state from the buttons.",
			VPX_SCRIPT_SOURCE, RT_PLAY,
		),
		_mechanism(
			"mech.pop-bumpers", "Three Pop Bumpers", "other", (9, 10, 11), (30, 31, 32),
			"Three pop bumpers at the rear right: coil 9 with switch 30 at the left, 10 with 31 at the right, and 11 with 32 at the bottom, nearest the player (PDF 11 and 95). In the retained gameplay "
			"probe the ROM fires each coil the moment its switch closes. The retained script pulses 30 from the bottom bumper, 31 from the left and 32 from the right one, "
			"a defect of the table; the ROM's names and three pages of the manual agree on the factory order. Lamp 27 lights an LED module in each cap.",
			VPX_SCRIPT_SOURCE, RT_SWITCH, RT_COIL, RT_PLAY,
		),
		_mechanism(
			"mech.slingshots", "Slingshots", "other", (25, 26), (26, 27),
			"Left slingshot: coil 25 with switch 26; right slingshot: coil 26 with switch 27. Each has two blade switches behind the rubber, wired as one, with a diode on one of them (PDF 94). In the "
			"retained gameplay probe the ROM fires each coil the moment its switch closes.",
			VPX_SCRIPT_SOURCE, RT_PLAY, assembly="500-5849-00-ND",
		),
		_mechanism(
			"mech.ramps", "Left Ramp, Jack Scoop and Right Ramp", "other", (), (10, 12, 13, 14, 57, 60),
			"The left ramp starts with gate switch 10 and ends at the spinning disc; a one-way gate keeps the ball from rolling back (PDF 110). The Jack scoop turns the ball around and sends it over "
			"the right wire ramp, where it passes switch 57 (PDF 111). The right plastic ramp carries the three top lanes with switches 12, 13 and 14 and, in its "
			"middle, the skill-shot hole marked PARLAY, below which the opto pair 60 sees the ball (PDF 112-113 and 117).",
			RT_SWITCH,
		),
		optional,
	]


def relationships() -> list[dict[str, Any]]:
	return [
		{
			"id": "rel.ship-motor-direction-relay",
			"kind": "relay_gated",
			"source": "solenoid.27",
			"destination": "solenoid.21",
			"provenance": provenance(*SCRIPT_REFS, RT_SHIP),
		}
	]


def conflicts() -> list[dict[str, Any]]:
	return [
		{
			"id": "conflict.coin-door-adjust-button-order",
			"path": "inputs[binding.device=-2,-1]",
			"description": (
				"Pinned sam.c disagrees with itself about which of the two red coin-door adjustment buttons "
				"lands on public switch -2 and which on -1. Its descriptive comment block over "
				"dedswitch_upper_r reads 'D21 - DED #22 - Plus (Coin Door)' then 'D22 - DED #23 - Minus', "
				"while its own keyboard input-port table SAM_COMPORTS assigns 'Minus' to the port bit that "
				"CORE_SETKEYSW shifts into switch-column-0 bit 5 (public -2) and 'Plus' to the bit that "
				"becomes bit 6 (public -1). This manual's own dedicated-switch block agrees with the "
				"input-port table: D-22 is MINUS (< / - RED BUTTON), part 180-5192-02, and D-23 is PLUS "
				"(+ / > RED BUTTON), same part. Two sources against one resolve it in favour of Minus at -2 "
				"and Plus at -1, which is what this record uses. It is recorded as a first-class conflict for "
				"provenance completeness in the same spirit as the naming defect already recorded for "
				"Williams Bram Stoker's Dracula, even though both addresses are coin-door service buttons "
				"and neither can affect an authored playfield device. "
				"Resolution path: an upstream correction to sam.c so its descriptive dedswitch_upper_r "
				"comment block agrees with its own SAM_COMPORTS assignment, which any contributor can open "
				"as a pull request against vpinball/pinmame and a maintainer can merge; no physical "
				"evidence is outstanding, because this machine's own dedicated-switch block already "
				"settles which red button is which."
			),
			"status": "ignored",
			"rationale": (
				"A naming defect in PinMAME source that higher-authority sources already settle, not a conflict "
				"(runbook, What is not a conflict): sam.c's own SAM_COMPORTS input-port table and this machine's "
				"printed dedicated-switch block both put Minus at public -2 and Plus at public -1, so only a "
				"descriptive source comment disagrees and nothing a recreation consumes is in doubt. Both device "
				"notes state it."
			),
			"source_refs": [CORE_SOURCE, MANUAL_SOURCE],
		},
	]


def drivers() -> list[dict[str, Any]]:
	catalog = load_json(ROOT / "catalog/pinmame.json")
	by_id = {record["id"]: record for record in catalog["drivers"]}
	items: list[dict[str, Any]] = []
	for driver_id in DRIVER_IDS:
		record = by_id[driver_id]
		item = {key: record[key] for key in ("id", "description", "year", "manufacturer", "flags")}
		if record.get("clone_of"):
			item["clone_of"] = record["clone_of"]
		compatibility, notes = DRIVER_COMPATIBILITY[driver_id]
		item["physical_compatibility"] = compatibility
		item["variant_notes"] = notes
		items.append(item)
	return items

# --- Definition ----------------------------------------------------------------------------------

def build(measured: dict[str, Any] | None = None) -> dict[str, Any]:
	definition = {
		"format": "pinmame-machine-definition",
		"schema_version": 2,
		"machine": {
			"id": MACHINE_ID,
			"name": "Pirates of the Caribbean",
			"manufacturer": "Stern",
			"year": 2006,
			"kind": "physical_pinball",
			"ipdb_id": 5163,
			"opdb_id": "GR7ZX-MQ23b",
			"playfield": {"width": PLAYFIELD_WIDTH, "height": PLAYFIELD_HEIGHT, "units": "vpx"},
		},
		"coverage": {
			"status": "partial",
			"missing": ["spatial_placement"],
			"dimensions": {
				name: "observed" if name == "spatial_placement" else "validated"
				for name in (
					"address_enumeration", "catalog_identity", "mechanisms", "physical_wiring", "recreation_knowledge", "semantic_naming", "spatial_placement", "variant_coverage",
				)
			},
		},
		"controller": {
			"platform": "pinmame.sam",
			"hardware_generation": "0x100000000000",
			"inversion_applied_by_emulator": True,
		},
		"drivers": drivers(),
		"inputs": input_devices(),
		"outputs": solenoid_outputs() + lamp_outputs() + gi_outputs(),
		"displays": displays(),
		"mechanisms": mechanisms(),
		"relationships": relationships(),
		"sources": source_records(),
		"knowledge": {"path": KNOWLEDGE_PATH, "status": "complete"},
		"conflicts": conflicts(),
	}
	register.apply(definition, measured or register.measure(table_objects()))
	drawing_callouts.apply_to_definition(definition, load_json(CALLOUT_PATH), CALLOUT_SOURCE)
	register.share(definition)
	identifiers = [device["id"] for device in definition["inputs"] + definition["outputs"]]
	duplicates = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
	if duplicates:
		raise RuntimeError(f"Pirates of the Caribbean device identifiers are not unique: {duplicates}")
	placement_ids: list[str] = []
	for device in definition["inputs"] + definition["outputs"]:
		spatial = device.get("spatial")
		if spatial and spatial["status"] != "not_applicable":
			placement_ids += [placement["id"] for placement in spatial["placements"]]
	placement_duplicates = sorted({item for item in placement_ids if placement_ids.count(item) > 1})
	if placement_duplicates:
		raise RuntimeError(f"Pirates of the Caribbean placement identifiers are not unique: {placement_duplicates}")
	return definition


def build_spatial_report(definition: dict[str, Any], measured: dict[str, Any]) -> dict[str, Any]:
	"""The spatial audit: every count, every check and what rests on what."""
	devices = [*definition["inputs"], *definition["outputs"], *definition["displays"]]
	placed = [device for device in devices if (device.get("spatial") or {}).get("placements")]
	placements = [place for device in placed for place in device["spatial"]["placements"]]
	seed = load_json(CALLOUT_PATH)
	callouts = drawing_callouts.summary(seed, drawing_callouts.evaluate(seed, drawing_callouts.placements_of(definition), seed["limit"]), CALLOUT_PATH.relative_to(ROOT).as_posix(), _file_sha256(CALLOUT_PATH))
	kept_back = register.held(measured["figures"])
	numbers = {name: number for number, name in register.GI.items()}
	return {
		"format": "pinmame-spatial-blockers",
		"version": 1,
		"machine_id": definition["machine"]["id"],
		"coordinate_convention": {
			"space": "playfield",
			"source_bounds": {"left": 0.0, "top": 0.0, "right": PLAYFIELD_WIDTH, "bottom": PLAYFIELD_HEIGHT},
			"x": f"x/{PLAYFIELD_WIDTH}; 0=left, 1=right",
			"y": f"y/{PLAYFIELD_HEIGHT}; 0=rear/backglass, 1=apron/player",
		},
		"source_hashes": {
			"embedded_script_sha256": SCRIPT_SHA256,
			"manual_sha256": MANUAL_SHA256,
			"table_sha256": TABLE_SHA256,
			"extraction_manifest_sha256": EXTRACTION_MANIFEST_SHA256,
			"geometry_dump_sha256": VPX_GEOMETRY_SHA256,
			"callout_seed_sha256": _file_sha256(CALLOUT_PATH),
		},
		"placed_device_count": len(placed),
		"placement_count": len(placements),
		"validated_placement_count": sum(place["provenance"]["status"] == "validated" for place in placements),
		"not_applicable_device_count": sum((device.get("spatial") or {}).get("status") == "not_applicable" for device in devices),
		"drawing_callout_check": callouts,
		"register": register.report(measured),
		"projections": {
			"trough switches (18-20) and up-kicker (coil 1, switches 21 and 22)": "The centre of the ball that rests at the switch, on the line of the trough's slot in the board. Both opto beams of the up-kicker watch the same ball's place, one above the other.",
			"autoplunger (coil 2)": "Shooter-lane switch 23, where the ball it strikes rests.",
			"flipper end-of-stroke switches (81, 83)": "The flipper's shaft; the contacts sit on the flipper assembly below the board.",
			"ship motor and limit switches (coil 21, switches 62 and 63)": "The middle of the motor frame below the ship; no single point on the frame is claimed for any of the three.",
			"sails (coils 5 and 28)": "The ship's outline, whose middle stands for the two coils in the hull.",
			"chest lid (coil 4)": "The lid's hinge edge, which the coil moves from below.",
			"slingshots (25, 26), bumpers (9-11), flippers (15, 16), eject hole (18)": "The part the coil moves or clears, not the coil body.",
			"back panel (lamps 33-39 and 78-80, G.I. emitters 27-36, one bulb each of flash lamps 22 and 30)": "The position along the panel, at the rear edge (y = 0).",
			"raised G.I. lamps (emitters 12, 13, 26, 37, 38 and 39)": "The lamp above the playfield, seen from straight above.",
		},
		"disclosures": [
			"The drawings are pages of one manual and count as one source, so none of them checks another.",
			"Six G.I. lamps stand above the playfield, where no drawing or bare board shows their place. Photographs of two machines, each with its own cameras, place the part that holds each of them: a hood's front screw, the rear screw "
			"of the ramp's island, or the plate at a reflector's neck. register.lamp_offsets gives the way from there to the lamp and how far the lamp can stand from that place, with its basis.",
			"Two measures of the cameras' uncertainty are given, and a place counts as validated only on the stricter one. On the less strict one, mixed, all six agree between the two machines within the limit. On the stricter one, worst, the rear island screw behind "
			"the ramp's third lamp (emitter 39) and the plate of the chest's spot light (emitter 26) differ by 0.026, just beyond the limit of 0.025, and for the chest's spot light the cameras' uncertainty on one machine and the lamp's play add up to 0.0251. These two placements therefore stay observed.",
			"The ramp's third lamp (emitter 39) lies under an opaque decal and shows on no photograph. Its place comes from the screw that holds its socket and from the manual's drawing of the socket.",
			"The three reflectors can be turned on their brackets. Their plates stand 0.005 to 0.008 apart on the two photographed machines. Two independent readers read the rim of the chest's reflector (26) on both machines, but could not make out "
			"the rims of the ship's two (12 and 13), except for one uncertain read. Their direction is a single reading made with the plates' places known, so these two placements stay observed.",
			"The back panel stands upright at the rear edge, so its lamps differ in height rather than in y. Their x is measured on the G.I. page's drawing, and photographs of one machine put every one of them within 0.02 along the panel; "
			"register.panel gives both positions and the difference for each.",
			"The three upper trough switches rest on the size of a ball, the slot in the board and the manual's side view of the trough; no photograph shows them.",
			"The relay board of the ship motor (27) is measured on the drawing of the underside; one photograph of an underside confirms it.",
			"The coin door's G.I. bulbs are counted, not placed.",
		],
		"excluded_objects": list(EXCLUDED_LAMP_OBJECTS),
		"unresolved_geometry": [
			{"placements": [f"gi.0.emitter.{numbers[name]}" for name in sorted(names, key=numbers.get)], "reason": reason, "resolution_path": path}
			for reason, path in (
				(kept_back.get("spot-ship-left"), "Find photographs of two machines without the right ramp over the ship's spot lights, or taken from their open side, on which two readers can read the reflectors' rims, and place the lamps from them."),
				(kept_back.get("spot-chest"), "Add photographs of a third machine that show the chest's reflector and the rear screw of the ramp's island among enough printed features, or measure both parts on a machine."),
			)
			if (names := [name for name in kept_back if kept_back[name] == reason])
		],
		"promotion_decision": (
			"Partial: four of the 55 G.I. lamps stay observed, the ship's two spot lights (emitters 12 and 13), the chest's spot light (26) and the LED of the ramp's island (39). Every other used or optional device has a placement that a second "
			"source confirms, or a disclosed projection onto such a part, or a controlled not-applicable record. The ROM's service tests name every switch, coil and "
			"lamp and settle the bumpers' order; the drilled board and the coil location drawing settle where the bulbs of flash lamps 22 and 30 sit. No conflict is open."
		),
	}


def render_spatial_report(report: dict[str, Any]) -> str:
	figures = report["register"]
	stability = figures["stability"]

	def table(header: tuple[str, ...], rows: list[tuple[Any, ...]]) -> list[str]:
		return ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |", *("| " + " | ".join(str(cell) for cell in row) + " |" for row in rows), ""]

	callouts = report["drawing_callout_check"]
	lines = [
		"# Pirates of the Caribbean (Stern, 2006) spatial review",
		"",
		f"{report['promotion_decision']}",
		"",
		f"- Placed devices: {report['placed_device_count']}, placements: {report['placement_count']}, validated: {report['validated_placement_count']}",
		f"- Devices with a controlled not-applicable record: {report['not_applicable_device_count']}",
		f"- Coordinates: x/{PLAYFIELD_WIDTH} and y/{PLAYFIELD_HEIGHT} of the retained table (SHA-256 `{TABLE_SHA256}`)",
		f"- Table objects confirmed by the manual's location drawings: {callouts['validated']} of {callouts['checked']} (`{callouts['seed']}`)",
		f"- Measured places: `{figures['seed']}` and `{figures['camera_seed']}`, checked by `tools/pirates_of_the_caribbean_register.py`",
		"",
		"## What the places stand for",
		"",
		*(f"- {name}: {text}" for name, text in report["projections"].items()),
		"",
		"## Disclosures",
		"",
		*(f"- {text}" for text in report["disclosures"]),
		"",
		"## Unresolved geometry",
		"",
		*(f"- {', '.join(f'`{name}`' for name in item['placements'])}: {item['reason']}. Resolution path: {item['resolution_path']}" for item in report["unresolved_geometry"]),
		"",
		"The holders of these lamps on the two machines, and both tests:",
		"",
		*table(
			("Emitter", "Holder", "First machine", "Second machine", "Apart", "Stricter test, one machine / between machines", "Less strict test"),
			[
				(number, held["holder"], *(f"x {place['x']:.3f}, y {place['y']:.3f} ({place['photographs']} photographs)" for place in held["holder_places"]), f"{held['holders_apart']:.3f}",
				 *(f"{held[key]['one_machine']:.4f} / {held[key]['between_machines']:.3f}" for key in ("stricter", "less_strict")))
				for number, name in figures["emitters"].items() if (held := figures["held_lamps"].get(name))
			],
		),
		"## Lamps above the playfield",
		"",
		"Distances are in shares of the playfield's width and length. The limit is "
		f"{figures['limit']}. \"Apart\" compares the holding part's place on the two machines; \"own\" is the cameras' uncertainty on one machine plus the lamp's play around its place.",
		"",
		*table(
			("Emitter", "Lamp", "Way from the holder", "Lamp's play", "Own, strict / less strict", "Apart, strict / less strict"),
			[
				(number, name, f"{lamp['dx']:+.3f}, {lamp['dy']:+.3f}", f"{lamp['allowance']:.3f}",
				 " / ".join(f"{stability[name][key] + lamp['allowance']:.3f}" for key in ("worst", "mixed")), " / ".join(f"{stability[name + '-2'][key]:.3f}" for key in ("apart_worst", "apart_mixed")))
				for number, name in figures["emitters"].items() if (lamp := figures["lamp_offsets"].get(name))
			],
		),
		*(f"- {name}: {lamp['basis']}." for name, lamp in figures["lamp_offsets"].items()),
		"",
		"## Back panel",
		"",
		*table(("Part", "x on the drawing", "x on photographs", "Difference"), [(name, f"{item['x']:.3f}", f"{item['photographs_x']:.3f}", f"{item['difference']:.3f}") for name, item in figures["panel"].items()]),
		"## Table objects that were left out",
		"",
		*(f"- {text}" for text in report["excluded_objects"]),
		"",
	]
	return "\n".join(lines)


def generate(root: Path = ROOT) -> Path:
	measured = register.measure(table_objects())
	definition = build(measured)
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	report = build_spatial_report(definition, measured)
	write_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT), report)
	write_text(root / SPATIAL_REPORT_MARKDOWN_PATH.relative_to(ROOT), render_spatial_report(report))
	return root / DEFINITION_PATH.relative_to(ROOT)


def check(root: Path = ROOT) -> None:
	register.verify_external(ROOT)
	drawing_callouts.verify_retained(load_json(CALLOUT_PATH), ROOT, *(Path(value) if (value := os.environ.get(name)) else None for name in ("PINMAME_MANUALS_ROOT", "PINMAME_REVIEW_ARTIFACTS_ROOT")))
	if (root / STALE_AUTHOR_READY_PATH.relative_to(ROOT)).exists():
		raise RuntimeError(f"a stale author-ready Pirates of the Caribbean definition is present: {STALE_AUTHOR_READY_PATH}")
	measured = register.measure(table_objects())
	definition = build(measured)
	report = build_spatial_report(definition, measured)
	for path, expected in (
		(DEFINITION_PATH, canonical_bytes(definition)), (SEED_PATH, canonical_bytes(definition)), (SPATIAL_REPORT_PATH, canonical_bytes(report)),
		(SPATIAL_REPORT_MARKDOWN_PATH, render_spatial_report(report).encode("utf-8")),
	):
		actual = root / path.relative_to(ROOT)
		if not actual.is_file() or actual.read_bytes() != expected:
			raise RuntimeError(f"Pirates of the Caribbean artifact is missing or drifted from its deterministic curator: {actual}")
	print("Pirates of the Caribbean definition, seed, and spatial audit match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator, the canonical definition, and the pinned seed")
	mode.add_argument("--regenerate", action="store_true", help="Write the canonical definition and pinned seed")
	mode.add_argument("--write-extraction-manifest", action="store_true", help="Write the retained full-file VPX extraction manifest")
	mode.add_argument("--verify-extraction", action="store_true", help="Verify the retained extraction against its pinned manifest identity")
	args = parser.parse_args()
	if args.write_extraction_manifest:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		print(f"Pirates of the Caribbean extraction manifest written: {write_extraction_manifest(source_root)}")
	elif args.verify_extraction:
		source_root = configured_vpx_sources_root(required=True)
		assert source_root is not None
		verify_extraction_manifest(source_root)
		print("Pirates of the Caribbean retained extraction matches its pinned manifest identity.")
	elif args.check:
		check(ROOT)
	elif args.regenerate:
		print(f"Wrote {generate(ROOT)}")
	else:
		raise RuntimeError("No curator mode was selected")


if __name__ == "__main__":
	main()

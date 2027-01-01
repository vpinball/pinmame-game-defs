"""Curate the physical Data East Lethal Weapon 3 (1992) machine definition.

Side-effect free and deterministic. The transcribed manual tables and the ROM inventory parsed
from pinned PinMAME are embedded as literals below, and the measured positions come from the pinned
seeds of ``lethal_weapon_3_spatial``, so ``--regenerate`` reproduces the canonical artifacts byte-for-byte
without reading any external evidence root. ``--check`` refuses drift.

The definition, the spatial report and the knowledge note are all generated here from the same
objects, so prose cannot outlive the data behind it. The comparison folds CRLF to LF first, so a
checkout Git rewrote under ``core.autocrlf=true`` still passes while every other byte difference
still fails; see ``_comparable``.

This file is the maintained curator. Edit it and use ``--regenerate`` to refresh the canonical
artifacts; use ``--check`` to refuse drift.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
from pathlib import Path

import lethal_weapon_3_spatial as spatial_evidence
from pinmame_game_defs.jsonio import load_json, write_json
from pinmame_flipper_column import (
    VPM_CORE_SHA256,
    VPM_DE_LIBRARY_SOURCE,
    VPM_DE_LIBRARY_URI,
    VPM_DE_SHA256,
    flipper_column_inputs,
    flipper_column_relationships,
    vpm_staged_flipper_notes,
)

ROOT = Path(__file__).resolve().parents[1]
DEFINITION_PATH = ROOT / "machines/partial/data-east/lethal-weapon-3-1992.json"
SEED_PATH = ROOT / "tools/seeds/data-east/lethal-weapon-3-1992.json"
SPATIAL_REPORT_PATH = ROOT / "reports/spatial/data-east/lethal-weapon-3-1992.json"
KNOWLEDGE_PATH = ROOT / "knowledge/data-east/lethal-weapon-3-1992.md"

TRANSCRIPTION = json.loads("{\n  \"addendum\": {\n    \"dated\": \"1992-07-02\",\n    \"display_correction\": {\n      \"affects\": \"manual printed page 23\",\n      \"printed\": \"The display is made up of 32 X 128 Dots not 32 X 64 Dots.\",\n      \"significance\": \"The manual as printed states the DMD is 32x64. The addendum corrects it to 32x128, which is what pinned PinMAME independently declares: lw3 uses de_128x32DMD and SNDBRD_DEDMD32 under GEN_DEDMD32. Without the addendum the manual and the emulator would appear to disagree about the display.\"\n    },\n    \"note\": \"A two-page factory addendum issued after the manual was published. It is a primary correction to the manual, not a secondary source.\",\n    \"part_revisions\": {\n      \"ball_eject_fiber_link\": \"545-5062-00 is a Nylon Link\",\n      \"ball_feed_fulcrum_bracket\": \"535-6446-01\",\n      \"flipper_button\": \"500-5026-32\",\n      \"flipper_coil\": \"23-1100 (090-5030-00)\",\n      \"flipper_plunger_and_link_assembly\": \"515-5052-00 (added)\",\n      \"flipper_return_spring\": \"265-5030-00\",\n      \"flipper_spring_bracket\": \"535-6469-00\",\n      \"gun_assembly_nyliner\": \"545-5352-00\",\n      \"left_flipper_assembly\": \"500-5606-74\",\n      \"right_flipper_assembly\": \"500-5606-73\",\n      \"spinning_light_assembly\": \"500-5365-01\",\n      \"usa_coin_door\": \"500-5018-17\"\n    }\n  },\n  \"auxiliary_solenoids\": {\n    \"17\": {\n      \"coil_type\": \"23-800\",\n      \"control\": {\n        \"connector\": \"CPU CN19-7\",\n        \"wire\": \"BLU-BRN\"\n      },\n      \"name\": \"Left Turbo Bumper\",\n      \"power\": {\n        \"connector\": \"PS CN3-6\",\n        \"wire\": \"RED\"\n      },\n      \"transistor\": \"Q11\"\n    },\n    \"18\": {\n      \"coil_type\": \"23-800\",\n      \"control\": {\n        \"connector\": \"CPU CN19-4\",\n        \"wire\": \"BLU-RED\"\n      },\n      \"name\": \"Center Turbo Bumper\",\n      \"power\": {\n        \"connector\": \"PS CN3-6\",\n        \"wire\": \"RED\"\n      },\n      \"transistor\": \"Q9\"\n    },\n    \"19\": {\n      \"coil_type\": \"23-800\",\n      \"control\": {\n        \"connector\": \"CPU CN19-3\",\n        \"wire\": \"BLU-ORN\"\n      },\n      \"name\": \"Right Turbo Bumper\",\n      \"power\": {\n        \"connector\": \"PS CN3-6\",\n        \"wire\": \"RED\"\n      },\n      \"transistor\": \"Q8\"\n    },\n    \"20\": {\n      \"coil_type\": \"23-800\",\n      \"control\": {\n        \"connector\": \"CPU CN19-6\",\n        \"wire\": \"BLU-YEL\"\n      },\n      \"name\": \"Left Slingshot\",\n      \"power\": {\n        \"connector\": \"PS CN3-6\",\n        \"wire\": \"RED\"\n      },\n      \"transistor\": \"Q10\"\n    },\n    \"21\": {\n      \"coil_type\": \"23-800\",\n      \"control\": {\n        \"connector\": \"CPU CN19-8\",\n        \"wire\": \"BLU-GRN\"\n      },\n      \"name\": \"Right Slingshot\",\n      \"power\": {\n        \"connector\": \"PS CN3-6\",\n        \"wire\": \"RED\"\n      },\n      \"transistor\": \"Q12\"\n    },\n    \"22\": {\n      \"coil_type\": \"23-800\",\n      \"control\": {\n        \"connector\": \"CPU CN19-9\",\n        \"wire\": \"BLU-BLK\"\n      },\n      \"name\": \"Kickback\",\n      \"note\": \"Printed 'Kickback (See Schematic)'. The legacy migrated record also names address 22 Kickback, so the two agree.\",\n      \"power\": {\n        \"connector\": \"PS CN3-6\",\n        \"wire\": \"RED\"\n      },\n      \"transistor\": \"Q13\"\n    }\n  },\n  \"coil_drivers\": {\n    \"direct\": {\n      \"10\": {\n        \"connector\": \"CPU CN12-2\",\n        \"name\": \"Left/Right Coil Relay\",\n        \"note\": \"Printed 'L/R COIL RELAY'. This is sxx.muxSol, which INITGAMES11 sets to 10 for every game it defines, and it is what re-publishes outputs 1-8 at 25-32. The legacy migrated record for this machine omits address 10 entirely.\",\n        \"power\": {\n          \"connector\": \"PS CN3-5\",\n          \"wire\": \"RED-WHT\"\n        },\n        \"transistor\": \"Q29\",\n        \"wire\": \"BLK-RED\"\n      },\n      \"11\": {\n        \"connector\": \"CPU CN12-4\",\n        \"name\": \"General Illumination Relay\",\n        \"note\": \"Printed 'GENERAL ILLUM. RELAY', relay K-1 at P.S. board CN7-1/3. Matches s11.c's own '// GI output' comment for the lw3_ typing block. The legacy migrated record also names it GI Relay, so the manual, pinned source and the superseded record all agree.\",\n        \"transistor\": \"Q28\",\n        \"wire\": \"BRN-ORN\"\n      },\n      \"12\": {\n        \"coil_type\": \"23-800\",\n        \"connector\": \"CPU CN12-5\",\n        \"name\": \"Ball Launch\",\n        \"note\": \"Driven through the PPB Board's Q4 at +50 V.\",\n        \"power\": {\n          \"connector\": \"PPB pin 3, +50 V\",\n          \"wire\": \"VIO-YEL\"\n        },\n        \"transistor\": \"Q27\",\n        \"wire\": \"BRN-YEL\"\n      },\n      \"13\": {\n        \"connector\": \"CPU CN12-6\",\n        \"name\": null,\n        \"note\": \"The Special Coil Wiring Diagram ends this line open and prints 'NO COIL AT THIS LOCATION'.\",\n        \"transistor\": \"Q26\",\n        \"wire\": \"BRN-GRN\"\n      },\n      \"14\": {\n        \"connector\": \"CPU CN12-7\",\n        \"name\": \"Mars Light Beacon\",\n        \"note\": \"The Special Coil Wiring Diagram draws MARS LIGHT on this line alone, with a 1 AMP S.B. fuse in its other lead. The retained script agrees: SolCallback(14) is SolRotateBeacons, commented 'Mars Light aka Beacon'.\",\n        \"power\": {\n          \"connector\": \"PS CN4-6/7\",\n          \"wire\": \"GRY, 1 AMP S.B. fuse, BLU\"\n        },\n        \"transistor\": \"Q25\",\n        \"wire\": \"BRN-BLU\"\n      },\n      \"15\": {\n        \"coil_type\": \"23-800\",\n        \"connector\": \"CPU CN12-8\",\n        \"name\": \"VUK\",\n        \"note\": \"Driven through the PPB Board's Q2 at +50 V.\",\n        \"power\": {\n          \"connector\": \"PPB pin 3, +50 V\",\n          \"wire\": \"VIO-YEL\"\n        },\n        \"transistor\": \"Q24\",\n        \"wire\": \"WHT-VIO\"\n      },\n      \"16\": {\n        \"bulbs\": \"(4)\",\n        \"connector\": \"CPU CN12-9\",\n        \"name\": \"Flash Lamps\",\n        \"note\": \"Through the PPB Board's R-14.\",\n        \"power\": {\n          \"connector\": \"PPB J6-4/5\",\n          \"wire\": \"ORG\"\n        },\n        \"transistor\": \"Q23\",\n        \"wire\": \"BRN-GRY\"\n      },\n      \"9\": {\n        \"bulbs\": \"(4) No. 89\",\n        \"connector\": \"CPU CN12-1\",\n        \"name\": \"IWSC Building Flash Lamps\",\n        \"note\": \"Printed '(4) IWSC BUILDING'.\",\n        \"power\": {\n          \"connector\": \"PPB J6-4/5\",\n          \"wire\": \"ORG\"\n        },\n        \"transistor\": \"Q30\",\n        \"wire\": \"BRN-BLK\"\n      }\n    },\n    \"muxed\": {\n      \"1\": {\n        \"connector\": \"CPU CN11-1\",\n        \"left\": {\n          \"coil_type\": \"23-840\",\n          \"control\": {\n            \"connector\": \"PPB J2-9\",\n            \"wire\": \"VIO-BRN\"\n          },\n          \"name\": \"Outhole\",\n          \"power\": {\n            \"connector\": \"PPB J6-3\",\n            \"wire\": \"BRN\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(4) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-5\",\n            \"wire\": \"BLK-BRN\"\n          },\n          \"placement\": \"2 playfield, 2 insert\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q46\",\n        \"wire\": \"GRY-BRN\"\n      },\n      \"2\": {\n        \"connector\": \"CPU CN11-3\",\n        \"left\": {\n          \"coil_type\": \"23-840\",\n          \"control\": {\n            \"connector\": \"PPB J2-8\",\n            \"wire\": \"VIO-RED\"\n          },\n          \"name\": \"Trough Eject\",\n          \"power\": {\n            \"connector\": \"PPB J6-3\",\n            \"wire\": \"BRN\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(4) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-6\",\n            \"wire\": \"BLK-RED\"\n          },\n          \"placement\": \"3 back panel, 1 playfield\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q45\",\n        \"wire\": \"GRY-RED\"\n      },\n      \"3\": {\n        \"connector\": \"CPU CN11-4\",\n        \"left\": {\n          \"control\": {\n            \"connector\": \"PPB J2-7\",\n            \"wire\": \"WHT-ORN\"\n          },\n          \"name\": null,\n          \"note\": \"The Special Coil Wiring Diagram ends this line open and prints 'NO COIL THIS LOCATION'\"\n        },\n        \"right\": {\n          \"bulbs\": \"(4) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-7\",\n            \"wire\": \"BLK-ORN\"\n          },\n          \"placement\": \"3 playfield, 1 insert\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q44\",\n        \"wire\": \"GRY-ORN\"\n      },\n      \"4\": {\n        \"connector\": \"CPU CN11-5\",\n        \"left\": {\n          \"coil_type\": \"23-840\",\n          \"control\": {\n            \"connector\": \"PPB J2-6\",\n            \"wire\": \"VIO-YEL\"\n          },\n          \"name\": \"Left Eject\",\n          \"power\": {\n            \"connector\": \"PPB J6-3\",\n            \"wire\": \"BRN\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(3) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-8\",\n            \"wire\": \"BLK-YEL\"\n          },\n          \"placement\": \"3 playfield\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q43\",\n        \"wire\": \"GRY-YEL\"\n      },\n      \"5\": {\n        \"connector\": \"CPU CN11-6\",\n        \"left\": {\n          \"coil_type\": \"23-840\",\n          \"control\": {\n            \"connector\": \"PPB J2-5\",\n            \"wire\": \"VIO-GRN\"\n          },\n          \"name\": \"Right Eject\",\n          \"power\": {\n            \"connector\": \"PPB J6-3\",\n            \"wire\": \"BRN\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(4) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-9\",\n            \"wire\": \"BLK-GRN\"\n          },\n          \"placement\": \"2 playfield, 2 insert\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q42\",\n        \"wire\": \"GRY-GRN\"\n      },\n      \"6\": {\n        \"connector\": \"CPU CN11-7\",\n        \"left\": {\n          \"coil_type\": \"23-800\",\n          \"control\": {\n            \"connector\": \"PPB J2-4\",\n            \"wire\": \"VIO-BLU\"\n          },\n          \"name\": \"Left 3 Bank\",\n          \"power\": {\n            \"connector\": \"PPB J6-3\",\n            \"wire\": \"BRN\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(3) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-10\",\n            \"wire\": \"BLK-BLU\"\n          },\n          \"placement\": \"3 playfield\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q41\",\n        \"wire\": \"GRY-BLU\"\n      },\n      \"7\": {\n        \"connector\": \"CPU CN11-8\",\n        \"left\": {\n          \"coil_type\": \"23-800\",\n          \"control\": {\n            \"connector\": \"PPB J2-2\",\n            \"wire\": \"VIO-BLK\"\n          },\n          \"name\": \"Right 3 Bank\",\n          \"power\": {\n            \"connector\": \"PPB J6-3\",\n            \"wire\": \"BRN\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(4) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-11\",\n            \"wire\": \"BLK-VIO\"\n          },\n          \"placement\": \"2 playfield, 2 insert\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q40\",\n        \"wire\": \"GRY-VIO\"\n      },\n      \"8\": {\n        \"connector\": \"CPU CN11-9\",\n        \"left\": {\n          \"coil_type\": \"23-800\",\n          \"control\": {\n            \"connector\": \"PPB Q5 pin 2\",\n            \"wire\": \"VIO-GRY\"\n          },\n          \"name\": \"Knocker\",\n          \"note\": \"The CPU Board line leaves the PPB Board on J2-1, WHT-GRY, and drives the PPB Board's Q5, a TIP36C, which switches the 50 V coil\",\n          \"power\": {\n            \"connector\": \"PPB J7-8/9\",\n            \"wire\": \"YEL-VIO\"\n          }\n        },\n        \"right\": {\n          \"bulbs\": \"(4) No. 89\",\n          \"control\": {\n            \"connector\": \"PPB J9-12\",\n            \"wire\": \"BLK-GRY\"\n          },\n          \"placement\": \"3 playfield, 1 insert\",\n          \"power\": {\n            \"connector\": \"PPB J6-4/5\",\n            \"wire\": \"ORN\"\n          }\n        },\n        \"transistor\": \"Q39\",\n        \"wire\": \"GRY-BLK\"\n      }\n    }\n  },\n  \"document\": {\n    \"bytes\": 10482189,\n    \"character_count\": 0,\n    \"extraction_status\": \"ocr_required\",\n    \"page_count\": 93,\n    \"text_page_count\": 0\n  },\n  \"document_sha256\": \"e285463cbee4fc69384b1690add6e3da4ddfc5d08245515cbc652dd179492ce5\",\n  \"flipper_solenoids\": {\n    \"left\": {\n      \"assembly\": \"090-5030-00\",\n      \"coil_type\": \"23-1100\",\n      \"control\": {\n        \"connector\": \"CPU CN19-2\",\n        \"wire\": \"ORN-GRY\"\n      },\n      \"flipper_pcb\": {\n        \"connector\": \"CN1-9\",\n        \"wire\": \"BLU-GRY\"\n      },\n      \"power\": {\n        \"connector\": \"CN2-1,2\",\n        \"wire\": \"GRY-YEL\"\n      }\n    },\n    \"note\": \"Printed as its own unnumbered 'Flipper Solenoids' table listing a left and a right flipper only - no upper flipper of either hand. Consistent with lw3GameData declaring FLIP1516 (FLIP_SWNO(15,16)) and no FLIP_SOL. Coil type 23-1100 is independently confirmed by the addendum's flipper-assembly parts table, item 12.\",\n    \"right\": {\n      \"assembly\": \"090-5030-00\",\n      \"coil_type\": \"23-1100\",\n      \"control\": {\n        \"connector\": \"CPU CN19-1\",\n        \"wire\": \"ORN-VIO\"\n      },\n      \"flipper_pcb\": {\n        \"connector\": \"CN1-1\",\n        \"wire\": \"BLU-VIO\"\n      },\n      \"power\": {\n        \"connector\": \"CN1-1\",\n        \"wire\": \"BLK-WHT\"\n      }\n    }\n  },\n  \"format\": \"pinmame-manual-transcription\",\n  \"lamp_matrix\": {\n    \"1\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"UziClip Bottom 1\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"10\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"3 Million\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"11\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Bonus Multiplier\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"12\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Lite Super Leo Getz\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"13\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Lite Video\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"14\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Start Crazy Riggs\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"15\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Freeway Loops\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"16\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Lethal Weap.1,23 10 Mill.\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"17\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Shoot Again\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"18\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Murtough's Retire\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"19\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Center Drop Tar. Left\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"2\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"UziClip 2\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"20\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Center Drop Tar. Mid.\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"21\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Center Drop Tar. Right\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"22\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Right Drop Tar. Top\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"23\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Right Drop Tar. Mid.\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"24\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN7-3\",\n        \"transistor\": \"Q69\",\n        \"wire\": \"YEL-ORN\"\n      },\n      \"name\": \"Right Drop Tar. Bot.\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"25\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"Lite Karate Kick\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"26\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"Million Plus\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"27\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"Subway\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"28\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"2X\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"29\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"4X\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"3\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"UziClip 3\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"30\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"6X\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"31\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"8X\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"32\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN7-4\",\n        \"transistor\": \"Q68\",\n        \"wire\": \"YEL-BLK\"\n      },\n      \"name\": \"Bonus Multiplier & Hold\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"33\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Cab.-Start Button\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"34\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Center Turbo Bumper\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"35\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Top Left Lane\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"36\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Top Middle Lane\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"37\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Top Right Lane\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"38\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Collect 1 L.W.123\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"39\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Lite Jackpot 1\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"4\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"UziClip 4\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"40\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN7-6\",\n        \"transistor\": \"Q67\",\n        \"wire\": \"YEL-GRN\"\n      },\n      \"name\": \"Extra Ball\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"41\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Ramp Looping\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"42\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Double Jackpot\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"43\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Victory Lap\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"44\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Silent Alarm\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"45\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Left Bank 1 Top\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"46\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Left Bank 2\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"47\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Left Bank 3\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"48\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN7-7\",\n        \"transistor\": \"Q66\",\n        \"wire\": \"YEL-BLU\"\n      },\n      \"name\": \"Left Bank 4 Bot.\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"49\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"3 Million\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"5\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"UziClip 5\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"50\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"6 Million\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"51\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"9 Million\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"52\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"12 Million\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"53\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"15 Million\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"54\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"Collect 2 L.W.123\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"55\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"Lite Jackpot 2\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"56\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN7-8\",\n        \"transistor\": \"Q65\",\n        \"wire\": \"YEL-VIO\"\n      },\n      \"name\": \"Video Mode\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"57\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Karate Kick\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    },\n    \"58\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Collect Jackpot\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN6-2\",\n        \"transistor\": \"Q73\",\n        \"wire\": \"RED-BLK\"\n      }\n    },\n    \"59\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Freeway For Extra Ball\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN6-3\",\n        \"transistor\": \"Q74\",\n        \"wire\": \"RED-ORN\"\n      }\n    },\n    \"6\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"UziClip Top 6\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"60\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Left Turbo Bumper\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN6-5\",\n        \"transistor\": \"Q75\",\n        \"wire\": \"RED-YEL\"\n      }\n    },\n    \"61\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Right Turbo Bumper\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN6-6\",\n        \"transistor\": \"Q76\",\n        \"wire\": \"RED-GRN\"\n      }\n    },\n    \"62\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Collect 3 L.W.123\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN6-7\",\n        \"transistor\": \"Q77\",\n        \"wire\": \"RED-BLU\"\n      }\n    },\n    \"63\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Lite Jackpot 3\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"64\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN7-9\",\n        \"transistor\": \"Q64\",\n        \"wire\": \"YEL-GRY\"\n      },\n      \"name\": \"Leo Getz\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"7\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"Fire Uzi\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN6-8\",\n        \"transistor\": \"Q78\",\n        \"wire\": \"RED-VIO\"\n      }\n    },\n    \"8\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN7-1\",\n        \"transistor\": \"Q71\",\n        \"wire\": \"YEL-BRN\"\n      },\n      \"name\": \"Bullet Proof Vest\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN6-9\",\n        \"transistor\": \"Q79\",\n        \"wire\": \"RED-GRY\"\n      }\n    },\n    \"9\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN7-2\",\n        \"transistor\": \"Q70\",\n        \"wire\": \"YEL-RED\"\n      },\n      \"name\": \"Start Getaway\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN6-1\",\n        \"transistor\": \"Q72\",\n        \"wire\": \"RED-BRN\"\n      }\n    }\n  },\n  \"machine_id\": \"data-east.lethal-weapon-3.1992\",\n  \"note\": \"Hand-transcribed from 400 dpi renders of the contributor-supplied operations manual. That document has no text layer at all (93 pages, 93 bytes of form feeds), so nothing here came from pdftotext. Both matrices are printed column-major: address = (column-1)*8 + row, which matches pinned PinMAME's core_m2swSeq(col,row) = col*8+row-7 rather than any col*10+row WPC convention.\",\n  \"pages\": {\n    \"lamp_locations\": {\n      \"pdf\": 31,\n      \"printed\": 27\n    },\n    \"lamp_matrix\": {\n      \"pdf\": 30,\n      \"printed\": 26\n    },\n    \"solenoids\": {\n      \"pdf\": 32,\n      \"printed\": 28\n    },\n    \"special_coil_wiring\": {\n      \"pdf\": 33,\n      \"printed\": 29\n    },\n    \"switch_locations\": {\n      \"pdf\": 29,\n      \"printed\": 25\n    },\n    \"switch_matrix\": {\n      \"pdf\": 28,\n      \"printed\": 24\n    }\n  },\n  \"resolved_by_script\": [],\n  \"switch_matrix\": {\n    \"1\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Plumb Tilt\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"10\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Outhole\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"11\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Trough #1 Left\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"12\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Trough #2 Center\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"13\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Trough #3 Right\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"14\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Shooter Lane\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"15\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Left EOS\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"16\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Right EOS\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"17\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Left 4 Bank Top 4\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"18\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Left 4 Bank Mid. 3\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"19\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Left 4 Bank Mid. 2\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"2\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"4th Coin\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"20\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Left 4 Bank Bot. 1\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"21\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Left Orbit Rollover\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"22\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Right Orbit Rollover\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"23\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"24\": {\n      \"column\": 3,\n      \"column_drive\": {\n        \"connector\": \"CN8-3\",\n        \"transistor\": \"Q53\",\n        \"wire\": \"GRN-ORN\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"25\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Center Drop Tar. Left\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"26\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Center Drop Tar. Mid.\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"27\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Center Drop Tar. Right\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"28\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Left Outlane\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"29\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Left Return\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"3\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Credit Button\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"30\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Left Slingshot\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"31\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"VUK\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"32\": {\n      \"column\": 4,\n      \"column_drive\": {\n        \"connector\": \"CN8-4\",\n        \"transistor\": \"Q52\",\n        \"wire\": \"GRN-YEL\"\n      },\n      \"name\": \"Right Saucer\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"33\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Right Drop Tar. Top\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"34\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Right Drop Tar. Mid.\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"35\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Right Drop Tar. Bot.\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"36\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Right Outlane\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"37\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Right Return\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"38\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Right Slingshot\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"39\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Left Stand-Up Target\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"4\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Right Coin\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"40\": {\n      \"column\": 5,\n      \"column_drive\": {\n        \"connector\": \"CN8-5\",\n        \"transistor\": \"Q51\",\n        \"wire\": \"GRN-BLK\"\n      },\n      \"name\": \"Left Saucer\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"41\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Left Top Lane\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"42\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Center Top Lane\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"43\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Right Top Lane\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"44\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Left Turbo Bumper\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"45\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Center Turbo Bumper\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"46\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Right Turbo Bumper\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"47\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Left Spinner\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"48\": {\n      \"column\": 6,\n      \"column_drive\": {\n        \"connector\": \"CN8-7\",\n        \"transistor\": \"Q50\",\n        \"wire\": \"GRN-BLU\"\n      },\n      \"name\": \"Right Spinner\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"49\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Ramp Entrance\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"5\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Center Coin\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"50\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Ramp Exit\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"51\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"52\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Right 10 Point\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"53\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"54\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Left Orbit R.O. Back Up\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"55\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Right Orbit R.O. Back Up\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"56\": {\n      \"column\": 7,\n      \"column_drive\": {\n        \"connector\": \"CN8-8\",\n        \"transistor\": \"Q49\",\n        \"wire\": \"GRN-VIO\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"57\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    },\n    \"58\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 2,\n      \"row_return\": {\n        \"connector\": \"CN10-8\",\n        \"transistor\": null,\n        \"wire\": \"WHT-RED\"\n      }\n    },\n    \"59\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 3,\n      \"row_return\": {\n        \"connector\": \"CN10-7\",\n        \"transistor\": null,\n        \"wire\": \"WHT-ORN\"\n      }\n    },\n    \"6\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Left Coin\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"60\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 4,\n      \"row_return\": {\n        \"connector\": \"CN10-6\",\n        \"transistor\": null,\n        \"wire\": \"WHT-YEL\"\n      }\n    },\n    \"61\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 5,\n      \"row_return\": {\n        \"connector\": \"CN10-5\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRN\"\n      }\n    },\n    \"62\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 6,\n      \"row_return\": {\n        \"connector\": \"CN10-3\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BLU\"\n      }\n    },\n    \"63\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"64\": {\n      \"column\": 8,\n      \"column_drive\": {\n        \"connector\": \"CN8-9\",\n        \"transistor\": \"Q48\",\n        \"wire\": \"GRN-GRY\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"7\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Slam Tilt\",\n      \"row\": 7,\n      \"row_return\": {\n        \"connector\": \"CN10-2\",\n        \"transistor\": null,\n        \"wire\": \"WHT-VIO\"\n      }\n    },\n    \"8\": {\n      \"column\": 1,\n      \"column_drive\": {\n        \"connector\": \"CN8-1\",\n        \"transistor\": \"Q55\",\n        \"wire\": \"GRN-BRN\"\n      },\n      \"name\": \"Not Used\",\n      \"row\": 8,\n      \"row_return\": {\n        \"connector\": \"CN10-1\",\n        \"transistor\": null,\n        \"wire\": \"WHT-GRY\"\n      }\n    },\n    \"9\": {\n      \"column\": 2,\n      \"column_drive\": {\n        \"connector\": \"CN8-2\",\n        \"transistor\": \"Q54\",\n        \"wire\": \"GRN-RED\"\n      },\n      \"name\": \"Launch Trigger\",\n      \"row\": 1,\n      \"row_return\": {\n        \"connector\": \"CN10-9\",\n        \"transistor\": null,\n        \"wire\": \"WHT-BRN\"\n      }\n    }\n  },\n  \"unresolved\": [],\n  \"version\": 1\n}")
ROM_SETS = json.loads("{\n  \"lw3_200\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3cpu.200\",\n      \"lw3dsp1.204\",\n      \"lw3dsp0.204\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_203\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3cpuu.203\",\n      \"lw3dsp1.204\",\n      \"lw3dsp0.204\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_205\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3gc5.205\",\n      \"lw3dsp1.205\",\n      \"lw3dsp0.205\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_207\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3gc5.207\",\n      \"lw3drom1.a26\",\n      \"lw3drom0.a26\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_208\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3cpuu.208\",\n      \"lw3drom1.a26\",\n      \"lw3drom0.a26\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_208p\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3cpuu.208\",\n      \"lw3drom1.a26\",\n      \"lw3drom0.a26\",\n      \"lw3u7.dat\",\n      \"lw3u17_vm.dat\",\n      \"lw3u21_vm.dat\"\n    ]\n  },\n  \"lw3_300\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"LW3CPUU.300\",\n      \"lw3drom1.300\",\n      \"lw3drom0.300\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_301\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"LW3CPUU.301\",\n      \"lw3drom1.300\",\n      \"lw3drom0.300\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  },\n  \"lw3_e204\": {\n    \"macro\": \"DE_ROMSTARTx0\",\n    \"roms\": [\n      \"lw3cpue.204\",\n      \"lw3dsp1a.202\",\n      \"lw3dsp0a.202\",\n      \"lw3u7.dat\",\n      \"lw3u17.dat\",\n      \"lw3u21.dat\"\n    ]\n  }\n}")
EVIDENCE_HASHES = json.loads("{\n  \"extraction_file_count\": 2135,\n  \"extraction_total_bytes\": 842643935,\n  \"manifest_file_sha256\": \"b52eac248a97cb4916924d48d46b485f378244e46ffe934c9a65dcf7dd716b32\",\n  \"manifest_sha256\": \"3735e00679d008b8bb7936bae43b11a93b231394f40b8b37a7ebf3f07fe9cb83\",\n  \"script_bytes\": 182169,\n  \"script_sha256\": \"d6c42eb3bd059ccc8126aa2ba27972ff59beb77ec53cf2efca6c1a9f6a204f11\",\n  \"table_bytes\": 374038528,\n  \"table_sha256\": \"915b733234b95497e2b47d4cfaa47e6c9fdea535d768ad61b54242419b734a52\"\n}")
DOCUMENT_HASHES = json.loads("{\n  \"LW3Addendum.pdf\": {\n    \"bytes\": 150889,\n    \"sha256\": \"c8f8a9d26532f712ac2f997d69fdec9a7701000b7d22c685cca8b63ea3e26490\"\n  },\n  \"Lethal_Weapon_3_OPS.pdf\": {\n    \"bytes\": 10482189,\n    \"sha256\": \"e285463cbee4fc69384b1690add6e3da4ddfc5d08245515cbc652dd179492ce5\"\n  }\n}")
# Digests of the committed excerpts. A changed transcription stops the build until its pin is reviewed.
EXCERPT_HASHES = {
    "addendum.md": "b45b935091aa167427518152b1b09725fef05a33db06c87a7dcc871466c7d5c5",
    "coil-drivers.md": "d1d61c93f6ad99a93d1a55ded97c0dc50c6598ef5aad9b4e7d9c60625f6a987b",
    "cpu-jumper-j8.md": "bb734f39f31fd2dfc690aeaf55793a2d59fb29f7334f5ad1afbc876030d26493",
    "lamp-matrix.md": "627fa49d6592b8d35a6536d346486add7971ff09a903406be0a8760e31cc2b68",
    "owner-photographs.md": "796bda2b0070fc20707348d70d8f888a4b66c8d45fc4d6dcf0fd9163c25e09a0",
    "spatial-method.md": "2b9c7f8dc55e99b8119c0bc1f225b15387982d235225c1c6777f848181f6260f",
    "switch-matrix.md": "f975d7d7557b6a4cdca85eeeb68ff3ec31e0b9b1010f340bb0370511d4f140f1",
    "vpm-script-library-flippers.md": "f171305e3876095bbd5c124be7f58db054a38e4842ac89a485bcd69cf1b205af",
}
COIL_LOCATION_IMAGE_SHA256 = "4625dcabd1840761e1816ff1edd7d3a687884c1f7858a8320d7fefc958fcc953"

# Committed crops are binary, so unlike the transcriptions they are hashed from
# the file on disk rather than from a literal in this curator.
EXCERPT_IMAGE_HASHES = {
    path.name: hashlib.sha256(path.read_bytes()).hexdigest()
    for path in sorted((ROOT / "evidence/excerpts/data-east.lethal-weapon-3.1992").glob("*.webp"))
}
MANUAL = "manual.data-east.lethal-weapon-3.1992"
ADDENDUM = "manual-addendum.data-east.lethal-weapon-3.1992"
CORE = "pinmame.core.4ec52ff0ac13"
CATALOG = "pinmame.catalog.4ec52ff0ac13"
TABLE = "vpx-table.lethal-weapon-3-vpw-2-0"
SCRIPT_REF = "vpx-script.lethal-weapon-3-vpw-2-0"
LEGACY = "legacy.game.lw3"
EXTRACTION = "vpx-extraction.lethal-weapon-3-vpw-2-0"
THREADS = spatial_evidence.THREADS
GALLERY = spatial_evidence.GALLERY
RUNTIME = "runtime.lethal-weapon-3-lw3-208-service-tests"
RUNTIME_PATH = "evidence/runtime/data-east/lethal-weapon-3-lw3_208-service-tests.json"
RUNTIME_SHA256 = "768e5ee4c66d4ee5eda9ac8f9989d5a28bef544909cedf07411e79495c395f41"
RUNTIME_SEED_SHA256 = "31a017f07c22e5eb3f1726f760ba94f6aa7f14ac26042ebf078035495175e211"
VPM_EXCERPT_SHA256 = "f171305e3876095bbd5c124be7f58db054a38e4842ac89a485bcd69cf1b205af"

SW = TRANSCRIPTION["switch_matrix"]
LAMPS = TRANSCRIPTION["lamp_matrix"]
AUX = TRANSCRIPTION["coil_drivers"]["direct"]
MUX = TRANSCRIPTION["coil_drivers"]["muxed"]
AUXSOL = TRANSCRIPTION["auxiliary_solenoids"]
HASHES = EVIDENCE_HASHES
ADDENDUM_SHA256 = DOCUMENT_HASHES["LW3Addendum.pdf"]["sha256"]

# Column 1 of the switch matrix is the dedicated cabinet/coin column, exactly as s11.h's
# DE_COMPORTS declares it. Address 9 is the separate cabinet gun-launch trigger. Addresses 15 and
# 16 are the cabinet flipper buttons: the matrix chart calls them EOS, but the same manual's Switch
# Part Numbers table marks both as cabinet switches, agreeing with PinMAME and the retained script.
CABINET_ROLES = {
    -7: ["service.advance"], -6: ["service.updown"],
    1: ["cabinet.tilt"], 2: ["cabinet.coin"], 3: ["cabinet.start"], 4: ["cabinet.coin"],
    5: ["cabinet.coin"], 6: ["cabinet.coin"], 7: ["cabinet.slam-tilt"],
    9: ["cabinet.launch"],
    15: ["cabinet.flipper.left-button"], 16: ["cabinet.flipper.right-button"],
}
# PinMAME owns these two. See the note built below.
EMULATOR_OWNED_SWITCHES = {15, 16}


def prov(status, refs):
    return {"status": status, "source_refs": list(refs)}


def not_applicable(reason, refs):
    return {"status": "not_applicable", "reason": reason, "provenance": prov("validated", refs)}


inputs = []
for address in range(1, 65):
    record = SW[str(address)]
    name = record["name"]
    unused = name == "Not Used"
    device_id = f"switch.matrix-{address}"
    notes = [
        f"Printed switch-matrix column {record['column']}, row {record['row']}.",
    ]
    if unused:
        notes.append("Printed NOT USED in the switch matrix; the address is strobed but carries no device.")
    if address in CABINET_ROLES:
        if address == 9:
            notes.append(
                "Cabinet launch trigger in the gun-style ball-launch control; it is not a "
                "playfield switch, which is why the manual's printed-page-25 location drawing "
                "has no address-9 callout on the playfield. The adjacent parts table does not "
                "mark 09 with its cabinet-switch asterisk, unlike 01-07 and 15-16; that legend "
                "variance is retained rather than silently read as positive cabinet evidence."
            )
        elif address == 2:
            notes.append(
                "Dedicated cabinet/coin-door column. The shared DE_COMPORTS macro labels this "
                "position 'Ball Tilt', but that is a generic platform label rather than this "
                "machine's fitted function: the machine-specific switch chart prints '4th "
                "Coin', which is used here."
            )
        elif record["column"] == 1:
            notes.append(
                "Dedicated cabinet/coin-door column. s11.h's DE_COMPORTS declares matrix column 1 "
                "as the cabinet inputs, and this manual's own chart agrees at this address."
            )
    if address in EMULATOR_OWNED_SWITCHES:
        notes.append(
            f"The manual contradicts itself at this address: the switch-matrix chart prints "
            f"'{name}', while the adjacent Switch Part Numbers table prints "
            "'Left Flip. Cab'/'Right Flip. Cab.', assigns part 180-5048-01, and marks each with "
            "the legend '* Indicates Cabinet Switches'. The cabinet-button interpretation is "
            "therefore the canonical physical semantic, and pinned PinMAME independently agrees: "
            "lw3GameData declares FLIP1516, which is "
            "FLIP_SWNO(15,16), and "
            "core.c:1740-1741 - under its own comment 'set switches in matrix for non-fliptronic "
            "games' - mirrors the flipper BUTTON state here through core_setSw. Because this game "
            "declares no FLIP_SOL, no FLIP_EOS bit is ever "
            "set and the EOS simulation at core.c:1756-1775 never runs, so no end-of-stroke state "
            "is modelled at all. The copy reads PinMAME's flipper column: with keyboard handling off "
            "(the LibPinMAME default; the retained script sets HandleKeyboard=0) core_updateSw "
            f"rewrites this address on every update from public {84 if address == 15 else 82} (the "
            f"{'left' if address == 15 else 'right'} cabinet button, "
            f"{'CORE_SWLLFLIPBUTBIT' if address == 15 else 'CORE_SWLRFLIPBUTBIT'}), so the ROM reads the "
            f"button state exactly as the host writes it there. A consumer drives {84 if address == 15 else 82}, "
            "not this address. The retained known-working VPW 2.0 script also writes this address "
            f"directly from the {'left' if address == 15 else 'right'} flipper key - script.vbs:"
            f"{928 if address == 15 else 929} on key down and {960 if address == 15 else 961} on key up - and "
            "those writes are overwritten on the next update and have no effect, a defect of the table "
            "rather than a fact about the machine; the same key reaches DE.VBS vpmKeyDown/vpmKeyUp, "
            f"which write {'swLLFlip = 84' if address == 15 else 'swLRFlip = 82'} (excerpt "
            "vpm-script-library-flippers). The two core_setSw calls sit inside the #ifdef "
            "PROC_SUPPORT / if (!coreGlobals.p_rocEn) guard at core.c:1733, so only a P-ROC build "
            "driving real hardware skips the copy and takes the state from the physical switch."
        )
    canonical_name = {
        15: "Left Flipper Cabinet Button",
        16: "Right Flipper Cabinet Button",
    }.get(address, name)
    entry = {
        "id": device_id,
        "label": canonical_name if not unused else f"Unused Switch {address}",
        "kind": "switch",
        "binding": {"group": "pinmame.input.switch", "device": address},
        "aliases": [{"namespace": "pinmame.switch", "value": str(address)},
                    {"namespace": "manual.address", "value": str(address)}],
        "availability": "unused" if unused else "used",
        "provenance": prov("validated", [MANUAL, CORE] + ([] if unused else [SCRIPT_REF, RUNTIME])),
        "physical": {"notes": " ".join(notes)},
        "wiring": {
            "board": "CPU Board",
            "driver_transistor": record["column_drive"]["transistor"],
            "drive_wire": record["column_drive"]["wire"],
            "drive_connection": record["column_drive"]["connector"],
            "return_wire": record["row_return"]["wire"],
            "return_connection": record["row_return"]["connector"],
        },
    }
    if not unused:
        # The ROM's Active Switch Test shows no name with every public input 0 and names an address
        # while it is held at 1; pia4a_r hands the matrix to the ROM as delivered.
        entry["normally_closed"] = False
    if address in CABINET_ROLES:
        entry["roles"] = CABINET_ROLES[address]

    if unused:
        entry["spatial"] = not_applicable("unused", [MANUAL])
    elif address in CABINET_ROLES:
        entry["spatial"] = not_applicable("cabinet_or_service", [MANUAL])
    elif address in EMULATOR_OWNED_SWITCHES:
        entry["spatial"] = not_applicable("cabinet_or_service", [MANUAL, CORE, SCRIPT_REF])
    inputs.append(entry)

# The two coin-door diagnostic buttons. s11.h defines DE_SWADVANCE = -7 and DE_SWUPDN = -6 and
# stops there: the -5 CPU-diagnostic and -4 sound-diagnostic addresses beside them are
# S11_SWCPUDIAG/S11_SWSOUNDDIAG, Williams System 11 only. Data East publishes two, not four,
# which is a real platform difference rather than an omission here. DE also inverts Advance
# relative to Williams (s11.c reads !core_getSw(DE_SWADVANCE)).
for _address, _label, _port_label in (
    (-7, "Advance (Black Button)", "Black Button"),
    (-6, "Up/Down (Green Button)", "Green Button"),
):
    inputs.append({
        "id": f"switch.diagnostic{_address}",
        "label": _label,
        "kind": "switch",
        "binding": {"group": "pinmame.input.switch", "device": _address},
        "aliases": [{"namespace": "pinmame.switch", "value": str(_address)}],
        "availability": "used",
        "normally_closed": _address == -6,
        "roles": CABINET_ROLES[_address],
        "provenance": prov("validated", [CORE, RUNTIME]),
        "physical": {"notes": (
            f"Coin-door diagnostic button, named '{_port_label}' by s11.h's DE_COMPORTS, which "
            "places it in switch column 0 rather than the playfield matrix. Data East defines "
            "only these two (DE_SWADVANCE -7, DE_SWUPDN -6); the -5 and -4 addresses beside them "
            "are S11_SWCPUDIAG and S11_SWSOUNDDIAG, which exist on Williams System 11 and not "
            "here. s11.c reads Advance inverted on Data East, as !core_getSw(DE_SWADVANCE). Public 1 "
            "is the pressed state: in the retained service runs each press of Black steps to the next "
            "test, and Green is a maintained push button that selects the direction."
            + ("" if _address == -7 else
               " The cabinet diagram (PDF page 46) draws its contact open and prints 'CLOSE ??????' under FOR / REV, so it does not say in "
               "which position the contact closes. CPU sheet 1 (PDF page 61) pulls CN14-4 up and gates it with the interrupt through an "
               "LS02, so the PIA's CB1 changes at every interrupt only while the contact is closed. s11.c changes CB1 at every interrupt "
               "only for public 0. So the contact is closed at public 0, with the button up (FORWARD), and open at public 1 (REVERSE).")
        )},
        "spatial": not_applicable("cabinet_or_service", [CORE]),
    })

# PinMAME's flipper column (public 81-88). FLIP1516 = FLIP_SWNO(15,16) is (left, right) in macro order:
# core_updateSw copies 84 into 15 and 82 into 16, so a consumer drives 82/84.
FLIP_SWNO = (15, 16)
inputs.extend(flipper_column_inputs(
    flip_swno=FLIP_SWNO, flip_swno_text="FLIP1516 = FLIP_SWNO(15,16)",
    core_refs=(CORE,), button_refs=(SCRIPT_REF, VPM_DE_LIBRARY_SOURCE),
    button_notes={
        side: (
            f"The retained known-working script drives it: Table1_KeyDown/Table1_KeyUp (script lines 919-970) hand the {side} "
            f"flipper key to DE.VBS vpmKeyDown/vpmKeyUp, which set Controller.Switch({'swLLFlip' if side == 'left' else 'swLRFlip'}) with "
            f"{'swLLFlip = 84' if side == 'left' else 'swLRFlip = 82'} (excerpt vpm-script-library-flippers). The physical counterpart is the "
            f"{side} cabinet flipper button, which the manual's Switch Part Numbers table lists at matrix {15 if side == 'left' else 16} "
            "as a cabinet switch. In the retained Active Switch Test the ROM names the button while this "
            f"address is held at 1, as {'LEFT FLIPPER EOS #15' if side == 'left' else 'RIGHT FLIPPER EOS #16'}, and shows nothing while it is 0, so the contact is normally open."
        )
        for side in ("left", "right")
    },
    unused_notes=vpm_staged_flipper_notes(library="DE.VBS"),
    unused_note_refs=(VPM_DE_LIBRARY_SOURCE,), button_normally_closed=False,
))

# DIP: s11.c declares MDRV_DIPS(1) and reads a single jumper bit on PIA2 PA7. The public address
# is 0, matching the platform profile's own {"values": [0]} rule and the Whirlwind record.
inputs.append({
    "id": "dip.jumper-w7",
    "label": "Jumper W7",
    "kind": "dip_switch",
    "binding": {"group": "pinmame.input.dip", "device": 0},
    "aliases": [{"namespace": "pinmame.dip", "value": "0"}],
    "availability": "used",
    "provenance": prov("validated", [CORE, MANUAL]),
    "physical": {"notes": (
        "One jumper bit, not an operator DIP bank. s11.c declares MDRV_DIPS(1), commented '(actually a jumper)', and pia2a_r reads "
        "it as core_getDip(0) << 7 on PIA2 PA7 under the shared Williams comment 'PA7 (I) Jumper W7'. On this machine's CPU Board the "
        "jumper on PIA 11B PA7 is J8, against a 4.7K pull-up to +5, and the manual's CPU Jumper Table lists J8 as installed for Lethal "
        "Weapon 3. A fitted J8 grounds the line and reads 0, which is PinMAME's default. DE_COMPORTS declares no country setting for it, "
        "and no source says what the firmware does with the bit: leave it at 0."
    )},
    "spatial": not_applicable("dip_switch", [CORE]),
})

outputs = []


def coil_wiring(entry):
    """Only the fields the manual actually prints. Drive 22 has no wire colour or coil type, and
    emitting a null there would assert 'the manual says none' rather than 'the manual is silent'."""
    wiring = {"board": "CPU Board"}
    if entry.get("transistor"):
        wiring["driver_transistor"] = entry["transistor"]
    if entry.get("wire"):
        wiring["control_wire"] = entry["wire"]
    if entry.get("connector"):
        wiring["control_connection"] = entry["connector"]
    if entry.get("power"):
        wiring["power_wire"] = entry["power"]["wire"]
        wiring["power_connection"] = entry["power"]["connector"]
    return wiring


def branch_wiring(entry, side):
    """One half of a relay-switched drive: the CPU Board's transistor, then the PPB Board's own pin for this half."""
    half = entry[side]
    wiring = {"board": "PPB Board", "driver_transistor": f"CPU Board {entry['transistor']}",
              "control_wire": half["control"]["wire"], "control_connection": half["control"]["connector"]}
    if half.get("power"):
        wiring |= {"power_wire": half["power"]["wire"], "power_connection": half["power"]["connector"]}
    return wiring


def drive_line(entry, address):
    return f"The CPU Board's {entry['transistor']} drives both halves over {entry['wire']} from {entry['connector'].removeprefix('CPU ')} to PPB J1-{address}."


# --- Public 1-8: the LEFT half of the Left/Right relay pair -------------------------------
# The manual states the mechanism in prose on printed page 28: "The Left/Right relay is used in
# conjunction with drives 1 through 8 to switch +32 volts between coils or flash lamps; these
# sets are termed 'left' and 'right'." Pinned PinMAME implements exactly that at s11.c:564-574,
# where energising the mux solenoid re-routes outputs 1-8 to 25-32.
for address in range(1, 9):
    entry = MUX[str(address)]
    left = entry["left"]
    fitted = left.get("name") is not None
    device_id = f"coil.driver-{address}"
    notes = [
        "Left half of the Left/Right relay pair on printed drive "
        f"{address}; the right half is published at address {address + 24}.",
        drive_line(entry, address),
    ]
    if address == 3:
        notes.append(
            "The ROM's Cycling Coils test names it 'COIL: NOT USED'. The printed-page-28 location drawing puts a callout 3L on the "
            "ball launch coil in the shooter housing. That coil is drive 12, a number the drawing does not show, so 3L is a wrong "
            "number for it and not a second coil."
        )
    if left.get("note"):
        notes.append(left["note"] + ".")
    if address == 6:
        notes.append(
            "The drive table's printed 'Left 3 Bank' label is preserved as a manual alias, but "
            "printed-page-28 callout 6L places this reset coil at the center drop-target bank; the "
            "switch chart and retained script's dtM binding independently agree on that mechanism."
        )
    record = {
        "id": device_id,
        "label": (
            "Center Drop-Target Bank Reset (manual: Left 3 Bank)"
            if address == 6 else
            left.get("name") or f"Unfitted Coil Driver {address} (Left)"
        ),
        "kind": "coil",
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)},
                    {"namespace": "manual.address", "value": str(address)}],
        "availability": "used" if fitted else "unused",
        "provenance": prov("validated", [MANUAL, CORE, RUNTIME] + ([SCRIPT_REF] if fitted else [])),
        "physical": {"notes": " ".join(notes)},
        "wiring": branch_wiring(entry, "left"),
    }
    if left.get("coil_type"):
        record["physical"]["part_number"] = left["coil_type"]
    if not fitted:
        record["spatial"] = not_applicable("unused", [MANUAL])
    elif address == 8:
        record["roles"] = ["cabinet.knocker"]
        record["spatial"] = not_applicable("cabinet_or_service", [MANUAL])
    outputs.append(record)

# --- Public 9-16: direct drivers on CN-12, not muxed ---------------------------------------
# Kind "gi" on an ordinary solenoid address: this platform has no separate GI channel, so a
# general-illumination device binds to pinmame.output.solenoid and is typed gi.
DIRECT_KIND = {
    "9": "flasher", "10": "relay", "11": "gi", "12": "coil",
    # Drive 13 is printed NO COIL AT THIS LOCATION. Drive 14 is the mars light.
    "13": "virtual", "14": "motor", "15": "coil", "16": "flasher",
}
# Where the flash lamps of each drive stand. The diagram gives the counts and the wire colours, and the
# photographs of the undersides show the sockets on those wires.
FLASHER_SOCKETS = {
    9: "Two of the four stand on brackets under the building behind the left ramp, two inside the building's tower beside lamp 44, behind its red dome.",
    16: ("Two stand below the FIRE UZI window and one in the ball launcher's gun over the shooter lane. The diagram prints '(4) PLFD', but the ROM's "
         "Cycling Coils test prints '1-INSERT 3-PLFD': the fourth lamp is on the backbox insert, and an owner's numbered picture counts three on the playfield."),
    25: "The two playfield lamps stand below the right dynamite window.",
    26: "The playfield lamp stands in the red dome beside the left outlane, the other three in the blue, red and blue domes on the back panel.",
    27: "Two playfield lamps stand below the left subway window, the third in the blue dome beside it.",
    28: "One stands in the red dome in the rear left corner, one below the window under the left ramp, one in the blue dome on a bracket behind the building.",
    29: "The two playfield lamps stand below the explosion window between the rear bumpers.",
    30: ("One stands below the round window in the rear right corner, one in the blue dome beside it, one in the red dome in the corner. The table's fourth "
         "light for this drive, on the back panel, stands for no lamp: the manual, the ROM, the drawing's three callouts 6R and the wires all give three."),
    31: "The two playfield lamps stand below the center dynamite window.",
    32: "Two playfield lamps stand below the right subway window, the third in the blue dome beside it.",
}
for address in range(9, 17):
    entry = AUX[str(address)]
    device_id = f"coil.driver-{address}"
    notes = ["Direct CPU driver on CN-12; not affected by the Left/Right relay."]
    if entry.get("bulbs"):
        where = f" ({entry['placement']})" if entry.get('placement') else ""
        notes.append(f"Drives {entry['bulbs'].removesuffix(' No. 89')} No. 89 flash lamps{where}.")
    if entry.get("note"):
        notes.append(entry["note"])
    record = {
        "id": device_id,
        "label": entry["name"] or (
            "Mars Light Beacon" if address == 14 else f"Unfitted Driver {address}"),
        "kind": DIRECT_KIND[str(address)],
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)},
                    {"namespace": "manual.address", "value": str(address)}],
        "availability": "unused" if address == 13 else "used",
        "provenance": prov("validated", [MANUAL, CORE, RUNTIME, SCRIPT_REF]),
        "physical": {"notes": " ".join(notes)},
        "wiring": coil_wiring(entry),
    }
    if address == 11:
        record["roles"] = ["playfield.general-illumination"]
    if entry.get("bulbs"):
        record["physical"]["quantity"] = 4
        record["physical"]["notes"] += " " + FLASHER_SOCKETS[address]
        record["provenance"]["source_refs"] += [THREADS, GALLERY]
    if address == 11:
        record["physical"]["quantity"] = 33
        record["physical"]["notes"] += (
            " The relay switches the 6.3 VAC illumination strings. Its playfield part is 33 bulbs, which an owner's numbered picture "
            "counts and the photographs show one by one; the quantity is those 33. The backbox has further bulbs on the same strings, "
            "which no source counts. The table's GI_BG light and its two wide lights GI17 and GI19 stand for no bulb."
        )
        record["provenance"]["source_refs"] += [THREADS, GALLERY]
    if address == 14:
        record["roles"] = ["cabinet.topper"]
        record["spatial"] = not_applicable("cabinet_or_service", [MANUAL, SCRIPT_REF])
    elif address == 13:
        record["spatial"] = not_applicable("unused", [MANUAL, SCRIPT_REF])
    elif address == 10:
        record["spatial"] = not_applicable("internal_nonvisual", [MANUAL])
    outputs.append(record)

# --- Public 17-22: the six switched/special solenoids ---------------------------------------
# CORE_FIRSTSSSOL is 17 and there are six of them; the manual heads this exact block "CPU
# Controlled Auxiliary Solenoids" and numbers it 17-22. Note DE uses its own permutation of the
# PIA CA2/CB2 lines, ssSolNo[1] = {3,4,5,1,0,2}, distinct from the Williams ordering.
for address in range(17, 23):
    entry = AUXSOL[str(address)]
    device_id = f"coil.driver-{address}"
    notes = [
        "One of the six switched/special solenoids; CORE_FIRSTSSSOL is 17 and Data East uses its "
        "own PIA CA2/CB2 permutation, ssSolNo[1] = {3,4,5,1,0,2}, not the Williams ordering. The "
        "drive-transistor assignment is transcribed from this machine's own printed table rather "
        "than assumed from the platform, because it is a per-game wiring fact.",
    ]
    if entry.get("note"):
        notes.append(entry["note"])
    record = {
        "id": device_id,
        "label": entry["name"],
        "kind": "coil",
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)},
                    {"namespace": "manual.address", "value": str(address)}],
        "availability": "used",
        "provenance": prov("validated", [MANUAL, CORE, RUNTIME, SCRIPT_REF]),
        "physical": {"notes": " ".join(notes)},
        "wiring": {k: v for k, v in {
            "board": "CPU Board",
            "driver_transistor": entry["transistor"],
            "control_wire": entry["control"]["wire"],
            "control_connection": entry["control"]["connector"],
            "power_wire": entry["power"]["wire"],
            "power_connection": entry["power"]["connector"],
        }.items() if v is not None},
    }
    if entry.get("coil_type"):
        record["physical"]["part_number"] = entry["coil_type"]
    outputs.append(record)

# --- Public 23, 24 --------------------------------------------------------------------------
outputs.append({
    "id": "coil.game-on",
    "label": "Game On / Flipper Enable",
    "kind": "control_signal",
    "binding": {"group": "pinmame.output.solenoid", "device": 23},
    "aliases": [{"namespace": "pinmame.solenoid", "value": "23"}],
    "availability": "used",
    "provenance": prov("validated", [CORE]),
    "physical": {"notes": (
        "S11_GAMEONSOL is 23, driven by PIA0 CB2 (s11.c:611-616) and typed CORE_MODOUT_PULSE. It "
        "gates the flippers and the switched solenoids rather than driving a device of its own."
    )},
    "spatial": not_applicable("virtual", [CORE]),
})
outputs.append({
    "id": "coil.unused-24",
    "label": "Unused Solenoid 24",
    "kind": "virtual",
    "binding": {"group": "pinmame.output.solenoid", "device": 24},
    "aliases": [{"namespace": "pinmame.solenoid", "value": "24"}],
    "availability": "unused",
    "provenance": prov("validated", [CORE]),
    "physical": {"notes": "Reserved slot between the switched solenoids and the muxed right set."},
    "spatial": not_applicable("unused", [CORE]),
})

# --- Public 25-32: the RIGHT half of the relay pair, all flash lamps ------------------------
for address in range(25, 33):
    drive = address - 24
    entry = MUX[str(drive)]
    right = entry["right"]
    device_id = f"flasher.driver-{drive}-right"
    record = {
        "id": device_id,
        "label": f"Flash Lamps, Drive {drive} (Right)",
        "kind": "flasher",
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)},
                    {"namespace": "manual.address", "value": str(drive)}],
        "availability": "used",
        "provenance": prov("validated", [MANUAL, CORE, RUNTIME, SCRIPT_REF, THREADS, GALLERY]),
        "physical": {
            "quantity": int(right["bulbs"].split("(", 1)[1].split(")", 1)[0]),
            "notes": (
                f"Right half of the Left/Right relay pair on printed drive {drive}; the left half "
                f"is published at address {drive}. Drives {right['bulbs']} ({right['placement']}). "
                "PinMAME types the whole 25-32 block uniformly as No. 89 flashers, and this "
                "machine's printed Special Coil Wiring Diagram agrees on every one of the eight "
                f"drives. {drive_line(entry, drive)} {FLASHER_SOCKETS[address]}"
                + (" The lamps printed INSERT stand on the backbox insert and have no playfield position." if "insert" in right["placement"] else "")
            ),
        },
        "wiring": branch_wiring(entry, "right"),
    }
    outputs.append(record)

# --- Public 33-44: inert on this platform ---------------------------------------------------
for address in range(33, 45):
    reason = ("core_getSol only serves 33-36 for GEN_ALLWPC/GEN_SAM, and this game is GEN_DEDMD32"
              if address <= 36 else
              "the S11 'extra' block at 37-44 is written only under S11_SNDOVERLAY or "
              "S11_PRINTERLINE, and lw3GameData sets gameSpecific1 = 0")
    outputs.append({
        "id": f"coil.inert-{address}",
        "label": f"Inert Solenoid Address {address}",
        "kind": "virtual",
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}],
        "availability": "unused",
        "provenance": prov("validated", [CORE]),
        "physical": {"notes": f"Always reads 0 on this machine: {reason}."},
        "spatial": not_applicable("virtual", [CORE]),
    })

# --- Public 45-48: synthesised lower flipper coils -------------------------------------------
FLIPPERS = {45: ("Synthetic Lower Right Flipper Power", "right"), 46: ("Synthetic Lower Right Flipper Hold", "right"),
            47: ("Synthetic Lower Left Flipper Power", "left"), 48: ("Synthetic Lower Left Flipper Hold", "left")}
for address, (label, side) in FLIPPERS.items():
    flip = TRANSCRIPTION["flipper_solenoids"][side]
    outputs.append({
        "id": f"coil.flipper-{address}",
        "label": label,
        "kind": "virtual",
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}],
        "availability": "used",
        "provenance": prov("validated", [MANUAL, CORE]),
        "physical": {
            "part_number": flip["coil_type"],
            "notes": (
                "Not a CPU-driven output on this machine. lw3GameData declares no FLIP_SOL, so "
                "core.c:1746-1753 synthesises these bits whenever the switched-solenoid enable is on "
                "and the corresponding cabinet button bit of PinMAME's flipper column is set: public "
                f"{82 if side == 'right' else 84}, the same bit core_updateSw copies into matrix switch "
                f"{16 if side == 'right' else 15}. Power and hold therefore assert and "
                "release together and are not independently controllable; a recreation must not "
                "model them as two separate coils. The physical coils are driven from the "
                "Flipper PCB, which the manual documents in its own unnumbered 'Flipper "
                "Solenoids' table listing a left and a right flipper only - there is no upper "
                "flipper of either hand."
            ),
        },
        "wiring": {
            "board": "Flipper PCB",
            "control_wire": flip["control"]["wire"],
            "control_connection": flip["control"]["connector"],
            "power_wire": flip["power"]["wire"],
            "power_connection": flip["power"]["connector"],
        },
        "spatial": not_applicable("virtual", [MANUAL, CORE]),
    })

# --- Public 49, 50 ---------------------------------------------------------------------------
for address, label, note in (
    (49, "Simulation Ball Shooter", "CORE_FIRSTSIMSOL is 49; a simulator slot, not machine hardware."),
    (50, "Reserved Solenoid 50", "The last address below CORE_FIRSTCUSTSOL; lw3GameData declares custSol = 0, so nothing is published from 51 upward."),
):
    outputs.append({
        "id": f"coil.reserved-{address}",
        "label": label,
        "kind": "virtual",
        "binding": {"group": "pinmame.output.solenoid", "device": address},
        "aliases": [{"namespace": "pinmame.solenoid", "value": str(address)}],
        "availability": "unused",
        "provenance": prov("validated", [CORE]),
        "physical": {"notes": note},
        "spatial": not_applicable("virtual", [CORE]),
    })

# --- Lamps 1-64 -------------------------------------------------------------------------------
# Every one of the 64 matrix positions is populated on this machine: the printed chart carries no
# "Not Used" cell anywhere, which is unusual and worth stating rather than assuming.
# The chart prints 3, 6, 9, 12 and 15 Million for the row at the flippers. The ROM's lamp test and the
# playfield's own windows read 5, 10, 15, 20 and 25.
LAMP_LABELS = {49: "5 Million", 50: "10 Million", 51: "15 Million", 52: "20 Million", 53: "25 Million"}
LAMP_NOTES = {
    **{address: (f"The chart prints '{LAMPS[str(address)]['name']}'; the ROM's Lamp Test and the window in the playfield both read "
                 f"{label}, which is used here.") for address, label in LAMP_LABELS.items()},
    7: "Two bulbs: one below the FIRE UZI window, one in the plastic cap at the end of the ball launcher's gun over the shooter lane.",
    9: "Two bulbs, one below each START GETAWAY window.",
    18: "Two bulbs, one below each badge at the outlanes.",
    27: "Two bulbs, one in each SUPER SPIN sign over the spinners. The red subway windows in the board belong to the flash lamps of public 27 and 32.",
    **{address: "One of the three round lights in the sign on the building over the ramp's entrance." for address in (41, 42, 43)},
    44: "The red lamp in the building's tower. The plastic at its dome reads MULTIBALL READY.",
}
for address in range(1, 65):
    record = LAMPS[str(address)]
    device_id = f"lamp.matrix-{address}"
    is_cabinet = record["name"].startswith("Cab.")
    entry = {
        "id": device_id,
        "label": LAMP_LABELS.get(address, record["name"]),
        "kind": "lamp",
        "binding": {"group": "pinmame.output.lamp", "device": address},
        "aliases": [{"namespace": "pinmame.lamp", "value": str(address)},
                    {"namespace": "manual.address", "value": str(address)}],
        "availability": "used",
        "provenance": prov("validated", [MANUAL, CORE, SCRIPT_REF, RUNTIME]),
        "physical": {"notes": f"Printed lamp-matrix column {record['column']}, row {record['row']}."},
        "wiring": {
            "board": "CPU Board",
            "driver_transistor": record["column_drive"]["transistor"],
            "drive_wire": record["column_drive"]["wire"],
            "drive_connection": record["column_drive"]["connector"],
            "return_wire": record["row_return"]["wire"],
            "return_connection": record["row_return"]["connector"],
            "return_component": record["row_return"]["transistor"],
        },
    }
    if address in LAMP_NOTES:
        entry["physical"]["notes"] += " " + LAMP_NOTES[address]
    if address in (7, 9, 18, 27):
        entry["physical"]["quantity"] = 2
        entry["provenance"]["source_refs"] += [THREADS]
    if is_cabinet:
        entry["roles"] = ["cabinet.start"]
        entry["spatial"] = not_applicable("cabinet_or_service", [MANUAL])
    outputs.append(entry)

displays = [{
    "id": "display.dmd",
    "label": "128x32 Dot Matrix Display",
    "kind": "dmd",
    "width": 128,
    "height": 32,
    "provenance": prov("validated", [CORE, MANUAL, ADDENDUM]),
    "spatial": not_applicable("cabinet_or_service", [CORE, MANUAL]),
}]
# The manual as printed is WRONG about this and the addendum is what fixes it. Printed page 23
# says the display is 32x64; the factory addendum of 2 July 1992 states "The display is made up of
# 32 X 128 Dots not 32 X 64 Dots", which is what pinned PinMAME independently declares through
# de_128x32DMD and SNDBRD_DEDMD32 under GEN_DEDMD32. Without the addendum the manual and the
# emulator would appear to disagree, and the manual would have been the wrong side to believe.

mechanisms = [
    {
        "id": "mechanism.ball-trough",
        "label": "Ball Trough",
        "kind": "kicker",
        "actuators": ["coil.driver-1", "coil.driver-2"],
        "sensors": ["switch.matrix-10", "switch.matrix-11", "switch.matrix-12", "switch.matrix-13"],
        "behavior": (
            "Outhole at 10 feeding a three-position trough at 11-13. The manual wires printed drive "
            "1 to the Outhole coil and drive 2 to the Trough Eject coil, and the retained script "
            "binds SolCallback(1) to SolTrough and SolCallback(2) to SolRelease, so the manual and "
            "the script agree on both actuators. The outhole coil kicks the drained ball from the front "
            "end over the wires of 11 and 12 to 13 at the rear end, and the eject coil lifts the ball at 13 "
            "into the shooter lane, where it closes 14. Three balls fill 11, 12 and 13. The table's three "
            "kickers stand farther apart than the balls of a real trough."
        ),
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.center-drop-bank",
        "label": "Center Drop Target Bank",
        "kind": "drop_target_bank",
        "actuators": ["coil.driver-6"],
        "sensors": ["switch.matrix-25", "switch.matrix-26", "switch.matrix-27"],
        "behavior": (
            "Three drop targets printed Center Drop Tar. Left/Mid./Right at 25-27, reset as a bank. "
            "These are genuinely drop targets rather than standups: the retained script builds a "
            "DropTarget instance per address (DT25, DT26, DT27) and binds the reset coil through "
            "SolCallback(6) = dtMSolDropUp. The drive table calls the left relay half 'LEFT 3 "
            "BANK', but the same manual's printed-page-28 location drawing places callout 6L "
            "beside the physical center bank, so the label denotes the relay half rather than a "
            "left-side playfield bank."
        ),
        "positions": [
            {"id": "mechanism.center-drop-bank.left", "label": "Center Drop Tar. Left", "sensors": ["switch.matrix-25"]},
            {"id": "mechanism.center-drop-bank.middle", "label": "Center Drop Tar. Mid.", "sensors": ["switch.matrix-26"]},
            {"id": "mechanism.center-drop-bank.right", "label": "Center Drop Tar. Right", "sensors": ["switch.matrix-27"]},
        ],
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.right-drop-bank",
        "label": "Right Drop Target Bank",
        "kind": "drop_target_bank",
        "actuators": ["coil.driver-7"],
        "sensors": ["switch.matrix-33", "switch.matrix-34", "switch.matrix-35"],
        "behavior": (
            "Three drop targets printed Right Drop Tar. Top/Mid./Bot. at 33-35, reset as a bank by "
            "printed drive 7 ('Right 3 Bank'). The script agrees on both counts: DT33/DT34/DT35 are "
            "DropTarget instances and SolCallback(7) is dtRSolDropUp."
        ),
        "positions": [
            {"id": "mechanism.right-drop-bank.top", "label": "Right Drop Tar. Top", "sensors": ["switch.matrix-33"]},
            {"id": "mechanism.right-drop-bank.middle", "label": "Right Drop Tar. Mid.", "sensors": ["switch.matrix-34"]},
            {"id": "mechanism.right-drop-bank.bottom", "label": "Right Drop Tar. Bot.", "sensors": ["switch.matrix-35"]},
        ],
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.left-four-bank",
        "label": "Left 4 Bank Targets",
        "kind": "other",
        "actuators": [],
        "sensors": ["switch.matrix-17", "switch.matrix-18", "switch.matrix-19", "switch.matrix-20"],
        "behavior": (
            "Four stationary stand-up targets printed Left 4 Bank Top 4 / Mid. 3 / Mid. 2 / Bot. "
            "1 at 17-20. The switch-parts table assigns all four ordinary stand-up target part "
            "180-5082-06, the printed coil inventory carries no reset drive for them, and the "
            "retained script models them as hit targets rather than DropTarget instances. They "
            "therefore have no actuator."
        ),
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.mars-light",
        "label": "Mars Light Beacon",
        "kind": "motorized",
        "actuators": ["coil.driver-14"],
        "sensors": [],
        "behavior": (
            "A rotating beacon outside the playfield. The Special Coil Wiring Diagram draws the MARS LIGHT on "
            "drive 14's BRN-BLU line, with a 1 AMP S.B. fuse to PSCN 4 in its other lead, and ends drive 13's "
            "line open beside 'NO COIL AT THIS LOCATION'. The ROM's Cycling Coils test names 14 'LIGHT: MARS' "
            "and 13 'COIL: NOT USED', and the script binds SolCallback(14) to SolRotateBeacons."
        ),
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.ball-locks",
        "label": "Ball Lock Ejects",
        "kind": "kicker",
        "actuators": ["coil.driver-4", "coil.driver-5"],
        "sensors": ["switch.matrix-32", "switch.matrix-40"],
        "behavior": (
            "Two eject assemblies, printed Left Eject on drive 4 and Right Eject on drive 5, with "
            "the Right Saucer at switch 32 and the Left Saucer at switch 40. The script binds them "
            "as two cvpmBallStack devices, SolCallback(4) = bsLock.SolOut and SolCallback(5) = "
            "bsLock2.SolOut. The same script explicitly initializes bsLock with sw40 and bsLock2 "
            "with sw32, so drive 4 pairs with the Left Saucer and drive 5 with the Right Saucer; "
            "the manual and script agree on both complete sensor-to-actuator paths."
        ),
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.vertical-up-kicker",
        "label": "Vertical Up-Kicker",
        "kind": "kicker",
        "actuators": ["coil.driver-15"],
        "sensors": ["switch.matrix-31"],
        "behavior": (
            "The VUK at switch 31, kicked by printed drive 15 which the manual wires at +50 V "
            "through Q2. The script agrees: SolCallback(15) is VukTopPop."
        ),
        "provenance": prov("validated", [MANUAL, SCRIPT_REF]),
    },
    {
        "id": "mechanism.kickback",
        "label": "Kickback",
        "kind": "kicker",
        "actuators": ["coil.driver-22"],
        "sensors": [],
        "behavior": (
            "Printed drive 22 is 'Kickback (See Schematic)' among the switched solenoids, and the "
            "script binds SolCallback(22) to SolKickback. The superseded legacy migrated record "
            "also names address 22 Kickback, so all three agree."
        ),
        "provenance": prov("validated", [MANUAL, SCRIPT_REF, LEGACY]),
    },
    {
        "id": "mechanism.turbo-bumpers",
        "label": "Turbo Bumpers",
        "kind": "other",
        "actuators": ["coil.driver-17", "coil.driver-18", "coil.driver-19"],
        "sensors": ["switch.matrix-44", "switch.matrix-45", "switch.matrix-46"],
        "behavior": (
            "Three pop bumpers. The switched-solenoid table gives Left, Center and Right Turbo "
            "Bumper on drives 17, 18 and 19, and the switch matrix gives the matching skirt "
            "switches at 44, 45 and 46, each side agreeing on the left/center/right ordering."
        ),
        "positions": [
            {"id": "mechanism.turbo-bumpers.left", "label": "Left Turbo Bumper", "sensors": ["switch.matrix-44"]},
            {"id": "mechanism.turbo-bumpers.center", "label": "Center Turbo Bumper", "sensors": ["switch.matrix-45"]},
            {"id": "mechanism.turbo-bumpers.right", "label": "Right Turbo Bumper", "sensors": ["switch.matrix-46"]},
        ],
        "provenance": prov("validated", [MANUAL]),
    },
]

relationships = [
    {
        "id": f"relationship.left-right-relay-{drive}",
        "kind": "relay_gated",
        "source": "coil.driver-10",
        "destination": f"flasher.driver-{drive}-right",
        "provenance": prov("validated", [MANUAL, CORE]),
    }
    for drive in range(1, 9)
] + flipper_column_relationships(
    flip_swno=FLIP_SWNO, matrix_ids={15: "switch.matrix-15", 16: "switch.matrix-16"}, refs=(CORE,),
)

conflicts = []

# --- Drivers ----------------------------------------------------------------------------------
# The variant prose is DERIVED from the parsed ROM inventory rather than asserted, and a guard
# below refuses to build if a note fails to name a ROM that actually differs. An earlier machine
# in this project shipped "only the CPU game ROM differs" for 45 clones when it was untrue for
# eight of them, so the rule is enforced mechanically here instead of being remembered.
DRIVER_LABELS = {
    "lw3_208": "Lethal Weapon 3 (2.08)", "lw3_207": "Lethal Weapon 3 (2.07 Canadian)",
    "lw3_205": "Lethal Weapon 3 (2.05)", "lw3_203": "Lethal Weapon 3 (2.03)",
    "lw3_200": "Lethal Weapon 3 (2.00)", "lw3_e204": "Lethal Weapon 3 (2.04 English)",
    "lw3_208p": "Lethal Weapon 3 (2.08p, Voices Mod)",
    "lw3_300": "Lethal Weapon 3 (3.00 unofficial MOD)",
    "lw3_301": "Lethal Weapon 3 (3.01 unofficial MOD)",
}
ROOT_DRIVER = "lw3_208"
# Years come from the catalog rather than being typed: this is a 1992 machine, and three of its
# nine drivers are later software (a 2013 voices mod and two 2020 community rulesets). An earlier
# revision hard-coded 1991 for all nine, which was Batman's year.
DRIVER_YEARS = {
    "lw3_200": "1992", "lw3_203": "1992", "lw3_205": "1992", "lw3_207": "1992",
    "lw3_208": "1992", "lw3_e204": "1992", "lw3_208p": "2013",
    "lw3_300": "2020", "lw3_301": "2020",
}
_root = ROM_SETS[ROOT_DRIVER]["roms"]
# Six ROMs per set on this machine, not Batman's four: the 128x32 display needs two
# display ROMs (drom1/drom0) where the 128x16 needed one.
# All six ROM roles, not three. The Voices Mod differs only in two SOUND ROMs, so a
# three-role comparison silently called it byte-identical to the root.
_ROLES = ("CPU", "display 1", "display 0", "sound U7", "sound U17", "sound U21")

drivers = []
for driver_id in sorted(ROM_SETS):
    roms = ROM_SETS[driver_id]["roms"]
    macro = ROM_SETS[driver_id]["macro"]
    if driver_id == ROOT_DRIVER:
        note = (
            "Clone-tree root and the latest shipped production firmware. Every lw3_* set shares one "
            "lw3GameData through PinMAME's CORE_GAMEDEF macro, so all nine present identical "
            "playfield hardware and identical public addresses. Three of the nine are later "
            "software rather than factory releases - a 2013 voices mod and two 2020 community "
            "rulesets - which run on this same physical machine and so remain driver variants of "
            "it rather than new games."
        )
    else:
        differing = [(role, mine) for role, mine, theirs in zip(_ROLES, roms, _root) if mine != theirs]
        if differing:
            note = "Differs from the root in " + ", ".join(
                f"the {role} ROM ({rom})" for role, rom in differing) + "."
        else:
            note = "Byte-identical ROM set to the root."
        if macro != ROM_SETS[ROOT_DRIVER]["macro"]:
            note += (f" Also uses a different ROM layout macro ({macro} rather than "
                     f"{ROM_SETS[ROOT_DRIVER]['macro']}), which changes how the CPU images are "
                     "loaded but not the hardware.")
        note += (" The shared lw3GameData means the address model is unchanged.")
        if DRIVER_YEARS[driver_id] != "1992":
            note += (f" PinMAME dates this set {DRIVER_YEARS[driver_id]}: it is later software for "
                     "the same physical machine, not a new game.")
    drivers.append({
        "id": driver_id,
        "description": DRIVER_LABELS[driver_id],
        "year": DRIVER_YEARS[driver_id],
        "manufacturer": "Data East",
        "flags": 0,
        "physical_compatibility": "identical",
        "variant_notes": note,
        **({} if driver_id == ROOT_DRIVER else {"clone_of": ROOT_DRIVER}),
    })

# Fail closed. A note that does not name a ROM which genuinely differs is a silent lie, and this
# is the only thing standing between the parsed inventory and the published prose.
for _driver in drivers:
    _roms = ROM_SETS[_driver["id"]]["roms"]
    for _role, _mine, _theirs in zip(_ROLES, _roms, _root):
        if _mine != _theirs and _mine not in _driver["variant_notes"]:
            raise SystemExit(
                f"{_driver['id']}: {_role} ROM {_mine} differs from the root but the note omits it")

sources = [
    {
        "id": CATALOG, "kind": "pinmame_catalog",
        "uri": "https://github.com/vpinball/pinmame",
        "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb",
        "locator": "PinmameGetGames", "license": "BSD-3-Clause",
        "attribution": "PinMAME contributors",
    },
    {
        "id": CORE, "kind": "pinmame_core",
        "uri": "https://github.com/vpinball/pinmame",
        "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb",
        "locator": "src/wpc/degames.c; src/wpc/s11.c; src/wpc/s11.h; src/wpc/core.c; src/wpc/core.h; src/wpc/dedmd.c; src/wpc/desound.c",
        "license": "BSD-3-Clause", "attribution": "PinMAME contributors",
    },
    {
        "id": MANUAL, "kind": "manual",
        "uri": "external:pinmame-manual-cache/by-machine/data-east.lethal-weapon-3.1992/contributor-supplied/Lethal_Weapon_3_OPS.pdf",
        "locator": "Lethal_Weapon_3_OPS.pdf; PDF 2, printed pages 24-29 (PDF 28-33) and PDF 63; contributor-supplied scan, 93 pages, no text layer",
        "sha256": TRANSCRIPTION["document_sha256"],
        "original_filename": "Lethal_Weapon_3_OPS.pdf",
        # A hash proves the local copy has not changed; it says nothing about what the document
        # said, and this manual is a 93-page image-only scan nobody else can grep. The regions
        # actually read are transcribed beside the definition and digest-checked.
        "excerpts": [
            {
                "id": "excerpt.lethal-weapon-3.switch-matrix",
                "locator": "printed pages 24-25 (PDF 28-29), Switch Matrix Chart and complete Switch Part Numbers table",
                "path": "evidence/excerpts/data-east.lethal-weapon-3.1992/switch-matrix.md",
                "sha256": EXCERPT_HASHES["switch-matrix.md"],
                "image": "evidence/excerpts/data-east.lethal-weapon-3.1992/switch-matrix.webp",
                "image_sha256": EXCERPT_IMAGE_HASHES["switch-matrix.webp"],
                "image_derivation": "Lethal_Weapon_3_OPS.pdf page 28, crop box 0.09,0.4,0.955,0.878, scanned page rendered at its native resolution (embedded image xref 135, 2552px across 8.51in), rendered at 116 dpi, capped to 850px wide, 851x613 WebP quality 80",
                "method": "manual",
                "transcribed_by": "curator, read from a 400 dpi render; this document has no text layer",
                "reviewed": True,
            },
            {
                "id": "excerpt.lethal-weapon-3.lamp-matrix",
                "locator": "printed page 26 (PDF 30), Lamp Matrix Chart",
                "path": "evidence/excerpts/data-east.lethal-weapon-3.1992/lamp-matrix.md",
                "sha256": EXCERPT_HASHES["lamp-matrix.md"],
                "image": "evidence/excerpts/data-east.lethal-weapon-3.1992/lamp-matrix.webp",
                "image_sha256": EXCERPT_IMAGE_HASHES["lamp-matrix.webp"],
                "image_derivation": "Lethal_Weapon_3_OPS.pdf page 30, crop box 0.09,0.445,0.955,0.878, scanned page rendered at its native resolution (embedded image xref 145, 2552px across 8.51in), rendered at 116 dpi, capped to 850px wide, 851x555 WebP quality 80",
                "method": "manual",
                "transcribed_by": "curator, read from a 400 dpi render; this document has no text layer",
                "reviewed": True,
            },
            {
                "id": "excerpt.lethal-weapon-3.coil-drivers",
                "locator": "printed pages 28-29 (PDF 32-33), CPU Controlled Auxiliary Solenoids, Flipper Solenoids and the Special Coil Wiring Diagram",
                "path": "evidence/excerpts/data-east.lethal-weapon-3.1992/coil-drivers.md",
                "sha256": EXCERPT_HASHES["coil-drivers.md"],
                "image": "evidence/excerpts/data-east.lethal-weapon-3.1992/coil-flash-location.webp",
                "image_sha256": COIL_LOCATION_IMAGE_SHA256,
                "image_derivation": "Lethal_Weapon_3_OPS.pdf page 32, rendered at 600 dpi with pdftoppm; 1600x3600-pixel crop at +500+2670, reduced to 900px wide grayscale, quality 25 WebP",
                "method": "manual",
                "transcribed_by": "curator, read from 400 dpi renders; this document has no text layer",
                "reviewed": True,
            },
            {
                "id": "excerpt.lethal-weapon-3.cpu-jumper-j8",
                "locator": "CPU Jumper Table row for this game (PDF 2) and J8 on CPU Board Logic Diagram sheet 2 of 4 (printed page 52, PDF 63)",
                "path": "evidence/excerpts/data-east.lethal-weapon-3.1992/cpu-jumper-j8.md",
                "sha256": EXCERPT_HASHES["cpu-jumper-j8.md"],
                "method": "manual",
                "transcribed_by": "curator, read from page renders; this document has no text layer",
                "reviewed": True,
            },
        ],
        "license": "NOASSERTION", "rights": "NOASSERTION",
        "attribution": "Data East Pinball, Inc.",
    },
    {
        # A primary factory correction to the manual, not a secondary commentary on it. Its most
        # consequential line is the display: the manual as printed says 32x64 and is simply wrong.
        "id": ADDENDUM, "kind": "service_bulletin",
        "uri": "external:pinmame-manual-cache/by-machine/data-east.lethal-weapon-3.1992/contributor-supplied/LW3Addendum.pdf",
        "locator": "LW3Addendum.pdf; 2 pages dated 2 July 1992; text changes to printed pages 19 and 23, parts changes to 30-41, and a flipper-assembly parts illustration",
        "sha256": ADDENDUM_SHA256,
        "original_filename": "LW3Addendum.pdf",
        # The addendum's excerpt hangs off the addendum, not off the manual. An earlier revision
        # attached it to the operations-manual source, so the digest described a document that
        # source did not name.
        "excerpts": [{
            "id": "excerpt.lethal-weapon-3.addendum",
            "locator": "factory addendum of 2 July 1992, both pages",
            "path": "evidence/excerpts/data-east.lethal-weapon-3.1992/addendum.md",
            "sha256": EXCERPT_HASHES["addendum.md"],
            "image": "evidence/excerpts/data-east.lethal-weapon-3.1992/addendum.webp",
            "image_sha256": EXCERPT_IMAGE_HASHES["addendum.webp"],
            "image_derivation": "LW3Addendum.pdf page 1, crop box 0.035,0.03,0.955,0.94, scanned page rendered at its native resolution (embedded image xref 6, 3296px across 10.99in), rendered at 109 dpi, capped to 850px wide, 851x1089 WebP quality 80",
            "method": "manual",
            "transcribed_by": "curator, read from the contributor-supplied addendum",
            "reviewed": True,
        }],
        "license": "NOASSERTION", "rights": "NOASSERTION",
        "attribution": "Data East Pinball, Inc.",
    },
    {
        "id": TABLE, "kind": "vpx_table",
        "uri": "external:pinmame-vpx-sources/data-east/lethal-weapon-3-1992/Lethal%20Weapon%203%20%28Data%20East%201992%29%20VPW%202.0.vpx",
        "locator": "retained known-working recreation, VPW 2.0; playfield 952 x 2162",
        "sha256": HASHES["table_sha256"],
        "known_working": True,
        "license": "NOASSERTION", "rights": "NOASSERTION",
        "attribution": "VPW; the table script credits tomate, apophis, iaakki, mcarter78, DGrimmReaper, fluffhead and Wylte",
    },
    {
        "id": SCRIPT_REF, "kind": "vpx_script",
        "uri": "external:pinmame-vpx-sources/data-east/lethal-weapon-3-1992/Lethal%20Weapon%203%20%28Data%20East%201992%29%20VPW%202.0.vbs",
        "locator": "table script; vpmMapLights AllLamps binding, SolCallback/SolModCallback map and Controller.Switch handlers",
        "sha256": HASHES["script_sha256"],
        "known_working": True,
        "license": "NOASSERTION", "rights": "NOASSERTION",
        "attribution": "VPW; the table script credits tomate, apophis, iaakki, mcarter78, DGrimmReaper, fluffhead and Wylte",
    },
    {
        "id": VPM_DE_LIBRARY_SOURCE, "kind": "vpx_script",
        "uri": VPM_DE_LIBRARY_URI,
        "original_filename": "de.vbs", "sha256": VPM_DE_SHA256, "acquired_at": "2026-09-25T23:32:01Z",
        "locator": (
            "The VPinMAME script library the retained table loads at runtime (script.vbs line 114 LoadVPM "
            "\"03060000\", \"DE.VBS\", 3.36; DE.VBS executes core.vbs), retained from the contributor's working "
            f"installation together with core.vbs (SHA-256 {VPM_CORE_SHA256}). DE.VBS defines swLRFlip = 82 and "
            "swLLFlip = 84 and sets them from the flipper keys in vpmKeyDown/vpmKeyUp, and names the staged upper "
            "flipper keys swURFlip/swULFlip at 86 and 88."
        ),
        "license": "NOASSERTION", "attribution": "VPinMAME / Visual Pinball script-library maintainers",
        "rights": "NOASSERTION",
        "excerpts": [
            {
                "id": "excerpt.lethal-weapon-3.vpm-script-library-flippers",
                "locator": "de.vbs lines 33-36, 62-79 and 94-111; core.vbs lines 2061-2062 and 2090; script.vbs lines 114, 336, 919-948 and 951-970",
                "path": "evidence/excerpts/data-east.lethal-weapon-3.1992/vpm-script-library-flippers.md",
                "sha256": VPM_EXCERPT_SHA256,
                "method": "manual", "transcribed_by": "curator, read from the library and script files", "reviewed": True,
            },
        ],
    },
    {
        "id": EXTRACTION, "kind": "vpx_table",
        "uri": "external:pinmame-vpx-sources/data-east/lethal-weapon-3-1992/extraction-manifest.json",
        "locator": (f"vpxtool extraction of the retained table, {HASHES['extraction_file_count']} files, "
                    f"{HASHES['extraction_total_bytes']} bytes; the manifest's own manifest_sha256 field is "
                    f"{HASHES['manifest_sha256']} and is recomputable by the algorithm the file states"),
        "sha256": HASHES["manifest_file_sha256"],
        "license": "NOASSERTION", "rights": "NOASSERTION",
        "attribution": "VPW; the table script credits tomate, apophis, iaakki, mcarter78, DGrimmReaper, fluffhead and Wylte",
    },
    {
        "id": LEGACY, "kind": "legacy_json",
        "uri": "https://github.com/vpinball/pinmame-game-defs",
        "revision": "4ea106d080728648a693af3b4dcabb091eee0a02",
        "locator": "games/lw3.json; origin=vbscript-parser",
        "attribution": "pinmame-game-defs contributors",
    },
    {
        "id": RUNTIME, "kind": "runtime_scenario",
        "uri": f"repo:{RUNTIME_PATH}", "sha256": RUNTIME_SHA256,
        "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
        "locator": ("lw3_208, CPU 2.08 and display A2.06: Active Switch Test with every address closed alone, Lamp Test and Cycling Coils. "
                    f"Every name with its picture is in tools/lethal_weapon_3_runtime.json, SHA-256 {RUNTIME_SEED_SHA256}; raw runs under "
                    "external:pinmame-review-artifacts/data-east.lethal-weapon-3.1992/session-20261224"),
        "acquired_at": "2026-12-24T23:00:00Z", "attribution": "PinMAME game definition curator",
    },
] + [
    {
        "id": source, "kind": "human_review", "uri": page, "sha256": digest, "acquired_at": acquired,
        "locator": f"{what}, retained at external:pinmame-manuals/{folder.as_posix()}. The digest is that of the folder's manifest; sources.json there gives every picture's address and digest.",
        "license": "NOASSERTION", "rights": "NOASSERTION",
        "attribution": "Pinside members; the post or picture number is in each file name",
        "excerpts": [
            {"id": f"excerpt.lethal-weapon-3.{name}", "locator": locator, "path": f"evidence/excerpts/data-east.lethal-weapon-3.1992/{name}.md",
             "sha256": EXCERPT_HASHES[f"{name}.md"], "method": "manual", "reviewed": True,
             "transcribed_by": "Curator visual inspection of the pictures and direct reads of retained source data"}
            for name, locator in (
                ("owner-photographs", "What each picture shows: flash lamp sockets and their wires, the launcher's gun, raised lamps, trough, illumination"),
                ("spatial-method", "Table identity, photo register, cameras, the part that marks each device, extrapolated and unused reads"))
        ],
    }
    for source, page, acquired, what, (_, folder, digest) in (
        (THREADS, "https://pinside.com/pinball/forum/topic/dataeast-leathal-weapon-3-lw3-club-join-if-you-have-one-or-haf-one", "2026-12-24T21:46:34Z",
         "Owners' photographs from Pinside forum posts", spatial_evidence.FOLDERS["threads"]),
        (GALLERY, "https://pinside.com/pinball/machine/lethal-weapon-3/gallery", "2026-12-24T21:34:33Z",
         "Photographs from the Pinside machine gallery", spatial_evidence.FOLDERS["gallery"]))
]

definition = {
    "format": "pinmame-machine-definition",
    "schema_version": 2,
    "machine": {
        "id": "data-east.lethal-weapon-3.1992",
        "name": "Lethal Weapon 3",
        "manufacturer": "Data East",
        "year": 1992,
        "kind": "physical_pinball",
        "ipdb_id": 1433,
        "opdb_id": "GRokL-MQP78",
    },
    "controller": {
        "platform": "pinmame.dataeast",
        "hardware_generation": "0x4000",
        "inversion_applied_by_emulator": True,
    },
    "coverage": {
        "status": "partial",
        "dimensions": {
            "catalog_identity": "validated",
            "address_enumeration": "validated",
            "semantic_naming": "validated",
            "physical_wiring": "validated",
            "mechanisms": "validated",
            "variant_coverage": "validated",
            "recreation_knowledge": "validated",
            "spatial_placement": "observed",
        },
        "missing": ["spatial_placement"],
    },
    "drivers": drivers,
    "inputs": inputs,
    "outputs": outputs,
    "displays": displays,
    "mechanisms": mechanisms,
    "relationships": relationships,
    "conflicts": conflicts,
    "sources": sources,
    "knowledge": {"path": "knowledge/data-east/lethal-weapon-3-1992.md", "status": "partial"},
}

# --- Spatial placements and report --------------------------------------------------------------
# Every placement comes from the photo register or the cameras of the spatial module, which refuses a
# device that is left without a spatial disposition.
spatial_evidence.apply(definition, ROOT)
spatial_report = spatial_evidence.report(definition, ROOT)

# --- Knowledge note ---------------------------------------------------------------------------
# ROM-level knowledge from the Total Recall re-theme's lw3_301 campaign (5 Sep - 3 Oct 2026),
# retained under review-artifacts/lethal-weapon-3-rom-state-2026-10-03/ in the working root.
# Firmware evidence only: nothing here feeds the definition, and none of it is promoted.
ROM_KNOWLEDGE = """## ROM-internal game state and operator settings

Everything in this section and the next is **contributor-reported candidate/observed firmware evidence**, gathered for a Total Recall re-theme of this table between 5 September and 3 October 2026 and listed under "ROM-level sources" at the end of this note. It asserts nothing about physical devices, wiring, polarity or placement, and none of it is promoted into the definition. Each fact names its proof:

- **code**: read from a 6800 disassembly of the CPU ROM;
- **rig**: observed in VPinMAME driven headlessly through its COM controller, with switches closed in the order a ball would trip them and no VPX, physics or ball, at about 10.7x real time unless stated;
- **prediction**: a value stated before the run and then produced by the ROM in the rig;
- **map**: `lw3_208.map.json` from tomlogic's Pinball Memory Maps project, whose ROM list includes both `lw3_208` and `lw3_301`.

**ROM scope.** The work ran on `lw3_301`, the unofficial 3.01 fan patch (CPU 3.01 and display 3.00 over the unchanged 2.08 sound ROMs), not on factory firmware. For addresses and routines, only two things were checked on `lw3_208`: the tomlogic base fields, which that map was written for, and the music-selection window below; every other address and routine here is verified on `lw3_301` only. The sound-command evidence spans both: captures before 5 September 2026 are `lw3_208`, later ones `lw3_301`, and the two share their sound ROMs. The patch's own code occupies the top of ROM, including 0xFCE1 and 0xFD00-0xFFFF; 0xFD00 is not its lower boundary. The start-of-ball save, Leo award 20 and the 0xFD43 award-0 hook do not exist in this form on 2.08. The operator strings were read from the 3.00 display ROM `lw3drom1.300`, not from 2.08's `lw3drom1.a26`.

**Address space.** The main CPU is a 6808 with 8 KB of RAM at 0x0000-0x1FFF, and reset clears everything below 0x1600, so 0x1600-0x1FFF is the battery-backed part (code). `Controller.NVRAM` returns 8238 bytes on this driver, and every RAM address below is a raw index into it: tomlogic's offsets read correctly unshifted and wrong when shifted by the 46-byte difference (rig). Data East's `ChangedNVRAM` returns no array, so a table polls and diffs the full image. 0x2C00 and 0x3402 are I/O ports, not RAM.

### Game state

| Address | Meaning | Encoding | Proof |
| --- | --- | --- | --- |
| 0x01A2 | current player; 0 means no game is running | int | map; rig |
| 0x01A3 | current ball | int | map; rig |
| 0x01A5 | players in the game | int | map; rig |
| 0x01C1 + i, then 0x01B1 + 4i to 0x01B4 + 4i | player i+1 score (i = 0-3), five BCD bytes, the most significant held apart from the other four | bcd | map |
| 0x16CE | credits | bcd | map; rig |
| 0x0024 bit 7 | EXTRA BALL lit: lamp 40's blink-plane bit, the ROM's own lit state; light shows do not touch it | bit | code + rig |
| 0x01C5 | extra balls pending (shoot again) | int | code |
| 0x01C6 | start-of-ball save summary: 0x01 armed, 0x09 expired, bit 7 set once the save is spent; cleared at the next ball. Other task/transitional values occur; this is not an exhaustive encoding | flags | code + rig, 3.01 only |
| 0x0810-0x0813 | ball time, four BCD bytes of seconds, ticked once a second and paused while a ball is held in a saucer | bcd | code + rig, 3.01 only |
| 0x04D6 | match number, written at 0xDA78 from the high nibble of 0x03E3 | bcd | code + one rig sighting |
| 0x0183 | byte the CPU stages for the display board; see "Display and attract" | raw | rig; meanings retracted |
| 0x0184 / 0x0185 | next sound command / last command sent | raw | code |

Lamp state lives in two planes: lamp n is bit `(n-1) & 7` of byte `0x18 + ((n-1) >> 3)` (on) and of `0x20 + ((n-1) >> 3)` (blink), and 0x0000-0x0007 hold the masks 0x01-0x80 (code). That is why 0x001B, the on-plane byte for lamps 25-32, steps 0/8/24/56/120 with the bonus-multiplier lamps 28-31; it is lamp output, not game state.

### Rule state

| Address | Meaning | Proof |
| --- | --- | --- |
| 0x140F | stunt rung. Between stunts it is the number completed this ball (0-5) and the next stunt is value + 1, wrapping 6 to 1; during a stunt it already holds the current rung, because the ROM increments it before dispatching | prediction: 9 of 9 over 10 cycles, all six rungs and the wrap; the cycle that started no stunt left it unchanged |
| 0x1406 / 0x1407 / 0x1408 | Lethal Weapon 1 / 2 / 3 collect latches: 0x80 this one is next, 0x01 collected, 0x00 idle. Completing the set resets 0x1406 to 0x80 and steps 0x140F; the LW1 collect arms 0x1407 at 0x8F82 and the LW2 (VUK) collect arms 0x1408 at 0x8FB7, so 0x1408 is armed only by the LW2 collect | code + rig |
| 0x1400-0x1405 | drop-bank completions, any bank in any order: the first sets 0x1400 and 0x1403, the second 0x1401 and 0x1404, the third 0x1402 and 0x1405 together with the pending-multiball byte 0x1019 | rig, 30 Sep re-run superseding a per-bank reading |
| 0x1018 / 0x1019 | multiball gate (0x81 while it runs) / multiball pending. Entry 0x7A8F requires 0x1018 = 0 and 0x1019 non-zero; the body at 0x7A9A clears 0x1019 | code + rig |
| 0x1420 | multiball status: incremented by the multiball body and read as a gate at 0x73B5, 0x7635, 0x779C, 0x8D38 and 0x8D4E; 0 outside multiball, 1 throughout every scripted multiball | code + rig |
| 0x1421 | jackpots collected this multiball, incremented in the collect routine | code + rig |
| 0x1422 | replays scored this game | code + one retained replay witness |
| 0x1423 | specials (free games) awarded this game | code |
| 0x1424 | extra balls earned this game | code |
| 0x1426 | Freeway ramps made, BCD, incremented at 0x781A | code + rig |
| 0x1429 | bonus multiplier: 0 means 1X, otherwise the literal 2, 4, 6 or 8 | rig |
| 0x142B | end-of-ball bonus, BCD in units of 10,000: paid = BCD x 10,000 x multiplier; zeroed the moment it is paid | prediction: 3 of 3 |
| 0x142E | 3 during a game and 0 outside; balls per game, or a balls-remaining count that never decremented in single-ball runs | rig, medium |
| 0x1409 | music track 0-2; it keeps its value across games | code + rig |
| 0x140A-0x140D | the selected track's four cue bytes, copied by 0xAD5F from the table at 0xAD84: select cue, play cue, 0x04, 0x05 | code |
| 0x10FA / 0x10FB | music-selection countdown, BCD | code + rig |
| 0x10FD / 0x10FE | ramp count at which the next ramp award comes / that award's code, from the table at 0xB0F5: 3, 7, 13, 21, 31, 43, 57, 73, 91 | code; no award at a listed count was checked in the rig. Every entry is odd, which fits the changelog's "awards on ODD ramp shots", but the changelog also lists 2.08's climbing ramp values as 3, 7, 14, 21, 31, 43, 57, 73, 91, 99 million, so counts against values is a reading of the code alone |
| 0x16F1 | ramps needed for EXTRA BALL LIT, 0 when the limit or lamp 40 forbids it | code; the separate role of 0x16F2 remains unresolved below |
| 0x109D | Leo Getz award index, 0-20 | code + rig |
| 0x10A4 | Leo award in progress | rig |
| 0x10A1 / 0x10A2 / 0x10A3 | super-wheel choice window (80 at open, held one second, then one tick per about 66 ms) / left-flipper award / right-flipper award | rig |
| 0x109E | pointer to the active Leo wheel table | rig |
| 0x1C84 / 0x1C85 | the machine's lifetime extra-ball percentage, computed at 0xBFF8 from the counters at 0x1C24 and 0x1C04 | code |

**Readings corrected by later evidence.** The 5 September map read 0x1422 as "double jackpot armed" and 0x1426 as "jackpot value level", both at medium confidence from two scripted multiballs. The 3 October code reading makes them replays this game and Freeway ramps made. Multiball jackpots are collected on the Freeway ramp, so a ramp counter steps once per jackpot and once more on the two-ramp double, which accounts for the earlier 0x1426 correlation. The retained `rec/jackpots2/nvram.npy` also corroborates the replay reading: at frame 7687, 0x1422 goes 0 to 1 as 0x1426 and 0x1421 both go 5 to 6 and the player-1 score rises from 162,235,270 to 207,485,270, crossing the configured replay thresholds of 175, 185, 195 and 205 million. Credits at 0x16CE rise from BCD 29 to 30 at frame 7688. The score and credit changes explain the earlier correlation with the double without making 0x1422 a double-jackpot flag. A 6 September note that 0x142B counts sinkhole visits is superseded by the 8 September bonus prediction.

**Retained-image correction.** `LW3_BLIND_SPOTS_ROM.md` reports 0x23 at 0x16F1, but direct reading of every retained `lw3_301` recording's `nvram.npy` gives 0x17 at both 0x16F1 and 0x16F2; the tournament-on run later zeroes both. The six retained `.nv.before` / `.nv.run` / `.nv.av_run` images also hold 0x17 at both addresses. That is 17 in BCD, consistent with the changelog's 17 ramps; the source's 0x23 is a copied reading error, not a discrepancy in the firmware.

**Unresolved.** The same source names the Freeway extra-ball target both 0x16F1 and 0x16F2 (the latter "starts at 17 on 3.01 and is re-derived from the lifetime percentage at ball start", 0xB036). Their equal values in the retained images do not settle their separate roles. 0x105C follows the stunt ladder with the values 5, 16, 21, 32, 37 and 80 and is not decoded. Freeway ramps are cleared at ball start unless 0x1E82 is non-zero (0xB0A0), a save flag whose menu entry is not tied. It is 0x01 in every retained image, so the source's code reading implies that the rig's setting preserves ramps across balls. The Uzi clip count, the Million Plus count and the Getaway hurry-up value produced no RAM candidate under any label tried; the contributor's reading, not demonstrated, is that the ROM keeps them as locals of tasks suspended in the coroutine sleep at 0x58D9, which an NVRAM image cannot show. The three-second Lethal Weapon 1 save and the five-second Tri-Ball save likewise have no countdown byte.

### Rules read from code

- **Start-of-ball save (3.01 only).** The once-a-second task at 0x43A8 calls 0xFCE1, which sets 0x01C6 from 0x0813 unless it is already 0x10 or above or has bit 7 set: 0 gives 0x00, 1-9 gives 0x01 (armed), 10 or more, or 0x0812 non-zero, gives 0x09 (expired). This summarizes that timed-save path; the retained samples also contain 0x02-0x05, 0x10-0x13 and 0x81-0x83/0x89, whose full task/transitional meanings are not decoded here. The drain path at 0xFE28 / 0xFE6E saves when 0x01C6 is 1-4: audit 0x1D44 FREEZE USED + 1, sound script 0x9E (heard as 0x51), 0x01C6 bit 7 set. While armed, seconds left = 10 - BCD(0x0813), and the window opens at the first playfield switch rather than at the serve. Rig: a drain at ball time 06 was saved; a drain at 20 was not. The 3.01 changelog gives 10 s at ball start (2.08: "4 switches"), 3 s after the LW1 eject outside Tri-Ball and 5 s at Tri-Ball start, and the contributor found no ball-save entry in the manual's adjustment table.
- **Extra ball.** One routine, 0x9694, lights it: lamp 40 to blink, display script 0xFC4C, light show 0xB0, sound script 0x98 (heard as 0x4F then 0xA6). It has two callers: Leo award 0 (0x968E via the patch hook 0xFD43), which bumps audit 0x1D24 EXBALL LIT FROM LEO about three seconds before the callout, and the ramp count at 0x783A, which bumps 0x1D20 EXBALL LIT FROM RAMP when 0x1426 reaches the target and lamp 40 is not lit. Collecting it (0x9275, then 0x5661) adds 1 to 0x1424 and 0x01C5, lights lamp 17 Shoot Again and bumps 0x1C24 while 0x1424 is under Ad 06; at the limit it pays 5,000,000 instead (0x56A1, a 3.01 rule).
- **Leo Getz wheel.** Each award has a predicate in the 21-entry table at 0x956B, and the wheel redraws until one passes, before any animation; the 1.3 s spin on the display is presentation only. Award 0's predicate (0x9662) refuses when Ad 06 is 0, an extra ball is pending, 0x1424 has reached Ad 06, the lifetime percentage has reached E Ad 42, or lamp 40 is already lit; award 19 (0x9637) adds a 50 % draw. The wheel tables are per ball at 0x94D0, 0x94E0 and 0x94F0, and ball 1's holds no award 0. Tournament mode skips the random number in the picker (0x6FE4). Rig: 0x109D is final about 50 ms after 0x10A4 rises, so read it at least two polls later; a 0 there is real only together with the 0x1D24 step.
- **Replay and special.** The score is compared with the replay levels at 0xDF65. The award follows Ad 04 (0x1E17): 1 gives an extra ball (0x1424 + 1 while under Ad 06); otherwise a credit, with 0x1422 + 1, while 0x1422 + 0x1423 is under Ad 05 (0x563B, knocker 0x47D3, display script 0xFC84). Leo award 1, SPECIAL, runs 0x56A7: Ad 04 = 0 pays nothing, 1 an extra ball, otherwise 0x1423 + 1; its predicate 0x96AE needs 0x1423 = 0 and a random draw. The retained replay witness above corroborates the credit case; the alternative award branches and special were not separately exercised in the rig.
- **Stunts.** Completing the Lethal Weapon 1-2-3 set starts the next rung of High Fall, Car Crash, Toilet Bomb, Explosion, Helicopter and Super Stunt Spectacular, awarding 5, 10, 15, 20, 25 and 50 million in BCD with lamps 49-53 (code), then resets. The 3.00 display ROM's lamp test names lamps 49-53 5, 10, 15, 20 and 25 MILLION, matching the code, while the manual's lamp chart names them 3, 6, 9, 12 and 15 Million. The 2.08 display ROM's lamp test prints 5 to 25 MILLION as well; what 2.08 awards was not checked. The 3.00 lamp test calls lamp 44, the manual's Silent Alarm, M.BALL READY; 2.08's calls it SILENT ALARM. The three holes are the left saucer (switch 40, solenoid 4), the VUK (switch 31, solenoid 15) and the right saucer (switch 32, solenoid 5) (rig).
- **Tri-Ball.** Three drop-bank completions in any order arm it, the third sending the Tri-Ball ready cue, and a VUK shot then starts it (rig, 30 Sep; an earlier reading of two passes is superseded). The 3.01 changelog gives a 20,000,000 initial jackpot, which the first scripted collection paid (+20,260,010 with incidental scoring). Whether the jackpot must be re-lit between collections is unresolved: the run that suggested it could not hold a multiball without real balls.
- **Shoot-out.** Verdict code 0x88EC-0x8932: the loop at 0x891B waits while 0x108C = 6; a trigger inside the window bumps audit 0x1DBC SHOOTOUT VICTORYS, increments 0x1410 and pays the award loop at 0x8932, and two expired windows bump 0x1DC0 SHOOTOUT DEFEATS with no award. Rig: the trigger wins when it lands 0.15-0.5 s after cue 0x00D5, and the counters, not the callouts, are the reliable verdict.
- **Music selection.** The selector task at 0xB450 opens once per game at the start press, on ball 1 only. Right flipper steps the track up, left steps it down, both end the selection; 0xB529 commits it and the expiry bumps MUSIC 1, 2 or 3. On `lw3_301` the USE FLIPPERS TO SELECT MUSIC screen showed for about 0.36 s after the start press in two real-time runs; on `lw3_208` it held for about 7.3 s with 0x005D ticking every 0.5 s. The patch therefore leaves the selector effectively unusable in VPinMAME.
- **Bonus multiplier.** A flipper press rotates the lit top lanes, and completing the three advances the multiplier; cue 0x00DC is sent on that advance only (rig, one advance in 27 hits).
- **Ball search** starts 15.3 s after the last switch and repeats every 17-18 s (rig); there is no adjustment for it.

### Operator adjustments

The adjustment bytes mapped below lie within 0x1E00-0x1E59. The source's claim that 0x1E5A onward is all 0xFF is incorrect: the first `rec/av_play_03oct/nvram.npy` image has 112 non-0xFF bytes in 0x1E5A-0x1FFF, including settings bytes `01 01 01 00 01 02 01 03 01` at 0x1E80-0x1E88 and text beginning at 0x1F40. The bytes tied to a menu entry so far, with the menu numbers as the contributor read them from the operations manual's adjustment table (Ad 01 to E Ad 56, not re-checked here):

| Address | Adjustment | Rig value | Tied by |
| --- | --- | --- | --- |
| 0x1E04 | Free play | - | map |
| 0x1E0D | E Ad 15 Balls per game | 03 | code (0x4ED0, 0x81CC); map gives BCD |
| 0x1E0E | E Ad 16 Tilt warnings | 02 | code: Tournament ON writes 02 at 0x9D24 |
| 0x1E0F | Maximum credits | - | map, BCD |
| 0x1E16 | Ad 03 Replay levels | 01 | code: Tournament ON writes 00 (none), OFF writes 01 |
| 0x1E17 | Ad 04 Game awards: 0 none, 1 extra ball, otherwise credit | 02 | code (0x56A7) |
| 0x1E18 | Ad 05 Limit freegame | 03 | code (0x5641) |
| 0x1E19 | Ad 06 Limit extra balls | 03 | code (0x5664) |
| 0x1E1A | E Ad 42 Extra ball percentage | 0x25 (25 %) | code (0x9650, 0x967C, 0xABCE, 0xB04D) |
| 0x1E53 | Ad 39 Tournament mode (on 2.08 this entry is Next Game Promo) | 00 | code (0x6FE4, 0x9D11) |

0x1E01 is carried to the sound board in the three-byte control message 0x0024; its menu entry is not tied. Turning Tournament mode on (0x9D11) also writes 0x1E0E = 02, 0x1E16 = 00, 0x1E17 = 00 and 0x1E19 = 00, so with it on neither the Leo wheel nor the ramp can light an extra ball. A scripted game run twice, tournament off and on, unlocked no unheard sound command and still played the match. The service buttons are not in the switch matrix, so the rig changes adjustments by writing these bytes.

The display ROM holds the operator text as NUL-separated ASCII: 336 switch, coil and test strings at 0x04000-0x06000, 153 player-facing strings at 0x15C00-0x163E9, the audit names at 0x163E9-0x16A30, and 198 adjustment and menu strings at 0x16A30-0x17600. The 198 mix adjustment names, setting words, design credits, instruction-card lines and German translations. The adjustment names, in ROM order, are: EXPAND ADJUSTS, MATCH PERCENT, BALLS PER GAME, TILT WARNINGS, REPLAY BOOST, CREDITS LIMIT, HISCORES ALLOWED, HISCORE 1-4 AWARDS, BACKUP WORLD RECORD, BACKUP HISCORE 1-5, RESET H.S.T.D. EVERY, VIDEO MODES, FREE PLAY, CUSTOM MESSAGE, ATTRACT MUSIC, FLASH LAMPS, COILS PULSE, LEVEL ADJUST BY, INSTALL COUNTRY, TOURNAMENT MODE, BUYIN ALLOWED, RESTART GAME, EXTRA BALL PERCENT, VOLUME CONTROL, BILL VALIDATOR, POLICE LIGHT, GUN ENABLED, SAVE 3 BANKS, SAVE UZI, SAVE RAMP EX. BALLS, L.W. 1-2-3 STYLE, SAVE STUNTS, 3 BANK STYLE, SPOT 3 BANK STYLE, RERACE STYLE, SAVE LW 1,2,3 and CUSTOM PRICING; the audit-name block ends with REPLAY/MANUAL, START REPLAY, REPLAY LEVELS, GAME AWARDS, LIMIT FREEGAME, LIMIT EX BALLS, GAME RULES, GAME PRICE, GAME CLEANED, COINS RESET, AUDITS RESET and RESTORE HISCORES. Only the bytes in the table above are tied to a name. The 3.01 changelog adds two numbered entries: it changes the default of Adjustment 50, "Earning LW 1,2,3", from 02 (FACTORY) to 00 (EXHARD) so that the three holes must be collected in order, and it lets Victory Lap run when Adjustment 4, Game Awards, is set to Extra Ball.

### Replay levels and high scores

Replay levels sit at 0x1668 + 5i as five-byte BCD (code: 0xDF60 computes 5i, 0xDF65 compares). The audits name four replay levels, which end at 0x167B where the high-score table begins. The high-score table (map) holds six entries: the low four score bytes at 0x167C + 4i, the most significant at 0x1694 + i, and three initials at 0x16BA + 3i. The display ROM's rank titles are CHIEF OF POLICE, DEPUTY CHIEF, COMMANDER, LIEUTENANT, SERGEANT and PATROLMAN.

### Audits

Audits are four-byte BCD counters bumped by `LDX #address / JSR $604A` (code), and the display ROM lists 111 audit names. Their addresses are derived: address = 0x1D4C + 4 x (index - 58), skipping a three-letter fragment at raw index 79 that would otherwise shift every name above 0x1DA0 by one. The formula is validated over 0x1D14-0x1DE0 only. It is anchored on the multiball routine, which bumps TRI-BALL AWARD and, on a restart, RERACE AWARD; four routines that each bump two counters produce names that belong together (0x7AB8, 0x92D6, 0xA130, 0xA192); 0x1DB4 stepped 30 times for 30 left orbits in the rig; and audit steps coincide with independently bound sound cues. Below 0x1D14 the formula is wrong: no counter it places there moves on a coin insert in 64 recordings, while 0x16A5, 0x16AD, 0x16B1 and 0x16B5-0x16B7 do. 0x1C04 and 0x1C24 are read as the ball and extra-ball totals by the percentage code at 0xBFF8.

| Index | Address | Name | | Index | Address | Name |
| --- | --- | --- | --- | --- | --- | --- |
| 44 | 0x1D14 | DRAINS LEFT | | 70 | 0x1D7C | STUNT 3 |
| 45 | 0x1D18 | DRAINS CENTER | | 71 | 0x1D80 | STUNT 4 |
| 46 | 0x1D1C | DRAINS RIGHT | | 72 | 0x1D84 | STUNT 5 |
| 47 | 0x1D20 | EXBALL LIT FROM RAMP | | 73 | 0x1D88 | SUPER STUNT |
| 48 | 0x1D24 | EXBALL LIT FROM LEO | | 74 | 0x1D8C | SUPER SPINNER READY |
| 49 | 0x1D28 | # OF 2X MADE | | 75 | 0x1D90 | CRAZY RIGGS |
| 50 | 0x1D2C | # OF 4X MADE | | 76 | 0x1D94 | LEO GETZ AWARD |
| 51 | 0x1D30 | # OF 6X MADE | | 77 | 0x1D98 | SUPER LEO GETZ |
| 52 | 0x1D34 | # OF 8X MADE | | 78 | 0x1D9C | GETAWAY AWARD |
| 53 | 0x1D38 | # OF BONUS HOLDS | | 79 | 0x1DA0 | LOOPING AWARD |
| 54 | 0x1D3C | LASER KICK USED | | 80 | 0x1DA4 | MAX # OF RAMPS |
| 55 | 0x1D40 | # SUPER LEO EXBALL | | 81 | 0x1DA8 | SUPER LETHAL WEAPON |
| 56 | 0x1D44 | FREEZE USED | | 82 | 0x1DAC | MPLUS TO 5M AWARD |
| 57 | 0x1D48 | TRI-BALL LIT | | 83 | 0x1DB0 | START FIGHT |
| 58 | 0x1D4C | TRI-BALL AWARD | | 84 | 0x1DB4 | LEFT ORBITS |
| 59 | 0x1D50 | RERACE AWARD | | 85 | 0x1DB8 | RIGHT ORBITS |
| 60 | 0x1D54 | JACKPOT LIT | | 86 | 0x1DBC | SHOOTOUT VICTORYS |
| 61 | 0x1D58 | 1 JACKPOT AWARD | | 87 | 0x1DC0 | SHOOTOUT DEFEATS |
| 62 | 0x1D5C | 2 JACKPOT AWARDS | | 88 | 0x1DC4 | SHOOTOUT BONUS |
| 63 | 0x1D60 | 3 JACKPOT AWARDS | | 89 | 0x1DC8 | VIDEO MODE |
| 64 | 0x1D64 | 4 OR MORE JACKPOTS | | 90 | 0x1DCC | VICTORY RAMPS AWARDED |
| 65 | 0x1D68 | RAMP DOUBLE JACKPOT | | 91 | 0x1DD0 | MUSIC 1 |
| 66 | 0x1D6C | TIMER DOUBLE JACKPOT | | 92 | 0x1DD4 | MUSIC 2 |
| 67 | 0x1D70 | QUAD JACKPOT | | 93 | 0x1DD8 | MUSIC 3 |
| 68 | 0x1D74 | STUNT 1 | | 94 | 0x1DDC | WON FIGHT |
| 69 | 0x1D78 | STUNT 2 | | 95 | 0x1DE0 | PROPRIETARY |

The Freeway code writes its ramp record to 0x1DA7, the lowest byte of MAX # OF RAMPS. Index 96 repeats PROPRIETARY from index 95; the source's name-based reverse lookup also assigns it 0x1DE0, which does not establish a second counter and must not be extended with the linear formula. Indices 0-43 are bookkeeping (coins, replays, score bands, averages) and 97-110 operator actions; their names are the ROM's, but no address is established for them. PROPRIETARY also appears at index 42 without an established address.

### Leo Getz awards

Every award was fired in the rig and the display captured (17 September 2026). "Prints" is the handler's own screen; a dash means the award never reached the super-wheel choice screen.

| # | Handler | Prints | Choice-screen words | Note |
| --- | --- | --- | --- | --- |
| 0 | 0x968E | EXTRA BALL LIT! / LETHAL WEAPON 1 | (blank) | cues 0x4F, 0xA6 |
| 1 | 0x96D7 | SPECIAL! | SPECIAL | credit + 1 |
| 2 | 0x96FF | LETHAL WEAPON 3 / HIGH FALL / 5 MILLION | - | starts the next stunt |
| 3 | 0x8B7F | SUPER SPINNER | (blank) | lamp 27 Subway on |
| 4 | 0x7E2C | nothing | - | code: lamp 57 Karate Kick on, lamp 25 off, 0x100B = 8 |
| 5 | 0x742E | TRI-BALL READY | TRI-BALL READY | cue 0x04 |
| 6 | 0x9790 | LOOPING READY! | LITE LOOPING | cue 0x5A |
| 7 | 0x97AF | VIDEO MODE READY | (blank) | |
| 8 | 0x97C6 | 8X | (blank) | cue 0xDC, audit # OF 8X MADE |
| 9 | 0x8DE5 | CRAZY RIGGS 2,500,000 | CRAZY RIGGS | cue 0x1C; +250,000 steps, 15 s clock |
| 10 | 0x7BFC | nothing | (blank) | inferred Super Pops: fills the timer block award 20 uses |
| 11 | 0x9837 | nothing; score + 5,000,000 | (blank) | |
| 12 | 0x989D | nothing | (blank) | lamp 18 Murtaugh's Retirement on |
| 13 | 0x8B6A | BONUS | (blank) | lamp 32 on: hold bonus |
| 14 | 0x8B65 | nothing | (blank) | lamp 9 Start Getaway on |
| 15 | 0x98C0 | armored-truck scene, + 5,000,000 | BANK HEIST | cue 0x6F |
| 16 | 0x962E | SUPER LETHAL WEAPON 10,000,000 | SUPER LETHAL WEAPON | cues 0x3C, 0x73; 30 s clock |
| 17 | 0x95E9 | HIT BOTH FLIPPERS TO FIGHT | FIGHT 20M | fight mode |
| 18 | 0x9847 | 10 MILLION | 10 MILLION | cue 0x74 |
| 19 | 0x95D9 | EXTRA BALL! | - | cue 0x71 |
| 20 | 0xFD20 | nothing | SUPER DUPER POPS | patch code; 0x101B = 0x81, 0x101D = 0x17 |

### Display and attract

The display board runs its own 68B09E and plays the attract loop itself; the main CPU marks it only through sound commands. One capture of the loop on `lw3_301` gave 190 s, from four logo-to-logo intervals of 187-195 s, and 43 numbered screens before it repeats. Most of that capture ran fast, with real time reconstructed from the ROM clock, and only its last 53.5 s ran at 1x. The screens are: the DATA EAST logo build, the title, STARRING and three cast cards, Silver Pictures and Warner Bros. cards, CREDITS / PUSH START / BEST VALUE groups, the 3.01 patch's own VISIT PINBALLCODE.COM card, drug and drink-driving cards, a chunk of the design-credit roll (a different chunk each loop), a Tales from the Crypt "Coming Soon" promotion, REPLAY AT with the first replay level, two high-score blocks in which each entry slides in beside a police badge carrying its initials (1.78 s hold, 0.15 s black, 0.33 s slide), BSMT2000 and DIGITAL STEREO cards, DATA EAST PIONEER IN DOT MATRIX TECHNOLOGY, HELP MURTAUGH MAKE BURGERS, and ten instruction cards. Timing came from the ROM's own RAM clock (0x014E centiseconds, 0x014F seconds); the measured spec is retained with the sources. A survey of eleven Data East titles' attract loops found the badge layout unique to this game among them.

In one 262 s real-time capture from power-up, the sound stream carried 0x0020 at 1.8, 32.3, 43.8, 90.7, 127.9 and 235.5 s, each preceded by 0x0000, and paired once each with 0x000F (power-up track, 1.8 s), 0x0011 (43.8 s), 0x0064 (90.7 s) and 0x005F (128.0 s). 0x0064 is the 10.9 s promotion audio and 0x005F its 3.2 s closing sting. Which attract card each cue lines up with is the contributor's alignment and is not re-derived here.

0x0183 holds a byte the CPU stages for the display board. A lift correlation against the sound stream over 90 recordings first gave its values meanings; watching play then showed it cycling 144, 92, 68, 64, 16, 80, 8, 24, 56 several times a second, so those meanings were retracted. Values with bit 7 set are the ones the display board's dispatch at 0x8D25 accepts as messages. What the byte means remains open.

## Controller interactions - sound commands

The sound board takes single-byte commands. Protocol facts, code-level on `lw3_301`:

- The sound latch is **0x3402**, written at 0x46AD from 0x0184 and strobed through 0x3403. A byte equal to the last one sent (0x0185) or equal to 0xFF is suppressed. 0x2C00 is the display board's latch; twenty early injection attempts went to it by mistake.
- A routine plays a sound by posting a four-byte display record `[count, id -> 0x0183, parameter -> 0x0184, duration -> 0x0186]` through 0x4BEA, so the command is the parameter of a display record. A record can carry a tail of up to two further `[sound, duration]` pairs, walked at 0x4C5E (count 1-3 over the 113 records reached by an explicit load). The music and mode band, 35 commands, goes through a direct single-byte send via 0x0182 and 0x4BD1 and never appears in a record. Pools are tables of record addresses, picked at random by five pickers (0x53C6, 0x7FC2, 0x9A1F, 0x9A31, and 0x91CF, which indexes by the stunt step).
- The script table at 0xD316 has a real script for 110 of the 256 indices; an entry pointing at 0xD554 is empty, so that number drives lamps only. 0xD516 refuses a send whose number is below the running priority in 0x0596.
- 133 commands have an immediate send site in the code. The final record map ties 179 commands to the routine that posts them and leaves one, 0x001B, unexplained. 0x0024 (a three-byte configuration message carrying 0x1E01), 0x0026 (a single control byte) and 0x002E (the sound-board reset handshake) are written to the queue directly and are control, not samples. 0x0028 has a sound script but no sample in the community altsound package, and 0x002A is carried in the ROM with no path to it.
- Writing 0x00 to 0x0185 and then a command to 0x0184 makes the ROM send that command (rig, 15 of 15 previously unheard commands). This is playback and says nothing about what triggers the command in play.
- The 3.01 patch changes when some commands are sent - gun clicks replace the skill-shot chimes, "Now!" at fight start, no explosion on a fight win, the machine gun on every trigger, a shorter ramp-entrance sound, "Step on it" at Getaway start, a sound for 10 and 20 million awards, "They got away" only after a failed video mode - while the sound ROMs are unchanged. Captures before 5 September 2026 are `lw3_208`; later ones are `lw3_301`.

Commonly cited cues; the evidence grade of each is its row in the table below, where several are `RE-DERIVED (unverified)` and the operator test tones were never heard in play: power-up 0x000F; game start 0x0018 then the track's select cue; no credit 0x00A5 three times; music select cues 0x000C, 0x0009, 0x0006 and play cues 0x000F, 0x0001, 0x0002 for tracks 1-3; sinkhole collects 0x00AE, 0x00AF, 0x00B0; Leo saucer award 0x00A7; stunt start 0x0068 with 0x00EF and 0x00D5, then the rung's animation and callout (High Fall 0x00D4 / 0x0014, Car Crash 0x00D1 / 0x0015, Toilet Bomb 0x00D2 / 0x0016, Explosion 0x00D3 / 0x0017, Helicopter 0x00D0 / 0x0003, Super Stunt Spectacular 0x0066 / 0x00E6); drop bank complete 0x004D; Tri-Ball ready 0x0004; multiball 0x0005 with 0x005C and the auto-plunger 0x0087; ramp jackpot 0x0008 with 0x0070; ramp entrance 0x0083; gun armed 0x00BB and gun ready 0x00D5; ball saved 0x0051; extra ball lit 0x004F then 0x00A6; extra ball awarded 0x0071; bonus multiplier advance 0x00DC; tilt warning 0x0061; game over 0x0011; operator sound test 0x00F0-0x00F2. 0x00F4-0x00FE repeat the mode-music band (0x001A, 0x001C, 0x001E, 0x003E, 0x0030, 0x0032, 0x0034, 0x0036, 0x0038, 0x003A, 0x003C) with the same audio.

### Command reference (244 commands)

Labels are the Total Recall project's names, not the ROM's or the altsound package author's: `mus_`, `sfx_`, `voc_` and `ctl_` give the class, `sys_` is the operator test bank, `unk_` marks audio never heard in play whose trigger is unknown, and `_dup` marks a command whose audio duplicates another. The evidence status and confidence are the contributor's own grades for that row.

| Opcode | Label (Total Recall project) | Class | Evidence status | Confidence |
| --- | --- | --- | --- | --- |
| 0x0000 | ctl_cmd_prefix_a | control | RE-DERIVED (unverified) | medium |
| 0x0001 | mus_track2_play | music | RE-DERIVED (unverified) | medium |
| 0x0002 | mus_track3_play | music | RE-DERIVED (unverified) | medium |
| 0x0003 | voc_stunt5_helicopter | voice | BOUND | high |
| 0x0004 | mus_triball_ready | music | VERIFIED | high |
| 0x0005 | mus_multiball | music | BOUND | high |
| 0x0006 | mus_track3_select | music | VERIFIED | high |
| 0x0007 | mus_track3_select_dup | music | DUPLICATE of a firing sample | high |
| 0x0008 | mus_jackpot | music | BOUND | high |
| 0x0009 | mus_track2_select | music | VERIFIED | high |
| 0x000A | mus_ball_start_alt | music | VERIFIED | high |
| 0x000B | ctl_rom_only_0b | control | ROM HAS A SOUND SCRIPT - no sample in the package | low |
| 0x000C | mus_track1_select | music | VERIFIED | high |
| 0x000D | dup_mus_default | music | DUPLICATE audio - but it HAS its own send site | medium |
| 0x000E | mus_ball_end | music | RE-DERIVED (unverified) | medium |
| 0x000F | mus_default | music | RE-DERIVED (unverified) | medium |
| 0x0010 | unk_quadrupl | music | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0011 | mus_gameover | music | BOUND | high |
| 0x0012 | unk_zz_top_music | voice | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0013 | mus_cc_factory_fadeout | music | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0014 | voc_stunt1_highfall | voice | BOUND | high |
| 0x0015 | voc_stunt2_carcrash | voice | BOUND | high |
| 0x0016 | voc_stunt3_toiletbomb | voice | BOUND | high |
| 0x0017 | voc_stunt4_explosion | voice | BOUND | high |
| 0x0018 | mus_stop | sfx | BOUND | high |
| 0x0019 | ctl_bonus_tally | control | BOUND - audit-witnessed | high |
| 0x001A | mus_videomode | music | VERIFIED | high |
| 0x001B | sfx_videomode_end | control | SILENT MARKER (band rule) | high |
| 0x001C | mus_crazy_riggs | music | VERIFIED | high |
| 0x001D | sfx_crazy_riggs_end | control | SILENT MARKER (band rule) | high |
| 0x001E | mus_fight | music | VERIFIED | high |
| 0x001F | voc_fight_win | control | SILENT MARKER (band rule) | high |
| 0x0020 | ctl_cmd_prefix_b | control | RE-DERIVED (unverified) | medium |
| 0x0021 | ctl_rom_only_21 | control | SILENT (odd band marker, no sample by design) | high |
| 0x0022 | ctl_rom_only_22 | control | LIGHT SHOW ONLY - no sound by design | high |
| 0x0023 | ctl_rom_only_23 | control | SILENT (odd band marker, no sample by design) | high |
| 0x0024 | ctl_rom_only_24 | control | SOUND BOARD CONTROL - 3-byte config command | high |
| 0x0025 | ctl_rom_only_25 | control | SILENT (odd band marker, no sample by design) | high |
| 0x0026 | ctl_rom_only_26 | control | SOUND BOARD CONTROL - single-byte command | high |
| 0x0028 | ctl_rom_only_28 | control | ROM HAS A SOUND SCRIPT - no sample in the package | low |
| 0x002A | ctl_rom_only_2a | control | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x002E | ctl_rom_only_2e | control | SOUND BOARD CONTROL - reset handshake | high |
| 0x002F | ctl_rom_only_2f | control | SILENT (odd band marker, no sample by design) | high |
| 0x0030 | unk_hurry_up_2 | music | DUPLICATE (unheard) | medium |
| 0x0031 | ctl_rom_only_31 | control | SILENT (odd band marker, no sample by design) | high |
| 0x0032 | mus_multiball_saucer | music | RE-DERIVED (unverified) | medium |
| 0x0033 | ctl_jackpot_modifier | control | VERIFIED | high |
| 0x0034 | mus_ramp_loop | music | VERIFIED | high |
| 0x0035 | sfx_ramp_loop_end | control | SILENT MARKER (band rule) | high |
| 0x0036 | mus_multiball_end | music | VERIFIED | high |
| 0x0037 | sfx_triball_transition | control | SILENT MARKER (band rule) | high |
| 0x0038 | mus_getaway | music | RE-DERIVED (unverified) | medium |
| 0x0039 | sfx_getaway_end | control | SILENT MARKER (band rule) | high |
| 0x003A | mus_award_lightshow | music | VERIFIED | high |
| 0x003B | sfx_ramp_award | control | SILENT MARKER (band rule) | high |
| 0x003C | mus_shootout_end | music | VERIFIED | high |
| 0x003D | sfx_extraball_collected_03 | control | SILENT MARKER (band rule) | high |
| 0x003E | mus_super_spinners | music | BOUND | high |
| 0x003F | sfx_super_spinners_end | control | SILENT MARKER (band rule) | high |
| 0x0040 | sfx_sling_01 | sfx | RE-DERIVED (unverified) | medium |
| 0x0041 | sfx_spinner | sfx | BOUND (corrected) | high |
| 0x0042 | sfx_bumper_04 | sfx | POOL (membership certain, member state not separable) | high |
| 0x0043 | sfx_trigger_shot | sfx | RE-DERIVED (unverified) | medium |
| 0x0044 | unk_machine_gun_a | sfx | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0045 | sfx_stunt_trigger_hit | sfx | RE-DERIVED (unverified) | medium |
| 0x0046 | unk_machine_gun | sfx | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0047 | sfx_stunt1_gunfire | sfx | OBSERVED IN PLAY - stunt 1 sequence | medium |
| 0x0048 | sfx_videomode_intro | sfx | VERIFIED | high |
| 0x0049 | sfx_saucer_bell | sfx | OBSERVED IN PLAY - after a saucer kickout, with a countdown running | medium |
| 0x004A | sfx_laser_kick_step | sfx | BOUND - not a duplicate after all | high |
| 0x004B | sfx_ramp_jackpot_step | sfx | BOUND | high |
| 0x004C | unk_bells | sfx | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x004D | sfx_drop_clear | sfx | BOUND | high |
| 0x004E | sfx_lane | sfx | BOUND | high |
| 0x004F | sfx_extraball_lit | sfx | VERIFIED | high |
| 0x0050 | unk_bell_3 | sfx | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0051 | voc_freeze | voice | BOUND - freeze / ball save, audit-proved | high |
| 0x0052 | sfx_sequence_end | sfx | VERIFIED | high |
| 0x0053 | sfx_kickback_dup | sfx | DUPLICATE of a firing sample | high |
| 0x0054 | sfx_kickback | sfx | VERIFIED | high |
| 0x0055 | sfx_bank_hit_1 | sfx | RE-DERIVED (unverified) | medium |
| 0x0056 | unk_echo_bells | sfx | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0057 | unk_bells_up_2 | sfx | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0058 | sfx_bank_hit_2 | sfx | BOUND | high |
| 0x0059 | sfx_gun_fire | sfx | VERIFIED | high |
| 0x005A | sfx_saucer_right_kickout_follow | sfx | VERIFIED | high |
| 0x005B | sfx_skillshot_made | sfx | VERIFIED | high |
| 0x005C | sfx_multiball_start | sfx | BOUND | high |
| 0x005D | sfx_ball_ready | sfx | BOUND | high |
| 0x005E | sfx_skillshot_miss | sfx | VERIFIED | high |
| 0x005F | mus_attract_promo_end | music | BOUND | high |
| 0x0060 | sfx_tilt | sfx | BOUND | high |
| 0x0061 | sfx_tilt_warning | sfx | BOUND | high |
| 0x0062 | sfx_gameover_credits | control | SILENT MARKER | high |
| 0x0064 | mus_attract_promo | music | BOUND | high |
| 0x0065 | sfx_shootout_end_miss | sfx | VERIFIED | high |
| 0x0066 | sfx_stunt6_superstunt | sfx | BOUND | high |
| 0x0067 | voc_pre_match | voice | PROVISIONAL (context only) | low |
| 0x0068 | sfx_stunt_start | sfx | VERIFIED | high |
| 0x006C | seq_shootout_arm | sequence | BOUND - a COMPOSITE: the whole shoot-out arming sequence | high |
| 0x006D | voc_shot | voice | BOUND | high |
| 0x006E | sfx_engine_down | sfx | BOUND - audit-witnessed | high |
| 0x006F | sfx_super_leo_select | sfx | VERIFIED | high |
| 0x0070 | voc_jackpot_01 | voice | VERIFIED | high |
| 0x0071 | voc_extraball_award | sfx | VERIFIED | high |
| 0x0072 | sfx_award_lightshow | sfx | VERIFIED | high |
| 0x0073 | voc_super_lw_10m | voice | VERIFIED | high |
| 0x0074 | voc_award_explosion | voice | BOUND - shared award cue | high |
| 0x0075 | sfx_million_plus | sfx | BOUND | high |
| 0x0076 | voc_ramp_award_03 | sfx | VERIFIED | high |
| 0x0077 | sfx_award_7m_ramp | sfx | VERIFIED (shared with the shoot-out result) | high |
| 0x0078 | voc_double_jackpot | voice | BOUND - the double jackpot callout | high |
| 0x0079 | voc_quad_jackpot | voice | BOUND - the quad jackpot callout | high |
| 0x007A | ctl_rom_only_7a | control | ROM HAS A SOUND SCRIPT - no sample in the package | low |
| 0x007B | sfx_bumper_01 | sfx | POOL member PLACED - shootout bonus | high |
| 0x007C | sfx_score_tick | sfx | RE-DERIVED (unverified) | medium |
| 0x007D | sfx_super_pops | sfx | RE-DERIVED (unverified) | medium |
| 0x007E | sfx_drop_tally | sfx | VERIFIED | high |
| 0x007F | ctl_rom_only_7f | control | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x0080 | unk_loud_machine_gun | sfx | DUPLICATE (unheard) | medium |
| 0x0082 | sfx_gun_reload | sfx | VERIFIED (shared, reload cue) | high |
| 0x0083 | sfx_ramp_enter | sfx | BOUND | high |
| 0x0084 | unk_burning_car | sfx | LIGHT SHOW ONLY - no sound by design | high |
| 0x0085 | sfx_player_added | sfx | BOUND | high |
| 0x0086 | sfx_helicopter_clean | sfx | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x0087 | sfx_autolaunch | sfx | BOUND | high |
| 0x0088 | unk_machine_noise | sfx | DUPLICATE (unheard) | medium |
| 0x0089 | sfx_ramp_timeout | sfx | VERIFIED | high |
| 0x008A | sfx_orbit_whoosh_1 | sfx | POOL (membership certain, member state not separable) | high |
| 0x008B | sfx_orbit_whoosh_3 | sfx | POOL (membership certain, member state not separable) | high |
| 0x008C | sfx_orbit_whoosh_2 | sfx | POOL (membership certain, member state not separable) | high |
| 0x008D | sfx_orbit_whoosh_4 | sfx | POOL (membership certain, member state not separable) | high |
| 0x008E | sfx_orbit_whoosh_5 | sfx | BOUND | high |
| 0x008F | sfx_bumper_02 | sfx | POOL (membership certain, member state not separable) | high |
| 0x0090 | unk_loaded | voice | DUPLICATE (unheard) | medium |
| 0x0091 | sfx_canon_fire_clean | voice | CLEAN TAKE - dry version of 0x00AB | medium |
| 0x0092 | unk_they_go_away | voice | LIGHT SHOW ONLY - no sound by design | high |
| 0x0093 | voc_playfield_05 | voice | POOL member PLACED - won fight | high |
| 0x0094 | voc_outlane_right_02 | voice | BOUND | high |
| 0x0095 | voc_playfield_04 | voice | POOL (membership certain, member state not separable) | high |
| 0x0096 | voc_freeze_single | voice | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x0097 | voc_multiball_feed | voice | VERIFIED | high |
| 0x0098 | voc_playfield_03 | voice | POOL (membership certain, member state not separable) | high |
| 0x0099 | dup_voc_playfield_02 | voice | DUPLICATE (package copy) - the ROM sends 0x00AC | high |
| 0x009B | voc_freeze_single_02 | voice | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x009C | ctl_rom_only_9c | control | ROM HAS A SOUND SCRIPT - no sample in the package | low |
| 0x009D | voc_jackpot_clean | voice | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x009E | sfx_canon_clean | sfx | CLEAN TAKE - dry version of 0x00AB | medium |
| 0x009F | sfx_canon_alt | sfx | BOUND - the cannon's 50/50 alternate | high |
| 0x00A0 | voc_extraball | voice | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x00A1 | unk_loaded_2 | voice | DUPLICATE (unheard) | medium |
| 0x00A2 | voc_outlane_right | voice | RE-DERIVED (unverified) | medium |
| 0x00A3 | voc_playfield_01 | voice | POOL (membership certain, member state not separable) | high |
| 0x00A4 | voc_back_in_action | voice | BOUND | high |
| 0x00A5 | voc_no_credit | voice | BOUND (shared: rebuff + playfield pool) | high |
| 0x00A6 | voc_extraball_lit | voice | BOUND | high |
| 0x00A7 | voc_leo_saucer_award | voice | BOUND - audit-witnessed | high |
| 0x00A8 | voc_leo_getz | voice | RE-DERIVED (unverified) | medium |
| 0x00A9 | voc_bumper_03 | voice | POOL (membership certain, member state not separable) | high |
| 0x00AA | ctl_rom_only_aa | control | ROM HAS A SOUND SCRIPT - no sample in the package | low |
| 0x00AB | sfx_canon_fire | sfx | BOUND - the cannon, posted by 0x87E3 | high |
| 0x00AC | voc_playfield_02 | voice | POOL (membership certain, member state not separable) | high |
| 0x00AD | voc_playfield_06 | voice | POOL (membership certain, member state not separable) | high |
| 0x00AE | sfx_lw_collect_1 | sfx | BOUND | high |
| 0x00AF | sfx_lw_collect_2 | sfx | BOUND | high |
| 0x00B0 | sfx_lw_collect_3 | sfx | BOUND | high |
| 0x00B1 | voc_drop_mid_hit | voice | RE-DERIVED (unverified) | medium |
| 0x00B2 | voc_match_no | voice | BOUND | high |
| 0x00B3 | voc_drop_bank_complete | voice | VERIFIED | high |
| 0x00B4 | voc_im_driving | voice | OBSERVED IN PLAY - playfield callout pool | medium |
| 0x00B5 | sfx_fight_clean | voice | CLEAN TAKE - the dry fight sample, mixed inside 0x00EB | medium |
| 0x00B6 | voc_attract_callout | voice | BOUND | high |
| 0x00B7 | voc_double_jackpot_clean | voice | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x00B8 | sfx_saucer_left | sfx | BOUND | high |
| 0x00B9 | sfx_saucer_vuk | sfx | RE-DERIVED (unverified) | medium |
| 0x00BA | sfx_saucer_right | sfx | RE-DERIVED (unverified) | medium |
| 0x00BB | sfx_bells_short | sfx | BOUND - precedes the NOW cue in every one of its fires | high |
| 0x00BC | voc_im_driving_2 | sfx | OBSERVED IN PLAY - isolated, with 0x10CD stepping | medium |
| 0x00BD | voc_shootout_result | voice | BOUND | high |
| 0x00BE | sfx_shared_launch_crazy_riggs_switch | sfx | RE-DERIVED (unverified) | medium |
| 0x00BF | sfx_crazy_riggs_switch | sfx | RE-DERIVED (unverified) | medium |
| 0x00C0 | sfx_ramp_shot | sfx | BOUND | high |
| 0x00C1 | sfx_ramp_award_03 | sfx | POOL (membership certain, member state not separable) | high |
| 0x00C2 | voc_ramp_award_02 | sfx | VERIFIED | high |
| 0x00C3 | voc_fight_punch_01 | voice | POOL (membership certain, member state not separable) | high |
| 0x00C4 | sfx_fight_punch_02 | sfx | POOL (membership certain, member state not separable) | high |
| 0x00C5 | voc_fight_punch_04 | voice | POOL (membership certain, member state not separable) | high |
| 0x00C6 | voc_fight_punch_03 | voice | POOL (membership certain, member state not separable) | high |
| 0x00C7 | sfx_impact_02 | voice | POOL (membership certain, member state not separable) | high |
| 0x00C8 | sfx_impact_03 | sfx | POOL (membership certain, member state not separable) | high |
| 0x00C9 | sfx_impact_04 | sfx | POOL (membership certain, member state not separable) | high |
| 0x00CA | sfx_impact_01 | sfx | POOL (membership certain, member state not separable) | high |
| 0x00CB | voc_ramp_award_01 | voice | VERIFIED | high |
| 0x00CC | voc_ramp_complete | voice | VERIFIED | high |
| 0x00CD | sfx_ramp_award_02 | sfx | POOL (membership certain, member state not separable) | high |
| 0x00CE | sfx_videomode_target | sfx | VERIFIED | high |
| 0x00CF | sfx_crazy_riggs_finish | sfx | BOUND (never captured - video paused) | high |
| 0x00D0 | sfx_stunt5_helicopter | sfx | BOUND | high |
| 0x00D1 | sfx_stunt2_carcrash | sfx | BOUND | high |
| 0x00D2 | sfx_stunt3_toiletbomb | sfx | BOUND | high |
| 0x00D3 | sfx_stunt4_explosion | sfx | BOUND | high |
| 0x00D4 | sfx_stunt1_highfall | sfx | BOUND | high |
| 0x00D5 | voc_now | voice | RE-DERIVED (unverified) | medium |
| 0x00D6 | voc_millions_clean | voice | CLEAN TAKE - dry version of a callout the package carries mixed | medium |
| 0x00D7 | sfx_super_jackpot | sfx | VERIFIED | high |
| 0x00D8 | sfx_saucer_kickout | sfx | BOUND | high |
| 0x00D9 | sfx_videomode_hit | sfx | BOUND | high |
| 0x00DA | sfx_fight_won | sfx | BOUND - won fight, audit-proved | high |
| 0x00DB | sfx_multiball_lost | sfx | BOUND | high |
| 0x00DC | sfx_top_lane_completed | sfx | VERIFIED | high |
| 0x00DD | sfx_bonus_step | sfx | BOUND | high |
| 0x00DE | sfx_orbit_right | sfx | RE-DERIVED (unverified) | medium |
| 0x00DF | sfx_orbit_left | sfx | RE-DERIVED (unverified) | medium |
| 0x00E0 | sfx_attract_beat | sfx | BOUND | high |
| 0x00E1 | sfx_menu_exit | sfx | VERIFIED | high |
| 0x00E2 | sfx_bomb_tail | sfx | BOUND - not a duplicate after all | high |
| 0x00E3 | sfx_video_cow | sfx | BOUND - the rare target appearing in the crime simulator | high |
| 0x00E4 | unk_million | sfx | BOUND - part of the quad jackpot award | high |
| 0x00E5 | sfx_bomb | sfx | BOUND - display script 0xF6 posts it | high |
| 0x00E6 | voc_stunt6_superstunt | voice | BOUND | high |
| 0x00E7 | voc_saucer_right_02 | voice | VERIFIED | high |
| 0x00E8 | voc_left_bank_reset_dup | voice | DUPLICATE of a firing sample | high |
| 0x00E9 | voc_left_bank_reset | voice | VERIFIED | high |
| 0x00EA | voc_murtaugh_retirement | voice | VERIFIED | high |
| 0x00EB | seq_fight_start | sequence | VERIFIED | high |
| 0x00EC | voc_shootout_end | voice | BOUND | high |
| 0x00ED | sfx_click | sfx | BOUND (shared: credit button + gun trigger) | high |
| 0x00EE | unk_owh_owh_owh | voice | ORPHANED - the ROM carries the sound with no path to it | low |
| 0x00EF | sfx_saucer_stage_arm | sfx | RE-DERIVED (unverified) | medium |
| 0x00F0 | sys_test_tone_left | system | SYSTEM (operator sound test) | high |
| 0x00F1 | sys_test_tone_right | system | SYSTEM (operator sound test) | high |
| 0x00F2 | sys_test_tone | system | SYSTEM (operator sound test) | high |
| 0x00F4 | mus_videomode_dup | music | DUPLICATE of a firing sample | high |
| 0x00F5 | mus_crazy_riggs_dup | music | DUPLICATE of a firing sample | high |
| 0x00F6 | mus_laser_kick | music | BOUND - not a duplicate after all | high |
| 0x00F7 | mus_super_spinners_dup | music | DUPLICATE of a firing sample | high |
| 0x00F8 | unk_hurry_up_sirens_3 | music | DUPLICATE (unheard) | medium |
| 0x00F9 | mus_multiball_saucer_dup | music | DUPLICATE of a firing sample | high |
| 0x00FA | mus_ramp_loop_dup | music | DUPLICATE of a firing sample | high |
| 0x00FB | mus_multiball_end_dup | music | DUPLICATE of a firing sample | high |
| 0x00FC | mus_getaway_dup | music | DUPLICATE of a firing sample | high |
| 0x00FD | mus_award_lightshow_dup | music | DUPLICATE of a firing sample | high |
| 0x00FE | mus_shootout_end_dup | music | DUPLICATE of a firing sample | high |
| 0x00FF | ctl_shared_marker | control | RE-DERIVED (unverified) | medium |

## ROM-level sources

- `rom.lw3-301`: `lw3_301.zip` from the contributor's VPinMAME ROM folder, SHA-256 `094935aa2f525c3bd46faab5c9de87a94c1bb13cde4238e5d62222d819ed8f13`, members `LW3CPUU.301` (CRC32 `e6a44d10`), `lw3drom0.300` (`af9c066b`), `lw3drom1.300` (`38f0ab03`), `Changelog-LW301.txt` and `ReadMe-LW301.txt`. It runs as the pinned PinMAME driver `lw3_301`, and its changelog is a primary source for the 3.01 rule changes. No ROM bytes, NVRAM images or disassembly byte columns are in this repository.
- `rom.lw3-208`: `lw3_208.zip` from the same folder, SHA-256 `3997903848a2cb0e5dc8cae3356e588f2797bbe0594155faae6baaafd33499ab`, used for the 2.08 music-selection run and the sound captures before 5 September 2026.
- `memory-map.tomlogic.lw3-208`: [`maps/dataeast/version3/lw3_208.map.json`](https://github.com/tomlogic/pinball-memory-maps/blob/7e63610464453e1902d6de2f90529a0705fdc2a2/maps/dataeast/version3/lw3_208.map.json) in tomlogic's Pinball Memory Maps repository at commit `7e63610464453e1902d6de2f90529a0705fdc2a2`, file version 9, "Copyright (C) 2026 by Tom Collins"; the file's own metadata gives the Open Data Commons Open Database License v1.0. The fields used here are its game state, credits, free play, maximum credits, ball count and high-score table. Local copy retained as `docs/lw3_208.map.json`, SHA-256 `e500263849de0ebf401213b2a728fea8ab982b0962e152469a88bf1bff3e20a1`; the blob at that commit has the same hash.
- `rom-state.lw3-301.totalrecall-2026-10-03`: the Total Recall project's Lethal Weapon 3 ROM work, 5 September to 3 October 2026, copied unchanged into the working root at `review-artifacts/lethal-weapon-3-rom-state-2026-10-03/`: 192 files, 725,479,096 bytes, listed in `MANIFEST.sha256` (SHA-256 `2c70ccd9801a1e0296d503b45cc3c1024b13735fbc335020476614b056599a56`). The rig drove VPinMAME through its COM controller; its version was not recorded in the retained metadata. The 6800 disassembler and rig scripts belong to that project and are not retained here, only their outputs. Documents relied on, under `docs/`:

  | File | SHA-256 | Holds |
  | --- | --- | --- |
  | `LW3_BLIND_SPOTS_ROM.md` | `13790c185e3e22ee0517e8869957f02eee195d2ef64bc3b1eeded036bfeaeac3` | 3 October code and rig findings: ball save, extra ball, Leo predicates, Freeway, replay, special, match, adjustment bytes, the tournament run |
  | `PAYLOAD_lw1_at_sw32.md` | `922ed1f33d299ca328c32ad4b82c91a038123b35680022d74651c136014c8a00` | the LW latch arming sites 0x8F82 and 0x8FB7 |
  | `lw3_blind_spots.md` | `1d7912e136781ab1fc4d148cf1cd05b508cca908494704063013664a7cc58854` | the 3 October blind-spot list and its corrections |
  | `project_knowledge.md` | `f9d84209418af56b0e2349d6196d82ec70d6606a84d3b8e426f71a833fcd2050` | sections 4d-4x: the rig method, the stunt counter, the 5 September state map, the disassembly, multiball, the LW latches, audits, the sound latch |
  | `lw3_301.map.json` | `8bf3137784fa6902196dcf9cdff5a29ed8a1dedd42b4a89dc2d118ed2b6c6629` | the 5 September mode-state map in tomlogic's file format |
  | `lw3_208.map.json` | `e500263849de0ebf401213b2a728fea8ab982b0962e152469a88bf1bff3e20a1` | local copy of tomlogic's map |
  | `AUDIT_NAMES.md` | `c2934ffb9eed415133c87e365273c34f317d20a912a8fe975e6c5e103d90a2ac` | the 111 audit names and derived addresses |
  | `AUDIT_MAPPING.md` | `351ae68ea317ce3d74ab6f06f796f46be9b1b3adb7f92a48c9addf0ba1cbc434` | the audit-address verification |
  | `LEO_AWARDS.md` | `7f0f185e80b76559bda47f39b7980eb1f98dbac2cbbab8eb41a44dbd2c18b079` | the 21 Leo awards fired in the rig |
  | `MUSIC_SELECT.md` | `0f3f61c48b83fb50c0ce4d1f13e6096f403509783e9bbad24dd5e9c9682eee27` | the music-selection code |
  | `SOUND_LATCH.md` | `889fced6d3e12a7512d5ae7e493350f7d239290c1de92d1f94a42ae7e50e5867` | the sound latch and record format |
  | `ROM_CRACK.md` | `cecc3bedcabc489ae840b04d34deb6fec16afd5c9cea1e0ba94dc24a3bb6f1d9` | the disassembly summary |
  | `EVENT_REGISTER.md` | `1facde9a4ba0cbe7007d45ded21425f642d44d0b116763e382e2f6979591bdf4` | the retracted 0x0183 correlation |
  | `display_text.md` | `b446bd20f32c0ac47cb853c22e24b8c8a303f6c2d425128f4cf299b833a69a49` | every plain-text string in `lw3drom1.300` |
  | `TR_SOUND_MAP.csv` | `50e0a9adc5f1a3adb56a85b4dae70a78de2f9932594bced71c3c047913af88ab` | the 244-row sound-command map behind the reference table |
  | `lw3_dmd_attract_spec.md` | `b7273e584a0f62a045cbaa2081d861e1cb47638c9b65d2e63411fd41dbd087db` | the measured attract loop |
  | `de_attract_survey.md` | `c8a7bfee52a228a3c44fed8098dc65309008c73a6036a4d4203ea0b8fb647b97` | the eleven-title Data East attract survey |
  | `dmd_log.md` | `870e42a9f132497b2fb862f2854e34f57d008f3133fe2e1a0d6d0d02a7aa16a3` | the 3 October attract-cue alignment |
  | `rom_mapping_effort.md` | `f9fca6b8f2ccf5fab8708ace55830031836602096f8e632cf6bad96de819715b` | the campaign's effort and platform notes |

  Rig recordings, under `rec/` (each holds `meta.json` with the sound stream and `nvram.npy` with the sampled RAM image):

  | Recording | `meta.json` SHA-256 | Shows |
  | --- | --- | --- |
  | `ballsave3` | `ce4102547432dff8794a35aa08d57ba2da1c53087d7b0c68c199b6ae5b352659` | ball save runs A-C |
  | `tourney_off` | `548553fa4ff56ba75bf7d93d08837dd51962866e95d30dc05646a0ed3863a86b` | tournament off |
  | `tourney_on` | `5dfaf978561d66eafbf39e9e5371c1905548119109ddfe703bfe321e9246b3b4` | tournament on |
  | `leo_dmd_award00` | `3d8ef155f87abfe03892fd04f85bfac3ba7c45b6bff49ee52ef7f71c8740845c` | Leo award 0 and the 0x1D24 / 0x0024 timing |
  | `av_attract_03oct_v3` | `aca9953f7cadd10e02f5fa0775dfa6c26f9b792fe3b60effeea6a89e88e2e2a3` | 262 s real-time attract with the sound stream |
  | `attract_1x` | `959686872a88ae83ef78f9ecc374a60d7cc812819001f0abf847b967cd74c388` | the attract-spec capture |
  | `musicsel_screen_lw3_208` | `cf828a3d6becd9e87bced302d64f5ec58a96e05e0b1e78fb6f0d0070c4e58111` | 2.08 music selection |
  | `musicsel_screen_lw3_301` | `ad3bd132bd146ef6c5479ecced0c5d24fd70e9bd3fefb46f81b419be152f0c67` | 3.01 music selection |
  | `stuntladder` | `f6d4492c7bb8c6376de643db09fe8ea0af52a639c849c1b2c86a0a928a9b591f` | the stunt ladder |
  | `l42` | `993f0683d6e0971c96f35d7d092edcabf23a5e8e31706ecc744cbc20e2a3c86e` | 0x140F during stunts |
  | `bonushunt` | `9b9943bfd3ee23a7da18eeae3329670342d67f5bccfa5bbb41955fd9e7a22bc5` | bonus byte |
  | `bonusmult` | `536003f61c185fc4bcd5bff80fa5673c0802f73d2c93344e8d27c57bc1bfc2c7` | bonus with the multiplier poked |
  | `jackpots2` | `e3abb5a4c197eb915a8fc8638c29e01d80ca3458483509ffd2a549b7985339eb` | jackpot scoring, flagged compromised for the re-lite question |
  | `av_play_03oct` | `f694106af304f4f0c4608b184667cf366625cd218728531c1a36086e70e6690a` | a full scripted game; Freeway count |
"""

OPEN_PLACES = (
	"Four places stay open. The three domes of solenoid 26 on the back panel rest on two machines' photographs, which agree as read but do not hold them on the panel when the reads are moved by the readers' error. "
	"The switch at the ramp's exit, 50, rests on the table's model, as the manual draws only the ramp's open end there"
)

knowledge_note = f"""# Lethal Weapon 3 (Data East, 1992)

Coverage: **partial - the full 8x8 switch and lamp matrices with connectors, wire colours and driver transistors, all 22 printed coil-driver slots with both halves of the Left/Right relay, nine mechanisms, and a measured position for every playfield switch, coil, flash lamp, controlled lamp and illumination bulb. Every switch, lamp and coil name was also read from the ROM's own service tests. {OPEN_PLACES}**

## Identity

Data East Lethal Weapon 3, 1992, `GEN_DEDMD32` - the 128x32 DMD generation, sound board DE2S. PinMAME roots the family at `lw3_208` with {len(drivers)} drivers, every one sharing `init_lw3` and therefore one `lw3GameData`, so all nine present identical playfield hardware. Three of the nine are later software rather than factory firmware - a 2013 voices mod and two 2020 community rulesets - which run on this same cabinet and so remain driver variants rather than new games. The voices mod is also the one set whose sound ROMs differ, swapping two of three for `_vm` variants; the other eight are uniform.

## The addendum corrects the manual about the display

The manual as printed says, on printed page 23, that the display is **32 x 64** dots. It is wrong. The factory addendum of 2 July 1992 states "The display is made up of 32 X 128 Dots not 32 X 64 Dots", and that is what pinned PinMAME independently declares through `de_128x32DMD` and `SNDBRD_DEDMD32`. Without the addendum the manual and the emulator would appear to disagree about the display and the manual would have been the wrong side to believe. It is recorded as its own source, not folded into the manual's, because it is a primary factory correction.

## The address model, and where it differs from WPC and Whitestar

Data East runs on the shared Williams System 11 core (`s11.c`); there is no `de.c`. `s11.c` installs no switch or lamp conversion of its own, so it inherits PinMAME's sequential defaults. **Both printed matrices are column-major**: address = (column - 1) x 8 + row. Column 1 of the switch matrix is the cabinet/coin column.

- **There is no GI channel at all.** General illumination is **public solenoid 11**, printed "GENERAL ILLUM. RELAY" (K-1) and commented `// GI output` in `s11.c`'s own `lw3_` typing block. The retained script agrees, naming its callback `SolRelayGI`. This is the second Data East machine in the project to confirm it, from a different manual.
- **Public solenoid 10 is the Left/Right relay**, printed "L/R COIL RELAY", which re-publishes outputs 1-8 at 25-32. The retained script binds all eight right-side addresses to Flash1R through Flash8R, so the pairing is confirmed on both sides. The superseded legacy record omits address 10 entirely.
- **64 lamps, and every one is populated** - the printed chart carries no "Not Used" cell.
- **Solenoids 33-44 are permanently zero on this machine.** That conclusion is scoped to `lw3GameData`: other Data East/System 11-derived configurations can populate part of the range through `S11_PRINTERLINE` or `S11_SNDOVERLAY`.

## Public switches 15 and 16 are cabinet flipper buttons despite the matrix labels

The manual contradicts itself. Its switch-matrix chart names addresses 15 and 16 Left EOS and Right EOS, but the adjacent Switch Part Numbers table lists `15* Left Flip. Cab` and `16* Right Flip. Cab.` with part number `180-5048-01`, and its legend says `* Indicates Cabinet Switches`. The parts table is the more specific physical identification and agrees with both PinMAME and the known-working script, so the canonical labels are Left/Right Flipper Cabinet Button while the printed EOS aliases remain documented.

`core.c:1740-1741` writes the flipper **button** state into the addresses `FLIP_SWNO(15,16)` names, and because this game declares no `FLIP_SOL` the end-of-stroke simulation at `core.c:1756-1775` never runs, so no end-of-stroke state is modelled.

**The mirroring is mode-dependent, and an unqualified rule here would be wrong.** Those two `core_setSw` calls sit inside `#ifdef PROC_SUPPORT` / `if (!coreGlobals.p_rocEn)` at `core.c:1733`, under the comment "Only handle flipper switches if we're not in a real game, otherwise they will get physically activated anyway". In an ordinary emulation build the addresses are rewritten from the flipper button bits on every `core_updateSw` pass, so a recreation cannot publish an end-of-stroke reading on them. In a P-ROC build driving real hardware the writes are skipped, because physical switches supply the state instead.

The mirrored state comes from PinMAME's flipper column, `CORE_FLIPPERSWCOL` (internal column 11), which `core_swSeq2m(n) = n + 7` publishes at switches 81-88. With keyboard handling off (the LibPinMAME default) `core_updateSw` copies the right button (82) into 16 and the left button (84) into 15, and fabricates 45/46 from 82 and 47/48 from 84, so **a consumer drives 82/84, never 15/16**. The other six column positions are end-of-stroke and upper-button bits this driver does not use and the ROM cannot read, and are recorded unused.

The retained known-working VPW 2.0 script writes both addresses directly from the cabinet flipper key, at `script.vbs:928-929` on key down and `960-961` on key up. In an emulation build those writes are overwritten on the next update and have no effect; that is a defect of the table, not a fact about the machine. The table still works because the same keys reach `DE.VBS` `vpmKeyDown`/`vpmKeyUp`, which write `swLRFlip = 82` and `swLLFlip = 84`. An earlier revision of this note read the direct writes as what a P-ROC-mode consumer would need. In a P-ROC build `core_updateSw` skips the copy and the state comes from the physical switches, so the table's writes are not what a P-ROC consumer needs either.

The superseded legacy record labels them "Left/Right Flipper Button", which describes what the emulator publishes rather than what the manual prints; both are recorded here.

## Lamps bind through `vpmMapLights`, not `Lampz`

The retained table uses the older idiom: each light's own `TimerInterval` field IS its ROM lamp index, and the lights sit in an `AllLamps` collection. A resolver written for the newer `Lampz.MassAssign` convention finds **zero** lamps here and reports a clean-looking result, which is how it was nearly missed. Four addresses - 7, 9, 18 and 27 - drive two bulbs at different places, and each bulb has its own position.

- **Lamp 7** lights the FIRE UZI window and a capped bulb in the ball launcher's gun, over the end of the shooter lane.
- **Lamp 27**, called Subway in the manual and in the ROM, lights the round red lamps in the two SUPER SPIN signs over the spinners. The two red subway windows in the board hold only flash lamps, of drives 3R and 8R.
- **Lamps 41, 42 and 43** stand in the sign on the building over the ramp's entrance, and lamp 44 in the building's tower.
- **Lamps 49 to 53** are 5, 10, 15, 20 and 25 Million. The manual's chart prints 3, 6, 9, 12 and 15 Million, but the ROM's lamp test and the windows in the playfield both read the higher values.
- **Lamp 44** is Silent Alarm in the manual and in 2.08's lamp test. The plastic under its dome reads MULTIBALL READY.

## Evidence and its limits

The contributor-supplied manual has **no text layer whatsoever** - {TRANSCRIPTION['document']['page_count']} pages, {TRANSCRIPTION['document']['character_count']} characters - so every table here was read from 400 dpi renders and transcribed by hand. The transcriptions are committed beside this definition and digest-checked.

**Positions** come from photographs. The frame is the retained VPW 2.0 table's playfield picture, 952 x 2162, a scan of a bare board. Photographs of two more bare boards, of assembled playfields and of wired undersides are fitted to it, and each position is measured in one picture and checked in others. The lamps that stand above the board (the building's sign and tower, the SUPER SPIN signs and the back panel's domes) are located by cameras fitted to photographs of assembled machines. The spinners and the ramp's two gates are the table's objects. The manual's switch drawing draws the spinners and the switch over the ramp's entrance and confirms them; of the ramp's exit it draws only the open end. `reports/spatial/data-east/lethal-weapon-3-1992.md` lists every check, and the `spatial-method` excerpt says which part marks which device.

**Flash lamps.** The Special Coil Wiring Diagram gives every drive its own wire, and the undersides show which sockets hang on it. The playfield has 29 flash lamps. An owner's numbered picture counts the same 29. The lamps the manual marks INSERT are on the backbox insert and have no position. Two windows can hold two lamps of one drive, and then one position stands for both. The table's flash lights are effects: it draws one light too many for drives 5R and 6R, on the back panel, whose three domes all belong to drive 2R.

**Drive 16** is printed as four playfield lamps. The ROM's coil test prints one insert and three playfield lamps, and photographs show three on the playfield: two below the FIRE UZI window and one in the launcher's gun.

**Drive 3's left half** has no coil. The Special Coil Wiring Diagram ends its line open beside NO COIL THIS LOCATION, and the ROM's coil test calls it NOT USED. The location drawing's callout 3L sits on the ball launch coil, which is drive 12, a number that the drawing does not show.

**Drive 6's right half** has three lamps. The manual, the ROM, the drawing's three callouts 6R and the undersides agree.

**Illumination.** The relay on solenoid 11 switches 33 playfield bulbs and the backbox bulbs, which no source counts.

**Switch polarity.** In the ROM's Active Switch Test no name shows while every public input is 0, and each address names itself while it is held at 1. All fitted matrix contacts are normally open.

**The CPU Board's jumper** that PinMAME calls W7 is J8 on this board. The manual's jumper table lists it as fitted for this game, which reads 0, PinMAME's default.

The drive-6 label is reconciled by the manual's own location drawing. Its drive table says `LEFT 3 BANK`, but printed page 28 places callout 6L beside the center drop-target bank, agreeing with the switch chart and the known-working script's `dtM` binding. The definition therefore calls the device Center Drop-Target Bank Reset while preserving `Left 3 Bank` as the manual wording; the relay-half name alone does not establish left-versus-center placement, as drive 7 appears in the same printed Left coil column but is named `RIGHT 3 BANK`.
""" + "\n" + ROM_KNOWLEDGE


def build() -> dict:
	"""Return the canonical definition assembled from the embedded literals."""
	return definition


def _comparable(payload: bytes) -> bytes:
	"""``payload`` with CRLF folded to LF, so the comparison ignores line endings and nothing else.

	These artifacts are compared byte-for-byte rather than as canonical JSON because their bytes
	are their identity: the gate has to keep refusing a reformatted definition, reordered keys or
	changed indentation. What it must not refuse is a checkout Git rewrote on the way to disk, as
	the Windows default ``core.autocrlf=true`` does to every LF in the working tree.
	"""
	return payload.replace(b"\r\n", b"\n")


def _definition_bytes() -> bytes:
	with tempfile.TemporaryDirectory() as scratch:
		probe = Path(scratch) / "definition.json"
		write_json(probe, definition)
		return probe.read_bytes()


def _artifacts() -> tuple[tuple[Path, bytes], ...]:
	spatial_markdown = spatial_evidence.report_markdown(spatial_report).encode("utf-8")
	report_bytes = (json.dumps(spatial_report, indent="\t", sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
	definition_bytes = _definition_bytes()
	return (
		(DEFINITION_PATH, definition_bytes),
		(SEED_PATH, definition_bytes),
		(SPATIAL_REPORT_PATH, report_bytes),
		(SPATIAL_REPORT_PATH.with_suffix(".md"), spatial_markdown),
		(KNOWLEDGE_PATH, knowledge_note.encode("utf-8")),
	)


def _write(root: Path) -> None:
	existing = root / "machines/author-ready/data-east/lethal-weapon-3-1992.json"
	if existing.is_file() and definition["coverage"]["status"] != "author_ready":
		raise RuntimeError(f"refusing to curate while an author-ready artifact exists (preserved): {existing}")
	write_json(root / DEFINITION_PATH.relative_to(ROOT), definition)
	write_json(root / SEED_PATH.relative_to(ROOT), definition)
	for path, payload in _artifacts()[2:]:
		target = root / path.relative_to(ROOT)
		target.parent.mkdir(parents=True, exist_ok=True)
		with target.open("wb") as stream:
			stream.write(payload)


def _check(root: Path) -> None:
	for path, expected in _artifacts():
		target = root / path.relative_to(ROOT)
		label = {"machines": "definition", "seeds": "seed", "reports": "spatial report"}.get(
			next((part for part in ("machines", "seeds", "reports") if part in target.parts), ""),
			"knowledge note")
		if not target.is_file():
			raise RuntimeError(f"Lethal Weapon 3 {label} is missing: {target}")
		if _comparable(target.read_bytes()) != _comparable(expected):
			raise RuntimeError(f"Lethal Weapon 3 {label} does not match the deterministic curator: {target}")
	report = load_json(root / SPATIAL_REPORT_PATH.relative_to(ROOT))
	expected_format = "pinmame-spatial-audit" if definition["coverage"]["status"] == "author_ready" else "pinmame-spatial-blockers"
	if report.get("format") != expected_format or report.get("machine_id") != definition["machine"]["id"]:
		raise RuntimeError(
			f"Lethal Weapon 3 spatial report must be {expected_format} for a "
			f"{definition['coverage']['status']} machine and must name this machine")
	placements = sum(
		len(device.get("spatial", {}).get("placements", []))
		for collection in ("inputs", "outputs")
		for device in definition[collection])
	if report.get("placement_count") != placements:
		raise RuntimeError(
			f"Lethal Weapon 3 spatial report claims {report.get('placement_count')} placements "
			f"but the definition carries {placements}")
	print("Lethal Weapon 3 definition, seed, spatial report, and knowledge note match the deterministic curator.")


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true", help="Refuse drift between the curator and the canonical artifacts.")
	mode.add_argument("--regenerate", action="store_true", help="Write the canonical definition and pinned seed.")
	parser.add_argument("--repository-root", type=Path, default=ROOT, help="Repository root to operate on.")
	args = parser.parse_args()
	root = args.repository_root.resolve()
	if args.regenerate:
		_write(root)
		print(f"Wrote {DEFINITION_PATH.relative_to(ROOT)} and {SEED_PATH.relative_to(ROOT)}")
		return
	_check(root)


if __name__ == "__main__":
	main()

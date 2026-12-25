"""Build the Star Trek Pro (Stern 2013) definition, its knowledge note, spatial report and ROM excerpt.

The names, numbers and wire colours of the lamps, coils and switches come from the Pro ROM's own service tests
(``star_trek_pro_runtime.py`` summarizes the runs). The Pro's published manual prints the Premium/Limited Edition's lamp and
coil pages, so nothing here rests on them alone. ``--check`` rebuilds every file and fails on any difference.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
for import_root in (ROOT / "src", TOOLS):
	if str(import_root) not in sys.path:
		sys.path.insert(0, str(import_root))

import photo_cameras  # noqa: E402
import playfield_register  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, write_bytes  # noqa: E402
from curate_star_trek import CATALOG_SOURCE, CORE_SOURCE, PINMAME_REVISION, SWITCHES, driver_records, inputs, mechanism, output, provenance  # noqa: E402
from star_trek_pro_runtime import PINMAME_REVISION as RUN_REVISION, SEED as SERVICE  # noqa: E402

MACHINE_ID = "stern.star-trek-pro.2013"
PARTIAL_PATH = "machines/partial/stern/star-trek-pro-2013.json"
KNOWLEDGE_PATH = "knowledge/stern/star-trek-pro-2013.md"
REPORT_PATH = "reports/spatial/stern/star-trek-pro-2013.json"
EXCERPT_ROOT = "evidence/excerpts/stern.star-trek-pro.2013"
ROM_EXCERPT_PATH = f"{EXCERPT_ROOT}/rom-service-tests.md"

MANUAL = "manual.star-trek-pro"
VPX_SOURCE = "vpx.star-trek-pro-fss"
TABLE_SOURCE = "vpx-table.star-trek-pro-fss"
BOOT_SOURCE = "runtime.star-trek-pro.boot-start"
LAMP_TEST = "runtime.star-trek-pro.lamp-test"
COIL_TEST = "runtime.star-trek-pro.coil-test"
SWITCH_TEST = "runtime.star-trek-pro.switch-test"
GAMEPLAY = "runtime.star-trek-pro.gameplay-probe"
RUN_CORE = f"pinmame.core.{RUN_REVISION[:12]}"
BARE_BOARD = "photos.star-trek-pro.bare-playfield"
FACTORY_PICTURE = "photo.star-trek-pro.factory"
MACHINE_PHOTOS = "photos.star-trek-pro.two-machines"
OWNER_POSTS = "posts.star-trek-pro.owners"
LE_TABLE_SOURCE = "vpx-table.star-trek-enterprise-le-geometry"

CAMERAS = json.loads((ROOT / "tools/seeds/stern/star-trek-pro-2013-cameras.json").read_text(encoding="utf-8"))
HOLES = json.loads((ROOT / "tools/seeds/stern/star-trek-pro-2013-board-holes.json").read_text(encoding="utf-8"))
HOLE_LIMIT = 0.015

# Centres of the retained Pro table's objects, normalized by its bounds.
INPUT_POSITIONS = {
	1: [(0.578782, 0.138478)], 2: [(0.671218, 0.138478)], 4: [(0.757878, 0.144565)],
	7: [(0.788121, 0.605974)], 8: [(0.798888, 0.631463)], 9: [(0.808342, 0.657495)],
	10: [(0.102416, 0.482826)], 11: [(0.516468, 0.312082)], 12: [(0.229517, 0.531196)],
	13: [(0.134454, 0.305924)], 14: [(0.319853, 0.235272)],
	18: [(0.703727, 0.946296)], 19: [(0.749432, 0.933741)], 20: [(0.796670, 0.921846)],
	21: [(0.849790, 0.906658)], 23: [(0.939863, 0.909891)],
	24: [(0.077731, 0.806522)], 25: [(0.149160, 0.790435)],
	26: [(0.242986, 0.774518)], 27: [(0.682742, 0.775298)],
	28: [(0.775998, 0.790978)], 29: [(0.851891, 0.809348)],
	30: [(0.581736, 0.214458)], 31: [(0.799698, 0.219893)], 32: [(0.675748, 0.290545)],
	33: [(0.500525, 0.297554)], 34: [(0.490021, 0.258207)],
	35: [(0.001576, 0.335054)], 36: [(0.202206, 0.062663)],
	37: [(0.808298, 0.239620)], 38: [(0.941702, 0.202228)],
	39: [(0.289259, 0.452677)], 40: [(0.293899, 0.478655)], 41: [(0.298363, 0.504959)],
	42: [(0.094844, 0.621680)], 43: [(0.090117, 0.648093)], 44: [(0.868172, 0.617935)],
	45: [(0.181548, 0.575738)], 46: [(0.298100, 0.347061)], 47: [(0.444547, 0.332966)],
	48: [(0.625131, 0.324235)], 49: [(0.633885, 0.413329)], 50: [(0.774991, 0.428872)],
	51: [(0.896534, 0.148261)], 52: [(0.067227, 0.236522)],
	81: [(0.621586, 0.888587)], 83: [(0.305935, 0.888587)],
}

SOLENOID_POSITIONS = {
	1: (0.849790, 0.906658), 2: (0.938813, 0.911467), 3: (0.498950, 0.261848),
	4: (0.516468, 0.312082), 5: (0.516468, 0.312082), 6: (0.102416, 0.482826),
	7: (0.490809, 0.234511), 9: (0.581736, 0.214458), 10: (0.799698, 0.219893),
	11: (0.675748, 0.290545), 12: (0.850839, 0.517146),
	13: (0.242986, 0.774518), 14: (0.682742, 0.775298),
	15: (0.305935, 0.888587), 16: (0.621586, 0.888587),
	19: (0.033482, 0.095380), 20: (0.756171, 0.117120),
	29: (0.233390, 0.533342), 31: (0.504202, 0.216957),
}

LAMP_POSITIONS = {
	4: (0.074711, 0.743166), 5: (0.148766, 0.726753), 7: (0.774028, 0.727296), 8: (0.850184, 0.746535),
	9: (0.460872, 0.736671), 10: (0.517069, 0.779280), 11: (0.573792, 0.821889), 12: (0.465074, 0.864063),
	13: (0.465993, 0.916101), 14: (0.355305, 0.821889), 15: (0.407826, 0.779280), 16: (0.464548, 0.821889),
	17: (0.460084, 0.698111), 18: (0.460084, 0.670285), 19: (0.460084, 0.643111), 20: (0.458246, 0.615285),
	21: (0.457195, 0.586264), 22: (0.456145, 0.558111), 23: (0.455095, 0.530285), 24: (0.454307, 0.502242),
	25: (0.210084, 0.653302), 26: (0.274947, 0.586128), 27: (0.820903, 0.458519),
	28: (0.683036, 0.449063), 29: (0.381828, 0.367106), 30: (0.518120, 0.363519),
	32: (0.269301, 0.698274), 33: (0.210084, 0.653302), 34: (0.274947, 0.586128),
	35: (0.820903, 0.458519), 36: (0.683036, 0.449063), 37: (0.381828, 0.367106),
	38: (0.518120, 0.363519), 40: (0.142069, 0.652133), 41: (0.210084, 0.653302),
	42: (0.274947, 0.586128), 43: (0.820903, 0.458519), 44: (0.683036, 0.449063),
	45: (0.381828, 0.367106), 46: (0.518120, 0.363519), 48: (0.146534, 0.623655),
	49: (0.319722, 0.636209), 50: (0.205095, 0.592894), 51: (0.135373, 0.585557),
	52: (0.106749, 0.536861), 53: (0.353466, 0.504633), 54: (0.346376, 0.477894),
	55: (0.341649, 0.452459), 56: (0.400604, 0.419796), 57: (0.326418, 0.355068),
	59: (0.446691, 0.353764), 60: (0.605436, 0.357948), 61: (0.589023, 0.393655),
	62: (0.531907, 0.415992), 63: (0.536371, 0.463600), 64: (0.543724, 0.511209),
	65: (0.577468, 0.100503), 66: (0.668592, 0.100503), 67: (0.757090, 0.106590),
	68: (0.620273, 0.433764), 69: (0.761029, 0.448872), 70: (0.658745, 0.501100),
	71: (0.783219, 0.507622), 72: (0.705751, 0.569905), 73: (0.638130, 0.586481),
	74: (0.738445, 0.610394), 75: (0.746849, 0.636372), 76: (0.756828, 0.662459),
}

GI_POSITIONS = [
	("newlighttest76", 0.767069, 0.841522), ("newlighttest77", 0.224790, 0.802391),
	("newlighttest78", 0.725840, 0.766957), ("newlighttest79", 0.702731, 0.803261),
	("newlighttest80", 0.037815, 0.631739), ("newlighttest81", 0.161239, 0.841522),
	("newlighttest82", 0.233718, 0.865652), ("newlighttest83", 0.694590, 0.865652),
	("newlighttest84", 0.538340, 0.136957), ("newlighttest85", 0.625525, 0.136522),
	("newlighttest86", 0.716387, 0.140652), ("newlighttest87", 0.807637, 0.154783),
	("newlighttest88", 0.827731, 0.611413), ("newlighttest89", 0.242122, 0.431957),
	("newlighttest90", 0.201681, 0.766087), ("gilight1", 0.850315, 0.516359),
	("gilight113", 0.305410, 0.887772), ("gilight114", 0.622111, 0.888207),
]


CABINET_INPUT_ROLES = {
	-7: "cabinet.tilt", -6: "cabinet.slam-tilt", -5: "cabinet.ticket-notch",
	-3: "service.back", -2: "service.down", -1: "service.up", 0: "service.enter",
	15: "cabinet.tournament-start", 16: "cabinet.start",
	65: "cabinet.coin.left", 66: "cabinet.coin.center", 67: "cabinet.coin.right", 68: "cabinet.coin.fourth",
	71: "cabinet.action", 82: "flipper.lower-right.button", 84: "flipper.lower-left.button", 86: "flipper.upper-right.button",
}


OBJECTS = {
	**{f"Light.l{address}": place for address, place in LAMP_POSITIONS.items()},
	"Light.f119a": SOLENOID_POSITIONS[19],
	"Bumper.Bumper1": SOLENOID_POSITIONS[9], "Bumper.Bumper2": SOLENOID_POSITIONS[10], "Bumper.Bumper3": SOLENOID_POSITIONS[11],
	"Flipper.UpRightFlipper": SOLENOID_POSITIONS[12], "Kicker.sw10": INPUT_POSITIONS[10][0],
	**{f"Trigger.sw{number}": INPUT_POSITIONS[number][0] for number in (1, 2, 4, 44, 51, 52)},
}

# Address: device ID, label. The IDs published before the ROM's names were read stay with the parts they name.
LAMPS = {
	1: ("lamp.start-button", "Start button"), 2: ("lamp.tournament-start-button", "Tournament start button"), 3: ("lamp.fire-button", "Fire button"),
	4: ("lamp.t-rek", "(T)REK"), 5: ("lamp.t-r-ek", "T(R)EK"), 6: ("lamp.bottom-spotlights", "Bottom spotlights"),
	7: ("lamp.tr-e-k", "TR(E)K"), 8: ("lamp.tre-k", "TRE(K)"),
	9: ("lamp.prime-directive", "Prime Directive"), 10: ("lamp.space-jump", "Space Jump"), 11: ("lamp.save-the-enterprise", "Save the Enterprise"),
	12: ("lamp.captain-s-chair", "Captain's Chair"), 13: ("lamp.shoot-again", "Shoot Again"), 14: ("lamp.destroy-the-drill", "Destroy the Drill"),
	15: ("lamp.klingon-battle", "Klingon Battle"), 16: ("lamp.nero", "Nero"),
	17: ("lamp.status-1-bottom", "Status 1 bottom"), **{number: (f"lamp.status-{number - 16}", f"Status {number - 16}") for number in range(18, 24)}, 24: ("lamp.status-8-top", "Status 8 top"),
	32: ("lamp.left-eject-enterprise-arrow", "Left eject Enterprise arrow"), 40: ("lamp.left-2-bank-bottom", "Left 2-bank bottom"), 48: ("lamp.left-2-bank-top", "Left 2-bank top"),
	49: ("lamp.left-orbit-enterprise-arrow", "Left orbit Enterprise arrow"), 50: ("lamp.red-target-1", "Red target 1"), 51: ("lamp.mission-start", "Mission start"),
	52: ("lamp.left-eject-lock", "Left eject lock"), 53: ("lamp.center-3-bank-bottom", "Center 3-bank bottom"), 54: ("lamp.center-3-bank-center", "Center 3-bank center"),
	55: ("lamp.center-3-bank-top", "Center 3-bank top"), 56: ("lamp.left-ramp-enterprise-arrow", "Left ramp Enterprise arrow"), 57: ("lamp.red-target-2", "Red target 2"),
	58: ("lamp.top-spotlight", "Top spotlight"), 59: ("lamp.red-target-3", "Red target 3"), 60: ("lamp.black-hole-arrow", "Purple black hole arrow"),
	61: ("lamp.red-target-4", "Red target 4"), 62: ("lamp.center-lane-enterprise-arrow", "Center lane Enterprise arrow"), 63: ("lamp.center-lane-lock", "Center lane lock"),
	64: ("lamp.extra-ball", "Extra ball"), 65: ("lamp.beam-me-up-65", "(BEAM) ME UP"), 66: ("lamp.beam-me-up-66", "BEAM (ME) UP"), 67: ("lamp.beam-me-up-67", "BEAM ME (UP)"),
	68: ("lamp.red-target-5", "Red target 5"), 69: ("lamp.red-target-6", "Red target 6"), 70: ("lamp.right-ramp-enterprise-arrow", "Right ramp Enterprise arrow"),
	71: ("lamp.right-orbit-enterprise-arrow", "Right orbit Enterprise arrow"), 72: ("lamp.away-team", "Away team"), 73: ("lamp.special", "Special"),
	74: ("lamp.right-3-bank-top", "Right 3-bank top"), 75: ("lamp.right-3-bank-center", "Right 3-bank center"), 76: ("lamp.right-3-bank-bottom", "Right 3-bank bottom"),
	77: ("lamp.warp-ramp-red", "Warp ramp red lens"), 78: ("lamp.vengeance-saucer", "Vengeance saucer LED"), 79: ("lamp.vengeance-nacelles", "Vengeance nacelle LEDs"),
	80: ("lamp.right-side-blue-playfield-spotlight", "Enterprise (optional)"),
}
# The red channel's address; green is eight and blue sixteen higher.
EMBLEMS = {25: "Left eject emblem", 26: "Left orbit emblem", 27: "Right orbit emblem", 28: "Right ramp emblem", 29: "Left ramp emblem", 30: "Center lane emblem", 31: "Warp ramp emblem"}
CABINET_LAMPS = {1: "cabinet.start", 2: "cabinet.tournament-start", 3: "cabinet.lighting"}
# Parts above the playfield, located by the cameras of the seed: address, then each placement's role and part.
RAISED_LAMPS = {
	6: (("left", "bottom-spotlight-left"), ("right", "bottom-spotlight-right")), 31: (("", "warp-emblem"),), 39: (("", "warp-emblem"),), 47: (("", "warp-emblem"),),
	58: (("", "top-spotlight"),), 77: (("", "warp-red-lens"),), 78: (("", "saucer-led"),), 79: (("left", "nacelle-left"), ("right", "nacelle-right")),
}
LAMP_NOTES = {
	6: "One address lights both reflector lamps above the slingshots, as '(X2)' in its name says. The Premium/Limited Edition drives lamps at these places as separate flashers.",
	58: "A reflector lamp on a gooseneck above the right ramp, turned by hand: Stern's picture and two owners' machines show it at slightly different angles.",
	60: "The purple insert above the round insert of red target 4. The ROM calls it an arrow and gives it no target; it points at the target marked BLACK HOLE.",
	61: "The round red insert below the purple arrow. The target it belongs to is switch 48, which the ROM calls BLACK HOLE TARGET.",
	77: "The red lens on the warp ramp's sign, below the emblem.",
	78: "The blue LED on the neck of the Vengeance.", 79: "One address lights the LED at the front of each nacelle, as '(X2)' in its name says.",
	80: "The name says that the three lamps are an option. Stern's picture of the Pro and photographs of two owners' machines show no Enterprise and no lamp at the right orbit, where the retained table draws its light l80. Where the option goes is not known, so it has no placement.",
}

# Address: device ID, label, kind, availability.
COILS = {
	1: ("trough-up-kicker", "Trough up-kicker", "coil", "used"), 2: ("auto-launch", "Auto launch", "coil", "used"), 3: ("center-lock-magnet", "Center lock magnet", "magnet", "used"),
	4: ("center-drop-target-up", "Center drop target up", "coil", "used"), 5: ("center-drop-target-down", "Center drop target down", "coil", "used"), 6: ("left-eject", "Left eject", "coil", "used"),
	7: ("vengeance-super-speed-kickback", "Vengeance kickback", "coil", "used"), 8: ("shaker-motor", "Shaker motor", "motor", "optional"),
	9: ("left-pop-bumper", "Left pop bumper", "coil", "used"), 10: ("right-pop-bumper", "Right pop bumper", "coil", "used"), 11: ("bottom-pop-bumper", "Bottom pop bumper", "coil", "used"),
	12: ("upper-right-flipper", "Upper-right flipper", "coil", "used"), 13: ("left-slingshot", "Left slingshot", "coil", "used"), 14: ("right-slingshot", "Right slingshot", "coil", "used"),
	15: ("left-flipper", "Left flipper", "coil", "used"), 16: ("right-flipper", "Right flipper", "coil", "used"),
	19: ("left-ramp-top-flasher", "Left ramp top flasher", "flasher", "used"), 20: ("right-ramp-top-flasher", "Right ramp top flasher", "flasher", "used"), 21: ("kickback-flasher", "Kickback flasher", "flasher", "used"),
	23: ("left-ramp-flasher", "Left ramp flasher", "flasher", "used"), 24: ("coin-meter", "Optional coil", "coil", "optional"),
	25: ("pop-bumper-flasher", "Pop bumper flasher", "flasher", "used"), 26: ("warp-ramp-entrance-flasher", "Warp ramp entrance flasher", "flasher", "used"), 27: ("center-three-bank-flasher", "Center 3-bank flasher", "flasher", "used"),
	28: ("right-ramp-flasher", "Right ramp flasher", "flasher", "used"), 29: ("left-loop-flasher", "Left loop flasher", "flasher", "used"), 30: ("upper-right-flipper-flasher", "Upper-right flipper flasher", "flasher", "used"),
	31: ("vengeance-ship-flasher", "Vengeance ship flasher", "flasher", "used"),
	51: ("left-orbit-control-gate", "Left orbit control gate", "coil", "used"), 52: ("right-orbit-control-gate", "Right orbit control gate", "coil", "used"), 53: ("vengeance-ship", "Vengeance ship", "coil", "used"),
}
UNFITTED = {
	17: "the asteroid flasher on the left", 18: "the asteroid flasher on the right", 22: "the laser motor", 32: "the left bottom spotlight, which the Pro lights with lamp 6",
}
UNFITTED_NOTE = "The coil chart in the manual's PDF is the Premium/Limited Edition's and gives this output {part}. The Pro's ROM names it 'COIL {address} (NOT USED)', its coil test skips it, and PinMAME publishes nothing here in the coil test or in a game that hits every playfield switch. {seen}"
UNFITTED_SEEN = {
	17: "On Stern's picture of the Pro and on two owners' machines the asteroid is a flat, unlit plastic, and the bare Pro board has only a general illumination hole under it.",
	18: "On Stern's picture of the Pro and on two owners' machines the asteroid is a flat, unlit plastic, and the bare Pro board has only a general illumination hole under it.",
	22: "A maker of accessories for the game writes that the Pro lacks the hardware, wiring and software to drive the laser and its motor, and no picture of a Pro shows one.",
	32: "Stern's picture and two owners' machines show the same two reflector lamps above the slingshots that lamp 6 names.",
}
AUXILIARY_UNUSED = {**{address: "this" for address in (54, 55, 56, *range(59, 65))}, **{address: "gap" for address in (57, 58, 65, 66)}}
# The nominal supply voltage of each power wire, from the I/O Power Driver board that every S.A.M. game carries.
VOLTAGES = {"YEL-VIO": (50, "dc"), "VIO-YEL": (50, "dc"), "GRY-YEL": (50, "dc"), "BLU-YEL": (50, "dc"), "ORG": (20, "dc"), "RED-WHT": (16, "ac"), "RED": (5, "dc")}
COIL_NOTES = {
	12: "The coil chart in the manual's PDF prints GRY as the power wire.",
	14: "The coil chart in the manual's PDF prints BLU-BLU as the control wire.",
	20: "The coil chart in the manual's PDF prints VIO-YEL as the control wire.",
	24: "The coil test shows it, but firing it changes no public solenoid; public 24 pulses once for each coin.",
	51: "An owner replaced this gate and later measured a constant 73 V at its burnt coil, where the right gate only got a short burst in the coil test. PinMAME publishes it as the first output of its 12-transistor auxiliary board. Which board the Pro carries is not known.",
	52: "One owner's machine had lost this gate; its plug fired the Vengeance when put on output 53. PinMAME publishes it as the second output of its 12-transistor auxiliary board. Which board the Pro carries is not known.",
	53: "The part behind this name has not been seen. An owner fired the Vengeance through its connector, and photographs show the ship on a spring above a box. In the retained game the ROM pulses it only when it searches for a lost ball. PinMAME publishes it as the third output of its 12-transistor auxiliary board.",
}
FLASHER_HOLES = {21: "flasher-21", 23: "flasher-23", 25: "slot-25", 26: "flasher-26", 27: "flasher-27", 28: "flasher-28"}
HOLE_NOTES = {
	21: "The large hole between two smaller ones beside the kickback. An owner's photograph shows a nine-LED lamp in it.",
	23: "The large hole left of the center drop target.",
	25: "The middle of the long slot between the bumpers; where the socket sits along the slot has not been seen.",
	26: "The large hole at the entrance of the warp ramp.",
	27: "The large hole at the foot of the center bank. The retained table stands a general illumination light (newlighttest89) here, but the hole is as wide as the other flashers' holes.",
	28: "The large hole left of the right ramp.",
}
HOLE_BASIS = "Measured on the bare Pro board. The hole is the flasher's by its size and by the output's name in the ROM; no photograph of the wired underside has confirmed the lead."

ROLLOVER = "A rollover in a lane, not a target: the bare Pro board has its slot, and the retained table models a rollover."
SWITCH_LABELS = {
	1: ("BEAM lane", ROLLOVER), 2: ("ME lane", ROLLOVER), 4: ("UP lane", ROLLOVER),
	24: ("(T)REK lane", ROLLOVER), 25: ("T(R)EK lane", ROLLOVER), 28: ("TR(E)K lane", ROLLOVER), 29: ("TRE(K) lane", ROLLOVER),
	44: ("Upper flipper lane", "The ROM's switch test calls this switch UPPER FLIPPER LANE. The table's rollover stands in that lane, right of the upper-right flipper."),
	48: ("Black hole target", "The ROM's switch test calls it BLACK HOLE TARGET; versions 1.2 to 1.5 call it BIG RED TARGET. Its insert is the lamp that the ROM calls RED TARGET 4."),
}


def rom(kind: str, address: int) -> list[str]:
	return SERVICE[kind][str(address)]


def lamp_devices() -> list[dict[str, object]]:
	items = []
	for address in range(1, 81):
		name, drive, back = rom("lamps", address)
		wiring = {"board": "I/O Power Driver board lamp matrix", "drive_wire": drive, "return_wire": back}
		notes = f"The ROM's single lamp test prints '{name}' and lights only this address."
		red = 25 + (address - 25) % 8
		channel = (address - 25) // 8
		if 25 <= address <= 47 and red in EMBLEMS and channel < 3:
			color = ("red", "green", "blue")[channel]
			slug = EMBLEMS[red].casefold().replace(" ", "-")
			physical = {"notes": f"{notes} One of the three channels of one tri-color {'sign on the warp ramp' if red == 31 else 'insert'}.", "quantity": 1, "shared_emitter_group": f"lamp.{slug}", "emitter_channel": color, "co_located_addresses": [red, red + 8, red + 16], "shared_physical_quantity": 1}
			device_id, label, kind = f"lamp.{slug}-{color}", f"{EMBLEMS[red]} {color}", "rgb_lamp"
		else:
			(device_id, label), kind = LAMPS[address], "lamp"
			physical = {"notes": f"{notes} {LAMP_NOTES[address]}" if address in LAMP_NOTES else notes, "quantity": {6: 2, 79: 2, 80: 3}.get(address, 1)}
		sources = (LAMP_TEST, VPX_SOURCE) if address in LAMP_POSITIONS else (LAMP_TEST, FACTORY_PICTURE, MACHINE_PHOTOS) if address in RAISED_LAMPS or address == 80 else (LAMP_TEST,)
		items.append(output(address, label, kind, "optional" if address == 80 else "used", "validated", sources, "pinmame.output.lamp", str(address), physical, wiring, device_id))
		if address in CABINET_LAMPS:
			items[-1]["roles"] = [CABINET_LAMPS[address]]
	return items


def coil_devices() -> list[dict[str, object]]:
	items = []
	for address in (*range(1, 34), *range(51, 67)):
		if address == 33:
			items.append(output(33, "PinMAME SAM game-on state", "virtual", "used", "validated", (CORE_SOURCE,), physical={"notes": "SAM_FASTFLIPSOL synthetic state used for low-latency flipper gating; not a physical I/O Power Driver transistor."}, output_id="virtual.game-on"))
		elif address in UNFITTED:
			seen = {17: (FACTORY_PICTURE, MACHINE_PHOTOS, BARE_BOARD), 18: (FACTORY_PICTURE, MACHINE_PHOTOS, BARE_BOARD), 22: (OWNER_POSTS,), 32: (FACTORY_PICTURE, MACHINE_PHOTOS, LAMP_TEST)}[address]
			notes = UNFITTED_NOTE.format(part=UNFITTED[address], address=address, seen=UNFITTED_SEEN[address])
			items.append(output(address, f"Unused solenoid output {address}", "coil", "unused", "validated", (COIL_TEST, GAMEPLAY, *seen), manual_address=str(address), physical={"notes": notes}, wiring={"board": "I/O Power Driver board", "driver_transistor": f"Q{address}"}, output_id=f"device.unused-solenoid-{address}"))
		elif address in AUXILIARY_UNUSED:
			notes = "PinMAME's 12-transistor auxiliary board has no output here." if AUXILIARY_UNUSED[address] == "gap" else "PinMAME can publish this output for every Star Trek ROM. The Pro's coil test ends at #53, and nothing is published here in the coil test or in a game that hits every playfield switch."
			items.append(output(address, f"Unused auxiliary output {address}", "coil", "unused", "validated", (COIL_TEST, GAMEPLAY, RUN_CORE), physical={"notes": notes}, output_id=f"device.unused-auxiliary-output-{address}"))
		else:
			slug, label, kind, availability = COILS[address]
			name, power, control = rom("coils", address)
			wiring = {"power_wire": power, "control_wire": control}
			if address < 33:
				wiring = {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", **wiring}
				wiring.update({"nominal_voltage_v": VOLTAGES[power][0], "voltage_type": VOLTAGES[power][1]})
			notes = f"The ROM's coil test prints '{name}'."
			if address in COIL_NOTES:
				notes += f" {COIL_NOTES[address]}"
			sources = (COIL_TEST, GAMEPLAY, OWNER_POSTS, RUN_CORE) if address > 50 else (COIL_TEST, GAMEPLAY, VPX_SOURCE) if availability == "used" else (COIL_TEST,)
			items.append(output(address, label, kind, availability, "validated", sources, manual_address=str(address), physical={"notes": notes, "quantity": 1}, wiring=wiring, output_id=f"device.{slug}"))
	return items


def switch_devices() -> list[dict[str, object]]:
	items = inputs(MANUAL, True, {number: spec for number, spec in SWITCHES.items() if number != 53}, VPX_SOURCE)
	for item in items:
		address = int(item["binding"]["device"])
		if item["binding"]["group"] != "pinmame.input.switch":
			continue
		if str(address) in SERVICE["switches"]:
			item["provenance"]["source_refs"].append(SWITCH_TEST)
		notes = []
		if address in SWITCH_LABELS:
			item["label"], note = SWITCH_LABELS[address]
			notes.append(note)
		if address == 61:
			notes.append("The ROM prints TAN-BLU for this unused switch, the wire of its neighbour 62; the manual's matrix prints TAN-GRN.")
		if address == 69:
			item.update({"id": "switch.fifth-coin-chute", "label": "Fifth coin chute", "availability": "optional"})
			notes.append("The ROM's switch test calls it FIFTH COIN SLOT; the manual's table leaves it unused.")
		if notes:
			item["physical"]["notes"] = " ".join(notes)
	return items


def fitted_cameras() -> dict[str, object]:
	return photo_cameras.evaluate(CAMERAS, OBJECTS)


def measured_holes() -> tuple[dict[str, tuple[float, float]], dict[str, dict[str, float | int]], dict[str, float]]:
	"""Place each hole of the bare board on the first picture whose controls enclose it; later pictures must agree."""
	places: dict[str, tuple[float, float]] = {}
	figures: dict[str, dict[str, float | int]] = {}
	apart: dict[str, float] = {}
	for key, page in HOLES["pages"].items():
		pairs = [(tuple(map(float, pixel)), OBJECTS[name]) for name, pixel in page["controls"].items()]
		worst = max(math.dist(playfield_register.project(playfield_register.homography(pairs[:index] + pairs[index + 1:]), pixel), place) for index, (pixel, place) in enumerate(pairs))
		if worst > HOLE_LIMIT:
			raise ValueError(f"{page['locator']}: a control left out misses its place by {worst:.4f}")
		figures[key] = {"controls": len(pairs), "largest_leave_one_out": round(worst, 4)}
		transform = playfield_register.homography(pairs)
		corners = playfield_register.hull([place for _, place in pairs])
		for name, pixel in page["reads"].items():
			place = playfield_register.project(transform, tuple(map(float, pixel)))
			if not playfield_register.inside(place, corners):
				continue
			if name not in places:
				places[name] = (round(place[0], 4), round(place[1], 4))
				continue
			apart[name] = max(apart.get(name, 0.0), round(math.dist(places[name], place), 4))
			if apart[name] > HOLE_LIMIT:
				raise ValueError(f"{name}: {page['locator']} puts it {apart[name]} from the picture before")
	if math.dist(places["magnet"], SOLENOID_POSITIONS[3]) > HOLE_LIMIT:
		raise ValueError("the magnet's hole does not lie where the table puts the magnet")
	return places, figures, apart


def place(device: dict[str, object], status: str, points: list[tuple[str, tuple[float, float]]], sources: tuple[str, ...]) -> None:
	device["spatial"] = {"status": status, "placements": [
		{"id": f"{device['id']}.{role}", "role": role.split(".")[0], "space": "playfield", "x": point[0], "y": point[1], "provenance": provenance(status, *sources)} for role, point in points
	]}


def nowhere(device: dict[str, object], reason: str, *sources: str) -> None:
	device["spatial"] = {"status": "not_applicable", "reason": reason, "provenance": provenance("validated", *sources)}


def note(device: dict[str, object], text: str) -> None:
	physical = device.setdefault("physical", {})
	physical["notes"] = f"{physical.get('notes', '')} {text}".strip()


TABLE = (VPX_SOURCE, TABLE_SOURCE)


def place_inputs(items: list[dict[str, object]]) -> None:
	for device in items:
		address = int(device["binding"]["device"])
		if device["binding"]["group"] == "pinmame.input.dip":
			nowhere(device, "dip_switch", MANUAL)
		elif device["availability"] == "unused":
			nowhere(device, "unused", MANUAL)
		elif address in INPUT_POSITIONS:
			if 18 <= address <= 21:
				place(device, "observed", [("sensor", INPUT_POSITIONS[address][0])], (*TABLE, LE_TABLE_SOURCE))
				note(device, "The place comes from a Limited Edition table: the retained Pro table draws no trough positions, so that table's four trough balls were moved onto the Pro table's ball release. No photograph of a Pro's trough has confirmed it.")
			else:
				place(device, "validated", [("sensor", INPUT_POSITIONS[address][0])], TABLE)
				if address in (26, 27):
					note(device, "The sensor is implicit in the table's slingshot wall; the centre of the wall is its place, good to about 0.02 in x and y.")
				elif address in (81, 83):
					note(device, "The contact is implicit in the flipper; the flipper's centre is its place, good to about 0.03 in x and y.")
		elif address == 22:
			note(device, "The retained Pro table does not model this opto, and no picture seen shows it, so it has no placement. It stands on the ejection path behind switch 21.")
		elif address == 69:
			device["roles"] = ["cabinet.coin.fifth"]
			nowhere(device, "cabinet_or_service", SWITCH_TEST)
		else:
			device.setdefault("roles", [CABINET_INPUT_ROLES[address]])
			nowhere(device, "cabinet_or_service", MANUAL)


def place_outputs(items: list[dict[str, object]], holes: dict[str, tuple[float, float]], cameras: dict[str, object]) -> None:
	for device in items:
		group, address = device["binding"]["group"], int(device["binding"]["device"])
		if device["kind"] == "virtual":
			nowhere(device, "virtual", CORE_SOURCE)
		elif device["availability"] == "unused":
			nowhere(device, "unused", COIL_TEST)
		elif group == "pinmame.output.gi":
			place(device, "observed", [(f"emitter.{name}", (x, y)) for name, x, y in GI_POSITIONS], TABLE)
		elif group == "pinmame.output.lamp":
			if address in CABINET_LAMPS:
				nowhere(device, "cabinet_or_service", LAMP_TEST)
			elif address in RAISED_LAMPS:
				points = [(f"emitter.{role}" if role else "emitter", (cameras["parts"][part]["x"], cameras["parts"][part]["y"])) for role, part in RAISED_LAMPS[address]]
				place(device, "observed", points, (FACTORY_PICTURE, MACHINE_PHOTOS))
				heights = " and ".join(str(cameras["parts"][part]["height"]) for _, part in RAISED_LAMPS[address])
				note(device, f"Located by the lines of sight of photographs of the assembled playfield, {heights} table units above the board. One curator read the pictures.")
			elif address in LAMP_POSITIONS:
				place(device, "validated", [("emitter", LAMP_POSITIONS[address])], TABLE)
		elif address in (8, 24):
			device["roles"] = ["cabinet.shaker" if address == 8 else "cabinet.coin-meter"]
			nowhere(device, "cabinet_or_service", COIL_TEST)
		elif address in FLASHER_HOLES:
			place(device, "observed", [("emitter", holes[FLASHER_HOLES[address]])], (BARE_BOARD, COIL_TEST, *((OWNER_POSTS,) if address == 21 else ())))
			note(device, f"{HOLE_NOTES[address]} {HOLE_BASIS}")
		elif address in SOLENOID_POSITIONS:
			status = "observed" if address == 20 else "validated"
			place(device, status, [("emitter" if device["kind"] == "flasher" else "effect", SOLENOID_POSITIONS[address])], TABLE)
			if address in (4, 5):
				note(device, "Outputs 4 and 5 move one drop target and share its place.")
			elif address in (13, 14):
				note(device, "The centre of the table's slingshot wall is its place, good to about 0.02 in x and y.")
			elif address == 20:
				note(device, "The place is the table's light. Photographs of three machines put the clear dome about 0.08 farther to the rear, near (0.77, 0.04), but that point lies outside the parts that fix the pictures.")
		elif address == 30:
			note(device, "The bare Pro board has a slot beside the upper-right flipper, near (0.88, 0.47), but it lies just outside the points that fix the picture, so the flasher has no placement.")


def mechanisms() -> list[dict[str, object]]:
	def add(name: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, sources: tuple[str, ...] = (SWITCH_TEST, GAMEPLAY), positions: list[dict[str, object]] | None = None, status: str = "validated") -> dict[str, object]:
		result = mechanism(f"mechanism.{name}", label, kind, [f"device.{item}" for item in actuators], [f"switch.{item}" for item in sensors], behavior, sources[0], True, positions, VPX_SOURCE, sources[1:])
		result["provenance"] = provenance(status, *sources, VPX_SOURCE)
		return result

	return [
		add("trough", "Four-ball trough", "kicker", ["trough-up-kicker"], ["trough-4-left", "trough-3", "trough-2", "trough-1", "trough-jam"], "Switches 18-21 hold four balls from left to right, and the jam opto, switch 22, stands on the ejection path. Output 1 ejects the ball at switch 21. The retained table creates four balls on 18-21 and does not model switch 22.", (SWITCH_TEST, GAMEPLAY, BOOT_SOURCE)),
		add("auto-launcher", "Auto launcher", "kicker", ["auto-launch"], ["shooter-lane"], "Output 2 launches the ball at shooter-lane switch 23. The retained table uses direction 40 degrees, base power 40, random variation 0.3 and a full-plunge time of 0.6 seconds."),
		add("left-eject", "Left eject", "kicker", ["left-eject"], ["left-eject"], "Switch 10 stays closed while the hole holds a ball, and output 6 ejects it. The retained table kicks at 184 degrees with force 22, Z velocity 55, and a variation of 2 in angle and force."),
		add("center-drop-target", "Center drop target", "drop_target_bank", ["center-drop-target-up", "center-drop-target-down"], ["center-drop-target"], "A hit drops the target and closes switch 11. Output 4 raises it and output 5 lowers it; raising it frees a ball held behind it.", positions=[{"id": "position.up", "label": "Up", "sensors": []}, {"id": "position.down", "label": "Down", "sensors": ["switch.center-drop-target"]}]),
		add("center-lock", "Center magnet lock", "toy", ["center-lock-magnet"], ["center-lock-bottom", "center-lock-top"], "Output 3 drives the magnet behind the center drop target; optos 33 and 34 see the ball at the bottom and the top of the lock. The retained table models a grab radius of 55 units with a centred capture."),
		add("vengeance", "Vengeance bash toy and kickback", "toy", ["vengeance-super-speed-kickback", "vengeance-ship"], ["center-drop-target"], "The Vengeance stands on a spring above the center lane and shakes when a ball hits it. Output 7 kicks back the ball under it; the retained table kicks at 175 degrees with force 40. Output 53 has the ship's name in the ROM and an owner fired the Vengeance through it, but the part it moves has not been seen, and in the retained game the ROM pulses it only when it searches for a lost ball. The ROM leaves switch 53, the Premium/Limited Edition's crash opto, unused.", (COIL_TEST, GAMEPLAY, FACTORY_PICTURE, MACHINE_PHOTOS, OWNER_POSTS), status="observed"),
		add("orbit-gates", "Two orbit control gates", "other", ["left-orbit-control-gate", "right-orbit-control-gate"], ["left-orbit", "right-orbit"], "Each gate has its own coil. The ROM pulses output 51, the left gate, when a ball closes the right orbit's switch 51, and output 52, the right gate, when it closes the left orbit's switch 52, so the ball can run through the whole orbit. A gate left closed ends the opposite orbit: with the left gate closed, balls from the right orbit and the plunger drop into the pop bumpers, as an owner whose gate had failed describes. The left gate stands behind the Vengeance. How long each gate stays open and where the right one stands have not been measured.", (COIL_TEST, GAMEPLAY, OWNER_POSTS), status="observed"),
		add("flippers", "Three flippers", "other", ["left-flipper", "right-flipper", "upper-right-flipper"], ["left-flipper-button", "left-flipper-end-of-stroke", "right-flipper-button", "right-flipper-end-of-stroke", "upper-right-flipper-button"], "Buttons 84 and 82 drive the lower flippers, outputs 15 and 16; their normally closed end-of-stroke contacts are 83 and 81. Switch 86, the second stage of the right button, drives the upper-right flipper, output 12. The retained table instead moves the upper flipper with output 16 and writes public switch 90; that is the table's simplification.", (MANUAL, SWITCH_TEST, COIL_TEST, GAMEPLAY)),
		add("pop-bumpers", "Three pop bumpers", "kicker", ["left-pop-bumper", "right-pop-bumper", "bottom-pop-bumper"], ["left-pop-bumper", "right-pop-bumper", "bottom-pop-bumper"], "Switches 30, 31 and 32 fire outputs 9, 10 and 11."),
		add("slingshots", "Left and right slingshots", "kicker", ["left-slingshot", "right-slingshot"], ["left-slingshot", "right-slingshot"], "Switches 26 and 27 fire outputs 13 and 14."),
		add("spinner", "Spinner", "other", [], ["spinner"], "Each turn of the spinner pulses switch 12."),
		add("beam-target-bank", "BEAM ME UP lanes", "other", [], ["beam-me-up-target-1", "beam-me-up-target-2", "beam-me-up-target-4"], "Three rollovers, switches 1, 2 and 4, in the three slotted lanes above the bumpers; their inserts are lamps 65-67.", (SWITCH_TEST, LAMP_TEST, BARE_BOARD)),
		add("trek-target-bank", "TREK lanes", "other", [], ["t-rek-target", "t-r-ek-target", "tr-e-k-target", "tre-k-target"], "Four rollovers, switches 24, 25, 28 and 29, in the slotted outlanes and inlanes; their inserts are lamps 4, 5, 7 and 8.", (SWITCH_TEST, LAMP_TEST, BARE_BOARD)),
		add("right-target-bank", "Right three-target bank", "other", [], ["right-3-bank-top", "right-3-bank-center", "right-3-bank-bottom"], "Switches 7, 8 and 9 from top to bottom; their inserts are lamps 74, 75 and 76.", (SWITCH_TEST, LAMP_TEST)),
		add("center-target-bank", "Center three-target bank", "other", [], ["center-3-bank-top", "center-3-bank-center", "center-3-bank-bottom"], "Switches 39, 40 and 41 from top to bottom; their inserts are lamps 55, 54 and 53, and flasher 27 is named after the bank.", (SWITCH_TEST, LAMP_TEST, COIL_TEST)),
		add("left-target-bank", "Left two-target bank", "other", [], ["left-2-bank-top", "left-2-bank-bottom"], "Switches 42 and 43; their inserts are lamps 48 and 40.", (SWITCH_TEST, LAMP_TEST)),
		add("red-targets", "Five red targets and the black hole target", "other", [], [f"red-target-{number}" for number in range(1, 7)], "Switches 45, 46, 47, 49 and 50 are red targets 1, 2, 3, 5 and 6, with the round inserts of lamps 50, 57, 59, 68 and 69. Switch 48, the fourth of the row, is the black hole target: the round insert in front of it is lamp 61, which the ROM calls red target 4, and the purple arrow behind that insert is lamp 60.", (SWITCH_TEST, LAMP_TEST)),
		add("ramps-and-orbits", "Ramps and orbits", "other", [], ["warp-ramp-entrance", "warp-ramp-exit", "left-ramp-entrance", "left-ramp-exit", "right-ramp-entrance", "right-ramp-exit", "left-orbit", "right-orbit"], "Entrance and exit switches are 13 and 36 on the warp ramp, 14 and 35 on the left ramp, 37 and 38 on the right ramp. Orbit switch 52 is on the left, 51 on the right. Flashers 19 and 20 stand at the tops of the left and right ramps, 23 and 28 beside them, 26 at the warp ramp's entrance and 29 at the left loop. The lane right of the upper-right flipper has its own switch, 44.", (SWITCH_TEST, COIL_TEST)),
		add("optional-shaker", "Optional shaker", "motorized", ["shaker-motor"], [], "Output 8 drives the optional shaker motor in the cabinet.", (COIL_TEST, GAMEPLAY)),
	]


KNOWLEDGE = """# Star Trek Pro (Stern, 2013)

Coverage: **partial**. Every address is named. Open are what the Vengeance ship's coil moves, how the orbit gates behave in detail, and several places; the spatial report lists them.

## Which source says what

This record covers every Star Trek driver without `h` in its name. PinMAME declares them as clones of an `h` set, but they run the Pro's own playfield.

The PDF that Stern publishes as the Pro's manual is largely the Premium/Limited Edition's. Its lamp pages (67-71), its coil chart and coil drawing (73, 74), its auxiliary board (117) and its general illumination drawing (150) describe the other edition. They list two asteroid flashers and a laser that the Pro does not have. The switch matrix on page 66 does hold for the Pro.

The names, numbers and wire colours of lamps, coils and switches therefore come from the ROM's own service tests, run on `st_161`. Each step of the lamp test lit only the lamp it named, and each step of the coil test fired the solenoid it named, except the optional coil 24.

## Outputs

| Outputs | What they drive |
| --- | --- |
| 1-7 | trough, auto launch, magnet, drop target up and down, left eject, Vengeance kickback |
| 8, 24 | optional shaker motor, optional coil such as a coin meter |
| 9-11, 13, 14 | bumpers and slingshots |
| 12, 15, 16 | upper-right, left and right flippers |
| 19-21, 23, 25-31 | flashers |
| 51, 52 | left and right orbit control gates |
| 53 | Vengeance ship |
| 17, 18, 22, 32 | nothing: no asteroid flashers, no laser motor, and the bottom spotlights are lamp 6 |
| 54-66 | nothing on the Pro |

Outputs 51-53 are easy to miss, because the coil chart in the PDF ends at 32. Owners of Pro machines describe both gates and the ship's coil. PinMAME publishes them where the Limited Edition's 12-transistor board stands. Which driver board the Pro carries for them is not known.

## Lamps

All 80 addresses are used; 80 is an option.

- Seven tri-color emblems use one address per color: red 25-31, green 33-39, blue 41-47. In order they are left eject, left orbit, right orbit, right ramp, left ramp, center lane and warp ramp. The first six are inserts. The seventh is the sign on the warp ramp, with a red lens of its own, lamp 77.
- The Enterprise arrows under the emblems are 32, 49, 56, 62, 70 and 71.
- The purple arrow is 60. The round insert in front of it is 61, which the ROM calls red target 4. Its target is switch 48, the black hole target.
- Lamp 6 lights both reflector lamps above the slingshots. Lamp 58 is the reflector lamp above the right ramp. Lamp 78 is the LED on the saucer's neck, and 79 lights both nacelles of the Vengeance.
- Lamps 1, 2 and 3 are the start, tournament and fire buttons.
- Lamp 80 is named `ENTERPRISE (OPTIONAL X3)`. No picture of a Pro shows it. The retained table draws a blue spotlight for it at the right orbit; that is the table's own idea.

The retained table names no lamps. A recreation that follows its artwork must still bind the addresses above.

## Switches

The trough holds four balls on switches 18-21, with the jam opto 22 on the ejection path. Switches 1, 2 and 4 are the BEAM ME UP lanes, and 24, 25, 28 and 29 the TREK lanes: rollovers, not targets. Switch 44 is the lane right of the upper-right flipper. Switch 53, the Limited Edition's crash opto, is unused.

Public addresses of the cabinet switches differ from the printed numbers: fire 71 (D-7), left flipper 84 (D-9) with end-of-stroke 83, right flipper 82 (D-11) with 81, upper-right flipper 86 (D-15). The end-of-stroke contacts are normally closed.

## Center lane, magnet and Vengeance

The drop target reports switch 11; output 4 raises it and 5 lowers it. Behind it the magnet, output 3, holds balls that optos 33 and 34 see. The Vengeance stands above on a spring and shakes when it is hit; it does not dive as the Limited Edition's does. Output 7 kicks back the ball under it.

Output 53 is named after the ship. An owner fired the Vengeance through its connector. In the retained game the ROM pulses it only when it searches for a lost ball. What it moves has not been seen.

## Orbit gates

The ROM pulses the left gate, 51, when a ball enters the right orbit, and the right gate, 52, when it enters the left orbit. The opened gate lets the ball run through. With the left gate closed, balls from the right orbit and the plunger drop into the bumpers. The left gate stands behind the Vengeance. On a machine whose gate has failed, the shot no longer returns to the flippers.

## Upper-right flipper

It has its own coil, output 12, and its own button contact, switch 86, the second stage of the right button. The retained table moves it with output 16 and writes switch 90. Use 12 and 86.

## Recreation checklist

- Bind lamps, coils and switches by the ROM's names in `evidence/excerpts/stern.star-trek-pro.2013/rom-service-tests.md`, not by the PDF's lamp and coil pages.
- Build the two orbit gates on 51 and 52, and give the Vengeance its coil on 53.
- Leave out the asteroid flashers, the laser, the diving Vengeance with its latch and crash opto, the rotating kicker and the bottom-drain kickback.
- The retained table's kick angles, forces and times are good starting values. They are that table's tuning, not measurements.
"""


MANUAL_EXCERPTS = [
	{"id": "excerpt.star-trek-pro.switch-table", "locator": "Star-Trek-Pro-Manual.pdf PDF page 66, crop box 0.05,0.06,0.95,0.92; complete shared switch matrix, dedicated switches, and DIP positions.", "path": "evidence/excerpts/stern.star-trek-pro.2013/switch-table.md", "sha256": "17195c0c9d5955ad400f742058b58ca4772abfc5e0f5ce2f5694f7635f099d04", "image": "evidence/excerpts/stern.star-trek-pro.2013/switch-table.webp", "image_sha256": "3303660129679699aa1147945bc0bcd4f7dfdb977ffb0b67dfae405cc0554b9c", "image_derivation": "Star-Trek-Pro-Manual.pdf page 66, crop box 0.05,0.06,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 299, 1053px across 10.97in), rendered at 71 dpi, capped to 700px wide, grayscale, 701x518 WebP quality 40", "method": "manual", "transcribed_by": "curator, read from the rendered source crop", "reviewed": True},
	{"id": "excerpt.star-trek-pro.coil-table", "locator": "Star-Trek-Pro-Manual.pdf PDF page 73, crop box 0.05,0.06,0.95,0.92; detailed Q1–Q32 coil chart.", "path": "evidence/excerpts/stern.star-trek-pro.2013/coil-table.md", "sha256": "02b9fd7335c4309e2e2b1597a410daa9a206bf46b4b977c5ce9fb8dbf5019278", "image": "evidence/excerpts/stern.star-trek-pro.2013/coil-table.webp", "image_sha256": "9c7f289817bb8c5ca437a1947888a905d0fe4f30c9769497594eb405a96f0f3e", "image_derivation": "Star-Trek-Pro-Manual.pdf page 73, crop box 0.05,0.06,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 329, 815px across 8.49in), rendered at 92 dpi, capped to 700px wide, grayscale, 701x865 WebP quality 40", "method": "manual", "transcribed_by": "curator, read from the rendered source crop", "reviewed": True},
	{"id": "excerpt.star-trek-pro.wiring-context", "locator": "Star-Trek-Pro-Manual.pdf PDF page 116, crop box 0.05,0.06,0.95,0.92; I/O board, CPU/sound board, and DMD connector overview.", "path": "evidence/excerpts/stern.star-trek-pro.2013/wiring-context.md", "sha256": "ecca494e23391cde3775eaa5e1a13da570ab2019967833b9443b818b7a7e4e07", "image": "evidence/excerpts/stern.star-trek-pro.2013/wiring-context.webp", "image_sha256": "1ac1986d0f2c7428dff3f03b05ccb16e47c04f20e663c9ee9a1f455865efb70e", "image_derivation": "Star-Trek-Pro-Manual.pdf page 116, crop box 0.05,0.06,0.95,0.92, scanned page rendered at its native resolution (embedded image xref 525, 1053px across 10.97in), rendered at 71 dpi, capped to 700px wide, grayscale, 701x518 WebP quality 40", "method": "manual", "transcribed_by": "curator, read from the rendered source crop", "reviewed": True},
]
LE_TABLE_RECORD = {
	"attribution": "The table authors credited by the table distribution",
	"id": LE_TABLE_SOURCE,
	"kind": "vpx_table",
	"known_working": True,
	"license": "NOASSERTION",
	"locator": "Star Trek Enterprise Limited Edition (Stern 2012).vpx (66,732,032 bytes), exact st_161hc table extracted with vpxtool git:v0.33.3. Used only for hidden trough-ball geometry: its drain is switch 18 and its four ball positions are switches 19-22, which are translated and mapped in order to physical Pro switches 18-21 by aligning the table's switch-22 trough-out with Pro BallRelease; no coordinate from its normalized frame is copied directly.",
	"original_filename": "Star Trek Enterprise Limited Edition (Stern 2012).vpx",
	"rights": "NOASSERTION",
	"sha256": "46e4642ebcfcbedc59c3cf950b92ccc0dcc68818752110004c4164cb1d54cc8e",
	"uri": "external:pinmame-vpx-sources/stern/star-trek-premium-limited-edition-2013/source/Star Trek Enterprise Limited Edition (Stern 2012).vpx",
}
TABLE_RECORDS = [
	{"id": "vpx.star-trek-pro-fss", "kind": "vpx_script", "uri": "local-evidence://vpx-script/star-trek-pro-fss", "sha256": "abc5dbb6ead12f16886143a50cfd2534c9baf855b070924dd7d82e404b4d69bf", "locator": "Star Trek Pro (Stern 2013)-[D&N][FSS][DMD].vbs extracted from the archived table; game st_161, initialization, switch handlers, solenoid callbacks, lamp timer, explicit GILighting collection behavior, and mechanism behavior", "license": "NOASSERTION", "attribution": "Table authors credited by the archived table", "original_filename": "Star Trek Pro (Stern 2013)-[D&N][FSS][DMD].vbs", "known_working": True},
	{"id": "vpx-table.star-trek-pro-fss", "kind": "vpx_table", "uri": "https://archive.org/details/Visual_Pinball_2020-06-20", "sha256": "2976e3313a6fa1ee6f26709d515661b81ade8f01894a847b907a5e608e5bb9e7", "locator": "Visual Pinball [VPXx] PinMame Tables [Full Single Screen]/Star Trek Pro (Stern 2013)-[D_N][FSS][DMD].zip; archive SHA-256 eaa577d4514b4945f6d98195a161c3de59d67c61f2b4d75e4c99169c9b6c1a34; exact 952 by 2300 game-item geometry, collections, and physical lamp objects extracted read-only with vpxtool git:v0.33.3", "license": "NOASSERTION", "attribution": "Table authors credited by the archived table", "original_filename": "Star Trek Pro (Stern 2013)-[D&N][FSS][DMD].vpx", "known_working": True},
]
BOOT_RECORD = {"id": "runtime.star-trek-pro.boot-start", "kind": "runtime_scenario", "uri": "external:pinmame-game-code/st_161c/harness/boot-start-pro.json", "revision": "4ec52ff0ac133ac251681518aed2249e19fe26eb", "sha256": "a8404eca7535f40ade66f652a94b3923d3d46c7c23315a38d554e475170656e7", "locator": "Exact st_161c boot/start scenario with switches 18-21 initialized, four coin pulses, and start; ROM archive SHA-256 f42dc29347fa2d8f9e2abff7b1ec958507d73e4c658a946c2fd5f3d290b557c0", "license": "NOASSERTION", "attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external"}
PINSIDE = "https://pinside.com/pinball"
RETAINED = "external:pinmame-review-artifacts/star-trek-pro-2013"


def sha256(path: str) -> str:
	return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def rom_excerpt() -> str:
	lines = [
		"# Star Trek Pro (Stern 2013): the names the ROM prints in its own service tests", "",
		"Read by eye on the retained 128x32 display frames; not independently reviewed. The Pro's published manual prints the Premium/Limited Edition's lamp and coil pages, so these screens are the source for the Pro's own names, numbers and wire colours.", "",
		"| Field | Value |", "| --- | --- |",
		"| Driver | `st_161` |", f"| Emulator | `pinmame64.dll` built from PinMAME `{RUN_REVISION}` |",
		"| Summaries | `evidence/runtime/sam/star-trek-pro-st_161-{lamp-test-sweep,coil-test-sweep,switch-test-sweep}.json`, with each frame's pixel hash |",
		"| Retained runs | `review-artifacts/star-trek-pro-2013/harness/` under the working root |", "",
		"## Single lamp test", "", "Each step lights only the public lamp address with the number shown. After #80 the test returns to #1.", "",
		"| Lamp | Name | Wires |", "| ---: | --- | --- |",
		*(f"| {number} | {name} | {first} / {second} |" for number, (name, first, second) in SERVICE["lamps"].items()), "",
		"## Single coil test", "", "The selector steps through these numbers and returns to #1. It never shows #17, #18, #22 or #32. SELECT fires the public solenoid with the number shown; only #24 fires none.", "",
		"| Coil | Name | Power wire / control wire |", "| ---: | --- | --- |",
		*(f"| {number} | {name} | {first} / {second} |" for number, (name, first, second) in SERVICE["coils"].items()), "",
		"## Switch test", "", "Each row is the frame shown while the public address was held at 1. `D-` numbers are dedicated switches. While 82, 84, 86 or 88 is held, PinMAME also closes the end-of-stroke bit below it, and the test names that one.", "",
		"| Public | Printed number | Name | Wires |", "| ---: | --- | --- | --- |",
		*(f"| {address} | {number} | {name} | {first} / {second} |" for address, (name, number, first, second) in SERVICE["switches"].items()), "",
	]
	return "\n".join(lines)


def runtime_source(source_id: str, kind: str, locator: str, excerpt_sha: str | None) -> dict[str, object]:
	path = f"evidence/runtime/sam/star-trek-pro-st_161-{kind}.json"
	record: dict[str, object] = {"id": source_id, "kind": "runtime_scenario", "uri": f"internal:{path}", "revision": RUN_REVISION, "sha256": sha256(path), "locator": locator, "license": "NOASSERTION", "attribution": "Generated locally with LibPinMAME from the user-authorized ROM corpus; ROM bytes remain external"}
	if excerpt_sha:
		record["excerpts"] = [{"id": f"excerpt.star-trek-pro.{kind}", "locator": f"Every screen of the st_161 {kind.replace('-', ' ')}", "path": ROM_EXCERPT_PATH, "sha256": excerpt_sha, "method": "manual", "transcribed_by": "curator", "reviewed": False}]
	return record


def photo_source(source_id: str, uri: str, digest: str, locator: str, attribution: str, acquired: str) -> dict[str, object]:
	return {"id": source_id, "kind": "human_review", "uri": uri, "sha256": digest, "locator": locator, "license": "NOASSERTION", "attribution": attribution, "acquired_at": acquired}


def sources(excerpt_sha: str) -> list[dict[str, object]]:
	return [
		{"id": MANUAL, "kind": "manual", "uri": "https://sternpinball.com/support/game-code/", "sha256": "23cb9e6683d7b357ada48678a8e157a8b64102ea012821c350a3f033fae66b28", "locator": "Star-Trek-Pro-Manual.pdf. Used for the Pro: PDF page 66, the switch matrix and dedicated switches, which agree with the ROM's switch test, and page 116, the board connectors. Drawn for the Premium/Limited Edition and not used for the Pro's names, fitment or places: pages 67 and 71 (switch and lamp drawings), 68-70 (RGB lamps), 73 (coil chart, which lists the asteroid flashers and the laser motor), 74 (coil drawing), 117 (auxiliary board) and 150 (general illumination).", "license": "NOASSERTION", "attribution": "Stern Pinball", "source_id": "stern", "original_filename": "Star-Trek-Pro-Manual.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-02T00:00:00Z", "excerpts": MANUAL_EXCERPTS},
		*TABLE_RECORDS, LE_TABLE_RECORD, BOOT_RECORD,
		runtime_source(LAMP_TEST, "lamp-test-sweep", "st_161 single lamp test, all 80 lamps: name, number, wires and the one public address that lights at each step", excerpt_sha),
		runtime_source(COIL_TEST, "coil-test-sweep", "st_161 single coil test, all 31 coils it offers: name, number, wires and the public solenoid that fires", excerpt_sha),
		runtime_source(SWITCH_TEST, "switch-test-sweep", "st_161 switch test with every public switch held in turn: name, number and wires", excerpt_sha),
		runtime_source(GAMEPLAY, "gameplay-probe", "st_161 game in which every playfield switch is hit, with the public solenoids each hit fires; outputs 17, 18, 22, 32 and 54-66 never change", None),
		photo_source(FACTORY_PICTURE, "https://wp.sternpinball.com/wp-content/uploads/2018/10/Stern-StarTrek-Pro-Playfield.png", CAMERAS["photos"]["factory-picture"]["image"]["sha256"], "Stern's picture of the assembled Pro playfield, 1036 by 2145 pixels", "Stern Pinball", "2026-12-25T00:00:00Z"),
		photo_source(MACHINE_PHOTOS, f"{PINSIDE}/market/classifieds/ad/226627", "ae3d395a32b1738056fba008940e0ba19ced8cefa2661e75a315bfb0e8f18cce", f"Five photographs of two owners' Pro machines, from ads 226627 and 224797; retained as {RETAINED}/photographs-spotlight, whose manifest has this SHA-256", "Pinside sellers", "2026-12-25T22:05:45Z"),
		photo_source(BARE_BOARD, f"{PINSIDE}/forum/topic/fs-stern-star-trek-pro-playfield/gallery", "81847ecb1020531cbab08110dc38c6317fac3b7197acd866ef76e7bca3716323", f"Seven photographs of a new, bare Pro playfield, top and underside (STAR TREK-PRO 830-5164-00); retained as {RETAINED}/photographs-bare-playfield, whose manifest has this SHA-256", "Pinside seller", "2026-12-25T22:38:15Z"),
		photo_source(OWNER_POSTS, f"{PINSIDE}/forum/topic/star-trek-clubmembers-only", "54a162841925a402a7809640bcacaccd1aee22e90f37eec1b75ec4dd41884451", f"Posts 3183485, 5851141, 5872317, 5875636, 6334871, 6342435 and 6349294 (the Pro's two orbit gates and the ship's coil), 4587238 and 8169725 (no laser), and 1166200 (no asteroid lights); texts and pictures retained as {RETAINED}/owner-posts, whose manifest has this SHA-256", "Pinside members", "2026-12-25T22:45:34Z"),
		{"id": CORE_SOURCE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "src/wpc/sam.c, Star Trek INITGAME and driver family; src/wpc/core.c, S.A.M. switch serialization; vpinball/scripts/sam.vbs, dedicated-switch constants", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": RUN_CORE, "kind": "pinmame_core", "uri": "https://github.com/vpinball/pinmame", "revision": RUN_REVISION, "locator": "src/wpc/sam.c: every Star Trek driver, Pro and Premium/Limited Edition alike, is declared with SAM_GAME_AUXSOL12, whose two strobes publish solenoids 51-56 and 59-64", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
		{"id": CATALOG_SOURCE, "kind": "pinmame_catalog", "uri": "https://github.com/vpinball/pinmame", "revision": PINMAME_REVISION, "locator": "PinmameGetGames", "license": "BSD-3-Clause", "attribution": "PinMAME contributors"},
	]


UNRESOLVED = [
	"Output 53, the Vengeance ship. The ROM names it and an owner fired the ship through its connector, but no picture shows the part it moves. Resolution path: a photograph of the mechanism under the ship on a Pro, or an owner's description of the ship during the coil test.",
	"Outputs 51 and 52, the orbit gates. One owner's photograph shows the left gate behind the Vengeance and the right gate has not been seen, so neither has a placement. Resolution path: photographs from above of the rear of a Pro with the ramps off.",
	"Flasher 30 has no placement: its slot on the bare board lies 0.006 outside the points that fix the picture. Resolution path: a photograph of the underside, or of the board with a known part nearer the right edge at the upper flipper.",
	"Flashers 21, 23 and 25-28 are placed at holes of the bare board that fit them by size and name. Only 21 has been seen with its lamp. Resolution path: a photograph of the wired underside of a Pro.",
	"Flasher 20. The table's light and the dome on three machines lie about 0.08 apart. Resolution path: a photograph whose controls reach the rear right corner.",
	"Lamps 6, 31, 39, 47, 58 and 77-79 are measured on photographs that one curator read. Resolution path: a second reader who has not seen these reads.",
	"Trough switches 18-21 come from a Limited Edition table, and the jam opto 22 has no placement. Resolution path: a photograph of a Pro's trough and the slot above it.",
	"Lamp 80, the optional three lamps of the Enterprise. Where the option goes is not known. Resolution path: its installation sheet, or a photograph of a Pro that has it.",
	"General illumination. The 18 places are the table's lights, not sockets that have been seen. Resolution path: a photograph of the wired underside of a Pro.",
]


def build() -> dict[str, bytes]:
	excerpt = rom_excerpt().encode("utf-8")
	holes, hole_figures, apart = measured_holes()
	cameras = fitted_cameras()
	switches, outputs = switch_devices(), coil_devices()
	outputs.append(output(0, "General illumination", "gi", "used", "validated", (CORE_SOURCE, BOOT_SOURCE), "pinmame.output.gi", physical={"notes": "The 18 places are the lights of the retained table's GILighting collection. They keep that table's lighting, but they are not sockets that have been seen: gilight1, gilight113 and gilight114 stand at the flippers' pivots. The manual's drawing of 41 lamps, PDF page 150, is the Limited Edition's."}, output_id="gi.general-illumination"))
	outputs += lamp_devices()
	place_inputs(switches)
	place_outputs(outputs, holes, cameras)
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE_ID, "name": "Star Trek Pro", "manufacturer": "Stern", "year": 2013, "ipdb_id": 6044, "opdb_id": "Gryw4-MwNky", "kind": "physical_pinball"},
		"coverage": {"status": "partial", "missing": ["mechanism_behavior", "spatial_placement"], "dimensions": {"catalog_identity": "validated", "address_enumeration": "validated", "semantic_naming": "validated", "physical_wiring": "validated", "mechanisms": "observed", "variant_coverage": "validated", "recreation_knowledge": "validated", "spatial_placement": "observed"}},
		"controller": {"platform": "pinmame.sam", "inversion_applied_by_emulator": True},
		"drivers": driver_records(False), "inputs": switches, "outputs": outputs,
		"displays": [{"id": "display.dmd", "label": "Dot-matrix display", "kind": "dmd", "width": 128, "height": 32, "spatial": {"status": "not_applicable", "reason": "cabinet_or_service", "provenance": provenance("validated", CORE_SOURCE)}, "provenance": provenance("validated", CORE_SOURCE, VPX_SOURCE, BOOT_SOURCE)}],
		"mechanisms": mechanisms(), "relationships": [], "sources": sources(hashlib.sha256(excerpt).hexdigest()),
		"knowledge": {"path": KNOWLEDGE_PATH, "status": "complete"}, "conflicts": [],
	}
	devices = [*switches, *outputs]
	located = [(device["id"], spot["id"], spot["provenance"]["status"]) for device in devices for spot in device.get("spatial", {}).get("placements", [])]
	report = {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "decision": "partial",
		"coordinate_convention": "x 0 left / 1 right; y 0 rear / 1 apron, player view; the retained Pro table's bounds, 952 by 2300",
		"counts": {"placements": len(located), "validated": sum(status == "validated" for *_, status in located), "observed": sum(status == "observed" for *_, status in located)},
		"without_placement": [device["id"] for device in devices if "spatial" not in device],
		"observed": [spot for _, spot, status in located if status == "observed"],
		"unresolved": UNRESOLVED,
		"table": {"source": TABLE_SOURCE, "script": VPX_SOURCE},
		"board_holes": {"seed": "tools/seeds/stern/star-trek-pro-2013-board-holes.json", "read_by": HOLES["read_by"], "limit": HOLE_LIMIT, "pictures": hole_figures, "places": {name: list(point) for name, point in holes.items()}, "largest_difference_between_pictures": apart, "magnet_from_table": round(math.dist(holes["magnet"], SOLENOID_POSITIONS[3]), 4)},
		"cameras": {"seed": "tools/seeds/stern/star-trek-pro-2013-cameras.json", "read_by": CAMERAS["read_by"], **cameras},
	}
	return {
		PARTIAL_PATH: canonical_bytes(definition), KNOWLEDGE_PATH: KNOWLEDGE.encode("utf-8"), REPORT_PATH: canonical_bytes(report),
		REPORT_PATH.replace(".json", ".md"): report_page(report).encode("utf-8"), ROM_EXCERPT_PATH: excerpt,
	}


def report_page(report: dict[str, object]) -> str:
	counts = report["counts"]
	return "\n".join([
		"# Star Trek Pro (Stern 2013): open placements", "",
		f"{counts['placements']} placements, {counts['validated']} validated and {counts['observed']} observed. The record stays partial.", "",
		"## Unresolved", "", *(f"- {item}" for item in UNRESOLVED), "",
		"## Method", "",
		"The frame is the retained Pro table, 952 by 2300 units. Inserts, switches and coils take the centres of the table objects its script binds.",
		"Flasher holes were read on three photographs of a bare Pro board. Each picture is fitted to inserts, bumpers and slots of the table that enclose the holes. The magnet's hole, which no fit uses, checks them.", "",
		"| Picture | Controls | Largest leave-one-out |", "| --- | ---: | ---: |",
		*(f"| {key} | {value['controls']} | {value['largest_leave_one_out']} |" for key, value in report["board_holes"]["pictures"].items()), "",
		"Parts above the board were located by the lines of sight of Stern's picture and photographs of two owners' machines.", "",
		"| Part | x | y | Height | Pictures |", "| --- | ---: | ---: | ---: | ---: |",
		*(f"| {name} | {part['x']} | {part['y']} | {part['height']} | {part['photos']} |" for name, part in report["cameras"]["parts"].items()), "",
	])


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("--check", action="store_true", help="fail if a file differs from what this script builds")
	arguments = parser.parse_args()
	files = build()
	if arguments.check:
		stale = [path for path, content in files.items() if not (ROOT / path).is_file() or (ROOT / path).read_bytes() != content]
		if stale:
			raise SystemExit(f"out of date: {', '.join(stale)}")
		return
	for path, content in files.items():
		write_bytes(ROOT / path, content)


if __name__ == "__main__":
	main()

"""Deterministically curate Stern Orbitor 1 from pinned, reviewed evidence.

Generation never reads a table, ROM, manual or photograph. ``--verify-evidence`` checks those
retained originals separately, with the lamp and coil behaviour the record relies on.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drawing_callouts
import playfield_register
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "stern.orbitor-1.1982"
DEFINITION = Path("machines/partial/stern/orbitor-1-1982.json")
NOTE = Path("knowledge/stern/orbitor-1-1982.md")
NOTE_SEED = Path("tools/seeds/stern/orbitor-1-1982-knowledge.md")
REPORT = Path("reports/spatial/stern/orbitor-1-1982.json")
REPORT_MD = REPORT.with_suffix(".md")
RUNTIME = Path("evidence/runtime/stern/orbitor-1-1982.json")
SEEDS = {
	"raw": (Path("tools/seeds/stern/orbitor-1-1982-raw.json"), "83cbc585174631d4c7a9fb13ac5734f13cf08fe0f005d1adcdbe8a726d3019f9"),
	"facts": (Path("tools/seeds/stern/orbitor-1-1982-facts.json"), "2d7b4feae7f70f434a6d799332e6b4b22c2730c3683b9bd85958d6aff67c452c"),
	"register": (Path("tools/seeds/stern/orbitor-1-1982-photo-register.json"), "5430eeb84be8b6e7a7581571b509bca75ea1010262d0b85507ff8e6ac829e4c2"),
	"callouts": (Path("tools/seeds/stern/orbitor-1-1982-callouts.json"), "b567bdca8da4551488acb61bf5b662cdda657028dea2cd4f61eb7bed4aee9cb7"),
}
EXCERPTS = "evidence/excerpts/stern.orbitor-1.1982/"
MANUAL, IDENTITY, TABLE, SCRIPT = "manual.orbitor-1", "ipdb.orbitor-1", "vpx-table.orbitor-1", "vpx-script.orbitor-1"
CORE, RUNS, CALLOUT_CHECK = "pinmame.orbitor-1", "runtime.orbitor-1", "review.orbitor-1.drawing-callouts"
CONTROLLER = "controller-profile.pinmame-stern-mpu200"
PHOTO = "photo.orbitor-1."
FILMS = {name: f"film.orbitor-1.{name}" for name in ("hibler", "tour", "tnt", "ray")}
PAGE_SOURCES = {
	"top": PHOTO + "top", "underside": PHOTO + "underside", "second-top": PHOTO + "second-top", "second-top-lit": PHOTO + "second-top-lit",
	"film-hibler": FILMS["hibler"], "film-tour": FILMS["tour"], "film-tnt": FILMS["tnt"],
}
BASE, CHANNEL, PLUG = PHOTO + "base-board", PHOTO + "ball-channel", PHOTO + "lamp-plug"

# Factory driver number (Q number of the self test) -> public address
PHYSICAL_TO_PUBLIC = dict(enumerate((2, 1, 6, 7, 3, 4, 5, 8, 11, 12, 14, 13, 9, 10, 19, 15, 17, 20, 18), 1))
TOP_BANK, LEFT_BANK, RIGHT_BANK = tuple(range(32, 25, -1)), (19, 20, 21), (22, 23, 24)
LETTERS = ("O1", "R1", "B", "I", "T", "O2", "R2")
LETTER_NAMES = {"O1": "first O", "R1": "first R", "B": "B", "I": "I", "T": "T", "O2": "second O", "R2": "second R"}

SWITCH_LABELS = {
	1: "Coin chute 1", 2: "Coin chute 2", 3: "Coin chute 3", 4: "Upper left target, increases the spinner value", 5: "Spinner", 6: "Credit button", 7: "Plumb-bob tilt",
	8: "Left and right side gates", 9: "Flipper time check", 17: "Lower rotor hit", 18: "Shooter lane, ball-ready light off",
	19: "Left bank, left target", 20: "Left bank, middle target", 21: "Left bank, right target", 22: "Right bank, left target", 23: "Right bank, middle target", 24: "Right bank, right target",
	25: "Upper rotor hit", 33: "Ball channel, right contact", 34: "Ball channel, left contact", 35: "Ball holder", 36: "Unused matrix position 36",
	37: "Rear left rubber", 38: "Rear right rubber", 39: "Front left rubber", 40: "Front right rubber",
	**{16 - i: f"Stand-up target, {LETTER_NAMES[letter]}" for i, letter in enumerate(LETTERS)},
	**{32 - i: f"Drop target, {LETTER_NAMES[letter]}" for i, letter in enumerate(LETTERS)},
}
SWITCH_ROLES = {1: ["cabinet.coin-1"], 2: ["cabinet.coin-2"], 3: ["cabinet.coin-3"], 6: ["cabinet.start"], 7: ["cabinet.tilt"]}
# Switch -> table objects that stand at its parts
SWITCH_OBJECTS = {4: ["sw4"], 5: ["sw5"], 8: ["sw8", "sw8a"], 9: ["LeftFlipper", "RightFlipper"], 17: ["Bumper2"], 25: ["Bumper1"], 35: ["sw35"],
                  **{n: [f"sw{n}"] for n in (*range(10, 17), *range(19, 25), *range(26, 33))}}
RUBBERS = (37, 38, 39, 40)
SWITCH_NOTES = {
	4: "One stand-up target below the ball holder.",
	5: "The wire of the spinner carries the target. The placement is the middle of the wire.",
	8: "The gate wire at the end of each side channel closes the same address. A closure scores 10 points and lets the ROM drop the leftmost standing letter target.",
	9: "The manual calls it FLIPPER TIME CHECK and draws the number at both flippers. The retained table closes it with either flipper key. A closure alone has no visible effect in the runs. It is not an end-of-stroke contact of the coil circuit, which is separate. Placed at the shafts of the flippers.",
	17: "A sensor board closes this contact when a ball brakes the lower rotor. Placed at the rotor's hub.",
	18: "The contact is on the shooter lane. The playfield sheet calls it BALL RDY LITE OFF, and the ROM turns the light off when it closes. It is not a rest position of the ball: a ball waiting at the plunger leaves it open. The retained table's trigger stands too far to the front and holds the address closed there.",
	25: "A sensor board closes this contact when a ball brakes the upper rotor. Placed at the rotor's hub.",
	33: "The contact next to the kicker. With two balls at home both contacts are closed. After a serve the other ball rolls here and 34 opens.",
	34: "The contact farther from the kicker. It opens when a ball is served and closes when the second ball is home.",
	35: "A ball that falls into the hole at the upper left stays there until the ROM fires solenoid 5.",
	37: "One leaf contact behind the rubber. No coil answers it.",
	38: "Two leaf contacts behind the rubber, wired together. No coil answers them.",
	39: "Two leaf contacts behind the rubber, wired together. The manual says bumper, but the part is a plate with a rubber and has no coil.",
	40: "Two leaf contacts behind the rubber, wired together. The playfield sheet prints BOTTOM LEFT BUMPER a second time here; the switch table and the location drawing say right.",
}
DIRECT = (
	(1, "Left flipper end-of-stroke", "LeftFlipper", True), (2, "Right flipper end-of-stroke", "RightFlipper", True),
	(3, "Coin-door memory clear", None, False), (5, "Front-door slam contact", None, False),
)
COILS = {
	1: ("device.top-bank-reset", "Seven-target bank reset", "coil", "B-24-1600"), 2: ("device.right-bank-reset", "Right bank reset", "coil", "B-27-2300"),
	3: ("device.left-bank-reset", "Left bank reset", "coil", "B-27-2300"), 4: ("device.outhole-kicker", "Outhole kicker to the shooter lane", "coil", None),
	5: ("device.ball-holder", "Ball holder release", "coil", None), 6: ("device.knocker", "Knocker", "coil", "N-26-1200"),
	7: ("device.unused-q4", "Unused Q4 driver", "coil", None), 8: ("device.unused-q8", "Unused Q8 driver", "coil", None),
	**{9 + i: (f"device.drop-target-{letter.lower()}", f"Drop target trip, {LETTER_NAMES[letter]}", "coil", "C1-31-1600") for i, letter in enumerate(LETTERS)},
	17: ("device.unused-q17", "Unused Q17 driver", "coil", None), 18: ("device.unused-q19", "Unused Q19 driver", "coil", None),
	19: ("device.flipper-enable-relay", "Flipper enable relay", "relay", None), 20: ("device.rotor-motors", "Rotor motors", "motor", "10B-6-1"),
}
COIL_NOTES = {
	1: "Lifts all seven letter targets. Placed at the middle of the bank. The coil itself is at the right end of the bank on the base board, where the solenoid drawing's leader ends.",
	2: "Placed at the middle of the bank's three targets.", 3: "Placed at the middle of the bank's three targets.",
	4: "Kicks the ball at the right end of the channel into the shooter lane. The parts list has two coils for this one and the ball holder, J-28-2300 (Ball Ejector Release) and N-26-1200 (Ball Trap), without saying which is which.",
	5: "Frees the ball from the hole at the upper left. The ROM fires it when all seven letter targets are down, and at power-up when it finds a ball on switch 35. See the outhole kicker for the coil's part number.",
	6: "Mounted in the cabinet. The ROM fires it with the SPECIAL award.",
	19: "On the solenoid driver board. Its contacts close the ground path of both flipper buttons. It is on during a game and drops on tilt and when the game ends.",
	20: "Q18 pulls in the motor relay 8A-291 in the lower cabinet. Its contacts switch line voltage to both motors, which run in parallel on the base board. PinMAME publishes the relay's state, on for about two seconds at power-up, for the whole game and also after a tilt. The two motors turn the rotors on their hubs. Assemblies C-2152 (clockwise) and C-2153 (counter-clockwise) exist; no source says which rotor has which. 10B-6-2 is the motor for 240 V/50 Hz. The retained table turns the rotors with public 18, which is Q19 and has no load.",
}
LAMPS = {
	**{n: f"Stand-up target, {LETTER_NAMES[letter]}" for n, letter in zip((1, 17, 33, 49, 2, 18, 34), LETTERS)},
	35: "Left bank, left target", 51: "Left bank, middle target", 4: "Left bank, right target", 50: "Right bank, left target", 3: "Right bank, middle target", 19: "Right bank, right target",
	5: "Special of the right bank", 9: "Spinner 3,000, rear", 41: "Spinner 3,000, front left", 25: "Spinner 3,000, front right",
	57: "Bonus multiplier 1X", 10: "Bonus multiplier 2X", 26: "Bonus multiplier 3X", 42: "Bonus multiplier 4X", 58: "Bonus multiplier 5X",
	11: "Extra ball insert and back-box shoot again", 21: "Shoot again, green insert", 15: "Extra ball at the T target", 54: "Special at the second R target",
	29: "Ball in shooter lane", 13: "High score to date", 45: "Game over and high game to date", 61: "Tilt", 63: "Match", 30: "100th game special, first bulb", 46: "100th game special, second bulb",
	**{n: f"Light path, bulb {i} from the spinner" for i, n in enumerate((37, 53, 20, 6, 36, 22), 1)},
}
LETTER_LAMPS = dict(zip((1, 17, 33, 49, 2, 18, 34), range(16, 9, -1)))
PATH_LAMPS = (37, 53, 20, 6, 36, 22)
BACKBOX_LAMPS = (13, 30, 45, 46, 61, 63)
COUNTER_LAMPS = (7, 8, 23, 24, 39, 40, 55, 56)
FLAG_LAMPS = {27: 26, 43: 27, 59: 28, 12: 29, 28: 30, 44: 31, 60: 32}
BACKBOX_PINS = {14: "J2-16", 31: "J2-15", 47: "J2-2", 62: "J2-7"}
SECOND_PINS = {12: "J2-13", 27: "J2-8", 28: "J2-12", 43: "J2-9", 44: "J2-4", 59: "J2-5", 60: "J2-3"}
# Lines of the circuits the lamp table has no row for, from the connector drawing
UNLISTED_PINS = {6: "J1-15", 20: "J1-3", 22: "J1-10", 36: "J3-17", 37: "J3-16", 53: "J3-9", 38: "J3-23", 52: "J3-11", 7: "J1-16", 8: "J1-28", 12: "J1-27", 23: "J1-7", 24: "J1-6", 27: "J1-4",
                 28: "J1-12", 39: "J3-27", 40: "J1-13", 43: "J3-22", 44: "J3-24", 55: "J3-4", 56: "J3-2", 59: "J3-13", 60: "J3-14", **BACKBOX_PINS}
LAMP_NOTES = {
	5: "The table's name is LEFT SPECIAL BY RIGHT DROP BANK. It lights with the last of the seven letters. The middle target of the bank collects it, as the manual says.",
	10: "The retained table exchanges the objects of 2X and 3X. The ROM lights 10 for 2X, and the insert printed 2X is the front one of the two.",
	26: "The retained table exchanges the objects of 2X and 3X. The ROM lights 26 for 3X.",
	11: "One output with two loads: J1-26 feeds the orange insert printed EXTRA BALL in front of the green one, J2-21 a back-box legend. The lamp table prints SHOOT AGAIN for the first and EXTRA BALL for the second. One placement for the insert. It flashes during the first seconds of each ball and stays lit once an extra ball is won.",
	21: "It flashes when a drained ball is served again, until that ball is back in play.",
	15: "The lamp table calls it EXTRA BALL SPECIAL and lists its connector under the back box, but the wire feeds the insert printed EXTRA BALL. It lights at 5X. The T target collects it if the ball came through the spinner.",
	54: "The insert printed SPECIAL. It lights at 7X. The target of the second R collects it if the ball came through the spinner.",
	29: "The bulb behind the yellow window BALL IN SHOOTER LANE. The ROM flashes it from the serve until the ball closes switch 18, which the playfield sheet calls BALL RDY LITE OFF. The lamp table prints SHOOT AGAIN (BACK BOX) and J2-23; the ROM's back-box legend for that is on public 11.",
	30: "One of two bulbs side by side in the light box of 100TH GAME SPECIAL.", 46: "One of two bulbs side by side in the light box of 100TH GAME SPECIAL.",
}
MULTIPLIER_TITLES = {9: "Spinner 3,000"}
GI_STRINGS = (
	(2, "gi.back-box-j3-11", "Back-box general illumination, feed J3-11", "cabinet.backglass", "Back-box light panel", ("A2J3-11", None), ("A2J3-2", None), 5.9, "The sheet prints no wire colours, and no source says which bulbs hang on which of the two feeds."),
	(3, "gi.back-box-j3-10", "Back-box general illumination, feed J3-10", "cabinet.backglass", "Back-box light panel", ("A2J3-10", None), ("A2J3-1", None), 5.9, "The wiring diagram prints this feed as A2 -10 and its return as A3J3-1; the board's own connector list has J3-10 and J3-1."),
	(4, "gi.coin-door", "Coin-door illumination", "cabinet.coin-door", "Coin door", ("A2J2-1", "Y-B"), ("A2J2-5", "G-R"), 7.3, "The cabinet sheet names the load FRONT DOOR LITES and gives no number of bulbs."),
)
ALWAYS_ON = "No relay or driver is drawn in the feed and PinMAME publishes no address for it: it is lit whenever the game has power."
BLOCKERS = (
	"The contacts 33 and 34 of the ball channel, its kicker (solenoid 4) and the shooter-lane contact 18 are estimates from an oblique photograph of the base board. The manual prints their numbers in open space. Resolution path: a photograph from straight above, with the clear playfield lifted off, that shows them with six or more parts the table models, of two machines or from two places.",
	"The bulb of the shooter-lane window (lamp 29) is read from the switch drawing, whose controls end left of it. Resolution path: a photograph from straight above that shows the window with parts of the playfield on both sides of it, or of two machines.",
	"The fluorescent tube is placed by its middle on oblique photographs of the base board. Resolution path: the first photograph, if it shows both ends of the tube.",
)
COORDINATES = {"x": "(x-left)/(right-left); 0=left, 1=right", "y": "(y-top)/(bottom-top); 0=rear/backglass, 1=apron/player"}


def sha256(path: Path) -> str:
	return hashlib.sha256(path.read_bytes()).hexdigest()


def load_seed(name: str, root: Path = ROOT) -> dict:
	path, digest = SEEDS[name]
	if sha256(root / path) != digest:
		raise ValueError(f"the Orbitor 1 {name} seed differs from the reviewed one")
	return load_json(root / path)


def prov(*refs: str, status: str = "validated") -> dict:
	return {"status": status, "source_refs": list(dict.fromkeys(refs))}


def na(reason: str, *refs: str) -> dict:
	return {"status": "not_applicable", "reason": reason, "provenance": prov(*refs)}


def slug(text: str) -> str:
	return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def aliases(group: str, number: int, legacy: bool = False) -> list[dict]:
	rows = [{"namespace": f"pinmame.{group}", "value": str(number)}]
	if legacy:
		rows += [{"namespace": "vpe-legacy.switch", "value": value} for value in dict.fromkeys((str(number), f"{number:02}", f"{number:03}"))]
	return rows


class Geometry:
	"""Normalized positions from the raw table geometry, the photograph register and the readings of the base board."""

	def __init__(self, raw: dict, register: dict):
		self.raw, self.seed = raw, register
		bounds = raw["table_bounds"]
		self.scale = lambda p: ((p[0] - bounds["left"]) / (bounds["right"] - bounds["left"]), (p[1] - bounds["top"]) / (bounds["bottom"] - bounds["top"]))
		self.objects = {name: self.scale(xy) for name, xy in raw["objects"].items()}
		self.register = playfield_register.evaluate(register, self.objects)
		weak = [key for key, item in self.register["positions"].items() if not (item["enclosed"] or "extrapolation" in item)]
		if weak:
			raise ValueError(f"no controls enclose these Orbitor 1 positions: {weak}")

	@staticmethod
	def record(identifier: str, xy: tuple[float, float], role: str, status: str, *refs: str) -> dict:
		return {"id": identifier, "role": role, "space": "playfield", "x": round(xy[0], 6), "y": round(xy[1], 6), "provenance": prov(*refs, status=status)}

	def at_objects(self, device: str, role: str, names: list[str]) -> dict:
		return {"status": "observed", "placements": [self.record(f"{device}.{role}.{slug(name)}", self.objects[name], role, "observed", TABLE, SCRIPT) for name in names]}

	def at_mean(self, device: str, name: str, switches: tuple[int, ...]) -> dict:
		points = [self.objects[f"sw{n}"] for n in switches]
		xy = tuple(sum(p[i] for p in points) / len(points) for i in (0, 1))
		return {"status": "observed", "placements": [self.record(f"{device}.effect.{name}", xy, "effect", "observed", TABLE, SCRIPT)]}

	def contacts(self, device: str) -> dict:
		"""The foot, on the table's rubber, of each leaf contact read on the underside."""
		spec, page = self.raw["contacts"][device], self.seed["pages"]["underside"]
		transform = playfield_register.homography([(tuple(c["pixel"]), self.objects[c["object"]]) for c in page["controls"]])
		(ax, ay), (bx, by) = self.raw["slingshot_segments"][spec["wall"]]
		bounds, rows = self.raw["table_bounds"], []
		for index, pixel in enumerate(spec["pixels"], 1):
			x, y = playfield_register.project(transform, tuple(pixel))
			x, y = x * bounds["right"], y * bounds["bottom"]
			t = ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
			if not 0 <= t <= 1:
				raise ValueError(f"{device}: contact {index} falls beside its rubber")
			rows.append(self.record(f"{device}.sensor.contact-{index}", self.scale((ax + t * (bx - ax), ay + t * (by - ay))), "sensor", "observed", TABLE, PHOTO + "underside"))
		return {"status": "observed", "placements": rows}

	def measured(self, device: str, lamp: int) -> dict:
		key = f"lamp.{lamp:02}"
		item, spec = self.register["positions"][key], self.seed["positions"][key]
		pages = [spec["page"], *(check["page"] for check in spec["checks"] if "page" in check)]
		refs = [*(PAGE_SOURCES[page] for page in pages), *([TABLE] if any("object" in check for check in spec["checks"]) else [])]
		return {"status": "validated", "placements": [self.record(f"{device}.emitter.insert" if lamp not in PATH_LAMPS else f"{device}.emitter.bulb", (item["x"], item["y"]), "emitter", "validated", *refs)]}

	def photographed(self, device: str, placement: str, role: str, *refs: str) -> dict:
		return {"status": "observed", "placements": [self.record(f"{device}.{role}.{placement}", tuple(self.raw["photographed_positions"][device]["xy"]), role, "observed", *refs)]}


def inputs(raw: dict, geometry: Geometry) -> list[dict]:
	rows = []
	for number, identifier, label, used, location, notes in (
		(-7, "switch.self-test", "Self test", True, "Inside the coin door", "Normally open push button, A4J3-1 (R) to A3J2-7 (Y-R)."),
		(-6, "switch.mpu-diagnostic-s33", "MPU S33, CPU diagnostic", True, "MPU board in the back box", "The memory-clear push button on the MPU-200 board. PinMAME's public -6 asserts the processor's NMI. The button in the coin door is a separate contact."),
		(-5, "switch.sound-diagnostic", "Unfitted sound diagnostic", False, "Emulator diagnostics", "The ST-300 sound board has no diagnostic input behind this address."),
	):
		reason = "cabinet_or_service" if used else "virtual"
		item = {"id": identifier, "label": label, "kind": "switch" if used else "virtual", "binding": {"group": "pinmame.input.switch", "device": number}, "aliases": aliases("switch", number),
		        "availability": "used" if used else "unused", "normally_closed": False, "pulse": True, "physical": {"location": location, "notes": notes}, "provenance": prov(CORE, MANUAL, CONTROLLER), "spatial": na(reason, CORE, MANUAL)}
		if used:
			item["physical"]["switch_type"], item["roles"] = "button", ["service.test"]
		if number == -7:
			item["wiring"] = {"board": "MPU-200 A4 / SDU-100 A3", "control_connection": "A4J3-1", "control_wire": "R", "return_connection": "A3J2-7", "return_wire": "Y-R"}
		rows.append(item)
	bus = lambda n: ("R-Y", "J3-2") if n in (1, 2, 3, 6, 7) else ("W-R", "J2-1") if n in (4, 5, 8) else (("BRN-W", "J2-2"), ("W-BLU", "J2-3"), ("W-Y", "J2-4"), ("Y-R", "J2-5"))[(n - 9) // 8]
	for row in raw["manual"]["switches"]:
		n = int(row["number"].rstrip("*"))
		identifier, cabinet, unused = f"switch.matrix-{n:02}", n in (1, 2, 3, 6, 7), n == 36
		kind = "microswitch" if n in (1, 2, 3) else "button" if n == 6 else "tilt" if n == 7 else "opto" if n in (17, 25) else "leaf"
		notes = f"The manual's name is {row['description']}."
		if n in (11, 15, 27, 31):
			notes += f" The word is ORBITOR from switch {16 if n < 17 else 32} on, so this is the {LETTER_NAMES[LETTERS[(16 if n < 17 else 32) - n]]}; the solenoid table numbers the letters that way."
		if n in LEFT_BANK + RIGHT_BANK + TOP_BANK:
			notes += " Closed while the target is down, until the bank's reset lifts it."
		if n in range(10, 17):
			notes += " One of the seven targets behind the drop targets. The ball reaches it when the drop target in front of it is down."
		if row["number"].endswith("*"):
			notes += " The manual marks it with a .05 capacitor."
		notes += f" {SWITCH_NOTES[n]}" if n in SWITCH_NOTES else ""
		item = {"id": identifier, "label": SWITCH_LABELS[n], "kind": "switch", "binding": {"group": "pinmame.input.switch", "device": n}, "aliases": aliases("switch", n, True),
		        "availability": "unused" if unused else "used", "normally_closed": False, "pulse": n in (*range(1, 9), *range(10, 19), 25, *RUBBERS),
		        "physical": {"location": "Cabinet" if cabinet else "Playfield", "switch_type": "unknown" if unused else kind, "notes": notes}, "provenance": prov(MANUAL, RUNS)}
		if not unused:
			wire, connection = bus(n)
			item["wiring"] = {"board": "MPU-200 A4", "control_wire": wire, "control_connection": "A4" + connection, "return_wire": row["wire"], "return_connection": "A4" + row["jack"]}
		if n in SWITCH_ROLES:
			item["roles"] = SWITCH_ROLES[n]
		if n in (8, 9, 38, 39, 40):
			item["physical"]["quantity"] = 2
		if n in (33, 34):
			item["initial_active"] = True
		if n in (17, 25):
			item["physical"]["assembly_part_number"] = "RS-100"
			item["physical"]["notes"] += " The board RS-100 counts the pulses of a slotted optical switch on the motor and compares the speed with the highest recent one. A transistor joins strobe and return only while the rotor is slower."
		if unused:
			item["spatial"] = na("unused", MANUAL)
			item["physical"]["notes"] = "The manual prints N/U. No contact is fitted; the ROM's switch test still reports the address."
		elif cabinet:
			item["spatial"] = na("cabinet_or_service", MANUAL)
		elif n in RUBBERS:
			item["spatial"] = geometry.contacts(identifier)
			item["provenance"] = prov(MANUAL, RUNS, PHOTO + "underside")
			item["physical"]["notes"] += " Each contact was read on a photograph from below and set on the table's rubber."
		elif n in SWITCH_OBJECTS:
			item["spatial"] = geometry.at_objects(identifier, "sensor", SWITCH_OBJECTS[n])
		else:
			item["spatial"] = geometry.photographed(identifier, {18: "lane-contact", 33: "outhole-right", 34: "outhole-left"}[n], "sensor", BASE, *([TABLE] if n == 18 else [CHANNEL]))
			item["provenance"] = prov(MANUAL, RUNS, BASE)
			item["physical"]["notes"] += " The position is approximate: it was estimated on a photograph of the base board, without controls around the part."
		rows.append(item)
	for n in (81, 82, 83, 84):
		used, side = n in (82, 84), "Right" if n < 83 else "Left"
		item = {"id": f"switch.flipper-{n}", "label": f"{side} cabinet flipper button" if used else f"Unfitted upper {side.lower()} flipper", "kind": "switch" if used else "virtual",
		        "binding": {"group": "pinmame.input.switch", "device": n}, "aliases": aliases("switch", n), "availability": "used" if used else "unused", "normally_closed": False, "pulse": False,
		        "physical": {"location": "Cabinet", "notes": "PinMAME's flipper column. The MPU cannot read it; the button drives the synthetic flipper outputs while the enable relay is on." if used else "The machine has two flippers. The address is a place of PinMAME's flipper column without a button."},
		        "provenance": prov(CORE, MANUAL), "spatial": na("cabinet_or_service" if used else "virtual", CORE, MANUAL)}
		if used:
			item["physical"]["switch_type"], item["roles"] = "button", [f"flipper.lower.{side.lower()}.button"]
			item["wiring"] = {"board": "SDU-100 A3", "control_connection": "A3J2-1" if n == 82 else "A3J2-2", "control_wire": "R" if n == 82 else "BLU", "return_connection": "A2J2-9", "return_wire": "O"}
		rows.append(item)
	options = {int(n): row for row in raw["manual"]["options"] for n in (re.findall(r"\d+", row["switches"]) if "to" not in row["switches"] else range(*(lambda a, b: (b, a + 1))(*map(int, re.findall(r"\d+", row["switches"])))))}
	for n in range(1, 33):
		row = options[n]
		notes = f"Table 7-2: {row['settings']}." if row["settings"] else "Pricing of this chute; the manual refers to the label on the side of the cabinet."
		if n == 22:
			notes += " Page 10 of the manual prints this switch the other way round, 3 with it on and 5 with it off."
		rows.append({"id": f"dip.option-{n:02}", "label": f"MPU option {n}: {row['option']}", "kind": "dip_switch", "binding": {"group": "pinmame.input.dip", "device": n}, "aliases": [], "availability": "used",
		             "physical": {"switch_type": "dip", "location": "MPU-200 option switches S1-S32", "notes": notes}, "spatial": na("dip_switch", MANUAL), "provenance": prov(MANUAL, CORE)})
	for n, label, obj, closed in DIRECT:
		identifier = f"switch.direct-{n}"
		item = {"id": identifier, "label": label, "kind": "switch", "availability": "used", "binding": {"group": "physical.input.direct", "device": n}, "aliases": [], "normally_closed": closed,
		        "physical": {"location": "Flipper assembly" if obj else "Coin door", "switch_type": "leaf" if obj else "button" if n == 3 else "tilt",
		                     "notes": "Bridges the hold winding at rest and opens at the end of the stroke. PinMAME has no address for it. Placed at the flipper's shaft." if obj else
		                     "Normally open push button. PinMAME has no address for it; public -6 is the button on the MPU board." if n == 3 else "Normally open contact into the MPU's own slam input. PinMAME has no address for it."},
		        "provenance": prov(MANUAL)}
		if obj:
			item["spatial"] = geometry.at_objects(identifier, "sensor", [obj])
		else:
			item["roles"] = ["service.reset"] if n == 3 else ["cabinet.slam-tilt"]
			item["wiring"] = {"board": "MPU-200 A4 / SDU-100 A3", "control_connection": "A4J3-5" if n == 3 else "A4J4-13", "control_wire": "W" if n == 3 else "B-O", "return_connection": "A3J2-7", "return_wire": "Y-R"}
			item["spatial"] = na("cabinet_or_service", MANUAL)
		rows.append(item)
	return rows


def outputs(raw: dict, geometry: Geometry) -> list[dict]:
	rows = []
	for row in raw["manual"]["solenoids"]:
		factory = int(row["number"])
		n = PHYSICAL_TO_PUBLIC[factory]
		identifier, label, kind, part = COILS[n]
		unused = row["description"] == "N/U"
		if unused != identifier.startswith("device.unused"):
			raise ValueError(f"the fitment of solenoid {n} differs from Table 8-3")
		item = {"id": identifier, "label": label, "kind": kind, "binding": {"group": "pinmame.output.solenoid", "device": n}, "aliases": aliases("solenoid", n) + [{"namespace": "manual.self-test", "value": str(factory)}],
		        "availability": "unused" if unused else "used", "provenance": prov(MANUAL, RUNS)}
		notes = f"Driver {row['transistor']}, number {factory} in the self test and in Table 8-3."
		if unused:
			item["physical"] = {"notes": f"{notes} The table prints N/U. The ROM fires the output only in its solenoid test{' and, for a moment, at power-up' if n in (17, 18) else ''}."}
			item["spatial"] = na("unused", MANUAL, RUNS)
			rows.append(item)
			continue
		letter = LETTERS[n - 9] if 9 <= n <= 15 else None
		if letter:
			notes += f" Trips the target of switch {41 - n} so that it falls. The side gates make the ROM fire the leftmost standing target. Coils on photographs are marked C1-31-1800."
		item["physical"] = {"location": "Cabinet" if n == 6 else "Solenoid driver board" if n == 19 else "Below the playfield", "quantity": 2 if n == 20 else 1, "notes": f"{notes} {COIL_NOTES[n]}" if n in COIL_NOTES else notes}
		if part:
			item["physical"]["part_number"] = part
		item["wiring"] = {"board": "SDU-100 A3", "driver_transistor": row["transistor"]}
		if n != 19:
			item["wiring"].update(control_connection="A3" + row["jack"], control_wire=row["wire"])
		if n in (6, 19):
			item["roles"] = ["cabinet.knocker"] if n == 6 else ["game.on", "flipper.enable"]
			item["spatial"] = na("cabinet_or_service" if n == 6 else "internal_nonvisual", MANUAL)
		elif n == 4:
			item["spatial"] = geometry.photographed(identifier, "kicker", "effect", BASE, CHANNEL)
			item["physical"]["notes"] += " The position is approximate: it was estimated on a photograph of the base board, without controls around the part."
		elif n in (1, 2, 3):
			item["spatial"] = geometry.at_mean(identifier, {1: "top-bank", 2: "right-bank", 3: "left-bank"}[n], {1: TOP_BANK, 2: RIGHT_BANK, 3: LEFT_BANK}[n])
		else:
			item["spatial"] = geometry.at_objects(identifier, "effect", ["Bumper1", "Bumper2"] if n == 20 else ["sw35"] if n == 5 else [f"sw{41 - n}"])
		rows.append(item)
	for n, obj, side, pin, wire in ((46, "RightFlipper", "right", "A3J1-9", "O"), (48, "LeftFlipper", "left", "A3J1-8", "G")):
		identifier = f"device.{side}-flipper"
		rows.append({"id": identifier, "label": f"{side.title()} flipper", "kind": "coil", "availability": "used", "binding": {"group": "pinmame.output.solenoid", "device": n}, "aliases": aliases("solenoid", n),
		             "physical": {"location": "Below the playfield", "quantity": 1, "part_number": "J-25-475/34-4500", "assembly_part_number": f"B-634-5{side[0].upper()}Y",
		                          "notes": "One coil with two windings. PinMAME derives this output from the button and the enable relay; it does not model the current or the end-of-stroke contact. Placed at the flipper's shaft."},
		             "wiring": {"board": "SDU-100 A3", "control_connection": pin, "control_wire": wire, "power_connection": "A2J1-6", "power_wire": "BLU-W", "nominal_voltage_v": 43, "voltage_type": "dc"},
		             "spatial": geometry.at_objects(identifier, "effect", [obj]), "provenance": prov(MANUAL, CORE)})
		rows.append({"id": f"signal.{side}-flipper-power-mirror", "label": f"{side.title()} synthetic flipper power mirror", "kind": "virtual", "availability": "used", "binding": {"group": "pinmame.output.solenoid", "device": n - 1},
		             "aliases": aliases("solenoid", n - 1), "physical": {"notes": "PinMAME's second state of the same flipper, not another coil."}, "spatial": na("virtual", CORE), "provenance": prov(CORE)})
	return rows + lamps(raw, geometry) + illumination(geometry)


def lamp_circuits(raw: dict) -> dict[int, str]:
	return {16 * (int(chip[1]) - 1) + code + 1: transistor for chip, row in raw["decoder"].items() for code, transistor in enumerate(row)}


def lamps(raw: dict, geometry: Geometry) -> list[dict]:
	printed: dict[str, list[dict]] = {}
	for row in raw["manual"]["lamps"]:
		printed.setdefault(row["transistor"], []).append(row)
	circuits, rows = lamp_circuits(raw), []
	if set(printed) - set(circuits.values()):
		raise ValueError("the lamp table names a transistor the decoder does not have")
	for n, transistor in sorted(circuits.items()):
		identifier, load = f"lamp.scr-{transistor.lower()}", printed.get(transistor, [])
		if bool(load) != (n in LAMPS and n not in PATH_LAMPS) or (n not in LAMPS) != (n in UNLISTED_PINS and n not in PATH_LAMPS):
			raise ValueError(f"the lamp table and the record disagree about public lamp {n}")
		item = {"id": identifier, "label": LAMPS.get(n, f"Unused lamp driver {transistor}"), "kind": "lamp", "availability": "used" if n in LAMPS else "unused", "binding": {"group": "pinmame.output.lamp", "device": n}, "aliases": aliases("lamp", n),
		        "wiring": {"board": "LDA-100 A5", "driver_transistor": transistor}, "provenance": prov(MANUAL, RUNS)}
		if load:
			item["wiring"].update(control_connection=f"A5{load[0]['jack']}-{load[0]['pin']}", control_wire=load[0]["wire"])
			notes = "The lamp table's name is " + " and ".join(dict.fromkeys(row["description"] for row in load)) + f", code {load[0]['code']} of {load[0]['ic']}."
			if n == 46:
				notes += " The table prints that code twice; pin 13 of the decoder is its 1101 output."
			if n == 30:
				notes += " The table prints 1100, but pin 13 of the decoder is its 1101 output."
			if n == 58:
				notes += " The connector drawing prints J3-8 for this line, the table J3-18."
		else:
			item["wiring"]["control_connection"] = "A5" + UNLISTED_PINS[n]
			notes = "The lamp table has no row for this output."
		if n in LAMP_NOTES:
			notes += f" {LAMP_NOTES[n]}"
		if n not in LAMPS:
			item["physical"] = {"notes": f"{notes} {unused_reason(n)}"}
			item["spatial"] = na("unused", MANUAL, RUNS)
			item["provenance"] = prov(MANUAL, RUNS, *(() if n in BACKBOX_PINS else (PHOTO + "underside", BASE)), *((PLUG,) if n in {**BACKBOX_PINS, **SECOND_PINS} else ()), *((PHOTO + "light-strip", FILMS["hibler"], FILMS["tour"]) if n in (38, 52) else ()))
			rows.append(item)
			continue
		item["physical"] = {"location": "Back box" if n in BACKBOX_LAMPS else "Playfield", "part_number": "8A-101", "quantity": 2 if n == 11 else 1}
		if n in BACKBOX_LAMPS:
			item["roles"], item["spatial"] = ["cabinet.backglass"], na("cabinet_or_service", MANUAL)
			if n in (30, 46):
				item["provenance"] = prov(MANUAL, RUNS, FILMS["ray"], PHOTO + "back-box-panel")
		elif n in LETTER_LAMPS:
			obj = f"sw{LETTER_LAMPS[n]}"
			item["spatial"] = geometry.at_objects(identifier, "emitter", [obj])
			for placement in item["spatial"]["placements"]:
				placement["provenance"] = prov(TABLE, BASE, status="observed")
			item["provenance"] = prov(MANUAL, RUNS, BASE)
			notes += f" The bulb stands in its own socket just behind stand-up target {LETTER_LAMPS[n]} and shines through its letter. The placement is the target, a projection; the socket is about 16 table units behind it."
		elif n == 29:
			item["spatial"] = geometry.photographed(identifier, "window", "emitter", MANUAL, PHOTO + "underside")
			item["provenance"] = prov(MANUAL, RUNS, PHOTO + "top", PHOTO + "underside")
			notes += " The position is approximate: no control of the drawing or the photograph stands beyond it to the right."
		else:
			item["spatial"] = geometry.measured(identifier, n)
			notes += " Measured on photographs." if n not in PATH_LAMPS else f" One of six bulbs on a strip under the moon surface. The films show it light in the ROM's step of public {n}. The placement is the light itself; an LED in the same socket can shift it by up to 0.02."
			if n in PATH_LAMPS:
				item["provenance"] = prov(RUNS, MANUAL, BASE, *(ref for ref in item["spatial"]["placements"][0]["provenance"]["source_refs"] if ref.startswith("film.")), PHOTO + "light-strip")
		item["physical"]["notes"] = notes
		rows.append(item)
	return rows


def unused_reason(n: int) -> str:
	if n in BACKBOX_PINS:
		state = {14: "The ROM lights it in attract mode with the other places of the show, never in a game.", 62: "The ROM lights it in attract mode with the other places of the show, never in a game.",
		         31: "The ROM blinks it once when the ball of a two-ball turn comes home, and in its lamp test; what the blink stands for is not known, but it has no bulb to light.", 47: "The ROM lights it together with 54, the SPECIAL insert, and in its lamp test."}[n]
		return f"Its only line ends at {BACKBOX_PINS[n]}, and that place is empty on the photographed plug, while its neighbours carry the wires the lamp table prints. Stern's standard wiring diagram has a wire there for other games. {state}"
	census = "Every socket on the photographed playfield and base board belongs to another output."
	if n in SECOND_PINS:
		census += f" A second line ends at {SECOND_PINS[n]}, which is empty on the photographed plug."
	if n in (38, 52):
		return f"{census} The strip of the light path has six bulbs on two machines and no other. The ROM uses the address as the last step of its light shows, and that step stays dark on the films."
	if n in FLAG_LAMPS:
		return f"{census} The ROM keeps the state of drop target {FLAG_LAMPS[n]} here: on while the target is down."
	if n not in COUNTER_LAMPS:
		raise ValueError(f"nothing explains the state of public lamp {n}")
	return f"{census} In a game the address changes with the switch closures, one of eight that behave like the digits of a counter."


def illumination(geometry: Geometry) -> list[dict]:
	tube = {"id": "gi.playfield-tube", "label": "Fluorescent tube below the moon surface", "kind": "gi", "availability": "used", "binding": {"group": "physical.output.gi", "device": 1}, "aliases": [],
	        "physical": {"location": "Base board below the playfield", "quantity": 1, "part_number": "8A-334",
	                     "notes": "One 20 W tube, 24 inches long, lies front to rear just right of the rotor motors and lights the painted surface through the clear playfield. Its ballast 8A-177 and starter 8A-175 take line voltage behind the power switch. "
	                              + ALWAYS_ON + " The playfield sheet also draws a 6 VAC lamp symbol GEN. ILLUM on A2J1-8 and A2J1-1; photographs of the playfield and the base board show no socket for it. The placement is the middle of the tube, and it is approximate."},
	        "wiring": {"board": "Sub-base board", "voltage_type": "ac"}, "provenance": prov(MANUAL, PHOTO + "tube", CHANNEL, PHOTO + "tube-label", CONTROLLER),
	        "spatial": geometry.photographed("gi.playfield-tube", "tube", "emitter", PHOTO + "tube", CHANNEL)}
	rows = [tube]
	for address, identifier, label, role, location, bus, back, volts, notes in GI_STRINGS:
		wiring = {"board": "TA-100 A2", "power_connection": bus[0], "return_connection": back[0], "voltage_type": "ac", "nominal_voltage_v": volts}
		if bus[1]:
			wiring.update(power_wire=bus[1], return_wire=back[1])
		rows.append({"id": identifier, "label": label, "kind": "gi", "availability": "used", "binding": {"group": "physical.output.gi", "device": address}, "aliases": [{"namespace": "manual.address", "value": bus[0]}], "roles": [role],
		             "physical": {"location": location, "notes": f"{notes} {ALWAYS_ON}"}, "wiring": wiring, "spatial": na("cabinet_or_service", MANUAL), "provenance": prov(MANUAL, CONTROLLER)})
	return rows


def share_placements(devices: dict[str, dict]) -> None:
	"""A second device on a part whose placement a drawing number confirms takes that placement's status."""
	def confirm(device: str, placement: dict, sources: list[dict]) -> None:
		status = "validated" if all(p["provenance"]["status"] == "validated" for p in sources) else "observed"
		placement["provenance"] = prov(*placement["provenance"]["source_refs"], *(ref for p in sources for ref in p["provenance"]["source_refs"] if ref != SCRIPT), status=status)
		spatial = devices[device]["spatial"]
		spatial["status"] = "validated" if all(p["provenance"]["status"] == "validated" for p in spatial["placements"]) else "observed"

	for device, owners in SHARED_PARTS.items():
		for placement in devices[device]["spatial"]["placements"]:
			name = placement["id"].rsplit(".", 1)[1]
			source = next(p for p in devices[owners[name]]["spatial"]["placements"] if p["id"].endswith("." + name))
			if (source["x"], source["y"]) != (placement["x"], placement["y"]):
				raise ValueError(f"{placement['id']} is not at {source['id']}")
			confirm(device, placement, [source])
		names = [owner.replace("switch.matrix-", "switch ").replace("device.ball-holder", "solenoid 5").replace("switch 0", "switch ") for owner in owners.values()]
		drawing = "solenoid" if device == "switch.matrix-35" else "switch"
		devices[device]["physical"]["notes"] += f" The {drawing} drawing confirms the {'target' if device.startswith('lamp.') else 'place'}, through the number of {' and '.join(names)}."
	targets = [devices[f"switch.matrix-{n}"]["spatial"]["placements"][0] for n in TOP_BANK]
	placement = devices["device.top-bank-reset"]["spatial"]["placements"][0]
	if any(abs(placement[axis] - sum(p[axis] for p in targets) / len(targets)) > 1e-5 for axis in "xy"):
		raise ValueError("the reset of the seven targets is not at their middle")
	confirm("device.top-bank-reset", placement, targets)
	devices["device.top-bank-reset"]["physical"]["notes"] += " The switch drawing confirms the seven targets."


LETTER_CIRCUITS = tuple(zip(("q14", "q29", "q36", "q57", "q12", "q27", "q38"), range(16, 9, -1)))
# Second device -> last part of its placement's ID -> the device whose number a drawing prints there
SHARED_PARTS = {
	"device.rotor-motors": {"bumper1": "switch.matrix-25", "bumper2": "switch.matrix-17"},
	"device.left-flipper": {"leftflipper": "switch.matrix-09"}, "device.right-flipper": {"rightflipper": "switch.matrix-09"},
	"switch.direct-1": {"leftflipper": "switch.matrix-09"}, "switch.direct-2": {"rightflipper": "switch.matrix-09"},
	"device.drop-target-o1": {"sw32": "switch.matrix-32"}, "device.drop-target-o2": {"sw27": "switch.matrix-27"},
	"switch.matrix-35": {"sw35": "device.ball-holder"},
	**{f"lamp.scr-{transistor}": {f"sw{n}": f"switch.matrix-{n}"} for transistor, n in LETTER_CIRCUITS},
}


def mechanisms() -> list[dict]:
	matrix = lambda *numbers: [f"switch.matrix-{n:02}" for n in numbers]
	rows = []

	def add(identifier: str, label: str, kind: str, actuators: list[str], sensors: list[str], behavior: str, *refs: str) -> None:
		rows.append({"id": f"mechanism.{identifier}", "label": label, "kind": kind, "actuators": actuators, "sensors": sensors, "behavior": behavior, "provenance": prov(MANUAL, RUNS, *refs)})

	add("orbitor-bank", "Seven ORBITOR targets", "drop_target_bank", ["device.top-bank-reset", *(f"device.drop-target-{letter.lower()}" for letter in LETTERS)], matrix(*sorted(TOP_BANK)),
	    "Seven drop targets stand side by side at the rear edge, one per letter from left to right, in front of seven lit stand-up targets. A target falls when a ball hits it, or when the ROM fires its own trip coil because a ball passed a side gate; then the leftmost standing one falls. "
	    "When all seven are down the ROM scores, advances the bonus multiplier, lifts the bank with one coil and frees a ball from the ball holder. The bank is also lifted when a ball is served. Contacts stay closed while targets are down.", TABLE)
	for side, reset, numbers in (("left", "device.left-bank-reset", LEFT_BANK), ("right", "device.right-bank-reset", RIGHT_BANK)):
		add(f"{side}-bank", f"{side.title()} three-target bank", "drop_target_bank", [reset], matrix(*numbers),
		    f"Three drop targets, left to right switches {numbers[0]}, {numbers[1]} and {numbers[2]}, each with a lamp that lights when it falls. With all three down the ROM advances the bonus multiplier and lifts the bank. The bank is also lifted when a ball is served.", TABLE)
	add("ball-channel", "Two-ball channel and outhole kicker", "kicker", ["device.outhole-kicker"], matrix(33, 34),
	    "The playfield slopes into the outhole between the flippers. A drained ball falls through it into a channel below the front edge that slopes to the right and holds two balls. The kicker at the right end sends the ball there up into the shooter lane, and the other ball rolls down to it. "
	    "With both balls home 33 and 34 are closed. The ROM kicks at the start of a game, after each drain, and when a ball is caught in the holder. The plunger is manual.", TABLE, BASE)
	add("ball-holder", "Ball holder at the upper left", "kicker", ["device.ball-holder"], matrix(35),
	    "A hole at the upper left keeps the ball that falls into it. The ROM then serves the second ball. When all seven ORBITOR targets are down it fires the holder and both balls are in play. IPDB describes that a hard hit on the caught ball also frees it. "
	    "With a ball in the hole at power-up the ROM fires the holder and refuses to start a game until both balls are home.", IDENTITY)
	add("rotors", "Two spinning rotors", "motorized", ["device.rotor-motors"], matrix(17, 25),
	    "Two rubber-ringed wheels stand in hollows of the playfield, and one motor below each keeps it turning during the whole game. They throw off a ball that touches them, with spin, and have no coil. "
	    "The hit slows the wheel for a moment, and the sensor board on its motor closes 17 for the lower or 25 for the upper one. Each closure scores 1,000 points.", BASE, IDENTITY)
	add("flippers", "Flippers", "other", ["device.left-flipper", "device.right-flipper"], ["switch.flipper-82", "switch.flipper-84", *matrix(9), "switch.direct-1", "switch.direct-2"],
	    "Two flippers near the front edge. The playfield also falls away behind them, so they can throw a ball rearwards that then rolls back to them. The cabinet buttons switch the coils directly through the enable relay. Switch 9 reports flips to the ROM.", TABLE, IDENTITY)
	add("spinner", "Spinner", "other", [], matrix(5), "A ball through the lane at the right middle turns the target, which closes switch 5 again and again. Each closure scores 1,000 points without a spinner lamp, and more with one, two or three of them. A ball that has just passed the spinner can collect EXTRA BALL at the T and SPECIAL at the second R.", TABLE)
	add("side-gates", "Side gates", "gate", [], matrix(8), "A wire gate crosses each side channel ahead of the flippers. A ball swings it aside and closes the shared switch 8; the gate falls back by itself. Each closure drops the leftmost standing ORBITOR target.", TABLE)
	add("rubbers", "Rubber-covered plates", "other", [], matrix(*RUBBERS), "Four plates carry a rubber with leaf contacts behind it. The ball rebounds from the rubber alone; no coil kicks. The rear left contact scores 1,000 points, the rear right one much more with the bonus, the front ones 10 points.", PHOTO + "underside")
	add("playfield-surface", "Contoured playfield", "other", [], [], "The ball runs on a clear plastic sheet moulded with hollows around the rotors and a raised rim. The slope pulls the ball toward the rotors and into the outhole; no magnet is fitted. The painted moon surface lies below the sheet and is lit from below. The retained table imitates the pull with magnets that are always on.", IDENTITY, BASE)
	return rows


def source_records(facts: dict) -> list[dict]:
	artifacts, revision = facts["artifacts"], facts["pinmame_revision"]

	def excerpt(name: str, locator: str) -> dict:
		return {"id": f"excerpt.orbitor-1.{name}", "path": facts["excerpts"][name]["path"], "sha256": facts["excerpts"][name]["sha256"], "locator": locator, "method": "mixed",
		        "transcribed_by": "Curator transcription, checked against the retained source", "reviewed": True}

	local = {"license": "NOASSERTION", "rights": "Rights not asserted; retained locally for curation and not redistributed"}
	register = set(PAGE_SOURCES.values())
	records = [
		{"id": MANUAL, "kind": "manual", "uri": "https://www.ipdb.org/files/1725/Stern_1982_Orbitor_1_Manual.pdf", "source_id": "1725", "original_filename": "Stern_1982_Orbitor_1_Manual.pdf", "sha256": artifacts["manual"]["sha256"],
		 "acquired_at": artifacts["manual"]["acquired_at"], "locator": f"48 PDF pages; the PDF page is the printed page plus one. Retained as {artifacts['manual']['path']}", "attribution": "Stern Electronics, Inc.; hosted by the Internet Pinball Database", **local,
		 "excerpts": [excerpt("manual-tables", "PDF 6, 8, 10, 11, 14, 16, 17, 19, 21 and 31: complete tables"), excerpt("wiring", "PDF 15, 22, 24, 25, 30, 31, 38 to 40 and 44 to 47"), excerpt("location-drawings", "PDF 18 and 20")]},
		{"id": IDENTITY, "kind": "human_review", "uri": "https://www.ipdb.org/machine.cgi?id=1725", "source_id": "1725", "sha256": artifacts["ipdb_page"]["sha256"], "acquired_at": artifacts["ipdb_page"]["acquired_at"],
		 "locator": f"Orbitor 1, Stern Electronics, February 1982, model 165, 889 units. Retained as {artifacts['ipdb_page']['path']}", "attribution": "Internet Pinball Database contributors", **local},
		{"id": TABLE, "kind": "vpx_table", "uri": "external:pinmame-vpx-sources/stern/orbitor-1-1982/Orbitor%201%20(Stern%201982).vpx", "original_filename": "Orbitor 1 (Stern 1982).vpx", "revision": "1.0", "sha256": artifacts["table"]["sha256"],
		 "acquired_at": artifacts["table"]["acquired_at"], "locator": f"Geometry of the parts; bounds 952 x 1974. Extraction manifest {artifacts['extraction']['sha256']}, {artifacts['extraction']['file_count']} files", "attribution": "32assassin", **local, "excerpts": [excerpt("vpx-table", "Bindings and known defects")]},
		{"id": SCRIPT, "kind": "vpx_script", "known_working": True, "uri": "external:pinmame-vpx-sources/stern/orbitor-1-1982/extracted/script.vbs", "revision": "1.0", "sha256": artifacts["script"]["sha256"], "acquired_at": artifacts["script"]["acquired_at"],
		 "locator": "extracted/script.vbs: solenoid callbacks from line 27, trough and holder from line 113, drop targets from line 120, switches from line 191, lamps from line 240", "attribution": "32assassin", **local, "excerpts": [excerpt("vpx-table", "Bindings and known defects")]},
		{"id": CORE, "kind": "pinmame_core", "uri": f"https://github.com/vpinball/pinmame/tree/{revision}", "revision": revision, "license": "GPL-2.0-or-later", "attribution": "PinMAME contributors",
		 "locator": "src/wpc/stgames.c:1325-1385", "excerpts": [excerpt("pinmame", "Display layout, drivers and ROM sets")]},
		{"id": RUNS, "kind": "runtime_scenario", "uri": "external:pinmame-review-artifacts/" + artifacts["runtime"]["path"].split("/", 1)[1], "revision": revision, "sha256": artifacts["runtime"]["sha256"], "acquired_at": artifacts["runtime"]["acquired_at"],
		 "locator": f"{len(facts['runtime'])} runs from new state directories; {RUNTIME.as_posix()}; library {facts['library_sha256']}; ROM archive {facts['rom_archive_sha256']}", "license": "MIT tooling; no ROM bytes redistributed", "attribution": "PinMAME contributors; Stern Electronics",
		 "excerpts": [excerpt("runtime", "What the ROM did in each run"), excerpt("films", "Which step of the light shows lights which bulb")]},
	]
	for row in facts["photographs"]:
		names = [("photographs", "Positions and parts on the photographs")] + ([("films", "The bulbs of the light path")] if row["id"] in (BASE, PHOTO + "light-strip") else [])
		records.append({"id": row["id"], "kind": "human_review", "uri": row["page"], "sha256": row["sha256"], "original_filename": row["file"], "acquired_at": row["acquired_at"], "attribution": f"Pinside user {row['posted_by']}", **local,
		                "locator": f"Picture {row['picture']}: {row['shows']}. {'A page of the photograph register. ' if row['id'] in register else ''}Retained under {artifacts['manuals']['path'].rsplit('/', 1)[0]}/pinside", "excerpts": [excerpt(*name) for name in names]})
	for row in facts["films"]:
		records.append({"id": row["id"], "kind": "human_review", "uri": row["video"], "sha256": artifacts["films"]["sha256"], "acquired_at": artifacts["films"]["acquired_at"], "attribution": row["maker"], **local,
		                "locator": f"{row['title']}. Frames {', '.join(row['files'])}, retained under {artifacts['films']['path'].rsplit('/', 1)[0]}; sha256 is the manifest over the frames of all films.", "excerpts": [excerpt("films", "Which step of the light shows lights which bulb")]})
	return records + [
		{"id": CALLOUT_CHECK, "kind": "human_review", "uri": f"internal:{SEEDS['callouts'][0].as_posix()}", "sha256": SEEDS["callouts"][1], "license": "NOASSERTION", "rights": "NOASSERTION", "attribution": "pinmame-game-defs contributors",
		 "locator": "Check of the placements against the manual's solenoid drawing (PDF 18) and switch drawing (PDF 20): every number read from gridded tiles without table data, then fitted by controls and by the numbers themselves. A placement within 0.07 of its own number under both fits is validated (tools/drawing_callouts.py)."},
		{"id": CONTROLLER, "kind": "human_review", "uri": "internal:controllers/pinmame/stern-mpu200.json", "revision": "repository", "license": "MIT", "attribution": "pinmame-game-defs curation", "locator": "Address groups, solenoid order, lamp decoder, direct contacts and uncontrolled illumination of the platform"},
	]


def placements(definition: dict) -> list[dict]:
	return [item for device in [*definition["inputs"], *definition["outputs"]] for item in device["spatial"].get("placements", [])]


def build_report(definition: dict, facts: dict, geometry: Geometry, callouts: dict, decisions: dict, root: Path) -> dict:
	statuses, excluded = {}, {}
	for device in [*definition["inputs"], *definition["outputs"], *definition["displays"]]:
		if device["spatial"]["status"] == "not_applicable":
			excluded[device["spatial"]["reason"]] = excluded.get(device["spatial"]["reason"], 0) + 1
	for item in placements(definition):
		statuses[item["provenance"]["status"]] = statuses.get(item["provenance"]["status"], 0) + 1
	register = geometry.register
	return {
		"format": "pinmame-spatial-blockers", "version": 1, "machine_id": MACHINE_ID, "coverage": {"status": definition["coverage"]["status"], "missing": definition["coverage"]["missing"]},
		"promotion_decision": "Not promoted: six parts below and beside the playfield have approximate positions only.",
		"coordinate_convention": {"space": "playfield", "source_bounds": geometry.raw["table_bounds"], **COORDINATES}, "definition_sha256": hashlib.sha256(canonical_bytes(definition)).hexdigest(), "artifacts": facts["artifacts"],
		"extraction_manifest_algorithm": "tools/build_external_evidence_manifest.py", "seeds": {name: {"path": path.as_posix(), "sha256": digest} for name, (path, digest) in SEEDS.items()},
		"placement_count": sum(statuses.values()), "placement_statuses": dict(sorted(statuses.items())), "not_applicable_counts": dict(sorted(excluded.items())),
		"unvalidated_placements": [{"id": item["id"], "x": item["x"], "y": item["y"], "basis": geometry.raw["photographed_positions"][item["id"].rsplit(".", 2)[0]]["basis"]} for item in placements(definition) if item["provenance"]["status"] != "validated"],
		"open_conflicts": [], "blockers": list(BLOCKERS),
		"photo_register": {"limit": geometry.seed["limit"], "limit_reason": geometry.seed["limit_reason"], "read_by": geometry.seed["read_by"], "reads_left_out": geometry.seed["reads_left_out"], "retained_artifacts": geometry.seed["retained_artifacts"],
		                   "checks_left_out": {"lamp.54": "The film frame of film-hibler misses this insert by 0.0501. The frame looks along the playfield and the insert lies beyond its controls; four other pictures check it."},
		                   "sources": PAGE_SOURCES, "pages": register["pages"], "positions": register["positions"], "largest_page_offset": max(c["offset"] for item in register["positions"].values() for c in item["checks"] if "page" in c),
		                   "largest_table_offset": max(c["offset"] for item in register["positions"].values() for c in item["checks"] if "object" in c)},
		"callout_check": {**drawing_callouts.summary(callouts, decisions, SEEDS["callouts"][0].as_posix(), SEEDS["callouts"][1]), "excluded_checks": callouts["excluded_checks"]},
		"projections": [
			{"devices": [f"lamp.scr-{q}" for q, _ in LETTER_CIRCUITS], "reason": "The stand-up target in front of the bulb; the sockets are about 16 table units behind it."},
			{"devices": [f"switch.matrix-{n}" for n in RUBBERS], "reason": "The foot of each leaf contact, read from below, on the table's rubber."},
			{"devices": ["device.top-bank-reset", "device.left-bank-reset", "device.right-bank-reset"], "reason": "The middle of the bank's targets, where the reset bar lifts them."},
			{"devices": ["device.rotor-motors", "device.left-flipper", "device.right-flipper", "switch.direct-1", "switch.direct-2"], "reason": "The hub or shaft the part turns or senses, confirmed through the numbers of switches 25, 17 and 9."},
			{"devices": [f"device.drop-target-{letter.lower()}" for letter in LETTERS] + ["device.ball-holder"], "reason": "The target or hole; the coil is below it."},
		],
		"excluded_object_classes": ["sw18: the table's lane trigger, about 290 units in front of the contact", "Drain and BallRelease: the table's ball collection and its serve point, not contacts of the ball channel", "L38 and L52: lights on two outputs without a bulb",
		                            "L10 and L26: exchanged in the table; the inserts are measured on photographs", "the three always-on magnets: stand-ins for the slope of the surface"],
	}


def render_report(report: dict) -> str:
	register, check = report["photo_register"], report["callout_check"]
	reached = {key: item["extrapolation"] for key, item in register["positions"].items() if "extrapolation" in item}
	return "\n".join([
		"# Orbitor 1 (Stern, 1982) spatial audit", "", f"Coverage: **{report['coverage']['status']}**. {report['promotion_decision']}", "",
		f"Placements: {', '.join(f'{n} {status}' for status, n in report['placement_statuses'].items())}. Devices without a playfield position: {', '.join(f'{n} {reason}' for reason, n in report['not_applicable_counts'].items())}.", "",
		"## Open positions", "", "| Placement | x | y | Basis |", "| --- | ---: | ---: | --- |", *(f"| `{row['id']}` | {row['x']} | {row['y']} | {row['basis']} |" for row in report["unvalidated_placements"]), "",
		*(f"- {item}" for item in report["blockers"]), "",
		"## Photographs", "", f"{register['limit_reason']} [Method](../../../evidence/excerpts/stern.orbitor-1.1982/photographs.md)", "",
		"| Page | Source | Controls | Largest residual | Largest leave-one-out |", "| --- | --- | ---: | ---: | ---: |",
		*(f"| `{key}` | `{register['sources'][key]}` | {page['controls']} | {page['residual_max']} | {page['leave_one_out_max']} |" for key, page in register["pages"].items()), "",
		f"The largest offset between two pictures is {register['largest_page_offset']}, the largest from a table light {register['largest_table_offset']}. The limit is {register['limit']}.", "",
		*(f"Left out, `{key}`: {reason}" for key, reason in register["checks_left_out"].items()), "",
		"These positions lie outside the controls of their pictures. Pictures of two different machines agree on each:", "",
		*(f"- `{key}`: {claim['disagreement']} apart ({playfield_register.extrapolation_figures(claim)})." for key, claim in sorted(reached.items())), "",
		"## Factory drawings", "", f"{check['validated']} of {check['checked']} checked placements lie within {check['limit']} of their own number on the switch and solenoid drawings.", "",
		"| Not checked | Reason |", "| --- | --- |", *(f"| `{key}` | {reason} |" for key, reason in sorted(check["excluded_checks"].items())), "",
		"## Projections", "", *(f"- {', '.join(f'`{device}`' for device in item['devices'])}: {item['reason']}" for item in report["projections"]), "",
		"## Table objects left out", "", *(f"- {item}." for item in report["excluded_object_classes"]), "",
	])


def runtime_evidence(facts: dict) -> dict:
	return {
		"format": "pinmame-machine-evidence", "version": 1, "extractor": {"id": "tools/curate_orbitor_1.py", "version": 1},
		"source": {"kind": "runtime_scenario", "repository": "https://github.com/vpinball/pinmame", "revision": facts["pinmame_revision"], "path": facts["artifacts"]["runtime"]["path"].split("/", 1)[1], "sha256": facts["artifacts"]["runtime"]["sha256"],
		           "license": "MIT tooling; original ROM rights retained", "attribution": "PinMAME contributors; Stern Electronics; authorized local ROM corpus", "quality": "observed"},
		"driver_ids": ["orbitor1"], "machine_ids": [MACHINE_ID], "switches": [], "outputs": [], "states": [], "mechanisms": [], "recreation_notes": [],
		"runtime": {
			"game": "orbitor1", "rom_archive_sha256": facts["rom_archive_sha256"], "emulator": {"binary": "builds/pinmame-46e1a01a/Release/pinmame64.dll", "sha256": facts["library_sha256"], "built_from_revision": facts["pinmame_revision"]},
			"raw_runs": [{"name": run["path"], "sha256": run["sha256"], "scenario_path": run["retained_scenario_path"], "scenario_sha256": run["scenario_sha256"], "action_count": run["action_count"], "self_test_pulses": run["self_test_pulses"],
			              "nvram_initialization": "New state directory; nothing inherited from another run."} for _, run in sorted(facts["runtime"].items())],
			"command_template": "python -B tools/run_pinmame_harness.py --library <working-root>/builds/pinmame-46e1a01a/Release/pinmame64.dll --game orbitor1 --rom-path <authorized-ROM-root> --work-dir <new-state> --scenario tools/harness-scenarios/stern/orbitor-1-<name>.json --output <review-root>/orbitor-1-1982/harness/<name>.json; awards runs through tools/frontier_dip_harness.py with --dip-bank 2=0xF9 --dip-bank 3=0xF0",
			"observations": {
				"lamp_addresses_seen": sorted({n for run in facts["runtime"].values() for n in run["lamp_addresses"]}), "solenoid_addresses_seen": sorted({n for run in facts["runtime"].values() for n in run["solenoid_addresses"]}), "gi_addresses_seen": [],
				"service_language": "numeric seven-segment diagnostics", "physical_service_solenoid_to_public": {str(k): v for k, v in PHYSICAL_TO_PUBLIC.items()},
				"named_action_observations": [{"label": label, "input_kind": "switch", "input_address": switch, "observed_switch_addresses": [], "active_solenoid_addresses": [], "transitioned_solenoid_addresses": coils, "result": "observed"}
				                              for label, switch, coils in (("Left bank completed", 21, [3]), ("Right bank completed", 24, [2]), ("Side gate with the first O standing", 8, [9]), ("Ball falls into the holder", 35, [4]), ("Seven targets down with a ball in the holder", 26, [1, 5]))],
			},
		},
	}


def build(root: Path = ROOT) -> dict[Path, bytes]:
	raw, facts, callouts = load_seed("raw", root), load_seed("facts", root), load_seed("callouts", root)
	for name, record in facts["excerpts"].items():
		if sha256(root / record["path"]) != record["sha256"]:
			raise ValueError(f"excerpt digest mismatch: {name}")
	geometry = Geometry(raw, load_seed("register", root))
	bounds = raw["table_bounds"]
	machine = {**copy.deepcopy(facts["machine"]), "kind": "physical_pinball", "model_number": "165", "playfield": {"width": bounds["right"], "height": bounds["bottom"], "units": "vpx", "provenance": prov(TABLE)}}
	variants = {"orbitor1": "The production program.", "orbitofp": "Free-play change of U5 and U2.", "orbitora": "Rule change in U1 and U5.", "orbitorb": "The rule change of orbitora with free play; replaces U1, U5 and U2.", "orbitorc": "The rule change of orbitora without the minimum playing time; replaces U1 and U5."}
	drivers = [{**copy.deepcopy(driver), "physical_compatibility": "identical", "variant_notes": f"{variants[driver['id']]} Same board generation, displays and sound ROMs; it runs on the same hardware."} for driver in facts["drivers"]]
	ins, outs = inputs(raw, geometry), outputs(raw, geometry)
	displays = [{"id": f"display.{i}", "label": label, "kind": "segment", "controller_index": i, "segment_start": start, "width": width, "height": 1, "physical_location": "cabinet_or_service", "spatial": na("cabinet_or_service", MANUAL, CORE), "provenance": prov(CORE, MANUAL, RUNS)}
	            for i, start, width, label in ((0, 1, 7, "Player 1 score"), (1, 9, 7, "Player 2 score"), (2, 17, 7, "Player 3 score"), (3, 25, 7, "Player 4 score"), (4, 36, 2, "Credits"), (5, 38, 2, "Ball in play and match"), (6, 33, 3, "Time on one ball"))]
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2, "machine": machine,
		"coverage": {"status": "partial", "missing": ["spatial_placement"], "dimensions": {
			**{name: "validated" for name in ("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms", "variant_coverage", "recreation_knowledge", "diagnostic_enumeration", "emulator_normalization")},
			"spatial_placement": "observed", "runtime_observation": "observed", "causal_exercise": "observed"}},
		"controller": {"platform": "pinmame.stern-mpu200", "hardware_generation": "0x1000000", "inversion_applied_by_emulator": True},
		"drivers": drivers, "inputs": ins, "outputs": outs, "displays": displays, "mechanisms": mechanisms(),
		"relationships": [{"id": f"relationship.enable-{side}-flipper", "kind": "relay_gated", "source": "device.flipper-enable-relay", "destination": f"device.{side}-flipper", "provenance": prov(MANUAL)} for side in ("left", "right")],
		"sources": source_records(facts), "knowledge": {"path": NOTE.as_posix(), "status": "partial"}, "conflicts": [],
	}
	decisions = drawing_callouts.apply_to_definition(definition, callouts, CALLOUT_CHECK)
	share_placements({device["id"]: device for device in ins + outs})
	still_open = {item["id"].rsplit(".", 2)[0] for item in placements(definition) if item["provenance"]["status"] != "validated"}
	if still_open != set(raw["photographed_positions"]):
		raise ValueError(f"the open positions of Orbitor 1 changed: {sorted(still_open)}")
	report = build_report(definition, facts, geometry, callouts, decisions, root)
	return {DEFINITION: canonical_bytes(definition), NOTE: (root / NOTE_SEED).read_bytes(), REPORT: canonical_bytes(report), REPORT_MD: render_report(report).encode("utf-8"), RUNTIME: canonical_bytes(runtime_evidence(facts))}


def check(root: Path = ROOT) -> None:
	for path, expected in build(root).items():
		if not (root / path).is_file() or (root / path).read_bytes() != expected:
			raise ValueError(f"curator drift: {path}")


def verify_behaviour(runs: dict[str, dict]) -> None:
	"""The lamp and coil behaviour that names, or explains, an output."""
	def edges(run: str, kind: str, number: int) -> list[tuple[float, int]]:
		return [(e["time_s"], e["state"]) for e in runs[run]["events"] if e["event"] == kind and e["number"] == number]

	def closed(run: str, number: int) -> list[float]:
		return [time for time, state in edges(run, "switch", number) if state]

	def follows(run: str, kind: str, number: int, switch: int, state: int = 1, within: float = 2.0) -> None:
		if not any(0 <= time - at <= within for at in closed(run, switch) for time, value in edges(run, kind, number) if value == state):
			raise ValueError(f"{run}: {kind} {number} does not turn {state} after switch {switch}")

	for lamp, switch in {**LETTER_LAMPS, 35: 19, 51: 20, 4: 21, 50: 22, 3: 23, 9: 4, 25: 24}.items():
		follows("gameplay", "lamp", lamp, switch)
	for lamp, switch in FLAG_LAMPS.items():
		if switch != 32:
			follows("gameplay", "lamp", lamp, switch)
	follows("gameplay", "lamp", 29, 18, state=0)
	follows("gates", "lamp", 60, 32)
	for run, coil, switch in (("gameplay", 3, 21), ("gameplay", 2, 24), ("gates", 9, 8), ("gates", 4, 35), ("gates", 1, 26), ("gates", 5, 26)):
		follows(run, "solenoid", coil, switch, within=3.0)
	fired = sorted((time, n) for n in range(9, 16) for time, state in edges("gates", "solenoid", n) if state)
	# At the last closure the ROM still counts all seven as down, because the scenario opened them late; it fires 15 again and lifts the bank
	if [n for _, n in fired] != [*range(9, 16), 15] or any(not 0 <= time - at < 0.5 for (time, _), at in zip(fired, closed("gates", 8), strict=True)):
		raise ValueError(f"gates: the trip coils fire in the order {fired}")
	started = {run: [time for time, state in edges(run, "solenoid", 19) if state][-1] for run in ("gameplay", "gates", "two-balls", "awards", "multiplier")}
	for run, start in started.items():
		lit = {n for n in (14, 31, 38, 41, 47, 52, 62) if any(state and time > start + 0.5 for time, state in edges(run, "lamp", n))}
		if lit != {"awards": {38, 47, 52}, "two-balls": {31}}.get(run, set()):
			raise ValueError(f"{run}: unexpected lamps in play {sorted(lit)}")
	tilt = closed("end-of-game", 7)[-1]
	for kind, number, state in (("lamp", 61, 1), ("solenoid", 19, 0)):
		if not any(0 <= time - tilt <= 3 and value == state for time, value in edges("end-of-game", kind, number)):
			raise ValueError(f"end-of-game: {kind} {number} does not turn {state} on the tilt")
	if edges("end-of-game", "solenoid", 20)[-1][1] != 1:
		raise ValueError("end-of-game: the rotor relay drops on the tilt")


def verify_external(root: Path = ROOT) -> None:
	"""Fail on any supplied bad root; skip only roots not supplied."""
	from build_external_evidence_manifest import build_manifest, check_manifest
	facts = load_seed("facts", root)
	roots = {name: Path(os.environ[variable]) if os.environ.get(variable) else None for name, variable in (("vpx-sources", "PINMAME_VPX_SOURCES_ROOT"), ("manuals", "PINMAME_MANUALS_ROOT"), ("review-artifacts", "PINMAME_REVIEW_ARTIFACTS_ROOT"))}
	for path in roots.values():
		if path is not None and not path.is_dir():
			raise ValueError(f"invalid evidence root: {path}")
	for name, record in facts["artifacts"].items():
		base, relative = record["path"].split("/", 1)
		if roots[base] is None:
			continue
		target = roots[base] / relative
		if sha256(target) != record["sha256"]:
			raise ValueError(f"artifact digest mismatch: {name}")
		if "file_count" in record:
			if check_manifest(target.parent, "orbitor1") != record["sha256"]:
				raise ValueError(f"manifest digest mismatch: {name}")
			files = build_manifest(target.parent, "orbitor1")["files"]
			if (len(files), sum(item["size"] for item in files)) != (record["file_count"], record["total_bytes"]):
				raise ValueError(f"manifest counts mismatch: {name}")
	register = load_seed("register", root)
	for page in register["pages"].values():
		base, relative = page["path"].split(":", 1)
		if roots[base] is not None and sha256(roots[base] / relative) != page["image"]["sha256"]:
			raise ValueError(f"photo register image changed: {relative}")
	drawing_callouts.verify_retained(load_seed("callouts", root), root, roots["manuals"], roots["review-artifacts"])
	if roots["manuals"] is not None:
		folder = roots["manuals"] / facts["artifacts"]["manuals"]["path"].split("/", 1)[1]
		for row in facts["photographs"]:
			if sha256(folder.parent / "pinside" / row["file"]) != row["sha256"]:
				raise ValueError(f"photograph changed: {row['id']}")
	for name, run in facts["runtime"].items():
		if sha256(root / run["scenario_path"]) != run["repository_scenario_sha256"]:
			raise ValueError(f"repository scenario mismatch: {name}")
	if roots["review-artifacts"] is not None:
		traces = {}
		for name, run in facts["runtime"].items():
			if sha256(roots["review-artifacts"] / run["path"]) != run["sha256"] or sha256(roots["review-artifacts"] / run["retained_scenario_path"]) != run["scenario_sha256"]:
				raise ValueError(f"retained run mismatch: {name}")
			traces[name] = load_json(roots["review-artifacts"] / run["path"])
			if traces[name]["failure"] is not None or traces[name]["library_sha256"] != facts["library_sha256"] or load_json(roots["review-artifacts"] / run["retained_scenario_path"]) != load_json(root / run["scenario_path"]):
				raise ValueError(f"invalid run: {name}")
		verify_behaviour(traces)


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true")
	parser.add_argument("--regenerate", action="store_true")
	parser.add_argument("--verify-evidence", action="store_true")
	args = parser.parse_args()
	if args.verify_evidence:
		verify_external()
	if args.regenerate:
		for path, payload in build().items():
			(ROOT / path).parent.mkdir(parents=True, exist_ok=True)
			(ROOT / path).write_bytes(payload)
	else:
		check()
	print("Orbitor 1: deterministic definition verified")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

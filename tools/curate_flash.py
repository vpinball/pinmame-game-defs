"""Build Flash from the checked factory excerpts, the ROM runs and pinned local evidence."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import flash_runtime_evidence as runtime
import flash_spatial as spatial
from build_external_evidence_manifest import check_manifest, sha256_file
from pinmame_game_defs.jsonio import canonical_bytes, load_json

ROOT = Path(__file__).resolve().parents[1]
MACHINE = "williams.flash.1979"
SLUG = "flash-1979"
SEED = Path(f"tools/seeds/williams/{SLUG}.json")
DEFINITION = Path(f"machines/author-ready/williams/{SLUG}.json")
PARTIAL = Path(f"machines/partial/williams/{SLUG}.json")
KNOWLEDGE = Path(f"knowledge/williams/{SLUG}.md")
REPORT = Path(f"reports/spatial/williams/{SLUG}.json")
EXCERPTS = Path(f"evidence/excerpts/{MACHINE}")
MANUAL, HANDBOOK, CATALOG, COMPONENTS = "manual.flash-manual", "manual.flash-handbook", "manual.flash-catalog", "manual.flash-components"
ROM, ROM_S4, CORE, CORE_S4, SOUND = "pinmame.flash-drivers", "pinmame.flash-l2-driver", "pinmame.system-6", "pinmame.system-4", "pinmame.sound-board"
PROFILE, SCRIPT, SOUND_ROM = "controller-profile.pinmame-system-6", "vpx.flash-script", "rom-static.flash"
RESTORATION, DATABASE = "photos.flash-restoration", "photos.flash-ipdb"
RUNS = {"flash_l1": "runtime.flash-l1", "flash_l2": "runtime.flash-l2", "flash_t1": "runtime.flash-t1"}
SWITCH, LAMP, SOLENOID, DIP, GI = (
	"pinmame.input.switch", "pinmame.output.lamp", "pinmame.output.solenoid", "pinmame.input.dip", "physical.output.gi",
)
BOARD = "Williams System 4/6 driver board"
UNCONTROLLED = "6.3 VAC display lamp feed, uncontrolled"
# Special solenoid -> the matrix switch from which PinMAME derives it.
SPECIAL = {17: 19, 18: 18, 19: 20, 20: 42, 21: 41}
BACKBOX_LAMPS = {*range(50, 56), *range(57, 65)}
TWO_BULBS = {43, 44, 45, 62, 63, 64}
SERVICE_ROLES = {-7: "service.advance", -6: "service.auto-manual", -5: "service.cpu-diagnostic", -4: "service.sound-diagnostic", -3: "service.master-command-enter"}
CABINET_ROLES = {1: "cabinet.tilt", 2: "cabinet.tilt", 3: "cabinet.start", 4: "cabinet.coin", 5: "cabinet.coin", 6: "cabinet.coin", 7: "cabinet.slam-tilt", 8: "service.high-score-reset"}
SWITCH_NOTES = {
	31: "Bank all-down series input for the three drop targets.",
	37: "Bank all-down series input for the five drop targets.",
	38: "Two leaf contacts behind the 5-bank share this address. The factory drawing shows both and numbers them 38 once.",
	41: "Two leaf contacts, one on each side of the kicker arm, share this address.",
	42: "Two leaf contacts, one on each side of the kicker arm, share this address.",
	47: "A long leaf with a weight on its end, below the front edge beside the outhole. A printed label TILT SWITCH stands beside it. It tilts the game at once.",
}
SWITCH_PARTS = {1: "", **dict.fromkeys((9, 10, 21, 22, 23), "SW-1A-133"), **dict.fromkeys((39, 40), "SW-1A-113"), 17: "SW-1A-118", 27: "SW-1A-130", 47: "SW-1A-117", 48: "SW-1A-125"}
# Lamp positions without a lamp whose state the ROMs still change.
FLAG_NOTES = {
	11: "No lamp is fitted. It is the tenth step of the bonus ladder, between 9000 at 10 and 10,000 at 12: it pulses when the count passes to 10,000 or 20,000 and stays lit at the full count of 30 until the bonus is collected.",
	46: "No lamp is fitted. L-2 pulses it while an outer special lane adds its bonus steps. L-1 and T-1 move it only in the lamp test.",
	47: "No lamp is fitted. The ROM pulses it while a return lane adds its bonus steps; L-1 and T-1 use it for the outer special lanes too.",
	48: "No lamp is fitted. The ROM pulses it once when the third or the fourth of the 1-4 rollovers raises the multiplier.",
}


def slug(label):
	return re.sub(r"[^a-z0-9]+", "-", label.lower().replace("#", "")).strip("-")


def provenance(*refs, status="validated"):
	return {"source_refs": list(dict.fromkeys(refs)), "status": status}


def not_applicable(reason, *refs):
	return {"reason": reason, "status": "not_applicable", "provenance": provenance(*refs)}


def device(identifier, label, kind, group, address, *refs, availability="used"):
	namespace = group.replace(".input", "").replace(".output", "")
	values = [str(address)]
	if group == SWITCH and address > 0:
		values = list(dict.fromkeys([str(address), f"{address:02}", f"{address:03}"]))
	return {"id": identifier, "label": label, "kind": kind,
		"binding": {"group": group, "device": address}, "availability": availability,
		"aliases": [{"namespace": namespace, "value": value} for value in values],
		"provenance": provenance(*refs)}


def rows(root, name, columns):
	for line in (root / EXCERPTS / name).read_text(encoding="utf-8").splitlines():
		if line.startswith("|"):
			fields = line.strip("|").split("|")
			if len(fields) == columns:
				yield tuple(cell.strip() for cell in fields)


def matrix(root, name, numbered):
	labels = {}
	for row, *cells in rows(root, name, 9):
		if not row[0].isdigit():
			continue
		for col, cell in enumerate(cells):
			address = 8 * col + int(row[0])
			if numbered:
				printed, cell = cell.split(" ", 1)
				if int(printed) != address:
					raise ValueError(f"{name}: expected printed address {address}, found {printed}")
			labels[address] = cell
	if sorted(labels) != list(range(1, 65)):
		raise ValueError(f"{name}: incomplete matrix")
	return labels


def matrix_wiring(address, lamp=False):
	col, row = divmod(address - 1, 8)
	return_wires = ("BRN", "BLK" if lamp else "RED", "ORN", "YEL", "GRN", "BLU", "VIO", "GRY")
	if lamp:
		wires = ("BRN", "RED", "ORN", "BLK", "GRN", "BLU", "VIO", "GRY")
		return {"board": BOARD, "drive_wire": f"YEL-{wires[col]}", "drive_connection": f"2P5-{(8, 9, 6, 7, 3, 5, 1, 2)[col]}",
			"return_wire": f"RED-{return_wires[row]}", "return_connection": f"2P7-{(1, 2, 3, 4, 5, 6, 9, 8)[row]}"}
	wires = ("BRN", "RED", "ORN", "YEL", "BLK", "BLU", "VIO", "GRY")
	return {"board": BOARD, "drive_wire": f"GRN-{wires[col]}", "drive_connection": f"2P2-{(9, 8, 7, 6, 5, 3, 2, 1)[col]}",
		"return_wire": f"WHT-{return_wires[row]}", "return_connection": f"2P3-{(9, 8, 7, 6, 5, 4, 3, 1)[row]}"}


def switches(root):
	service = ("Advance", "Auto-Up / Manual-Down", "CPU Diagnostic", "Sound Diagnostic", "Master Command Enter")
	for address, label in enumerate(service, -7):
		d = device(f"switch.{slug(label)}", label, "switch", SWITCH, address, MANUAL, CORE, CORE_S4)
		d["roles"] = [SERVICE_ROLES[address]]
		d["spatial"] = not_applicable("cabinet_or_service", MANUAL, COMPONENTS)
		d["physical"] = {"location": "coin door" if address <= -6 else "cabinet, sound board" if address == -4 else "backbox, CPU board"}
		d["normally_closed"] = False
		if address == -6:
			d["physical"]["notes"] = "Two-position service selector. Public 1 is Auto-Up. It has no rest state, and normally_closed follows that public convention."
		if address == -4:
			d["physical"]["notes"] = "The DIAGNOSTIC button on the sound board. PinMAME reads it for the System 6 sets. Its System 4 port, which flash_l2 uses, leaves this position unused."
		yield d

	for address, printed in sorted(matrix(root, "switch-matrix.md", True).items()):
		used = printed != "Not Used"
		label = printed.replace('"', "").replace("side", "Side") if used else f"Unused matrix switch {address}"
		d = device(f"switch.{slug(label)}", label, "switch", SWITCH, address, MANUAL, HANDBOOK, CORE, *(RUNS.values() if used else ()),
			availability="used" if used else "unused")
		d["wiring"] = matrix_wiring(address)
		d["aliases"].append({"namespace": "manual.address", "value": f"{address:02}"})
		if used:
			d["normally_closed"] = False
			d["physical"] = {"location": "coin door" if 4 <= address <= 8 else "cabinet" if address < 4 else "playfield"}
			if address <= 8:
				d["roles"] = [CABINET_ROLES[address]]
				d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
			if address in (1, 2, 7, 47):
				d["physical"]["switch_type"] = "tilt"
			if address in SWITCH_NOTES:
				d["physical"]["notes"] = SWITCH_NOTES[address]
			if SWITCH_PARTS.get(address):
				d["physical"]["part_number"] = SWITCH_PARTS[address]
				d["provenance"]["source_refs"].append(CATALOG)
		else:
			d["spatial"] = not_applicable("unused", MANUAL)
		yield d

	for address in range(81, 89):
		side = {82: "right", 84: "left"}.get(address)
		label = f"{side.title()} Flipper Button" if side else f"Unused flipper-column position {address}"
		d = device(f"switch.{slug(label)}", label, "virtual", SWITCH, address, CORE, ROM,
			availability="used" if side else "unused")
		d["spatial"] = not_applicable("virtual", CORE, ROM)
		if not side:
			d["physical"] = {"notes": "Generic flipper-column bit that Flash's driver never copies into the matrix, so the ROM never reads it."}
		else:
			d["roles"] = [f"flipper.lower.{side}.button"]
			d["physical"] = {"location": "cabinet", "notes": "Host button state for the synthesized flipper outputs. Flash declares no matrix copy for this button."}
			if side == "right":
				d["physical"]["notes"] += " The button works both right flippers: a contact on the lower right flipper's switch assembly A-8160 closes the upper right flipper's coil circuit."
		yield d


def dips():
	commands = {17: "Zero Audit Totals", 18: "Restore Factory Settings", 19: "Auto-Cycle Mode"}
	for address in [1, 2, *range(9, 25)]:
		label = "Sound Select (sound board SW1)" if address == 2 else commands.get(address)
		active = label is not None
		label = label or ("Unused sound option 1" if address == 1 else f"CPU Lower Bank F{address - 8}" if address <= 16 else f"Master Command D{address - 16}")
		refs = (MANUAL, SOUND, SOUND_ROM) if address <= 2 else (MANUAL, CORE)
		d = device(f"dip.{slug(label)}", label, "dip_switch", DIP, address, *refs, availability="used" if active else "unused")
		d["spatial"] = not_applicable("dip_switch", *refs[:2])
		d["physical"] = {"location": "cabinet, sound board" if address <= 2 else "backbox, CPU board", "switch_type": "dip"}
		if address == 1:
			d["physical"]["notes"] = "No such switch is on Flash's sound board. PinMAME presents this bit on PB5 of the sound board's command port, and the sound program does not test it."
		if address == 2:
			d["physical"]["notes"] = "Public 0 selects musical notes, public 1 synthesized sounds. PinMAME presents it on PB6 of the sound board's command port. With musical notes there is no background sound."
		if address in commands:
			d["physical"]["notes"] = f"Master Command position {25 - address}; sampled while Master Command Enter is held."
		elif address >= 9:
			d["physical"]["notes"] = "The manual says that this bank is not used." if address <= 16 else "The manual gives this position no function."
		yield d


def lamps(root):
	for address, printed in sorted(matrix(root, "lamp-matrix.md", False).items()):
		used = printed != "Not Used"
		label = re.sub(r"\b(THUNDER|LIGHTNING|TEMPEST|SUPER|FLASH)\b", lambda m: m.group().title(), printed.replace('"', "")) if used else f"Unused lamp {address}"
		d = device(f"lamp.{slug(label)}", label, "lamp", LAMP, address, MANUAL, CORE, *RUNS.values(), availability="used" if used else "unused")
		d["wiring"] = matrix_wiring(address, lamp=True)
		if used:
			backbox = address in BACKBOX_LAMPS
			d["physical"] = {"location": "backbox insert board" if backbox else "playfield", "quantity": 2 if address in TWO_BULBS else 1}
			if backbox:
				d["roles"] = ["cabinet.backglass"]
				d["spatial"] = not_applicable("cabinet_or_service", MANUAL, DATABASE)
				d["provenance"]["source_refs"] += [RESTORATION, DATABASE]
				d["physical"]["notes"] = f"Insert door column at 9P1-{6 if address <= 56 else 7}; row at 9P1-{(address - 1) % 8 + 8}."
			if address in {40, 41, 42}:
				side = {40: "rear left", 41: "rear right", 42: "front"}[address]
				d["physical"]["notes"] = f"The cap of the {side} jet bumper. The ROM lights the three caps together in play. The retained table's script lights another bumper with this lamp."
			if address == 43:
				d["physical"]["notes"] = "One bulb below each upper left arrow. The retained table also lights the two upper left stars with it, but those two hang on the general illumination string."
			if address in {44, 45}:
				d["physical"]["notes"] = f"The ROM always lights 44 and 45 together during a game; only the attract mode steps through them. The retained table has the two addresses the other way round. This record follows the manual's matrix, which gives {'the spinner and the upper right star' if address == 44 else 'the other two right stars'} to {address}."
			if address == 56:
				d["physical"]["notes"] = "Lights the credit window in the apron. The retained table leaves it out."
		else:
			d["spatial"] = not_applicable("unused", MANUAL)
			d["physical"] = {"notes": FLAG_NOTES.get(address, "No lamp is fitted. The ROMs move this position only in the lamp test.")}
		yield d


def solenoids(root):
	printed_rows = [(int(n), label, wire, connections, transistor, part, None) for n, label, wire, connections, transistor, part in rows(root, "solenoid-connections.md", 6) if n.isdigit()]
	printed_rows += [(int(n), label, coil, connections, transistor, part, (switch_wire, contacts)) for n, label, switch_wire, coil, transistor, part, connections, contacts in rows(root, "solenoid-connections.md", 8) if n.isdigit()]
	if sorted(r[0] for r in printed_rows) != list(range(1, 23)):
		raise ValueError("incomplete solenoid table")
	for address, printed, wire, connections, transistor, part, special in sorted(printed_rows):
		used = printed != "Not Used"
		kind = "flasher" if address == 6 else "control_signal" if 9 <= address <= 13 else "coil"
		label = {6: "Flash Lights", 19: "Lower Jet Bumper"}.get(address, f"Sound Command Line {address - 8}" if kind == "control_signal" else printed if used else f"Unused solenoid {address}")
		d = device(f"{kind}.{slug(label)}", label, kind, SOLENOID, address, MANUAL, HANDBOOK, CORE, *(RUNS.values() if used else ()), availability="used" if used else "unused")
		d["wiring"] = {"board": BOARD, "drive_wire": wire, "drive_connection": connections, "driver_transistor": transistor}
		d["aliases"].append({"namespace": "manual.address", "value": f"{address:02}"})
		if address in SPECIAL:
			d["physical"] = {"notes": f"A separate contact on {special[0]} ({special[1]}) fires the coil directly on the driver board. PinMAME derives this output from scoring switch {SPECIAL[address]} while game-on is set."}
			if address in (17, 18):
				d["physical"]["notes"] += (" The manual numbers the coil on the board's first special line (Q2) 18 and the one on the second (Q4) 17, and PinMAME's scoring outputs follow the manual. "
					"In the solenoid test L-1 and T-1 pulse public 17 at step 17 and 18 at step 18; L-2 pulses 18 at step 17 and 17 at step 18.")
		if part != "--":
			d.setdefault("physical", {})["part_number"] = part
		if not used:
			d["spatial"] = not_applicable("unused", MANUAL)
			d["physical"] = {"notes": "No coil is fitted."}
		elif kind == "control_signal":
			d["spatial"] = not_applicable("internal_nonvisual", MANUAL, SOUND)
		elif address in {14, 16}:
			d["roles"] = ["cabinet.knocker" if address == 14 else "cabinet.coin-lockout"]
			d["spatial"] = not_applicable("cabinet_or_service", COMPONENTS)
			d["physical"]["location"] = "cabinet, left side" if address == 14 else "coin door"
		else:
			d.setdefault("physical", {})["location"] = "playfield"
		if address == 6:
			d["provenance"]["source_refs"].append(CATALOG)
			d["physical"].update(part_number="24A-8704", quantity=2, notes="Two type 89 bulbs in sockets 24A-6421-2 below the curved FLASH window 3B-7535. They flash together. The handbook notes that they glow dimly as part of normal operation.")
		if address in (2, 3):
			targets = "1 to 3, switches 32 to 34" if address == 2 else "4 and 5, switches 35 and 36"
			d["physical"]["notes"] = f"Lifts targets {targets}. The ROM fires both reset coils of the bank together. The retained table's script divides the bank the other way round."
		yield d

	d = device("relay.game-on", "Game-On / Flipper Enable", "relay", SOLENOID, 23, MANUAL, CORE, *RUNS.values())
	d["roles"] = ["cabinet.flipper-enable-relay"]
	d["spatial"] = not_applicable("cabinet_or_service", MANUAL, CORE)
	d["physical"] = {"location": "backbox driver board", "notes": "Enables the flippers and the special solenoids during a game. A tilt drops it."}
	yield d
	for address in range(45, 49):
		side = "right" if address <= 46 else "left"
		label = f"{side.title()} Flipper {'Power' if address % 2 else 'Hold'} (Synthetic)"
		d = device(f"virtual.{slug(label)}", label, "virtual", SOLENOID, address, CORE, ROM, *RUNS.values())
		d["spatial"] = not_applicable("virtual", CORE)
		d["physical"] = {"notes": "The power/hold pair follows the single button state while game-on is set. The synthetic states do not model winding or EOS timing."
			+ (" The upper right flipper has no output of its own; drive it from this pair too." if side == "right" else "")}
		yield d


def illumination():
	fixed = "It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address."
	specs = (
		("gi.general-illumination", "General illumination", "Playfield", None, "8P2-1", "8P2-2", (RESTORATION, "photos.flash-machines"),
			"The playfield's bulbs outside the lamp matrix. " + fixed + " The manual prints no count, so the 31 bulbs are counted and measured on photographs. 29 stand in holes of the board, and one lights each star button at the upper left, switches 9 and 10. "
			"Two bare wires join them on the undersides of both machines, and on the reproduction board they burn together while every matrix lamp is dark."),
		("gi.back-box", "Back box general illumination", "Back box insert door", 33, "9P1-1, 9P1-4", "9P1-2, 9P1-5", (RESTORATION, DATABASE),
			"The string behind the glass. " + fixed + " The manual prints no count. The front and the back of one insert door and the lit insert of another machine show the same 33 bulbs."),
		("gi.coin-door", "Coin door general illumination", "Coin door", 2, "7P2-1", "7P2-2", (RESTORATION,),
			"One bulb above each of the two coin chutes. " + fixed + " The manual prints no count; the bulbs are counted on a photograph of the door."),
	)
	for number, (identifier, label, location, quantity, power, returning, pictures, notes) in enumerate(specs, 1):
		d = {"id": identifier, "label": label, "kind": "gi", "binding": {"group": GI, "device": number}, "availability": "used", "aliases": [], "provenance": provenance(MANUAL, PROFILE, *pictures),
			"physical": {"location": location, "notes": notes},
			"wiring": {"board": UNCONTROLLED, "nominal_voltage_v": 6.3, "voltage_type": "ac", "power_connection": power, "power_wire": "YEL", "return_connection": returning, "return_wire": "YEL-WHT"}}
		if quantity:
			d["physical"]["quantity"] = quantity
			d["roles"] = ["cabinet.backglass" if number == 2 else "cabinet.coin-door"]
			d["spatial"] = not_applicable("cabinet_or_service", MANUAL)
		yield d


def displays():
	for index, (name, start, width) in enumerate([
		("Player 1 Score", 0, 6), ("Player 2 Score", 8, 6), ("Player 3 Score", 20, 6),
		("Player 4 Score", 28, 6), ("Credits", 14, 2), ("Ball in Play / Match", 6, 2),
	]):
		yield {"id": f"display.{slug(name)}", "label": name, "kind": "segment", "controller_index": index,
			"segment_start": start, "width": width, "physical_location": "cabinet_or_service",
			"spatial": not_applicable("cabinet_or_service", CORE, MANUAL), "provenance": provenance(CORE, MANUAL, *RUNS.values())}


def mechanisms(ids):
	def mids(group, addresses):
		return [ids[group, address] for address in addresses]

	flipper = "The cabinet button works the coil directly while the flipper enable relay is on. The coil SFL-20-300/30-800-DC has a power and a hold winding with an end-of-stroke contact. PinMAME presents a synthetic output pair."
	specs = [
		("Outhole and Ball Release", "kicker", (1,), (48,), "The drained ball lies in the slanted outhole opening at the front edge, right of the middle, and closes 48. Coil 1 kicks it to the shooter lane. A game start and a drain both reset the two banks before the serve."),
		("Eject Hole", "kicker", (5,), (27,), "A saucer near the right edge, behind the rail that carries the three right side standups. The ball closes 27, scores the highest lit value or the extra ball, and coil 5 throws it back into play."),
		("5-Bank Drop Targets", "drop_target_bank", (2, 3), (32, 33, 34, 35, 36, 37), "Five targets along the left rail. Each stays down when hit. All five down close the series contact 37; the ROM then fires 2, which lifts the three rear targets, and 3, which lifts the two front ones, and flashes output 6. The first completion lights the upper left arrows, the spinner, the right stars and the eject hole's 10,000, the second the eject hole's Extra Ball, the third both outer special lanes and all five arrows."),
		("3-Bank Drop Targets", "drop_target_bank", (4,), (28, 29, 30, 31), "Three targets above the middle, numbered from right to left. All three down close the series contact 31; the ROM fires 4 and flashes output 6. The completions score 1,000, 5,000, 10,000 and 20,000 and light Thunder, Lightning, Tempest and Super Flash, the fifth scores 50,000 and puts the four lamps out."),
		("5-Bank Standup", "other", (), (38,), "The rubber behind the 5-bank. With targets down the ball passes over them and hits it. Two leaf contacts stand behind it at the rear and the front half of the bank and share switch 38."),
		("Spinner", "other", (), (17,), "The spinning target 8-7875-486 hangs over the lane at the rear right. Every turn closes 17 for 100 points, 1,000 while lamp 44 is lit."),
		("Flash Crescent", "other", (6,), (), "Two No. 89 bulbs light the curved blue FLASH window above the bonus circle. The ROM flashes them at bank completions and in the attract mode."),
		("Right Flipper", "other", (45, 46), (82,), flipper + " Its pivot is measured at 0.623, 0.863."),
		("Upper Right Flipper", "other", (), (82,), "The third flipper, below the eject hole's lane on the right side, with its pivot measured at 0.779, 0.446. A contact on the lower right flipper's switch assembly A-8160 closes its coil circuit, so it follows the lower one. It has the same coil and no PinMAME output of its own; move it with the right flipper's pair 45 and 46."),
		("Left Flipper", "other", (47, 48), (84,), flipper + " Its pivot is measured at 0.281, 0.863."),
	]
	for output, sensor in SPECIAL.items():
		label = {17: "Right Jet Bumper", 18: "Left Jet Bumper", 19: "Lower Jet Bumper", 20: "Right Kicker", 21: "Left Kicker"}[output]
		specs.append((label, "other", (output,), (sensor,), "A separate normally open contact fires the coil on the driver board while game-on is set. The matrix scoring switch reports the hit; PinMAME uses it to synthesize the same drive."))
	for label, kind, actuators, sensors, behavior in specs:
		refs = [MANUAL, *RUNS.values()]
		if label in {"Flash Crescent", "Upper Right Flipper"}:
			refs.insert(1, CATALOG)
		if "pivot" in behavior or label == "5-Bank Standup":
			refs += [RESTORATION, "photos.flash-machines"]
		yield {"id": f"mech.{slug(label)}", "label": label, "kind": kind, "actuators": mids(SOLENOID, actuators),
			"sensors": mids(SWITCH, sensors), "behavior": behavior, "provenance": provenance(*refs)}


def build(root, seed):
	sources = seed["sources"]
	by_id = {source["id"]: source for source in sources}
	for source in sources:
		for excerpt in source.get("excerpts", ()):
			if sha256_file(root / excerpt["path"]) != excerpt["sha256"]:
				raise ValueError(f"excerpt changed: {excerpt['path']}")
	for game, run in RUNS.items():
		if sha256_file(root / runtime.OUTPUT / f"{game}.json") != by_id[run]["sha256"]:
			raise ValueError(f"runtime evidence changed: {game}")
	inputs = [*switches(root), *dips()]
	outputs = [*lamps(root), *solenoids(root), *illumination()]
	devices = {(d["binding"]["group"], d["binding"]["device"]): d for d in inputs + outputs}
	if len(devices) != len(inputs) + len(outputs):
		raise ValueError("duplicate binding")
	ids = {key: d["id"] for key, d in devices.items()}
	relationships = [
		{"id": f"relationship.special-{sensor}-{drive}", "kind": "direct", "source": ids[SWITCH, sensor],
			"destination": ids[SOLENOID, drive], "provenance": provenance(CORE, ROM, *RUNS.values())}
		for drive, sensor in SPECIAL.items()
	]
	definition = {
		"format": "pinmame-machine-definition", "schema_version": 2,
		"machine": {"id": MACHINE, "name": "Flash", "manufacturer": "Williams", "year": 1979,
			"model_number": "486", "kind": "physical_pinball", "ipdb_id": 871, "opdb_id": "Grypn-MQdbe"},
		"controller": {"platform": "pinmame.system-6", "hardware_generation": "0x20000", "inversion_applied_by_emulator": True},
		"drivers": seed["drivers"], "inputs": inputs, "outputs": outputs, "displays": list(displays()),
		"mechanisms": list(mechanisms(ids)), "relationships": relationships, "sources": sources, "conflicts": [],
		"coverage": {"status": "author_ready", "missing": [],
			"dimensions": dict.fromkeys(("catalog_identity", "address_enumeration", "semantic_naming", "physical_wiring", "mechanisms",
				"variant_coverage", "recreation_knowledge", "spatial_placement"), "validated")},
		"knowledge": {"path": KNOWLEDGE.as_posix(), "status": "complete"},
	}
	return spatial.apply(definition, root)


def verify_external(seed, vpx_root=None, manuals_root=None, review_root=None):
	for base, name in ((vpx_root, "vpx"), (manuals_root, "manuals")):
		if base is None:
			continue
		for path, expected in seed["external"][name].items():
			if sha256_file(base / path) != expected:
				raise ValueError(f"retained {name} evidence changed: {path}")
	roots = {"PINMAME_VPX_SOURCES_ROOT": vpx_root, "PINMAME_MANUALS_ROOT": manuals_root, "PINMAME_REVIEW_ARTIFACTS_ROOT": review_root}
	spatial.verify_external(ROOT, roots.get)
	if review_root is not None:
		for directory, digest in seed["external"]["review_folders"].items():
			if check_manifest(review_root / directory, "flash_l1") != digest:
				raise ValueError(f"retained review evidence changed: {directory}")
		runtime.check(review_root, ROOT)


def artifacts(root):
	seed = load_json(root / SEED)
	definition = build(root, seed)
	audit = spatial.report(definition, root)
	return {DEFINITION: canonical_bytes(definition), REPORT: canonical_bytes(audit),
		REPORT.with_suffix(".md"): spatial.report_markdown(audit).encode("utf-8"), KNOWLEDGE: seed["knowledge"].encode("utf-8")}


def curate(root=ROOT, *, check=False):
	if (root / PARTIAL).exists():
		raise ValueError("a partial Flash still stands beside the author-ready record")
	for relative, content in artifacts(root).items():
		path = root / relative
		if check:
			if not path.is_file() or path.read_bytes() != content:
				raise ValueError(f"Flash generated artifact is missing or stale: {relative}")
		else:
			path.parent.mkdir(parents=True, exist_ok=True)
			path.write_bytes(content)


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true")
	parser.add_argument("--vpx-root", type=Path)
	parser.add_argument("--manuals-root", type=Path)
	parser.add_argument("--review-root", type=Path)
	args = parser.parse_args()
	verify_external(load_json(ROOT / SEED), args.vpx_root, args.manuals_root, args.review_root)
	curate(check=args.check)

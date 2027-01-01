"""Device records of a Stern S.A.M. game, built from tables of what its ROM and its manual say.

The boards are the same in every S.A.M. game, so the connector pins, the transistors and the order of the addresses live here
and in ``shrek_devices``; names, wire colours that a game's ROM prints otherwise, parts and notes come from the game's own
``Game``. Ids carry the address alone: ``switch.matrix-7``, ``switch.dedicated-71``, ``solenoid.14``, ``lamp.31``, ``gi.0``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from shrek_devices import CONTROL_CONNECTION, CONTROL_WIRE, DEDICATED_GROUNDS, DEDICATED_WIRES, LAMP_COLUMN, LAMP_ROW, MATRIX_DRIVE, MATRIX_RETURN, aliases, provenance

CORE = "pinmame.core.46e1a01a0f73"
CATALOG = "pinmame.catalog.46e1a01a0f73"
SAM_REFERENCE = "manual.stern-sam-io-reference.2014"
SWITCH_GROUP, DIP_GROUP = "pinmame.input.switch", "pinmame.input.dip"
SOLENOID_GROUP, LAMP_GROUP, GI_GROUP = "pinmame.output.solenoid", "pinmame.output.lamp", "pinmame.output.gi"


@dataclass(frozen=True)
class Switch:
	label: str
	rom: str
	kind: str
	note: str
	sources: tuple[str, ...]
	part: str = ""
	location: str = "Playfield"
	pulse: bool = False
	roles: tuple[str, ...] = ()
	quantity: int = 1
	closed_at_start: bool = False


@dataclass(frozen=True)
class Dedicated:
	label: str
	rom: str
	kind: str
	availability: str
	note: str
	sources: tuple[str, ...]
	part: str = ""
	location: str = ""
	role: str = ""
	normally_closed: bool = False
	pulse: bool = False
	closed_at_start: bool = False


@dataclass(frozen=True)
class Coil:
	label: str
	kind: str
	rom: str
	supply: str
	note: str
	sources: tuple[str, ...]
	part: str = ""
	quantity: int = 1
	availability: str = "used"
	assembly: str = ""
	role: str = ""
	fires: bool = True
	# False for an output that the Single Coil Test leaves out; the name then comes from the ROM's list of names.
	listed: bool = True


@dataclass(frozen=True)
class Lamp:
	label: str
	rom: str
	sources: tuple[str, ...]
	location: str = "Below the playfield, behind its insert"
	note: str = ""
	part: str = ""
	role: str = ""


@dataclass(frozen=True)
class Game:
	title: str
	driver: str
	manual: str
	rt_switch: str
	rt_coil: str
	rt_lamp: str
	returns: tuple[str, ...]
	switches: dict[int, Switch]
	dedicated: dict[int, Dedicated]
	coils: dict[int, Coil]
	lamps: dict[int, Lamp]
	gi: dict[str, Any]
	game_on_note: str
	aux_note: str
	unused_coils: dict[int, str]
	unused_lamp_note: str
	unused_lamp_sources: tuple[str, ...]
	extended_note: str = ""
	extended_sources: tuple[str, ...] = ()
	supplies: dict[str, dict[str, Any]] = field(default_factory=dict)
	# Finished records of outputs that only this game has, such as the lamps of an auxiliary board.
	extra_outputs: tuple[dict[str, Any], ...] = ()


# D-number -> public address.
DEDICATED_ADDRESS = {**{n: 64 + n for n in range(1, 9)}, **{9: 84, 10: 83, 11: 82, 12: 81, 13: 88, 14: 87, 15: 86, 16: 85}, **{n: n - 24 for n in range(17, 25)}}
# samswitch_r copies each button bit into the contact bit next to it, so the switch test names the contact for both.
BUTTON_SHOWS = {84: 83, 82: 81, 88: 87, 86: 85}


def dedicated_id(number: int) -> str:
	address = DEDICATED_ADDRESS[number]
	return f"switch.dedicated-{address}" if address in range(65, 73) else f"switch.flipper-{address}" if address > 80 else f"switch.service-d{number}"


def matrix_switch(game: Game, number: int) -> dict[str, Any]:
	spec = game.switches.get(number)
	drive, column = divmod(number - 1, 16)
	transistor, drive_wire, drive_pin = MATRIX_DRIVE[drive]
	component, _, return_pin = MATRIX_RETURN[column]
	wire = game.returns[column]
	sources = [game.rt_switch, CORE, SAM_REFERENCE]
	if spec:
		sources += spec.sources
		physical: dict[str, Any] = {"switch_type": spec.kind, "location": spec.location, "notes": (
			f"The ROM's switch test prints \"{spec.rom}\" with the wire colours {drive_wire} / {wire}. {spec.note} "
			"normally_closed is false: the public bit is active-high (pinned PinMAME's samswitch_r complements the matrix word on its way to the CPU's active-low port, and the ROM names the switch while the public bit is 1).")}
		if spec.part:
			physical["part_number"] = spec.part
		if spec.quantity != 1:
			physical["quantity"] = spec.quantity
	else:
		sources.append(game.manual)
		physical = {"switch_type": "unknown", "notes": f"The ROM's switch test prints only its generic name \"SWITCH #{number}\", and neither the manual nor a retained table has a switch here."}
	result: dict[str, Any] = {
		"id": f"switch.matrix-{number}", "label": spec.label if spec else f"Unused matrix switch {number}", "kind": "switch",
		"binding": {"group": SWITCH_GROUP, "device": number}, "aliases": aliases("pinmame.switch", number, str(number)),
		"normally_closed": False, "pulse": bool(spec and spec.pulse), "availability": "used" if spec else "unused", "physical": physical,
		"wiring": {"board": "CPU/Sound board switch matrix", "driver_transistor": transistor, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": wire, "return_connection": return_pin, "return_component": component},
		"provenance": provenance(*sources),
	}
	if spec and spec.roles:
		result["roles"] = list(spec.roles)
	if spec and spec.closed_at_start:
		result["initial_active"] = True
	return result


def dedicated_switch(game: Game, number: int) -> dict[str, Any]:
	spec, address = game.dedicated[number], DEDICATED_ADDRESS[number]
	component, wire, pin = DEDICATED_WIRES[number - 1]
	ground, ground_pin = DEDICATED_GROUNDS[number - 1]
	sources, notes = [CORE, SAM_REFERENCE], []
	if address <= -4 or address > 0:
		shown = BUTTON_SHOWS.get(address, address)
		last = next(other for other, place in DEDICATED_ADDRESS.items() if place == shown)
		sources.append(game.rt_switch)
		notes.append(f"The ROM's switch test prints \"{game.dedicated[last].rom}\" / LAST SW. D-{last} with the wire colours {DEDICATED_WIRES[last - 1][1]} / {DEDICATED_GROUNDS[last - 1][0]} while public {address} is held"
		             + (f": pinned PinMAME's samswitch_r copies this bit into the bit of public {shown} as the CPU reads the dedicated word, so the test never names this one." if shown != address else "."))
	notes.append(spec.note)
	physical: dict[str, Any] = {"switch_type": spec.kind, "notes": " ".join(notes)}
	if spec.part:
		physical["part_number"] = spec.part
	if spec.location:
		physical["location"] = spec.location
	result: dict[str, Any] = {
		"id": dedicated_id(number), "label": spec.label, "kind": "switch",
		"binding": {"group": SWITCH_GROUP, "device": address}, "aliases": aliases("pinmame.switch", address, f"D-{number}"),
		"normally_closed": spec.normally_closed, "pulse": spec.pulse, "availability": spec.availability, "physical": physical,
		"wiring": {"board": "CPU/Sound board dedicated-switch input", "drive_wire": wire, "drive_connection": pin, "return_wire": ground, "return_connection": ground_pin, "return_component": component},
		"provenance": provenance(*sources, *spec.sources),
	}
	if spec.role:
		result["roles"] = [spec.role]
	if spec.closed_at_start:
		result["initial_active"] = True
	return result


def extended_switch(game: Game, address: int) -> dict[str, Any]:
	return {
		"id": f"switch.extended-{address}", "label": f"Unused public address {address}", "kind": "switch", "binding": {"group": SWITCH_GROUP, "device": address}, "aliases": aliases("pinmame.switch", address),
		"availability": "unused", "physical": {"switch_type": "unknown", "notes": game.extended_note}, "provenance": provenance(CORE, *game.extended_sources),
	}


def dip_switch(number: int) -> dict[str, Any]:
	return {
		"id": f"dip.sw1-{number}", "label": f"CPU/Sound board DIP switch {number}", "kind": "dip_switch", "binding": {"group": DIP_GROUP, "device": number}, "aliases": aliases("pinmame.dip", number, f"D-{24 + number}"),
		"availability": "used", "provenance": provenance(SAM_REFERENCE, CORE),
		"physical": {"switch_type": "dip", "location": "CPU/Sound board", "notes": f"Position {number} of the CPU/Sound board's eight-position DIP switch, which the ROM reads as D-{24 + number}. Positions 1 to 5 select the country."},
	}


def inputs(game: Game) -> list[dict[str, Any]]:
	return [
		*(matrix_switch(game, number) for number in range(1, 65)), *(dedicated_switch(game, number) for number in range(1, 25)),
		*(extended_switch(game, address) for address in range(73, 81) if game.extended_note), *(dip_switch(number) for number in range(1, 9)),
	]


def output(group: str, address: int, identifier: str, label: str, kind: str, availability: str, sources: tuple[str, ...], physical: dict[str, Any], manual_address: str | None = None, wiring: dict[str, Any] | None = None, role: str = "") -> dict[str, Any]:
	namespace = {LAMP_GROUP: "pinmame.lamp", GI_GROUP: "pinmame.gi"}.get(group, "pinmame.solenoid")
	result: dict[str, Any] = {"id": identifier, "label": label, "kind": kind, "binding": {"group": group, "device": address}, "aliases": aliases(namespace, address, manual_address), "availability": availability, "physical": physical, "provenance": provenance(*sources)}
	if wiring:
		result["wiring"] = wiring
	if role:
		result["roles"] = [role]
	return result


def coil_output(game: Game, address: int) -> dict[str, Any]:
	board = {"board": "I/O Power Driver board", "driver_transistor": f"Q{address}", "control_wire": CONTROL_WIRE[address - 1], "control_connection": CONTROL_CONNECTION[address - 1]}
	if address in game.unused_coils:
		return output(SOLENOID_GROUP, address, f"solenoid.{address}", f"Unused driver output {address}", "coil", "unused", (game.rt_coil, CORE, SAM_REFERENCE), {"notes": game.unused_coils[address]}, f"Q{address}", board)
	spec = game.coils[address]
	text = f"The ROM's Single Coil Test shows \"{spec.rom}\" / #{address} / {spec.supply} / {CONTROL_WIRE[address - 1]}" + (f" and fires public solenoid {address} when Select is pressed." if spec.fires else ".")
	if not spec.listed:
		text = f"The ROM's list of coil names calls it \"{spec.rom}\"."
	physical: dict[str, Any] = {"quantity": spec.quantity, "notes": f"{text} {spec.note}"}
	if spec.part:
		physical["part_number"] = spec.part
	if spec.assembly:
		physical["assembly_part_number"] = spec.assembly
	return output(SOLENOID_GROUP, address, f"solenoid.{address}", spec.label, spec.kind, spec.availability, (game.rt_coil, CORE, SAM_REFERENCE, *spec.sources), physical, f"Q{address}", {**board, "power_wire": spec.supply, **game.supplies.get(spec.supply, {})}, spec.role)


def solenoid_outputs(game: Game) -> list[dict[str, Any]]:
	unwritten = ("No driver transistor stands behind this address. For a S.A.M. game pinned PinMAME's core_getSol answers 34-36 with the game-on state of 33, but the calls that LibPinMAME publishes leave 34-50 at 0.")
	return [
		*(coil_output(game, address) for address in range(1, 33)),
		output(SOLENOID_GROUP, 33, "solenoid.33", "PinMAME S.A.M. game-on state", "virtual", "used", (CORE,), {"notes": game.game_on_note}),
		*(output(SOLENOID_GROUP, address, f"solenoid.{address}", f"Unused public address {address}", "virtual", "unused", (CORE,), {"notes": unwritten}) for address in range(34, 51)),
		*(output(SOLENOID_GROUP, address, f"solenoid.{address}", f"Unused S.A.M. auxiliary address {address}", "virtual", "unused", (CORE,), {"notes": game.aux_note}) for address in range(51, 67)),
	]


def lamp_output(game: Game, address: int) -> dict[str, Any]:
	row, column = divmod(address - 1, 8)
	_, drive_wire, drive_pin = LAMP_COLUMN[column]
	transistor, return_wire, return_pin = LAMP_ROW[row]
	spec = game.lamps.get(address)
	wiring = {"board": "I/O Power Driver board lamp matrix", "driver_transistor": transistor, "drive_wire": drive_wire, "drive_connection": drive_pin, "return_wire": return_wire, "return_connection": return_pin, "return_component": transistor, "nominal_voltage_v": 18, "voltage_type": "dc"}
	shown = f"The ROM's Single Lamp Test prints \"{spec.rom if spec else f'LAMP #{address}'}\" / LAMP #{address} with the wire colours {drive_wire} / {return_wire}"
	if not spec:
		notes = shown + ", its generic name for an address without a lamp. Neither the manual nor a retained table has a lamp here. " + game.unused_lamp_note
		return output(LAMP_GROUP, address, f"lamp.{address}", f"Unused lamp {address}", "lamp", "unused", (game.rt_lamp, CORE, SAM_REFERENCE, game.manual, *game.unused_lamp_sources), {"notes": notes}, str(address), wiring)
	physical: dict[str, Any] = {"quantity": 1, "location": spec.location, "notes": " ".join(text for text in (shown + " and lights this public address alone.", spec.note) if text)}
	if spec.part:
		physical["part_number"] = spec.part
	return output(LAMP_GROUP, address, f"lamp.{address}", spec.label, "lamp", "used", (game.rt_lamp, CORE, SAM_REFERENCE, *spec.sources), physical, str(address), wiring, spec.role)


def outputs(game: Game) -> list[dict[str, Any]]:
	return [*solenoid_outputs(game), *(lamp_output(game, address) for address in range(1, 81)), *game.extra_outputs,
	        output(GI_GROUP, 0, "gi.0", game.gi["label"], "gi", "used", (CORE, *game.gi["sources"]), {"location": game.gi["location"], "notes": game.gi["notes"]}, "GI-0")]

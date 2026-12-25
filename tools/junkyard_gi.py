"""Name the general-illumination string of Junk Yard's playfield sockets from the wires on five photographed machines.

String 1 is fed by a white-brown and a brown wire, string 2 by a white-orange and an orange one. Thin plain jumpers carry
either on from socket to socket. The retained table's split between the strings is wrong, so only wires count here.
"""
from __future__ import annotations

from typing import Any

FORMAT = "pinmame-junkyard-gi"


def _confirmed(seed: dict[str, Any], readings: list[dict[str, Any]]) -> bool:
	"""Whether one of the machines that show a wire still has its factory wiring."""
	return any(seed["machines"][item["machine"]]["factory"] for item in readings)


def trace(seed: dict[str, Any], name: str, seen: frozenset[str] = frozenset()) -> set[tuple[int, bool]]:
	"""The strings that agreed readings lead to from a socket, each with whether a factory-wired machine shows every step."""
	if name in seen:
		return set()
	readings = [item for item in seed["sockets"][name]["readings"] if item["agreed"]]
	found = set()
	for string in sorted({item["string"] for item in readings if "string" in item}):
		found.add((string, _confirmed(seed, [item for item in readings if item.get("string") == string or item.get("excludes") == 3 - string])))
	for other in sorted({item["jumper_to"] for item in readings if "jumper_to" in item}):
		confirmed = _confirmed(seed, [item for item in readings if item.get("jumper_to") == other])
		found |= {(string, step and confirmed) for string, step in trace(seed, other, seen | {name})}
	return found


def decide(seed: dict[str, Any]) -> dict[str, dict[str, Any]]:
	"""Per socket: the string its wires show, and whether they settle it.

	A reading counts only where two separate readings agree on the wire. The re-used harness of one machine and the wiring of
	a rebuilt one settle nothing alone: each step from the socket to the feed must also be seen on a machine as it left the factory.
	For a feed that machine may instead show a wire that cannot be the other string's.
	"""
	if seed.get("format") != FORMAT:
		raise ValueError("not a Junk Yard general-illumination seed")
	result, used = {}, set()
	for name, socket in seed["sockets"].items():
		if name != f"gi.string-{socket['string']}.emitter.{socket['emitter']}" or name in used:
			raise ValueError(f"{name}: its name does not match its string and number")
		used.add(name)
		for item in socket["readings"]:
			if item["agreed"] and sum(key in item for key in ("string", "jumper_to", "excludes")) != 1:
				raise ValueError(f"{name}: an agreed reading names one feed, one jumper or one string that the wires exclude")
			if item["agreed"] and item.get("excludes") == socket["string"]:
				raise ValueError(f"{name}: its wires exclude string {socket['string']}")
		strings = trace(seed, name)
		if {string for string, _ in strings} - {socket["string"]}:
			raise ValueError(f"{name}: its wires lead to {sorted(strings)}")
		result[name] = {"string": socket["string"], "wire": bool(strings), "settled": any(confirmed for _, confirmed in strings)}
	if used & set(seed["retired_placements"]):
		raise ValueError(f"retired placement numbers are in use: {sorted(used & set(seed['retired_placements']))}")
	return result

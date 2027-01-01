"""The public addresses of the six coils that a contact of their own fires on Data East's System 11 boards.

Before REV.B no PIA line of the CPU board reaches these six drivers, so their wiring gives the coils no public address.
Every record then uses the order of the REV.B board, where the PIA lines do. docs/PLATFORMS.md explains it.
"""
from __future__ import annotations

import hashlib
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar

ROOT = Path(__file__).resolve().parents[1]
Key = TypeVar("Key")

# public address -> driver transistor on the REV.B board
TRANSISTORS = {17: "Q11", 18: "Q9", 19: "Q8", 20: "Q10", 21: "Q12", 22: "Q13"}
# public address -> the PIA line that s11.c publishes there, and the control register that sets the line
LINES = {17: ("PIA 4 CA2", "$3001"), 18: ("PIA 3 CB2", "$2C03"), 19: ("PIA 4 CB2", "$3003"), 20: ("PIA 1 CA2", "$2401"), 21: ("PIA 1 CB2", "$2403"), 22: ("PIA 3 CA2", "$2C01")}


def held_high(register: str) -> str:
	"""What every program but RoboCop's does with the line."""
	return f"the program sets that line high at start-up through {register} and never lets it fall"


def by_public_address(transistors: Mapping[Key, str]) -> dict[int, Key]:
	"""A game's own numbers of the six coils, each with its transistor, keyed by public address."""
	numbers = {transistor: number for number, transistor in transistors.items()}
	return {public: numbers[transistor] for public, transistor in TRANSISTORS.items()}


def pairing_note(public: int, sheet: str, program: str, action: Callable[[str], str] = held_high) -> str:
	"""Why the coil has this address and why the address reads 0. sheet and program name the excerpts that show it."""
	transistor, (line, register) = TRANSISTORS[public], LINES[public]
	return (
		f"The pairing of {transistor} with public {public} is a convention of this project, taken from Data East's later REV.B CPU board. "
		f"On this game's CPU board only the trigger and the enable line reach a gate, no PIA line does (excerpt {sheet}), so its wiring gives the coil no public address. "
		f"**This address always reads 0.** PinMAME publishes {line} here; {action(register)} (excerpt {program}), and INITGAMES11 names no switch for it."
	)


@dataclass(frozen=True)
class Evidence:
	"""The two excerpts that one record cites for its switched coils, and the retained program runs behind the second."""
	machine_id: str
	slug: str
	locator: str
	schematic_sha256: str
	runs_sha256: str
	folder: str
	driver: str
	games: str
	manifest_sha256: str
	output_sha256: str

	@property
	def source_id(self) -> str:
		return f"rom.{self.slug}.cpu-runs-20270101"

	def _excerpt(self, name: str, locator: str, sha256: str) -> dict[str, object]:
		path = Path("evidence/excerpts") / self.machine_id / f"{name}.md"
		if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != sha256:
			raise ValueError(f"{path} does not match its pin")
		return {"id": f"excerpt.{self.slug}.{name}", "locator": locator, "path": path.as_posix(), "sha256": sha256, "method": "manual", "transcribed_by": "curator 2027-01-01", "reviewed": True}

	def schematic_excerpt(self) -> dict[str, object]:
		return self._excerpt("switched-solenoid-schematic", self.locator, self.schematic_sha256)

	def source(self) -> dict[str, object]:
		return {
			"id": self.source_id, "kind": "rom_static_analysis", "uri": f"local:review-artifacts/{self.folder}/cpu-runs-20270101/special-lines.txt", "sha256": self.output_sha256,
			"locator": f"{self.games}: every store to the control registers behind public 17 to 22, in an instrumented run of the CPU program; manifest {self.manifest_sha256}",
			"license": "NOASSERTION", "attribution": "Data East game code; ROM bytes remain external",
			"excerpts": [self._excerpt("rom-cpu-runs", "Which PIA line belongs to which public address, and what the programs write to it", self.runs_sha256)],
		}


SECRET_SERVICE = Evidence(
	"data-east.secret-service.1988", "secret-service", "CPU board sheet 3 of 4, PDF page 38, printed page 33", "8a19e8ff29ea412fcce30e91a6f6203c75270d5ca3fb254dcb4bd224ca3cb820", "b8a48d003f2e266e9ecbea7b3f2719fddf32bb3b622d3c85860908b47013cb48",
	"data-east.secret-service.1988", "ssvc_a26", "ssvc_a26, ssvc_b26 and ssvc_a42", "11a68a08594ea760a8f8b5ce9038c240962f2a05bea1d55ec1028a4b9f7dec1b", "2974bace86a41e8c5c454f49a30aea1c5a9a00a3c3068fc53e0804b03d363349",
)
TORPEDO_ALLEY = Evidence(
	"data-east.torpedo-alley.1988", "torpedo-alley", "CPU board sheet 3 of 4, PDF pages 49 and 50, printed pages 36 and 37", "623ea2023847a7f9f4eab2364f480cc115bfdfac70f6ad2902d93ce49f9625af", "653ec789bfdeb51bc78ba282f3af6878e9586973e469d8ebbb5573a42c2c2f89",
	"data-east.torpedo-alley.1988", "torp_e21", "torp_e21 and torp_a16", "0e8c1f9003a76eaa7bba0f39e54d31d2861bac2e3ea9e841d9597688ac5f5d11", "c2ee2d6d5e32eda41ca1a11136db6b9689bda883bca833aac0b4385a700a174c",
)
PLAYBOY_35TH = Evidence(
	"data-east.playboy-35th-anniversary.1989", "playboy-35th", "CPU board sheet 3 of 4, PDF pages 50 and 51, printed pages 38 and 39", "3ee53fe2e583ea95f50937c5ae16bd4e5c0b52bd417c6f24722a051f62ebe5fb", "cc644a6e0c00c78d97f1c329fa128bd15eb1e75b29fc692c7497f41e417058b5",
	"data-east.playboy-35th-anniversary.1989", "play_a24", "play_a24", "46120d82c497816a528e2841c1d2d454200be0e3a714e42b3fbe2b26bfd2f6ce", "0a5cdcdcc8747507f0ff099e5beca8e28992a188adb9b8a4395e8e3ef8d32db4",
)
PHANTOM = Evidence(
	"data-east.phantom-of-the-opera.1990", "phantom", "CPU board sheet 3 of 4, PDF page 54, printed page 49", "46f5b1d17a384d7dca8a6df40c310c1fe5a6ad9dbba86deb0fc5a4f3bf4a9504", "63acb7323745621048fc37dc955c60c58988b6a35f9eeb2dc3475dcbd1edf3b1",
	"phantom-of-the-opera-1990", "poto_a32", "poto_a29 and poto_a32", "373a1c59c76bea6af272201d7052be5f536d2e1ddf3a66004a609fe67306f014", "37c8d15abd9163be4ac011dc633240fa33c8545c18d187f60493f251326e7a1f",
)
EVIDENCE = (SECRET_SERVICE, TORPEDO_ALLEY, PLAYBOY_35TH, PHANTOM)

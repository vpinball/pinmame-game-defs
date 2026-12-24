#!/usr/bin/env python3
"""Build the spatial audit report for Bally Kiss (1979) from its author-ready definition.

Writes ``reports/spatial/bally/kiss-1979.json`` and ``.md``. The placement counts, the resolved addresses, the
controlled not-applicable records and the photograph figures follow from the definition and the photo register;
the evidence decisions are prose. ``--check`` refuses drift and never writes.

    python tools/kiss_spatial_report.py (--check | --regenerate)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]

import bally_board_register as register  # noqa: E402
from centaur_spatial_report import HEIGHT, WIDTH, grouped  # noqa: E402

DEFINITION = ROOT / "machines" / "author-ready" / "bally" / "kiss-1979.json"
REPORT_JSON = ROOT / "reports" / "spatial" / "bally" / "kiss-1979.json"
REPORT_MD = ROOT / "reports" / "spatial" / "bally" / "kiss-1979.md"
REGISTER_SEED = "tools/seeds/bally/kiss-1979-photo-register.json"

VPX_SHA256 = "c46c74d640d95672acc02a70e5c2675493f9ce522f53d2f77f919f6beec32b5e"
EXTRACTION = {
	"fail_closed": True,
	"file_count": 2605,
	"manifest_algorithm": "Canonical JSON containing format/version and every extracted file as sorted relative POSIX path, byte size, and SHA-256.",
	"manifest_sha256": "50488710d4777ca101649652ea380241d3dd890be2735ff976281764e1e54ba7",
	"source_ref": "vpx-table.kiss-2-0-0",
	"total_bytes": 313060497,
	"vpxtool_version": "vpxtool git:v0.33.3",
}
SOURCE_HASHES = {
	"as_2518_43_schematic_pdf": "c5b151bfc2d2672fce7b405519bda07051bd54e115e9484f39fe05159d47bc23",
	"embedded_script": "245b996baedb9e0ebb9fb6f986c17feb0d5ede66e214896b08621205d37015bb",
	"ipdb_page_text": "8f70f7e6876c0190bbda0675dc35877cb289d5c6de066b6489f842bdbc50b3ad",
	"lamp_chart_page_text": "6b1560451d9c43668c23854fbf40f8b5e4567dda63231e5fa7c866e1e89c7fc7",
	"manual": "b9f7b1dfbc76267bce3e14544f9f576b07a08b9909acc13913f3e906464292d1",
	"vpx": VPX_SHA256,
}
PROJECTIONS = [
	"Solenoid 14, Drop Target Reset: the reset coil is mounted beneath the four-target bank rather than on the playfield surface, so it is "
	"projected onto the mean of the four drop target positions. This is a projection onto the mechanism the coil drives, not a centroid of "
	"unrelated devices, and it does not land on top of another placed device.",
	"Solenoid 7, Outhole Kicker, and switch 8: the middle of the outhole's ball cut-out, measured on photographs of two boards. The coil and "
	"the switch are both under that hole.",
	"Solenoids 12 and 13, the slingshot coils: the opening behind the rubber through which each kicker arm works, measured on photographs of "
	"two boards.",
	"Solenoids 46 and 48, the flipper coils: the bushing hole of the flipper each one turns, measured on photographs of two boards.",
]
EXCLUDED = [
	"swNa, swNp and swNo render primitives stacked on the primary swN target object; a single physical target is modelled as a trigger or hit "
	"target plus several decorative primitives at the same point, and only the primary object is a contact",
	"bumpersmalllight1-4 and bumperbiglight1-4, helpers that draw the light of the four bumpers. The script drives them from lamps 26 and 42; "
	"those lamps are placed at the bumpers themselves, and the helpers' timer_interval values are not lamp numbers",
	"l26 and l42, placeholders in the apron whose brightness the script copies to the bumpers; every other lNN object marks a real lamp",
	"BallRelease and Drain, the kickers between which the script moves the ball: BallRelease stands in the shooter lane and Drain in front of "
	"the outhole's cut-out",
	"LEDnnn objects, which are the seven-segment display digits rendered as lights",
]
REVIEWED = [
	"manual PDF page 5, rendered: the installation steps with the three tilt switches",
	"manual PDF page 22, rendered: solenoid and switch identification tables",
	"manual PDF page 36, rendered: AS-2518-43 assembly drawing and component parts list",
	"manual PDF pages 40, 42 and 53, rendered: general illumination, cabinet wiring, transformer and solenoid driver connectors",
	"manual PDF page 51, rendered: A5 lamp driver schematic W-1182-14",
	"manual PDF page 52, rendered: plug-connector harness sheet, A5 J1/J2/J3 pin functions and the A1 insert block",
	"Centaur manual PDF page 51, rendered: AS-2518-43 auxiliary lamp driver schematic W-1207-11",
	"photographs of the stripped original board from above and below, its wired underside, the reproduction board, that board's rebuilt "
	"underside and the back box light board",
]
DECISIONS = """- The Bally game #1152-E manual is the physical inventory, wiring and connector-function authority; the ROM's own solenoid self test captured by the pinned LibPinMAME harness owns the printed-to-public solenoid mapping; pinned PinMAME owns controller topology; the retained table supplies geometry; and photographs of real boards confirm that geometry or replace it.
- The retained table runs `kisse`, a seven-digit conversion that PinMAME models with `lampCol = 0`. It therefore has no auxiliary lamp bindings at all, which is why the twelve A9 circuits are identified from the board schematic and the lamp chart rather than from the table.
- The lamp chain is derived rather than read off one page. `public = 16*k + lampadr + 1` follows from `by35_lampStrobe`; decoder output to SCR is AS-2518-23 board wiring and therefore game-independent; and Kiss's own schematic and plug-connector sheet supply the connector endpoint and the function printed against it.
- An SCR does not reach exactly one connector pin. The board fans several out to more than one branch and each game's harness plugs a different one, so endpoints are read from Kiss's own schematic. An earlier pass reused another machine's single-endpoint list, lost eight lamps, and had to be corrected.
- The 60 main board addresses and the 16 that the auxiliary board can select split into 53 that light the playfield, 18 that light only the back box, including the twelve auxiliary circuits, 1 unused and 4 unpopulated. The retained table models exactly 53 lamp objects - the independent check that the derivation is right. The addresses 69-79, 85-95, 101-111 and 117-127 repeat the first four auxiliary selectors on the board and are never strobed, so they are `unused`.
- A5J2 is marked TO BACKBOX, but Table B on the connector sheet routes seven of its pins through the panel-to-back-cab plug to playfield inserts. Those seven are placed at the insert. They have no second bulb behind the back glass: photographs of the light board account for all of its 52 sockets, 24 on the general illumination strings, 17 in the letters and 11 on the six caption circuits.
- Lamps 26 and 42 light two bumpers each, as their printed names say, so each has a bulb at both bumpers' centres.
- The twelve auxiliary circuits are the K-I-S-S backglass letter animation and are likewise `cabinet_or_service`. Their board wiring is primary; the function printed against each A9J2 pin is from the Bally Kiss lamp chart, a secondary source disclosed in every affected device note.
- `Q3` is marked N/U on all four MC14555B halves, so latched address 3 - public 68, 84, 100 and 116 - reaches no bulb. The retained runtime trace corroborates it: those four latch on early and never change again while the twelve fitted circuits switch throughout a game.
- Only A5J2-16 is marked N/U, so public 14 alone drives nothing. Public 43's SCR Q40 also reaches A5J3-22, "Same Player Shoots Again", on the block marked TO PLAYFIELD, so it is a real lamp.
- The playfield's general illumination string has 25 bulbs, counted on the stripped underside and measured on photographs.
- Of the three contacts on the tilt address only the panel tilt is on the playfield, and switch 7 is placed there. Each slingshot switch is placed at both of its leaf switches.
- Both flipper buttons are on public 82 and 84 and take `cabinet_or_service`; 45 and 47 double 46 and 48 and are `virtual`.
- The displays are backbox hardware and take controlled `not_applicable` records with both PinMAME core and manual provenance."""


def build(definition: dict) -> dict:
	items = definition["inputs"] + definition["outputs"]
	unplaced = [item["id"] for item in items if (item.get("spatial") or {}).get("status") not in ("validated", "not_applicable")]
	if unplaced or definition["coverage"]["status"] != "author_ready":
		raise SystemExit(f"Kiss is not fully placed: {unplaced}")

	def placed(collection: str) -> list[dict]:
		return [item for item in definition[collection] if item["spatial"]["status"] == "validated"]

	return {
		"coordinate_convention": {
			"source_bounds": {"bottom": HEIGHT, "left": 0.0, "right": WIDTH, "top": 0.0},
			"space": "playfield",
			"x": f"x/{WIDTH}; 0=left, 1=right",
			"y": f"y/{HEIGHT}; 0=rear/backglass, 1=apron/player",
		},
		"excluded_object_classes": EXCLUDED,
		"extraction": EXTRACTION,
		"format": "pinmame-spatial-audit",
		"machine_id": "bally.kiss.1979",
		"not_applicable_inputs": grouped(definition, "inputs"),
		"not_applicable_outputs": grouped(definition, "outputs"),
		"photo_register": register.report(definition, register.load("kiss-1979")),
		"placement_count": sum(len(item["spatial"].get("placements", [])) for item in items),
		"projections": PROJECTIONS,
		"resolved_input_addresses": sorted(item["binding"]["device"] for item in placed("inputs")),
		"resolved_output_bindings": sorted(f"{item['binding']['group']}:{item['binding']['device']}" for item in placed("outputs")),
		"source_hashes": SOURCE_HASHES,
		"status": "validated and promoted to machines/author-ready/bally/kiss-1979.json",
		"unresolved": [],
		"version": 1,
		"visual_review_cache": REVIEWED,
	}


def markdown(report: dict) -> str:
	return "\n".join([
		"# Kiss (Bally, 1979) spatial review",
		"",
		"Status: validated and promoted to `machines/author-ready/bally/kiss-1979.json`.",
		"",
		f"The matching source is the retained known-working `Kiss (Bally 1979) v2.0.0.vpx` at SHA-256 `{VPX_SHA256}`. A fresh "
		f"`{EXTRACTION['vpxtool_version']}` extraction produced {EXTRACTION['file_count']} files totalling {EXTRACTION['total_bytes']} bytes, manifest "
		f"SHA-256 `{EXTRACTION['manifest_sha256']}`. `vpxtool` established exact playfield bounds `left=0 top=0 right={WIDTH} bottom={HEIGHT}`, and every "
		f"canonical coordinate is x/{WIDTH} and y/{HEIGHT} rounded to at most six fractional places. {report['placement_count']} placements are recorded.",
		"",
		"## Evidence decisions",
		"",
		DECISIONS,
		"",
		"## Explicit projections",
		"",
		*(f"- {text}" for text in PROJECTIONS),
		"",
		*register.report_lines(report["photo_register"], REGISTER_SEED),
		"## Excluded table objects",
		"",
		*(f"- {text}" for text in EXCLUDED),
		"",
		"## Unresolved",
		"",
		"None. Every enumerated address is either placed, or carries a controlled not-applicable record whose reason the evidence supports.",
		"",
	])


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument("--check", action="store_true")
	mode.add_argument("--regenerate", action="store_true")
	args = parser.parse_args()
	report = build(json.loads(DEFINITION.read_text(encoding="utf-8")))
	texts = {REPORT_JSON: json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n", REPORT_MD: markdown(report)}
	if args.check:
		stale = [path.relative_to(ROOT).as_posix() for path, text in texts.items() if not path.is_file() or path.read_text(encoding="utf-8") != text]
		if stale:
			print("spatial report drift: " + ", ".join(stale), file=sys.stderr)
			return 1
		print("Kiss spatial report matches the definition.")
		return 0
	for path, text in texts.items():
		path.write_bytes(text.encode("utf-8"))
		print(f"wrote {path.relative_to(ROOT).as_posix()}")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

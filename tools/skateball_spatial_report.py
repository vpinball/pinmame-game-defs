#!/usr/bin/env python3
"""Reproduce Skateball's spatial audit reports from the definition and its seeds.

The checked-in inputs are sufficient; verification of the retained VPX extraction
is a separate gate. Refuse to describe a definition that has drifted from the
seeds, so report hashes and the lists of positions cannot silently go stale.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import bally_board_register as register  # noqa: E402
import photo_camera_stability  # noqa: E402
import photo_cameras  # noqa: E402
from pinmame_game_defs.jsonio import canonical_bytes, file_sha256  # noqa: E402

DEFINITION = ROOT / "machines/author-ready/bally/skateball-1980.json"
SEED = ROOT / "tools/seeds/bally/skateball-1980-spatial.json"
REPORT = ROOT / "reports/spatial/bally/skateball-1980.json"
MARKDOWN = ROOT / "reports/spatial/bally/skateball-1980.md"
MACHINE_ID = "bally.skateball.1980"
GAME = "skateball-1980"
REGISTER_SEED = "tools/seeds/bally/skateball-1980-photo-register.json"
CAMERA_SEED = "tools/seeds/bally/skateball-1980-cameras.json"
REGISTER_PATH, CAMERA_PATH = ROOT / REGISTER_SEED, ROOT / CAMERA_SEED
SECOND_READS_MANIFEST = "bfee58dbce4c4ab86a4df45c96435cc8c470901eaf7563f028bc43daf42f9a31"


def cameras(definition: dict) -> dict:
    """Solve the cameras of the raised parts against the definition's own coordinates."""
    seed, scan = json.loads(CAMERA_PATH.read_text(encoding="utf-8")), register.load(GAME)["pages"]["table-playfield"]
    ground = {name: (read["pixel"][0] / scan["image"]["width"], read["pixel"][1] / scan["image"]["height"]) for name, read in scan["reads"].items()}
    recorded = register.placements(definition)
    result = photo_cameras.evaluate(seed, {**ground, **recorded})
    photo_cameras.check_placements(seed, result, recorded)
    # The caps only check the cameras. The spinner rests on them, so it also has to stay in place under other lenses and reads.
    placed = {name: part for name, part in seed["parts"].items() if "placement" in part}
    result["stability"] = photo_camera_stability.evaluate({**seed, "parts": placed}, {**ground, **recorded})
    for name, item in result["stability"].items():
        if max(item["worst"], item["mixed"]) > seed["limit"]:
            raise ValueError(f"{name}: other lenses and reads put it up to {item['worst']} from its place")
    # The same test on the two photographs that show the plate best, with the reads off by one pixel, says why the third is needed.
    plate = {**placed["spinner-plate"], "reads": {key: placed["spinner-plate"]["reads"][key] for key in ("original-a-top", "original-b-rear")}}
    photos = {key: {**photo, "second_reads": photo["reads"]} for key, photo in seed["photos"].items()}
    result["stability_on_two_photographs"] = photo_camera_stability.evaluate({**seed, "photos": photos, "parts": {"spinner-plate": plate}}, {**ground, **recorded})
    return result


def build_report(definition: dict, seed: dict, definition_hash: str, seed_hash: str) -> tuple[dict, str]:
    if definition["machine"]["id"] != MACHINE_ID or seed["machine_id"] != MACHINE_ID:
        raise ValueError("Unexpected machine identity")
    if definition["coverage"]["status"] != "author_ready" or definition["coverage"]["missing"]:
        raise ValueError("The audit is for an author-ready machine")
    devices = {}
    for group in ("inputs", "outputs"):
        for device in definition[group]:
            binding = device["binding"]
            family = {"pinmame.input.switch": "switch", "pinmame.output.solenoid": "solenoid",
                      "pinmame.output.lamp": "lamp"}.get(binding["group"])
            if family:
                devices[f"{family}:{binding['device']}"] = device
    if definition["machine"].get("playfield") != seed["playfield"]:
        raise ValueError("Definition playfield extent differs from seed")
    board, raised = register.report(definition, register.load(GAME)), cameras(definition)
    confirmed = {*board["confirmed_table_positions"], *(part["object"] for part in raised["parts"].values() if "object" in part)}
    replaced = []
    for key, spatial in seed["device_spatial"].items():
        if key not in devices:
            raise ValueError(f"Definition lacks a device of the seed: {key}")
        points = {point["id"]: point for point in devices[key].get("spatial", {}).get("placements", [])}
        for point in spatial["placements"]:
            here = points.get(point["id"])
            if here is None:
                raise ValueError(f"Definition spatial data differs from seed: {point['id']}")
            if point["id"] in board["measured_positions"]:
                replaced.append(point["id"])
            elif point["id"] not in confirmed or (here["x"], here["y"]) != (point["x"], point["y"]):
                raise ValueError(f"Definition spatial data differs from seed: {point['id']}")
    sources = {source["id"]: source for source in definition["sources"]}
    for source in seed.get("sources", []):
        if sources.get(source["id"]) != source:
            raise ValueError(f"Definition source differs from seed: {source['id']}")

    status_counts: Counter[str] = Counter()
    na_counts: Counter[str] = Counter()
    unplaced = []
    unvalidated = []
    for collection in ("inputs", "outputs", "displays"):
        for device in definition[collection]:
            spatial = device.get("spatial")
            if spatial is None:
                if device.get("availability") == "used":
                    unplaced.append({"id": device["id"], "label": device["label"], "binding": device.get("binding")})
                continue
            if spatial["status"] == "not_applicable":
                na_counts[spatial["reason"]] += 1
                continue
            for placement in spatial["placements"]:
                status = placement["provenance"]["status"]
                status_counts[status] += 1
                if status != "validated":
                    unvalidated.append(placement["id"])
    if unplaced or unvalidated:
        raise ValueError(f"Not every used device has a validated place: {unplaced} {unvalidated}")
    classes: dict[str, list[str]] = {}
    for key, derivation in seed["derivations"].items():
        classes.setdefault(derivation["method"], []).append(key)
    report = {
        "format": "pinmame-spatial-audit", "version": 1, "machine_id": MACHINE_ID,
        "coordinate_convention": {"space": "playfield", "x": "0=left, 1=right in player view",
                                  "y": "0=rear/backglass end, 1=front/apron end"},
        "coverage": definition["coverage"], "definition_sha256": definition_hash,
        "transformation": seed["transformation"],
        "source_hashes": {"vpx_table_sha256": seed["source_vpx_sha256"],
                          "vpx_script_sha256": seed["source_script_sha256"],
                          "extraction_manifest_sha256": seed["extraction_manifest_sha256"],
                          "spatial_seed_sha256": seed_hash,
                          "manual_sha256": "0758b23c3d33b28c06be006ba768151075b0f31ae9cddad6739e6c5ab7513a1a",
                          "schematic_sha256": "1a16295a490fb6b3b00c9a88e829dbe9ee0aa3577c3b050dd0159406e241c91c",
                          "photographs": {source["id"]: source["sha256"] for source in definition["sources"] if source["id"].startswith(("photo.", "human-review.skateball."))},
                          "photo_register_seed_sha256": file_sha256(REGISTER_PATH), "camera_seed_sha256": file_sha256(CAMERA_PATH),
                          "spinner_reads_manifest_sha256": SECOND_READS_MANIFEST},
        "extraction": {"file_count": seed["extraction_file_count"], "total_bytes": seed["extraction_total_bytes"],
                       "vpxtool": "vpxtool git:v0.33.3", "bounds": seed["bounds"],
                       "external_path": "vpx-sources/bally/skateball-1980/extracted-vpxtool"},
        "placement_status_counts": dict(sorted(status_counts.items())),
        "not_applicable_counts": dict(sorted(na_counts.items())),
        "projection_classes": {key: sorted(values) for key, values in sorted(classes.items())},
        "lamp_bulb_audit": seed["lamp_bulb_audit"],
        "supplemental_vpw_audit": seed["supplemental_vpw_audit"],
        "lane_orientation": seed["lane_orientation"],
        "photo_register": board, "raised_parts": raised, "replaced_table_positions": sorted(replaced),
        "unplaced_physical_devices": unplaced, "unvalidated_placements": unvalidated,
        "promotion_decision": "Promoted: photographs of real boards confirm or give every placement, and no used playfield device is unplaced.",
    }
    lines = [
        "# Skateball (Bally 1980) spatial audit", "",
        "Coverage: **author ready**. " + report["promotion_decision"], "",
        f"The retained VPX table SHA-256 is `{seed['source_vpx_sha256']}`; script `{seed['source_script_sha256']}`; extraction manifest `{seed['extraction_manifest_sha256']}` ({seed['extraction_file_count']} files, {seed['extraction_total_bytes']} bytes). The machine definition is `{definition_hash}` and spatial seed `{seed_hash}`.", "",
        seed["transformation"], "",
        f"The seed holds {len(seed['objects'])} raw object anchors with their file hashes and drag points where applicable, and every derivation of a table position. There are {sum(status_counts.values())} placements: " + ", ".join(f"{v} {k}" for k, v in sorted(status_counts.items())) + ". Every used device on the playfield has one.", "",
        *register.report_lines(board, REGISTER_SEED),
        "## The spinner, above the board", "",
        f"`{CAMERA_SEED}` solves the cameras of three photographs of two original boards from flat inserts and lane slots. The caps of the three bumpers, which also stand above the board, are the check: they land "
        + ", ".join(f"{raised['parts'][name]['offset']}" for name in ("cap-left", "cap-right", "cap-bottom")) + f" from the bumpers. The middle of the spinner's plate lands at ({raised['parts']['spinner-plate']['x']}, {raised['parts']['spinner-plate']['y']}), {raised['parts']['spinner-plate']['height']} table units above the wood and {raised['parts']['spinner-plate']['offset']} from the table's Spinner object, whose place is kept.", "",
        f"Two photographs alone would not hold it: with the lenses named below and the reads off by one pixel they put the plate up to {raised['stability_on_two_photographs']['spinner-plate']['worst']} from the object, over the limit of {raised['limit']}. So it was read on the third photograph too, and by a second reader on all three. With focal lengths up to 5 per cent shorter and longer, with and without distortion, and all reads off by the largest difference between the two readers, {raised['stability']['spinner-plate']['read_error_pixels']} pixels, in the worst directions, it stays within {raised['stability']['spinner-plate']['worst']}; over every mixture of the two readers' reads within {raised['stability']['spinner-plate']['mixed']}.", "",
        "## Decisions", "",
        "- **Replaced table positions**: " + ", ".join(f"`{name}`" for name in sorted(replaced)) + ". The table has only the middle of a wall there. The three contacts of switch 17 at the drop-target banks stand in the stubs of the slots; the slingshot switches and kicker arms in their own slots and holes.",
        "- **Drop targets and bank resets**: the plates divide a bank's slot evenly. The register reads the two ends of each slot on the playfield picture and on both sides of the reproduction board and works out the middle of each plate; the feet of standing targets on two photographs from above agree. Each reset coil is under its bank and is placed at the bank's middle target.",
        "- **Coils**: bumper and saucer coils are placed at the bumper and the saucer's hole, the slingshot coils at the slot of the kicker's arm, the outhole kicker at the outhole, each flipper at the bushing of its shaft.",
        "- **Lower flippers**: the ends of their shafts stand above the wood in the collars of the cranks, so an oblique view moves them. Those of original board A lie 0.013 and 0.017 from the bushings and are used; those of board B lie 0.022 and 0.024 away and are not.",
        "- **Rear lanes**: " + seed["lane_orientation"]["basis"] + ". " + seed["lane_orientation"]["placement_decision"] + ".",
        "- **Lamps**: each controlled playfield lamp is one socket under its insert, measured on the drawn opening of the insert and on the boards. The schematic (SHA-256 `1a16295a490fb6b3b00c9a88e829dbe9ee0aa3577c3b050dd0159406e241c91c`) PDF 10 names the left, bottom and right thumper lamps; the retained table script swaps left and right for 25 and 57.",
        f"- **General illumination**: 29 sockets belong to no lamp circuit. The census of the register names what fills each of the {len(register.load(GAME)['open_holes'])} openings of the playfield picture. The table shows {seed['lamp_bulb_audit']['show_bulb_mesh_true']} lights with a bulb mesh, all of its general illumination, and no measured position comes from them.",
        f"- The VPW 1.0 recreation (table SHA-256 `{seed['supplemental_vpw_audit']['table_sha256']}`) is based on a mod of the same table and is not used for any position.", "",
        "## Derivation of the table positions", "",
        *[f"- `{kind}`: {', '.join(f'`{key}`' for key in sorted(keys))}." for kind, keys in sorted(classes.items())], "",
        "Retained evidence: `manuals/by-machine/bally.skateball.1980/` for the originals, rendered pages, OCR and the photographs in `pinside/`; `vpx-sources/bally/skateball-1980/` for the table and its extraction; `review-artifacts/skateball-1980/photo-reads/` for the complete readings of the photographs with the readers' instructions, and `photo-reads-second/` beside it for the two later readings of the spinner's plate.", "",
    ]
    return report, "\n".join(lines)


def artifacts() -> dict[Path, bytes]:
    definition_bytes = DEFINITION.read_bytes()
    definition = json.loads(definition_bytes)
    seed = json.loads(SEED.read_text(encoding="utf-8"))
    if definition_bytes != canonical_bytes(definition):
        raise ValueError("Definition is not canonical")
    report, markdown = build_report(definition, seed, file_sha256(DEFINITION), file_sha256(SEED))
    return {REPORT: canonical_bytes(report), MARKDOWN: markdown.encode("utf-8")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--regenerate", action="store_true")
    args = parser.parse_args()
    try:
        generated = artifacts()
        if args.check:
            drift = [str(path.relative_to(ROOT)) for path, content in generated.items()
                     if not path.exists() or path.read_bytes() != content]
            if drift:
                raise ValueError("Spatial report drift: " + ", ".join(drift))
        else:
            for path, content in generated.items():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
        print("Skateball spatial reports match" if args.check else "Regenerated Skateball spatial reports")
        return 0
    except (KeyError, ValueError, OSError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Reproduce the reviewed TX-Sector definition, its note and its spatial report.

The seed holds the reviewed facts; tx_sector_spatial.py adds the placements from
the pinned register and cameras. External sources are optional for ordinary
regeneration; when configured, they must match their pinned hashes and complete
extraction manifests before any write.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, load_json
from pinmame_game_defs.validation import validate_against_schema, validate_machine
from build_external_evidence_manifest import check_manifest
import tx_sector_spatial as spatial

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.tx-sector.1988"
SEED = ROOT / "tools/seeds/gottlieb/tx-sector-1988.json"
NOTE_SEED = ROOT / "tools/seeds/gottlieb/tx-sector-1988.md"
PARTIAL = ROOT / "machines/partial/gottlieb/tx-sector-1988.json"
READY = ROOT / "machines/author-ready/gottlieb/tx-sector-1988.json"
NOTE = ROOT / "knowledge/gottlieb/tx-sector-1988.md"
AUDIT = ROOT / "reports/spatial/gottlieb/tx-sector-1988.json"
AUDIT_MD = ROOT / "reports/spatial/gottlieb/tx-sector-1988.md"

# environment variable of the root, path below it, SHA-256, whether that is a folder's manifest
RETAINED = (
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/TX-Sector (Gottlieb 1988).vpx", "a4845b1595f55293fdf5b6f0a4c825b504ea4ba9c541d1e37786847a19b4ec88", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/full-extraction-vpxtool", "3babb92928e512b7fc549888d5025b395d9ac98b7d720924d97800a96c59906d", True),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/vpm-libraries/core.vbs", "a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/vpm-libraries/sys80.vbs", "5e14a206222039389c220aac40bf410e35fd7c730786bb6686d1b8ab6494de8c", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/vpm-libraries/VPMKeys.vbs", "563f599c5d5adf22ac0f9ba8cf2ffe90491fe868b72233f7e7b4960b81e8f4c1", False),
    ("PINMAME_MANUALS_ROOT", "by-machine/gottlieb.tx-sector.1988/gottlieb-tx-sector-fichier-pdf.pdf", "7b9d03dc3105d758b3603a14ef942f2219007ef1de0796bde8ae21a5ebbf6ec5", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80games.c", "153659b7e44bd4c8a2d05aeb430be8936f5b3a6c43bc2b8de0de6b85c542e610", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80.c", "9e1669e2ef720aef53e6204a3639196b1fc912c583849e51fb12a3e6efc4dfad", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/core.c", "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/core.h", "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80.h", "38d6750443a340bf19613310169a5dfed0e2be4aa625d41f2fb9ea7d92b77482", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80s.c", "a82ae6a67d9b05f6f9e92505a304f43e517a308b22d3998f617fd6d0473dfa63", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/vpintf.c", "c62312cad37fdc228819058b086c94ca4beec056bdfb4f08f826ee89022fbd37", False),
    ("PINMAME_WORKING_ROOT", "builds/pinmame-46e1a01a/Release/pinmame64.dll", "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/harness", "2e9e70a39fdcaf267863fd220a4e53ea53fe0b236915ee940b06a150fd219f48", True),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/runtime-observations.json", "1c0d0b1907777c93e5eae8ab351175265dfd510544a0be8b41095d46c8e46f08", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/derivations/inventory/controller-rom-audit.json", "06ec17915aac242f719fe5f4aa3a040dd431ec01d644d8917d5d53c7f2b99e16", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/parent-browser/ipdb-machine-2699.html", "cfc243157998081a8cb11d232836dd31eb79cf8e6b595e2a4b8fddb3061f983b", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/parent-browser/pinside-machine.html", "0b26125586d9d63c5b4ed602638f3b3607f9b37c32147db655d319472fcf52d4", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/parent-browser/pinside-2850224-playfield.jpg", "508c185568fe66a5653be77254a00dc124c02c63101e454cba0e1d233deaeb4f", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/parent-browser/pinside-2850228-upper-playfield.jpg", "c58e11af32b839e95d309f157bebe55d43bd20d954770edf96fcf210f6d554ab", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/newer-sg1bson-1-1/TX-Sector (Gottlieb 1988) SG1bsoN Mod V1.1.vpx", "eaab51777892f9a6f79905a840934b775390d01e98bc3469408cff125bcbbad5", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/newer-sg1bson-1-1/acquisition.json", "f721ef9f258e3a94e4c089d9ca768cdee2ee6651a054027b7a6b0f99daeb8546", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/newer-sg1bson-1-1/vpu-source-page.html", "e169e97d70fe856a678152ccff6e22fd4e5a5c27460fbb701982b653c7b30144", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/session-20261029/derivations/photo/inputs/photo-manifest.json", "693e8634288ab107ddc99040a3c33c98d4fcdb3f69a07ab06d47a364ae4530d8", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/tx-sector-1988/newer-sg1bson-1-1/full-extraction-vpxtool", "5633fc402f19af7331ee8d293d2316547b45885420f6ec2a2dca56055b72bbda", True),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.tx-sector.1988/sound-dip-scan-20261225", "1237829fefc6584b667528542ebac89e2c66d9518ed54b5fa3ac4dd00c9f8956", True),
)


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_excerpts(definition: dict) -> None:
    for source in definition["sources"]:
        for excerpt in source.get("excerpts", []):
            for key, hash_key in (("path", "sha256"), ("image", "image_sha256")):
                if key not in excerpt:
                    continue
                path = ROOT / excerpt[key]
                if not path.is_file() or digest(path) != excerpt[hash_key]:
                    raise ValueError(f"Missing or changed excerpt: {path}")
                if key == "path" and b"tokens truncated" in path.read_bytes():
                    raise ValueError(f"Truncated source excerpt: {path}")


def configured_root(name: str) -> Path | None:
    return Path(os.environ[name]) if os.environ.get(name) else None


def verify_external(retained: tuple[tuple[str, str, str, bool], ...] = RETAINED) -> None:
    for environment, relative_path, expected, is_folder in retained:
        root = configured_root(environment)
        if root is None:
            continue
        path = root / relative_path
        if is_folder:
            actual = check_manifest(path, "txsector")
        else:
            if not path.is_file():
                raise ValueError(f"Missing retained artifact: {path}")
            actual = digest(path)
        if actual != expected:
            raise ValueError(f"Changed retained artifact: {path}")


def build() -> dict:
    definition = load_json(SEED)
    if definition["machine"]["id"] != MACHINE_ID:
        raise ValueError("Wrong machine seed")
    verify_excerpts(definition)
    spatial.apply(definition, ROOT)
    errors = validate_against_schema(definition, ROOT / "schemas/machine.schema.json", str(SEED)) + validate_machine(definition, ROOT)
    if errors:
        raise ValueError("Invalid reviewed seed: " + "; ".join(errors))
    expected = {
        "pinmame.input.switch": set(range(-8, 0)) | {10 * s + r for s in range(8) for r in range(8)} | set(range(111, 119)),
        "pinmame.input.dip": set(range(1, 43)),
        "pinmame.output.solenoid": set(range(1, 12)) | set(range(45, 49)),
        "pinmame.output.lamp": set(range(64)),
        "pinmame.output.gi": {0},
    }
    for group, addresses in expected.items():
        actual = {d["binding"]["device"] for d in definition["inputs"] + definition["outputs"] if d["binding"]["group"] == group}
        if actual != addresses:
            raise ValueError(f"Incomplete controller address inventory: {group}")
    return definition


def artifacts() -> dict[Path, bytes]:
    definition = build()
    report = spatial.report(definition, ROOT)
    return {READY: canonical_bytes(definition), NOTE: NOTE_SEED.read_bytes(), AUDIT: canonical_bytes(report), AUDIT_MD: spatial.report_markdown(report).encode("utf-8")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--regenerate", action="store_true")
    args = parser.parse_args()
    if args.check == args.regenerate:
        parser.error("choose --check or --regenerate")
    if PARTIAL.exists():
        raise ValueError("A partial record of the same machine is left over")
    verify_external()
    spatial.verify_external(ROOT, configured_root)
    for path, data in artifacts().items():
        if args.regenerate:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        elif not path.is_file() or path.read_bytes() != data:
            raise ValueError(f"Curator drift: {path}")
    print("TX-Sector: checked" if args.check else "TX-Sector: regenerated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

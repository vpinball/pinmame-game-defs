"""Reproduce the reviewed Genesis definition, its note and its spatial report.

The seed holds the reviewed facts; genesis_spatial.py adds the placements from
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
import genesis_spatial as spatial

ROOT = Path(__file__).resolve().parents[1]
MACHINE_ID = "gottlieb.genesis.1986"
SEED = ROOT / "tools/seeds/gottlieb/genesis-1986.json"
NOTE_SEED = ROOT / "tools/seeds/gottlieb/genesis-1986.md"
PARTIAL = ROOT / "machines/partial/gottlieb/genesis-1986.json"
READY = ROOT / "machines/author-ready/gottlieb/genesis-1986.json"
NOTE = ROOT / "knowledge/gottlieb/genesis-1986.md"
AUDIT = ROOT / "reports/spatial/gottlieb/genesis-1986.json"
AUDIT_MD = ROOT / "reports/spatial/gottlieb/genesis-1986.md"

# environment variable of the root, path below it, SHA-256, whether that is a folder's manifest
RETAINED = (
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/genesis-1986/source/Genesis (Gottlieb 1986) 1.0.vpx", "100bd3b4f600b0bf905310fd499a94d751defdb361b245e09c483fb3d6f686fb", False),
    ("PINMAME_VPX_SOURCES_ROOT", "gottlieb/genesis-1986/extracted-vpxtool", "2a25a32413a9cd5178f65e6b7aeec0dee9873204d48d08d3d656ec706b9b5e15", True),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80games.c", "153659b7e44bd4c8a2d05aeb430be8936f5b3a6c43bc2b8de0de6b85c542e610", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80.c", "9e1669e2ef720aef53e6204a3639196b1fc912c583849e51fb12a3e6efc4dfad", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/core.c", "38a4418adba7f2ef408e8f92bfcf3e5ab950c45164cb69461460af3747386c00", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/core.h", "b6c03b20a09fbadff1ce16f9f1cfc9e5bace08857cb998b92d8f304695ec97c0", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80.h", "38d6750443a340bf19613310169a5dfed0e2be4aa625d41f2fb9ea7d92b77482", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/gts80s.c", "a82ae6a67d9b05f6f9e92505a304f43e517a308b22d3998f617fd6d0473dfa63", False),
    ("PINMAME_SOURCE_ROOT", "src/wpc/vpintf.c", "c62312cad37fdc228819058b086c94ca4beec056bdfb4f08f826ee89022fbd37", False),
    ("PINMAME_WORKING_ROOT", "builds/pinmame-46e1a01a/Release/pinmame64.dll", "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5", False),
    ("PINMAME_MANUALS_ROOT", "by-machine/gottlieb.hollywood-heat.1986/Hollywood Heat Pinball Manual.pdf", "9f7955c1bf6f414ed9ea6c56f378b245c384f7287ab61f3fe182acd630b64984", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "genesis-1986/ipdb-996.html", "d6618618711b0243e4a4924e2126be0b5fb844750f3e6aeab78bcab35ce846a1", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "vpm-script-libs/sys80.vbs", "5e14a206222039389c220aac40bf410e35fd7c730786bb6686d1b8ab6494de8c", False),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.genesis.1986/pinside", "2156b56ede4e8d9230f8c61fd11af82e7cf6c7a3c7dc21da20d43ed4b518ab51", True),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.genesis.1986/photo-reads-20270101", "1de0691f4f338ff301441b7de6375d604c30ad7a07a8fa88333665cd54877a82", True),
    ("PINMAME_REVIEW_ARTIFACTS_ROOT", "gottlieb.genesis.1986/sound-dip-scan-20270101", "ba983e51f3c67fb48494991daec0e8d0a3d238c1dbf548b8510e1cb2a4741181", True),
    ("PINMAME_RUNTIME_EVIDENCE_ROOT", "gottlieb.genesis.1986/genesis-service-sweep.json", "568c5853e42241a8fca9c3ee6d0de901f78a1bae5d406302b2eaf8a571de9480", False),
    ("PINMAME_RUNTIME_EVIDENCE_ROOT", "gottlieb.genesis.1986/genesis-gameplay-probe.json", "bcedca7f0ef726f2f45f949a5450243059b44b06020aa0c2a8c3f9e4e6626730", False),
    ("PINMAME_RUNTIME_EVIDENCE_ROOT", "gottlieb.genesis.1986/runs-20270101", "6c47f1018c360ec82f51c2b09acb1a3409faf19205db1f30d9e5c4ef35895e7c", True),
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
            actual = check_manifest(path, "genesis")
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
    print("Genesis: checked" if args.check else "Genesis: regenerated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

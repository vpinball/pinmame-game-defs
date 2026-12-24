"""Generate the Stern Avengers Pro definition, knowledge note and spatial report."""

from __future__ import annotations

import argparse
from pathlib import Path

from pinmame_game_defs.jsonio import canonical_bytes, write_bytes

import avengers_le_spatial as le_spatial
import avengers_pro_spatial as spatial
from curate_avengers import PRO_KNOWLEDGE, SOURCE_ROOT, build, configured_root


ROOT = Path(__file__).resolve().parents[1]
PARTIAL_PATH = Path("machines/partial/stern/avengers-pro-2012.json")
AUTHOR_READY_PATH = Path("machines/author-ready/stern/avengers-pro-2012.json")
KNOWLEDGE_PATH = Path("knowledge/stern/avengers-pro-2012.md")
AUDIT_PATH = Path("reports/spatial/stern/avengers-pro-2012.json")
REPORT_PATH = Path("reports/spatial/stern/avengers-pro-2012.md")
TARGET_LAMPS_EVIDENCE = "evidence/runtime/sam/avengers-pro-avs_170-target-lamps.json"

TABLE_SHA256 = "45de396493ddf562f06baa6950a5b3b46d7803f4aca1ed1df4ad7f45a6a4c5df"
TABLE_SOURCE_RECORD = {
	"attribution": "The Visual Pinball table archive and credited table authors",
	"id": spatial.TABLE,
	"kind": "vpx_table",
	"license": "NOASSERTION",
	"locator": "Avengers (Pro), The (Stern 2012).vpx; ROM avs_170; SHA-256 prefix 45de3964; 81,530,880 bytes; exact playfield bounds 0,0 through 952,2115; read-only extraction/candidate audit in pinmame-review-artifacts/stern.avengers-le/extracted/03-archive-pro and spatial-candidates-03-archive-pro.json",
	"original_filename": "Avengers (Pro), The (Stern 2012).vpx",
	"sha256": TABLE_SHA256,
	"uri": "local-evidence://vpx-table/stern.avengers-pro-archive-45de3964",
}
PHOTOS = "external:pinmame-review-artifacts/stern/avengers-pro-2012/register/"
EXTRA_SOURCES = [
	TABLE_SOURCE_RECORD,
	{
		"id": le_spatial.MANUAL, "kind": "manual", "uri": "https://wp.sternpinball.com/wp-content/uploads/2018/10/Avengers-LE-Manual-compressed.pdf", "sha256": le_spatial.MANUAL_SHA,
		"locator": "The Limited Edition's manual, Avengers-LE-Manual-compressed.pdf, used here for the board that both editions share: PDF page 117, plan of the holes; 49 and 51, top and bottom views; 5, side view of the four-ball trough; 37, back panel. The Limited Edition's record holds the excerpts of these pages",
		"license": "NOASSERTION", "attribution": "Stern Pinball", "source_id": "stern", "original_filename": "Avengers-LE-Manual-compressed.pdf", "rights": "NOASSERTION", "acquired_at": "2026-08-02T00:00:00Z",
	},
	{
		"id": spatial.GALLERY, "kind": "human_review", "uri": "https://pinside.com/pinball/machine/the-avengers/gallery", "acquired_at": "2026-12-24T15:48:54Z",
		"locator": f"Two pictures of the machine page's gallery, retained under {PHOTOS}: the playfield from above on the factory's flyer, pinside-flyer-2.png (SHA-256 6d47a8e4e4db0da71c4ee1eda8d08fcf2a1f321aad22ac7731a46fa67862ba00), and a lit machine from above the front, pinside-019.jpg (4152df29a804ae1e88346a01c0331dfb05fea5c126597bbcad7df43c0a415d71)",
		"license": "NOASSERTION", "attribution": "Pinside contributors",
	},
	{
		"id": spatial.TARGET_LAMPS, "kind": "runtime_scenario", "uri": f"internal:{TARGET_LAMPS_EVIDENCE}", "revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
		"locator": "One hash-pinned LibPinMAME harness run of avs_170 from empty NVRAM (scenario tools/harness-scenarios/stern/avs-pro-target-lamps.json) that hits switches 1 to 4 and 52 to 55 in play and shows which lamp each one lights: 14 to 17 and 47 to 50. Output 6 fires after the last of 52 to 55",
		"license": "NOASSERTION", "attribution": "Generated locally from pinned PinMAME and the user-authorized ROM corpus; ROM bytes remain external",
	},
]


def artifacts() -> dict[Path, bytes]:
	"""Every generated file of the Pro, by its path in the repository."""
	definition = build(False)
	definition["sources"].extend(EXTRA_SOURCES)
	definition["schema_version"] = 2
	definition["machine"]["kind"] = "physical_pinball"
	coverage = definition["coverage"]
	coverage.update(status="partial", missing=["spatial_placement"])
	coverage["dimensions"]["spatial_placement"] = "observed"
	spatial.apply_spatial(definition, SOURCE_ROOT)
	audit = spatial.spatial_audit(definition, SOURCE_ROOT)
	heading = "## Identity and evidence precedence"
	return {
		PARTIAL_PATH: canonical_bytes(definition),
		AUDIT_PATH: canonical_bytes(audit),
		REPORT_PATH: spatial.report_markdown(audit).encode("utf-8"),
		KNOWLEDGE_PATH: PRO_KNOWLEDGE.replace(heading, "## Unresolved placements\n\n" + "\n".join(f"- {text}" for text in audit["unresolved"]) + f"\n\n{heading}", 1).encode("utf-8"),
	}


def main(check: bool = False) -> None:
	generated = artifacts()
	if check:
		spatial.verify_external(SOURCE_ROOT, configured_root)
		stale = [path.as_posix() for path, content in generated.items() if not (ROOT / path).is_file() or (ROOT / path).read_bytes() != content]
		if stale or (ROOT / AUTHOR_READY_PATH).exists():
			raise SystemExit(f"out of date: {stale or AUTHOR_READY_PATH.as_posix()}")
		print("The Avengers Pro definition, knowledge note and spatial report match.")
		return
	if (ROOT / AUTHOR_READY_PATH).exists():
		raise SystemExit(f"refusing to write a partial definition beside {AUTHOR_READY_PATH.as_posix()}")
	for path, content in generated.items():
		write_bytes(ROOT / path, content)


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--check", action="store_true", help="compare the generated files with the repository instead of writing them")
	main(parser.parse_args().check)

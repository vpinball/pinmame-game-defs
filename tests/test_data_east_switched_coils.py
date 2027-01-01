"""Public 17 to 22 on Data East's alphanumeric boards follow one order in every record."""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_external_evidence_manifest as manifests
import data_east_switched_coils as switched

# record -> public address: (part of the label, switch that fires the coil)
RECORDS = {
	"author-ready/data-east/laser-war-1987.json": {17: ("Red", 43), 18: ("Yellow", 44), 19: ("Blue", 45), 20: ("Left Sling", 15), 21: ("Right Sling", 14)},
	"author-ready/data-east/time-machine-1988.json": {17: ("Left Pop", 46), 18: ("Center Pop", 47), 19: ("Right Pop", 48), 20: ("Left Sling", 21), 21: ("Right Sling", 22)},
	"partial/data-east/secret-service-1988.json": {17: ("Red", 20), 18: ("Clear", 21), 19: ("Blue", 22), 20: ("Left Sling", 28), 21: ("Right Sling", 29)},
	"partial/data-east/torpedo-alley-1988.json": {17: ("Left Thumper", 49), 18: ("Right Thumper", 50), 19: ("Center Thumper", 51), 20: ("Left Sling", 52), 21: ("Right Sling", 53)},
	"partial/data-east/playboy-35th-anniversary-1989.json": {17: ("Left Pop", 46), 18: ("Right Pop", 48), 19: ("Center Pop", 47), 20: ("Left Sling", 21), 21: ("Right Sling", 22)},
	"partial/data-east/robocop-1989.json": {17: ("Left Turbo", 46), 18: ("Center Turbo", 47), 19: ("Right Turbo", 48), 20: ("Left Sling", 21), 21: ("Right Sling", 22)},
	"partial/data-east/phantom-of-the-opera-1990.json": {17: ("Left Pop", 46), 18: ("Center Pop", 47), 19: ("Right Pop", 48), 20: ("Left Sling", 21), 21: ("Right Sling", 22)},
}


def load(path: str) -> dict:
	return json.loads((ROOT / "machines" / path).read_text(encoding="utf-8"))


class SwitchedCoilTests(unittest.TestCase):
	def test_every_record_uses_the_rev_b_order(self) -> None:
		for path, coils in RECORDS.items():
			definition = load(path)
			outputs = {item["binding"]["device"]: item for item in definition["outputs"] if item["binding"]["group"] == "pinmame.output.solenoid"}
			for public, transistor in switched.TRANSISTORS.items():
				with self.subTest(path=path, public=public):
					item = outputs[public]
					notes = item["physical"]["notes"]
					self.assertEqual(transistor, item["wiring"]["driver_transistor"])
					self.assertEqual("validated", item["provenance"]["status"])
					self.assertIn(f"The pairing of {transistor} with public {public} is a convention of this project", notes)
					self.assertIn("**This address always reads 0.**", notes)
					self.assertEqual("used" if public in coils else "unused", item["availability"])
					if public in coils:
						label, switch = coils[public]
						self.assertIn(label.casefold(), item["label"].casefold())
						self.assertRegex(notes, rf"switch {switch}\b")
						mechanism = next(entry for entry in definition["mechanisms"] if entry["actuators"] == [f"coil.driver-{public}"])
						self.assertEqual([f"switch.matrix-{switch}"], mechanism["sensors"])

	def test_no_note_claims_that_the_wiring_or_a_run_gave_the_address(self) -> None:
		for path in RECORDS:
			definition = load(path)
			texts = [item["physical"]["notes"] for item in definition["outputs"] if item["binding"]["device"] in switched.TRANSISTORS and item["binding"]["group"] == "pinmame.output.solenoid"]
			texts += [item["behavior"] for item in definition["mechanisms"]] + [(ROOT / definition["knowledge"]["path"]).read_text(encoding="utf-8")]
			for text in texts:
				self.assertIsNone(re.search(r"Data East PIA (map|SS\d)|derives? (printed|public)|deriving printed|setSSSol publishes SP", text), path)

	def test_evidence_is_pinned(self) -> None:
		root = os.environ.get("PINMAME_REVIEW_ARTIFACTS_ROOT")
		for evidence in switched.EVIDENCE:
			with self.subTest(machine=evidence.machine_id):
				runs = ROOT / evidence.source()["excerpts"][0]["path"]
				text = runs.read_text(encoding="utf-8")
				evidence.schematic_excerpt()
				for public, (line, register) in switched.LINES.items():
					self.assertRegex(text, rf"(?m)^\| {public} \| {line} \| \{register} \| ")
				if root:
					folder = Path(root) / evidence.folder / "cpu-runs-20270101"
					self.assertEqual(evidence.manifest_sha256, manifests.check_manifest(folder, evidence.driver))
					output = folder / "special-lines.txt"
					self.assertEqual(evidence.output_sha256, hashlib.sha256(output.read_bytes()).hexdigest())
					results = re.findall(r"a line driven low: (.+)", output.read_text(encoding="utf-8"))
					self.assertEqual({"never"}, {result.strip() for result in results})
					stores = re.findall(r"public (\d+), PIA\d C[AB]2, (\$\w+): (\w+) writes \$38 \d+x, (\w+) writes \$3C", output.read_text(encoding="utf-8"))
					for public, register, low, high in stores:
						self.assertRegex(text, rf"(?m)^\| {public} \| [^|]+ \| \{register} \| {low}, {high} \| \$38, \$3C \|$")
					self.assertEqual(0, len(stores) % 6)
					self.assertTrue(stores)


if __name__ == "__main__":
	unittest.main()

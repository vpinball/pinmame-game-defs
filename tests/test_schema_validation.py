from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from jsonschema.validators import validator_for  # noqa: E402

from pinmame_game_defs.schema_validation import _identified, validate_against_schema  # noqa: E402

MACHINE_SCHEMA = ROOT / "schemas" / "machine.schema.json"
DEFINITION = ROOT / "machines" / "author-ready" / "bally" / "fathom-1981.json"


def worded(instance: object, schema_path: Path) -> list[str]:
	"""The errors of a new, unchanged jsonschema validator, in the words and the order of ``validate_against_schema``."""
	schema = json.loads(schema_path.read_text(encoding="utf-8"))
	errors = sorted(validator_for(schema)(schema).iter_errors(instance), key=lambda item: (list(item.absolute_path), item.message))
	return ["x $" + "".join(f"[{part}]" if isinstance(part, int) else f".{part}" for part in error.absolute_path) + f": {error.message}" for error in errors]


class SchemaValidationTests(unittest.TestCase):
	def test_an_error_is_reported_wherever_and_as_often_as_it_occurs(self) -> None:
		definition = json.loads(DEFINITION.read_text(encoding="utf-8"))
		self.assertEqual([], validate_against_schema(definition, MACHINE_SCHEMA, "x"))
		broken = copy.deepcopy(definition)
		for device in broken["inputs"][:3]:
			device["provenance"] = {"status": "certain", "source_refs": []}
		broken["outputs"][0]["id"] = "Not An Identifier"
		found = validate_against_schema(broken, MACHINE_SCHEMA, "x")
		for index in range(3):
			self.assertTrue(any(error.startswith(f"x $.inputs[{index}].provenance.status: ") for error in found), found)
		self.assertTrue(any(error.startswith("x $.outputs[0].id: ") for error in found), found)
		self.assertEqual(worded(broken, MACHINE_SCHEMA), found)
		self.assertEqual(found, validate_against_schema(broken, MACHINE_SCHEMA, "x"))
		self.assertEqual([], validate_against_schema(definition, MACHINE_SCHEMA, "x"))

	def test_the_same_value_is_checked_for_each_definition_and_type(self) -> None:
		schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": "https://example.org/a", "$defs": {"small": {"type": "integer", "maximum": 5}, "large": {"type": "integer", "minimum": 5}},
			"properties": {"small": {"items": {"$ref": "#/$defs/small"}}, "large": {"items": {"$ref": "#/$defs/large"}}}}
		with tempfile.TemporaryDirectory() as folder:
			path = Path(folder) / "a.json"
			path.write_text(json.dumps(schema), encoding="utf-8")
			for instance in ({"small": [1, 1, 5]}, {"large": [5, 1, 1]}, {"small": [1, True, "1", 1.5, 9, 9]}, {"small": [1], "large": [1]}):
				with self.subTest(instance):
					self.assertEqual(worded(instance, path), validate_against_schema(instance, path, "x"))
			self.assertEqual(2, len(validate_against_schema({"large": [1, 1]}, path, "x")))
			# The file decides, not its name: a changed schema is read again.
			schema["$defs"]["small"]["maximum"] = 0
			path.write_text(json.dumps(schema), encoding="utf-8")
			self.assertEqual(["x $.small[0]: 1 is greater than the maximum of 0"], validate_against_schema({"small": [1]}, path, "x"))

	def test_a_reference_means_what_its_part_of_the_document_says(self) -> None:
		schema = {"$schema": "https://json-schema.org/draft/2020-12/schema", "$defs": {"it": {"type": "integer"}, "other": {"$id": "https://example.org/b", "$defs": {"it": {"type": "string"}}, "$ref": "#/$defs/it"}},
			"properties": {"a": {"$ref": "#/$defs/it"}, "b": {"$ref": "#/$defs/other"}}}
		with tempfile.TemporaryDirectory() as folder:
			path = Path(folder) / "a.json"
			for root in ({}, {"$id": "https://example.org/a"}):
				for text in (json.dumps({**schema, **root}), json.dumps({**schema, **root}).replace('"$id"', '"\\u0024id"')):
					with self.subTest(text):
						path.write_text(text, encoding="utf-8")
						self.assertEqual(["x $.b: 1 is not of type 'string'"], validate_against_schema({"a": 1, "b": 1}, path, "x"))

	def test_every_schema_of_the_repository_remembers_what_it_met(self) -> None:
		for path in sorted((ROOT / "schemas").glob("*.schema.json")):
			with self.subTest(path.name):
				self.assertFalse(any(map(_identified, json.loads(path.read_text(encoding="utf-8")).values())))


if __name__ == "__main__":
	unittest.main()

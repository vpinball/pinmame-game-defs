from __future__ import annotations

import functools
import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from jsonschema import SchemaError
from jsonschema.exceptions import ValidationError
from jsonschema.validators import extend, validator_for

from .jsonio import load_json


def check_schema_documents(repository_root: Path) -> list[str]:
	errors: list[str] = []
	for path in sorted((repository_root / "schemas").glob("*.schema.json")):
		schema = load_json(path)
		validator_class = validator_for(schema)
		try:
			validator_class.check_schema(schema)
		except SchemaError as error:
			errors.append(f"{path.relative_to(repository_root).as_posix()} $: invalid JSON Schema: {error.message}")
	return errors


# Only short instances are remembered; they are the ones that repeat, such as a provenance or an identifier.
REMEMBERED_LENGTH = 300
REMEMBERED_COUNT = 200_000


def _identified(node: Any) -> bool:
	"""Whether a part of a schema document sets an identifier of its own, in any draft's spelling."""
	if isinstance(node, dict):
		return isinstance(node.get("$id"), str) or isinstance(node.get("id"), str) or any(map(_identified, node.values()))
	return isinstance(node, list) and any(map(_identified, node))


@functools.lru_cache(maxsize=32)
def _validator(schema_text: bytes) -> Any:
	"""The validator of one schema document, which checks equal instances against the same definition once.

	Only an instance that met a ``$ref`` without any error is remembered, so every error is found and worded by jsonschema itself.
	"""
	schema = json.loads(schema_text)
	validator_class = validator_for(schema)
	# An identifier below the root gives the same reference another meaning in that part of the document.
	if any(map(_identified, schema.values())) or "$ref" not in validator_class.VALIDATORS:
		return validator_class(schema)
	check_reference = validator_class.VALIDATORS["$ref"]
	met: set[tuple[str, str]] = set()

	def reference(validator: Any, ref: str, instance: Any, subschema: Any) -> Iterator[ValidationError]:
		key = (ref, repr(instance))
		if key in met:
			return
		valid = True
		for error in check_reference(validator, ref, instance, subschema):
			valid = False
			yield error
		if valid and len(key[1]) <= REMEMBERED_LENGTH:
			if len(met) >= REMEMBERED_COUNT:
				met.clear()
			met.add(key)
	return extend(validator_class, {"$ref": reference})(schema)


def validate_against_schema(instance: Any, schema_path: Path, label: str) -> list[str]:
	validator = _validator(schema_path.read_bytes())
	errors: list[str] = []
	for error in sorted(validator.iter_errors(instance), key=lambda item: (list(item.absolute_path), item.message)):
		path = "$"
		for component in error.absolute_path:
			path += f"[{component}]" if isinstance(component, int) else f".{component}"
		errors.append(f"{label} {path}: {error.message}")
	return errors

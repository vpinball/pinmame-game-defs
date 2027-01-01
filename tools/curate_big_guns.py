#!/usr/bin/env python3
"""Deterministic, fail-closed curation of Williams Big Guns (1987); see big_guns_data.py and system11_record.py."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import big_guns_data  # noqa: E402
import system11_record  # noqa: E402

if __name__ == "__main__":
	system11_record.run(big_guns_data)

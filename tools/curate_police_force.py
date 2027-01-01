#!/usr/bin/env python3
"""Deterministic, fail-closed curation of Williams Police Force (1989); see police_force_data.py and system11_record.py."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import police_force_data  # noqa: E402
import system11_record  # noqa: E402

if __name__ == "__main__":
	system11_record.run(police_force_data)

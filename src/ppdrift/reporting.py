"""Helpers shared by the report writer."""

from __future__ import annotations

import math
import platform

import numpy as np
import pandas as pd
import scipy

import ppdrift

LF = {"lineterminator": "\n"}


def table(headers: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    lines += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    return "\n".join(lines)


def environment() -> dict:
    return {
        "payment-procurement-drift-monitor": ppdrift.__version__,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scipy": scipy.__version__,
    }


def clean_json(value):
    """Convert NaN to null and NumPy scalars to plain Python for JSON output."""
    if isinstance(value, dict):
        return {key: clean_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if isinstance(value, np.generic):
        value = value.item()
    if isinstance(value, float) and math.isnan(value):
        return None
    return value

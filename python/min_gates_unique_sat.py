"""
Compatibility shim: this module is now located at python/src/min_gates_unique_sat.py.
Keep importing from python.min_gates_unique_sat working by re-exporting symbols.
"""

from __future__ import annotations

from typing import List, Tuple

import numpy as np

# Re-export from new location
from .src.min_gates_unique_sat import (  # type: ignore[F401]
    min_gates_unique_sat,
)

__all__ = [
    'min_gates_unique_sat',
]



"""
Compatibility shim: this module is now located at python/src/sat_problem.py.
Keep importing from python.sat_problem working by re-exporting symbols.
"""

from __future__ import annotations

# Re-export from new location
from .src.sat_problem import SatProblem  # type: ignore[F401]

__all__ = [
    'SatProblem',
]



# Python port of SAT-parser symmetry-breaking flow

This folder contains a PySAT-based rewrite of the MATLAB code in `SAT-parser/src`.

### Layout

- `src/`: main library code
  - `src/sat_problem.py`: SatProblem helper mirroring MATLAB `satProblem.m` using PySAT
  - `src/min_gates_unique_sat.py`: Port of `minGatesUniqueSAT.m` (CNF + symmetry breaking + enumeration)
- Top-level `python/` keeps import compatibility:
  - `from python import min_gates_unique_sat` (re-export)
  - `from python import SatProblem` (re-export)

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r python/requirements.txt
```

## Usage

```python
from python import min_gates_unique_sat

n = 3
F = [1,0,0,0,0,0,0,0]  # 3-input NOR
rmax = 15
min_gates, min_W, min_A, W_list, A_list = min_gates_unique_sat(
    n_bits=n, F=F, rmax=rmax, order='MSBfirst', solver='glucose'
)

print('min gates:', min_gates)
print('min_W shape:', None if min_W is None else min_W.shape)
print('min_A shape:', None if min_A is None else min_A.shape)
```

Accepted solvers: `glucose`, `glucose4`, `glucose3`, `minisat`, `minisat22`. Defaults to Glucose4 (falling back to Glucose3).

## Examples: enumerate ALL minimum circuits for all functions

CAUTION: Number of Boolean functions is 2^(2^n). Practical for small n only.

```bash
python python/examples/enumerate_all_min_circuits.py --n 3 --rmax 10 --outdir out
```

Options:
- `--start/--end` to limit function index range
- `--order` to pick `MSBfirst` or `LSBfirst`
- `--solver` to choose PySAT backend
- `--save_models` to save per-function W/A lists as NPZ

## Notes

- Indexing inside the SAT builder uses MATLAB-like 1-based indices on the API surface to remain close to the original code.
- Truth table ordering supports `MSBfirst` and `LSBfirst` to match the MATLAB behavior.
- Additional solutions at the minimum gate count are enumerated by adding a single blocking clause equal to the negation of the full model (matching the MATLAB script's behavior).



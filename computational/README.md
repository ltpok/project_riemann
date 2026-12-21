# Computational notes

Each experiment lives in `research/experiments/<exp>/` with its own scripts, data and report. Run scripts **from inside that folder** (some read sibling folders, e.g. `../exp006C/gamma.json`).

## Environments actually used
| Experiments | Interpreter | Packages |
|---|---|---|
| 006 random search, 006-A, 006-B, 006-C | system Python 3.12.3 | sympy 1.12, mpmath 1.2.1, numpy 1.26.4, scipy 1.11.4 |
| 006-D, 007-C | Python 3.12.3 venv | python-flint 0.9.0, sympy 1.14.0, mpmath 1.3.0 |

Pinned files: `requirements-base.txt`, `requirements-arb.txt`.

## Arithmetic used, per experiment
| Experiment | Arithmetic | Certified? |
|---|---|---|
| checkpoint006_random_search.py | float, random sampling (no fixed seed) | no |
| exp006A common/a1/triple/witness | exact rationals, sympy root counting | **exact** |
| exp006A a2_sweep.py | Nelder–Mead (seed 20261220) + exact check of candidates | candidates exact; sweep incomplete |
| exp006B c2n/partial/jensen_f | mpmath 60–80 digits | no |
| exp006C gamma/sweep | mpmath 60–80 digits | no |
| exp006D c2n_certified.py | Arb balls, rigorous integration + analytic tail bound | **interval** |
| exp006D cert_generic.py | Arb sign alternation (cells 12,2 / 16,5); float for control sequences | **interval** for the two cells |
| exp006D why.py | mpmath check + exact sympy root counts | identity numerical; root counts **exact** |
| exp007C measure.py | mpmath + Arb | conditional on uncertified γ |

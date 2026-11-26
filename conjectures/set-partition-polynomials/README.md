# Set-partition polynomial investigation

This directory preserves an exact, bounded computational investigation of the ordinary set-partition polynomial counting blocks of size at least a threshold. **REPORT.md** contains the completed outcome: no counterexample for `4<=j<=40,0<=n<=160`; independent audit passed. This does not prove the infinite conjecture.

- `PROTOCOL.md`: fixed question, status screen, resource budget, and initial grid.
- `THEORY.md`: coefficient recurrences, exact certificate argument, and trust limits.
- `research.py`: generation, validation controls, and bounded search.
- `audit.py`: separate marked-block coefficient construction and sampled replay; does not import `research.py`.
- `finalize.py`: coverage, certificate-sign, integrity, and recorded-budget checks for the archived `grid_v3` run.
- `requirements.txt`: pinned dependencies.
- `results/`: manifests, exact coefficients, determinant certificates, timing, audit, and failure logs.
- `sources/`: source index and retrieval/status notes.

## Later results

- [Quadratic proof](QUADRATIC_REPORT.md)
- [Cubic proof and analytic real-rootedness range](CUBIC_REPORT.md)
- [Consecutive interlacing proof and exact search](INTERLACING_REPORT.md)

## Reproduce

From this directory, create an isolated environment (the original investigation used Python 3.14.6):

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Run one command at a time. Mathematical library threads are fixed to one in both programs. The search also lowers its scheduling priority and imposes wall-clock and CPU-time limits. On the original eight-core machine, one single-threaded worker uses at most 12.5% of total CPU capacity. On a different machine with fewer than five cores, use an external CPU limiter before repeating this experiment under the same 20% constraint.

```sh
nice -n 19 .venv/bin/python research.py test
nice -n 19 .venv/bin/python -u research.py search \
  --name reproduction --nmax 160 --jmin 4 --jmax 40 \
  --seconds 900 --sturm-n 40 --sturm-stride 20 --sturm-max-degree 25
nice -n 19 .venv/bin/python audit.py results/reproduction \
  --seconds 300 --sturm-through 100
```

The search refuses to overwrite an existing run directory. JSONL coefficient vectors use **ascending** powers of `t`. Large determinants are decimal strings; Python readers must lift the default large-integer string-conversion limit, as the supplied programs do. All computations are deterministic. No random seed is required.

Replay a historical run with its `research_snapshot.py` if its manifest code hash differs from the current search script. Preserve failed runs: an infrastructure error is not mathematical evidence of a counterexample.

## Interpretation

A completed run's `summary.json` is authoritative for its tested prefix at each threshold. A requested range in a command is not evidence that the range finished. `audit.json` states the independent audit's actual completed range. If either process times out, its completed records remain available. Neither a finite successful search nor agreement of implementations proves the infinite conjecture or establishes novelty.

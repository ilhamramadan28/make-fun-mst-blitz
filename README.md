# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ilhamramadan28/make-fun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ilhamramadan28/make-fun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver in pure Python 3.13 (standard library only). Reads one graph
from `/input/<id>.in` and writes the exact MST total weight (or `-1` when
disconnected) to `/output/<id>.out`.

## Algorithm

Kruskal with union-find (path halving + union by size), exact Python integers
throughout — weights reach 2^62 - 1 and totals pass 2^63, so no floats
anywhere. Fast paths:

- One `bytes.split()` + `map(int, ...)` parse, then `sorted(zip(weights,
  us, vs))` — the sort is the C implementation.
- Inlined find with path halving (no per-edge function calls).
- Early exit once `n - 1` tree edges are taken.

## Local results

All 7 public examples pass (practice test: 17,600 vertices / 50,600 edges).
Timed locally on synthetic max-size inputs (50,000 vertices / 100,000 edges,
verified against an independent heap-Prim reference):

| case | time |
| --- | --- |
| random, full-range weights | ~0.58 s |
| long chain | ~0.25 s |
| weights 1–3 only | ~0.26 s |
| dense (5,000 vertices) | ~0.20 s |

Hidden-test caps are 1.05–1.28 s per case.

https://make.fun/?ref=wa8qfxzr

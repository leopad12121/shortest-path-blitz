# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leopad12121/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leopad12121/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact shortest-path solver for batches of queries on large sparse directed graphs. Python 3.13, standard library only, no network.

## Algorithm

Dijkstra with a binary heap (`heapq`), run once per distinct query source, stopping as soon as every target asked from that source is settled. Exact Python integers throughout (path totals can exceed 2^53). Non-negative weights including 0, parallel edges and self-loops are kept as given; a query from a node to itself is answered 0 without a search, and queries sharing a (source, target) pair are answered once.

Speed details:

- One C-level parse of the whole input file (`map(int, data.split())`).
- Adjacency as plain lists of `(neighbour, weight)` tuples.
- Distances kept in two flat lists reused across sources via a generation stamp, so there is no O(N) re-initialisation per source (this matters on the many-source tests: 458 sources on the edge-graph test, 291 on the many-sources test).
- Heap push/pop bound to locals; early stop per source.

## Run it

In grading, the entry reads the case from `/input/<id>.in` and writes its answers to `/output/<id>.out`. For local testing it also accepts a file pair:

```sh
python3 main.py <case.in> <answers.out>
```

## Validation (local, Python 3.12.3 — grader runs Python 3.13)

- Public examples `ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`: outputs byte-identical to the reference outputs.
- 3,200 random graphs cross-checked against an independent per-query Dijkstra (small graphs with zero weights, parallel edges, self-loops, unreachable targets, repeated pairs; long chains with weights up to 10^12 and zero cycles): 0 mismatches.
- Two runs of the practice test write byte-identical outputs.
- Timings on this machine (indicative only — the grader's hardware differs): practice test 0.137–0.154 s wall (cap 1.6 s); synthetic 25,000-node / 60,000-edge / 50,000-query case with 3 sources 0.335 s (cap 1.65 s); 20,000-node chain 0.070 s; 150-component many-source case 0.061 s; hub fan-out 0.070 s; no-edge case 0.029 s.

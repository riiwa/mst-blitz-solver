# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/riiwa/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/riiwa/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or `-1` when the graph is not connected. Built for
make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

## Run it

```sh
MAKEFUN_INPUT_DIR=/path/to/input MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## Algorithm

Kruskal's algorithm with an iterative union-find:

- Reads the whole input file as bytes and bulk-parses the integers.
- Orders the edges cheapest-first with Python's C-level sort on edge
  indices (`sorted(range(m), key=weights.__getitem__)`).
- Union-find with negative-size roots, union by size, and path halving.
- Skips self-loops, stops as soon as `n - 1` edges are accepted.
- Sums weights with exact Python integers (totals can pass 2^63).

## I/O contract

- Reads the single `*.in` file in `/input` and writes `/output/<id>.out`.
  For local testing the directories can be overridden with
  `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`.
- Reads no standard input and writes nothing to standard output.
- Input: `n m` on the first line (`1 <= n <= 50000`, `0 <= m <= 100000`),
  then `m` lines of `u v w` (`0 <= u, v < n`, `0 <= w < 2^62`).
- Output: one line with the exact MST weight (`0` when `n == 1`),
  or `-1` when the graph is disconnected.

## Verification

- All 7 public examples from the kit pass byte-exact, practice case
  (17,600 vertices, 50,600 edges) in ~0.11s wall on this machine.
- Extra edge cases checked: single vertex, no edges, loops only,
  repeated edges, zero and 2^62-scale weights, totals past 2^63,
  disconnected graphs with an isolated vertex.

---

<sub>Entered on [make.fun](https://make.fun/?ref=crhe60km&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

# minimum-spanning-tree-blitz-20261210

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chnasa/minimum-spanning-tree-blitz-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chnasa/minimum-spanning-tree-blitz-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver (Python 3.13, standard library only) for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins". Reads one graph and writes the exact total weight of its minimum spanning tree, or -1 when the graph is not connected. Kruskal over packed integers (weight in the high bits, endpoints in the low 32 bits), sorted in C; a heap (heapify in C, lazy pops) takes over on dense graphs where only ~n pops are needed. Exact Python integers throughout — no floats — so weights up to 2^62 - 1 and totals past 2^63 are exact. Handles loops, repeated edges, zero weights, and disconnected graphs (including isolated vertices).

## Run it

```sh
python3 main.py < graph.in
```

In grading the program reads `/input/<id>.in` and writes its answer to `/output/<id>.out` (honoring `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when the harness sets them); the stdin/stdout path above is only a local-testing fallback.

---

<sub>Entered on [make.fun](https://make.fun/?ref=gtbx7haj&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

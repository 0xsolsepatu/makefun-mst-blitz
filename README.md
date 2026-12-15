# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/0xsolsepatu/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/0xsolsepatu/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum-spanning-tree solver, entered in the
[Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## Run it

```sh
python3 main.py
```

The single input file under `/input` holds a header `n m` and then
`m` undirected edges `u v w` with 0-based vertices and weights below
2^62. The program writes the exact MST total to the matching `.out`
file under `/output`, or -1 when the graph is disconnected. All
arithmetic uses Python's exact integers, so totals beyond 2^63 stay
correct and no float ever appears.

Kruskal's algorithm does the work. Each edge is packed into one int
with its weight in the high bits, so sorting plain ints orders the
edges by weight without tuple comparisons. Sparse graphs sort the
packed list; dense graphs heapify it instead and pop only until the
tree is complete, skipping most of the edges entirely. Union-find
uses path halving and union by size, plus a shortcut: when both
endpoints already share an immediate parent they share a root, so
the edge is skipped without two find walks. Loops and parallel
edges need no special handling, and the scan stops as soon as
`n - 1` edges have been taken. Two fast exits cover the trivial
cases: a single vertex answers 0, and fewer than `n - 1` edges
cannot connect the graph, so the answer is -1 at once.

The solver was checked against an independent Prim implementation
on hundreds of random graphs, including loops, parallel edges,
zero and near-maximum weights, and disconnected inputs, with
identical answers throughout. Output is deterministic: repeated
runs on the same input produce byte-identical files. Only the
Python standard library is used and nothing touches the network.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

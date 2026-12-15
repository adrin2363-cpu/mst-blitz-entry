# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adrin2363-cpu/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adrin2363-cpu/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

This is the entry for the make.fun bounty.

## How it works

Kruskal's algorithm sorts edges by weight and accepts an edge when its endpoints belong to different components. A union-find structure with path halving and union by size tracks those components. The implementation packs sortable edge keys when the weight and vertex ranges fit, and otherwise sorts tuples.

Input comes from stdin: the first line contains V E, followed by E lines containing u v w. The program prints the exact MST total, or -1 when the graph is disconnected.

In a seeded 100,000-edge ordering benchmark, packed-key sorting took 0.1132 s; sorted tuples took 0.2445 s. Packed keys were faster and are used when their range guards hold.

## Bounty

Bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

Public repo: https://github.com/adrin2363-cpu/mst-blitz-entry

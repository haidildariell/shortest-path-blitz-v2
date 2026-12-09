# Shortest Path Blitz — Fastest Solver

A fast exact shortest-path solver for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins".

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/haidildariell/shortest-path-blitz-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/haidildariell/shortest-path-blitz-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

## Approach

Per-source Dijkstra with `heapq`, queries grouped by source, early exit once
all targets of a source are settled, and a touched-list distance reset so only
visited nodes are cleared between sources. Parsing uses fast `map(int,
data.split())`, adjacency is built from C-level stepped slices plus a single
`zip` loop, and the relaxation loop iterates `(v, w)` tuples directly with a
single `nd < dist[v]` comparison against an `INF = 1 << 62` sentinel. Exact
integer arithmetic throughout — no floats — so answers above 2^53 stay exact.
Fast paths cover the no-edge case and sources whose only targets are
themselves. Python 3.13 standard library only, no network.

## Run

Place one case file at `/input/<id>.in`, then run `python3 main.py`; the
answer is written to `/output/<id>.out`.

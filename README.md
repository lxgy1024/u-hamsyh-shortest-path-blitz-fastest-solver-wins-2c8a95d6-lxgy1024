# Shortest Path Blitz solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/lxgy1024/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-lxgy1024/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/lxgy1024/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-lxgy1024/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest paths for many queries on a directed graph with non-negative
integer weights (parallel edges, self-loops and zero weights allowed).

Algorithm: parse the whole case with `map(int, data.split())`, build an
adjacency list of `(to, weight)` pairs, and group queries by source
(merging repeated pairs; `s == t` answers 0 directly). For each distinct
source, run one binary-heap Dijkstra (`heapq`) with exact Python integers —
no floats anywhere, so answers past 2^53 stay exact — and stop as soon as
every target asked from that source has been settled. Unreached targets
answer -1. A shared distance array is reset through a touched-node list,
so many-source cases avoid allocating a fresh size-N list per source.

Run: the program reads the single case file from `$MAKEFUN_INPUT_DIR`
(default `/input`) and writes `<id>.out` to `$MAKEFUN_OUTPUT_DIR`
(default `/output`):

    python3.13 -P -s main.py

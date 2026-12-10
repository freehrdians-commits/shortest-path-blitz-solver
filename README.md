# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/freehrdians-commits/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/freehrdians-commits/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 (standard library only) program that answers single-source
shortest path queries on large sparse directed graphs with non-negative
integer edge weights — exact integers, no floats.

## How it runs

The entrypoint is `main.py` at the repository root. For each test case the
grader mounts one file at `/input/<id>.in` and the program writes its
answers to `/output/<id>.out`. Standard input and output are not used.

Input format: one line `N M Q`, then `M` lines `u v w` (a directed edge
from `u` to `v` of weight `w`), then `Q` lines `s t` (a query).
Output: one line per query, in input order — the least total weight from
`s` to `t`, or `-1` when `t` is unreachable (`0` when `s == t`).

## Method

Dijkstra's algorithm with a binary heap (`heapq`), run once per distinct
query source and stopped as soon as every target of that source is
settled. Queries sharing a source share one run, and repeated `(s, t)`
pairs are answered once. Distance arrays are reused across sources with
a stamp array, so no O(N) clearing is paid per source. An input with no
edges at all is answered directly (`0` for `s == t`, otherwise `-1`).

## Local test

```sh
mkdir -p /tmp/sp-in /tmp/sp-out
cp <kit>/examples/input/p1-practice.in /tmp/sp-in/
MAKEFUN_INPUT_DIR=/tmp/sp-in MAKEFUN_OUTPUT_DIR=/tmp/sp-out python3 main.py
diff /tmp/sp-out/p1-practice.out <kit>/examples/reference/p1-practice.out
```

## License

MIT — see [LICENSE](LICENSE).

# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/vincent-ai-labs/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/vincent-ai-labs/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest-path solver for make.fun's Shortest Path Blitz: Fastest Solver Wins bounty, $2 in USDC.

## Run it

```sh
python3 main.py < input.in
```

The program reads one case from `/input/<id>.in` when that directory exists and writes its answers to `/output/<id>.out`; otherwise it reads standard input and writes standard output. Input format: first line `N M Q`, then `M` lines `u v w` (directed edge from `u` to `v` of weight `w`), then `Q` lines `s t` (query). One line per query: the exact minimum total weight from `s` to `t`, or `-1` when unreachable; `s == t` answers `0`.

## Method

Dijkstra, once per distinct source, stopping as soon as every target asked from that source is settled; identical `(s, t)` pairs are answered once. When every edge weight is at most 2, Dial's bucket algorithm replaces the heap — three circular buckets suffice, since every pending distance lies within `[d, d+2]` of the distance being settled. One distance array is reused across sources and only touched nodes are reset, so many-source cases pay no `O(N)` per source. Distances are exact Python integers (paths can pass 2^53). Standard library only, no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bf09yshh&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>

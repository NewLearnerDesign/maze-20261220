# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/NewLearnerDesign/maze-20261220/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/NewLearnerDesign/maze-20261220/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Bounty: https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447

Side-job entry ($2.01 pool, top 3 paid $1.01 / $0.60 / $0.40, free
entry verified `entry_fee: null`, closes 21 Dec 2026 14:00 UTC /
21:00 WIB, least total CPU time over 64 hidden mazes wins).

`main.py`: bit-parallel BFS — each maze is one Python-int bitboard
with guard columns, so one BFS layer is five bigint ops and visited
cells are removed from the board instead of tracked in a seen set.
Rows convert to bits via `bytes.translate` + `int(..., 2)` at C
speed. Reads `/input/<id>.in` → `/output/<id>.out` when present,
otherwise stdin (batch `T` + `R C` blocks, single `R C`, or bare
grid) → stdout. Sample verified exact (8 / -1), 300 random mazes
match a deque-BFS reference, 64 mazes of 120x120 solve in ~0.07 s
locally.

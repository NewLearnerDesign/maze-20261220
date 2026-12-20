#!/usr/bin/env python3
"""Fastest maze shortest-path solver: bit-parallel BFS over Python ints.

Each maze becomes one big integer bitboard with a guard column on both
sides, so one BFS layer is five bigint ops:
    frontier = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & open & ~seen
Rows are converted to bits with bytes.translate + int(..., 2), both C
speed, instead of a per-cell Python loop.

Input formats handled (brief: one grid maze, hidden set of 64 mazes):
  * /input/<id>.in files  -> /output/<id>.out, one answer per file
  * stdin batch:  T, then T blocks of "R C" + R grid lines
  * stdin single: "R C" + R grid lines, or bare grid lines
Grid chars: '#' wall, '.' open, 'S' start, 'E' exit.
Output: minimum 4-directional steps S->E, or -1 when unreachable.
"""
import os
import sys
from glob import glob

# byte -> bit char: open/start/exit = '1', everything else '0'
_TABLE = bytes(49 if c in b".SE" else 48 for c in range(256))


def solve_rows(rows):
    """rows: list[bytes] of equal length. Return shortest steps or -1."""
    r_count = len(rows)
    c_count = len(rows[0])
    width = c_count + 2  # guard columns stop left/right wrap
    open_bits = 0
    start = exit_bit = 0
    for r, row in enumerate(rows):
        base = r * width + 1
        open_bits |= int(row.translate(_TABLE), 2) << base
        s = row.find(83)  # 'S'
        if s >= 0:
            start = 1 << (base + (c_count - 1 - s))
        e = row.find(69)  # 'E'
        if e >= 0:
            exit_bit = 1 << (base + (c_count - 1 - e))
    if not start or not exit_bit:
        return -1
    if start == exit_bit:
        return 0
    frontier = start
    open_bits &= ~start
    dist = 0
    while frontier:
        dist += 1
        frontier = (
            (frontier << 1) | (frontier >> 1)
            | (frontier << width) | (frontier >> width)
        ) & open_bits
        if frontier & exit_bit:
            return dist
        open_bits &= ~frontier  # visited cells leave the board
    return -1


def parse(data):
    """Parse bytes in any supported layout -> list of answers."""
    lines = [ln.strip() for ln in data.split(b"\n")]
    lines = [ln for ln in lines if ln]
    if not lines:
        return []
    answers = []
    i = 0
    # Batch header: single integer T followed by R C blocks.
    first = lines[0].split()
    if len(first) == 1 and first[0].isdigit() and len(lines) > 1 \
            and len(lines[1].split()) == 2:
        i = 1
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            r_count = int(parts[0])
            rows = lines[i + 1:i + 1 + r_count]
            i += 1 + r_count
        elif len(parts) == 1 and parts[0].isdigit():
            i += 1
            continue
        else:  # bare grid: consume consecutive grid-looking lines
            rows = []
            while i < len(lines) and not lines[i].split()[0].isdigit():
                rows.append(lines[i])
                i += 1
        if rows:
            answers.append(solve_rows(rows))
    return answers


def main():
    inputs = sorted(glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, "rb") as fh:
                answers = parse(fh.read())
            name = os.path.basename(path)[:-3] + ".out"
            with open(os.path.join("/output", name), "w") as fh:
                fh.write("\n".join(map(str, answers)) + "\n")
    else:
        answers = parse(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(map(str, answers)) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()

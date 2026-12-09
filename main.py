"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads a batch of mazes (T, then per maze "R C" plus R rows of '.', '#', 'S',
'E') and prints one line per maze: the fewest 4-directional steps from 'S'
to 'E', or -1 when unreachable.

Grading mode: reads the single test file from /input/<id>.in and writes the
answers to /output/<id>.out. When /input holds no test file, reads standard
input and writes standard output instead (the public sample check).

Speed: bidirectional breadth-first search over a flat grid padded with
walls, level by level, expanding from 'S' and from 'E' in lockstep. The two
frontiers meet in the middle, so open grids cost roughly the square root of
a one-sided search, and a side boxed into a small pocket empties at once.
"""

import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def _solve_one(grid, w):
    """Shortest S->E distance in one padded flat grid, or -1.

    One distance array holds both searches: a cell reached from 'S' stores
    its depth + 1 (positive), a cell reached from 'E' stores -(depth + 1),
    unvisited cells store 0. Walls stay 0 and are filtered by the grid.
    """
    n = len(grid)
    s = grid.find(START)
    e = grid.find(EXIT)
    dc = [0] * n
    dc[s] = 1
    dc[e] = -1
    fs = [s]
    fe = [e]
    g = grid
    wall = 35  # ord('#'), bound local for the hot loop
    while fs and fe:
        # Expand one level from S. A meeting found here is exact: any
        # candidate in this phase is at most 2r-1 with r the round, and the
        # true answer L has r = ceil(L/2), so a candidate here equals L.
        nd = dc[fs[0]]
        nxt = []
        ap = nxt.append
        for u in fs:
            v = u - 1
            d = dc[v]
            if d < 0:
                return nd - d - 1
            if d == 0 and g[v] != wall:
                dc[v] = nd + 1
                ap(v)
            v = u + 1
            d = dc[v]
            if d < 0:
                return nd - d - 1
            if d == 0 and g[v] != wall:
                dc[v] = nd + 1
                ap(v)
            v = u - w
            d = dc[v]
            if d < 0:
                return nd - d - 1
            if d == 0 and g[v] != wall:
                dc[v] = nd + 1
                ap(v)
            v = u + w
            d = dc[v]
            if d < 0:
                return nd - d - 1
            if d == 0 and g[v] != wall:
                dc[v] = nd + 1
                ap(v)
        fs = nxt
        if not fs:
            return -1
        # Expand one level from E. Candidates here can overshoot L by one
        # within the phase, so take the minimum over the whole level.
        nd = -dc[fe[0]]
        nxt = []
        ap = nxt.append
        best = 1 << 30
        for u in fe:
            v = u - 1
            d = dc[v]
            if d > 0:
                c = nd + d - 1
                if c < best:
                    best = c
            elif d == 0 and g[v] != wall:
                dc[v] = -(nd + 1)
                ap(v)
            v = u + 1
            d = dc[v]
            if d > 0:
                c = nd + d - 1
                if c < best:
                    best = c
            elif d == 0 and g[v] != wall:
                dc[v] = -(nd + 1)
                ap(v)
            v = u - w
            d = dc[v]
            if d > 0:
                c = nd + d - 1
                if c < best:
                    best = c
            elif d == 0 and g[v] != wall:
                dc[v] = -(nd + 1)
                ap(v)
            v = u + w
            d = dc[v]
            if d > 0:
                c = nd + d - 1
                if c < best:
                    best = c
            elif d == 0 and g[v] != wall:
                dc[v] = -(nd + 1)
                ap(v)
        if best < 1 << 30:
            return best
        fe = nxt
    return -1


def solve_all(data):
    """Solve every maze in one input batch; return the answer text."""
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    append = out.append
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        top = b"#" * w
        # Padded grid in one join: '#' + row + '#' per row, wall rows top/bottom.
        # Rows are joined with '##': each row keeps its own trailing '#'
        # and the next row its own leading '#'.
        grid = top + b"#" + b"##".join(toks[idx:idx + r]) + b"#" + top
        idx += r
        append(str(_solve_one(grid, w)))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    in_files = [nm for nm in names if nm.endswith(".in")]
    if in_files:
        with open(os.path.join("/input", in_files[0]), "rb") as f:
            data = f.read()
        out_path = "/output/" + in_files[0][:-3] + ".out"
    else:
        data = sys.stdin.buffer.read()
        out_path = None
    result = solve_all(data)
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(result.encode())
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()

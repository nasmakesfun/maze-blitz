"""Fastest Python solver for 64-Maze Blitz (make.fun).

Reads the batch of mazes from /input/<id>.in (the only file in /input)
and writes one answer line per maze to /output/<id>.out: the fewest
4-directional steps from 'S' to 'E', or -1 when unreachable.

Method: hybrid. The primary engine is a bidirectional whole-grid
bitboard BFS: one Python int holds the whole maze, one guard bit per
row, so one layer expansion is four shifts, three ors and one and
for the entire frontier. When the wavefront stays thin (long narrow
corridors), it bails out to a per-cell bidirectional BFS, which
solves those mazes from scratch.

Local testing only: pass input and output paths as argv, e.g.
python3 main.py sample.in sample.out
"""

import os
import sys

# '#' -> '0', everything else ('.', 'S', 'E') -> '1'.
_T01 = bytes(48 if i == 35 else 49 for i in range(256))
# '#' -> wall marker 3 for the per-cell engine.
_TABLE = bytes(3 if i == 35 else 0 for i in range(256))

# Bail out of the bitboard engine after this many consecutive thin
# samples (sampled every _SAMPLE_EVERY expansions).
_SAMPLE_EVERY = 16
_BAIL_SAMPLES = 3
_BAIL_WIDTH = 8


def bfs_bits(open_grid, sbit, ebit, st):
    """Bidirectional whole-grid bitboard BFS. Returns the distance,
    -1 when unreachable, or None when the wavefront stays thin (the
    caller falls back to the per-cell engine)."""
    us = open_grid & ~sbit
    ue = open_grid & ~ebit
    vs = sbit
    ve = ebit
    fs = sbit
    fe = ebit
    ds = de = 0
    thin = 0
    while fs and fe:
        if ds <= de:
            ds += 1
            ns = (((fs >> 1) | (fs << 1) | (fs >> st) | (fs << st)) & us)
            if ns & ve:
                return ds + de
            if not ns:
                return -1
            us &= ~ns
            vs |= ns
            fs = ns
        else:
            de += 1
            ne = (((fe >> 1) | (fe << 1) | (fe >> st) | (fe << st)) & ue)
            if ne & vs:
                return ds + de
            if not ne:
                return -1
            ue &= ~ne
            fe = ne
            ve |= ne
        if (ds + de) & (_SAMPLE_EVERY - 1) == 0:
            if fs.bit_count() <= _BAIL_WIDTH and fe.bit_count() <= _BAIL_WIDTH:
                thin += 1
                if thin >= _BAIL_SAMPLES:
                    return None
            else:
                thin = 0
    return -1


def bfs_cells(grid, s, e, w):
    """Per-cell engine: bidirectional BFS, one Python step per cell."""
    seen = bytearray(grid.translate(_TABLE))
    seen[s] = 1
    seen[e] = 2
    qs = [s]
    qe = [e]
    ds = de = 0
    aps = qs.append
    ape = qe.append
    while qs and qe:
        if len(qs) <= len(qe):
            layer = qs[:]
            del qs[:]
            ds += 1
            for u in layer:
                v = u - w
                f = seen[v]
                if not f:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
                v = u + w
                f = seen[v]
                if not f:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
                v = u - 1
                f = seen[v]
                if not f:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
                v = u + 1
                f = seen[v]
                if not f:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
        else:
            layer = qe[:]
            del qe[:]
            de += 1
            for u in layer:
                v = u - w
                f = seen[v]
                if not f:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
                v = u + w
                f = seen[v]
                if not f:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
                v = u - 1
                f = seen[v]
                if not f:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
                v = u + 1
                f = seen[v]
                if not f:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
    return -1


def solve(data):
    toks = data.split()
    t = int(toks[0])
    k = 1
    out = []
    for _ in range(t):
        r = int(toks[k])
        c = int(toks[k + 1])
        k += 2
        w = c + 2
        rows = toks[k:k + r]
        k += r
        sr = sc = er = ec = -1
        for i, row in enumerate(rows):
            j = row.find(83)
            if j >= 0:
                sr, sc = i, j
            j = row.find(69)
            if j >= 0:
                er, ec = i, j
        st = c + 1
        # Rows in reverse order, each with a '#' guard bit ahead of
        # it: int(s, 2) then has bit r*st+(c-1-j) = cell (r, j) (columns
        # mirrored) and bit r*st+c = 0 (guard, always closed).
        sgrid = b"".join(b"#" + row for row in rows[::-1])
        sgrid = sgrid.translate(_T01)
        open_grid = int(sgrid, 2)
        d = bfs_bits(open_grid, 1 << (sr * st + (c - 1 - sc)),
                     1 << (er * st + (c - 1 - ec)), st)
        if d is None:
            wall = b"#" * w
            grid = wall + b"".join(b"#" + row + b"#" for row in rows) + wall
            d = bfs_cells(grid, (sr + 1) * w + sc + 1,
                          (er + 1) * w + ec + 1, w)
        out.append(str(d))
    return ("\n".join(out) + "\n").encode()


def main():
    if len(sys.argv) > 1:
        inp = sys.argv[1]
        outp = sys.argv[2]
    else:
        names = sorted(os.listdir("/input"))
        inp = "/input/" + names[0]
        outp = "/output/" + names[0][:-3] + ".out"
    with open(inp, "rb") as f:
        data = f.read()
    res = solve(data)
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "wb") as f:
        f.write(res)


if __name__ == "__main__":
    main()

"""Fastest Python solver for 64-Maze Blitz (make.fun).

Reads the batch of mazes from /input/<id>.in (the only file in /input)
and writes one answer line per maze to /output/<id>.out: the fewest
4-directional steps from 'S' to 'E', or -1 when unreachable.

Method: bidirectional breadth-first search over a flat grid padded
with walls. The grid is one bytes object, walls are pre-marked in a
bytearray (3), and each side marks the cells it reaches (1 from 'S',
2 from 'E'). Frontiers are plain lists, one layer at a time, and the
smaller frontier expands first, so a start or exit sealed inside a
small walled pocket ends the search after that pocket alone. The two
searches meet when one side reaches a cell marked by the other.

Local testing only: pass input and output paths as argv, e.g.
python3 main.py sample.in sample.out
"""

import os
import sys

_TABLE = bytes(3 if i == 35 else 0 for i in range(256))


def bfs(grid, s, e, w):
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
                if f == 0:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
                v = u + w
                f = seen[v]
                if f == 0:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
                v = u - 1
                f = seen[v]
                if f == 0:
                    seen[v] = 1
                    aps(v)
                elif f == 2:
                    return ds + de
                v = u + 1
                f = seen[v]
                if f == 0:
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
                if f == 0:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
                v = u + w
                f = seen[v]
                if f == 0:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
                v = u - 1
                f = seen[v]
                if f == 0:
                    seen[v] = 2
                    ape(v)
                elif f == 1:
                    return ds + de
                v = u + 1
                f = seen[v]
                if f == 0:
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
        s = e = -1
        for i, row in enumerate(rows):
            j = row.find(83)
            if j >= 0:
                s = (i + 1) * w + j + 1
            j = row.find(69)
            if j >= 0:
                e = (i + 1) * w + j + 1
        wall = b"#" * w
        grid = wall + b"".join(b"#" + row + b"#" for row in rows) + wall
        out.append(str(bfs(grid, s, e, w)))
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

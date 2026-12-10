# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/nasmakesfun/maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/nasmakesfun/maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz bounty on make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): write a fast Python 3.13 exact shortest-path solver for batches of grid mazes.

## What it does

`main.py` (standard library only, no network) solves each maze with a
bidirectional breadth-first search over a flat grid padded with walls.
The whole input file is parsed as bytes, walls are pre-marked in a
bytearray, and each side marks the cells it reaches, expanding the
smaller frontier first layer by layer. That keeps the search small on
open grids and ends it after a walled pocket alone when the start or
exit is sealed inside one, instead of sweeping the whole maze.

## File I/O contract

The program reads a file and writes a file. Standard input and output
are not used. It reads `/input/<id>.in` (the only file in `/input`) and
writes `/output/<id>.out`. Input format: first line `T`, then per maze
a line `R C` followed by `R` lines of `C` characters (`.`, `#`, `S`,
`E`). Output: `T` lines, the fewest 4-directional steps from `S` to
`E` per maze, or `-1` when unreachable, in input order.

## Run

```sh
python3 main.py
```

For local testing only, input and output paths can be passed as
arguments: `python3 main.py sample.in sample.out`.

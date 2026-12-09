[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/samidyt/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/samidyt/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver

A fast exact shortest-path solver for batches of up to 64 grid mazes,
written for the [64-Maze Blitz bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
on make.fun. Python 3.13, standard library only.

## Input / output

- Grading: reads the batch from `/input/<id>.in`, writes one answer per
  maze to `/output/<id>.out`.
- Sample check: with no file in `/input`, reads standard input and writes
  standard output.

Input format: line 1 is `T` (1..64). Each maze starts with `R C`
(2 <= R, C <= 120), followed by `R` lines of `C` characters: `.` open,
`#` wall, `S` start, `E` exit. Output is one line per maze: the minimum
number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

## How it is fast

Bidirectional breadth-first search over a flat grid padded with walls,
level by level, expanding from `S` and from `E` in lockstep. One distance
array holds both searches (positive from `S`, negative from `E`), so a
meeting cell gives the exact shortest distance. Open grids cost roughly
half a one-sided search, and a side boxed into a small pocket empties at
once instead of flooding the whole grid.

## Try it

```sh
printf '2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n' | python3 main.py
# 8
# -1
```

## License

MIT — see [LICENSE](LICENSE).

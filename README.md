# makefun-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kingderuk/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kingderuk/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An exact maze solver for make.fun’s 64-Maze Blitz, where the least CPU time among fully correct entries wins. main.py (Python 3.13, standard library only) reads a batch of up to 64 mazes and answers each with the fewest steps from S to E (or -1). Each maze becomes one flat bytearray padded with a border of walls — the input’s own line breaks turn into the right-hand wall, so neighbour checks need no bounds tests — and a bidirectional breadth-first search expands the smaller frontier layer by layer; the moment the two searches touch, the step count is exact, and a maze whose frontier empties answers -1. The solver was built with Google Antigravity (agy) on the entrant’s instruction and verified independently against a plain deque BFS on synthetic batches (dense, serpentine, pocket and open mazes up to 250,000 cells). No network, no randomness, the same answers on every run.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=6hw7pzx3&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>

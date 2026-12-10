# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), in Python 3.12+ (standard library only).

## Layout

```
days/dayNN/solution.py   # parse(), part1(), part2() for each day
days/dayNN/example.txt   # example input from the puzzle text
days/dayNN/input.txt     # your personal input (git-ignored)
utils/                   # shared helpers: input parsing, grids, ...
templates/solution.py    # starting point for a new day
run.py                   # runner
new_day.py               # scaffolds a new day
```

## Usage

```sh
python new_day.py 2          # create days/day02/ from the template
python run.py 2 --example    # run against example.txt
python run.py 2              # run against input.txt
python run.py                # run every day
```

Puzzle inputs are not committed, per the [Advent of Code FAQ](https://adventofcode.com/about#faq_copying).
Put your own input in `days/dayNN/input.txt` to run a solution.

## Progress

| Day | Title      | Part 1 | Part 2 |
|----:|------------|:------:|:------:|
|   1 | Dusty Shed |   ⭐   |   ⭐   |
|   2 | Fulminating Farmland |   ⭐   |   ⭐   |
|   3 | Foggy Forest |   ⭐   |      |

"""Run Advent of Code solutions.

    python run.py 1             # run day 1 on input.txt
    python run.py 1 --example   # run day 1 on example.txt
    python run.py               # run every day that has a solution
"""

import argparse
import importlib
import time

from utils.parsing import DAYS_DIR, read_input


def run_day(day: int, example: bool) -> None:
    module = importlib.import_module(f"days.day{day:02d}.solution")
    data = module.parse(read_input(day, example))

    print(f"Day {day:02d}{' (example)' if example else ''}")
    for part in ("part1", "part2"):
        start = time.perf_counter()
        answer = getattr(module, part)(data)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  {part}: {answer}  ({elapsed_ms:.1f} ms)")


def available_days() -> list[int]:
    return sorted(
        int(path.parent.name.removeprefix("day"))
        for path in DAYS_DIR.glob("day*/solution.py")
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("day", type=int, nargs="?", help="day to run (default: all)")
    parser.add_argument("-e", "--example", action="store_true", help="use example.txt")
    args = parser.parse_args()

    for day in [args.day] if args.day else available_days():
        run_day(day, args.example)


if __name__ == "__main__":
    main()

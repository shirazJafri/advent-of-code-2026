"""Day 3: TITLE"""

from utils.grid import parse_grid  # noqa: F401


def parse(text: str):
    return parse_grid(text)


def part1(data) -> int:
    rows = len(data)
    cols = len(data[0]) if rows > 0 else 0

    number_of_squares = 0
    for row in range(rows):
        for col in range(cols):
            if data[row][col] == "#":
                max_size = min(rows - row, cols - col)

                for size in range(1, max_size):
                    if (
                        data[row][col + size] == "#"
                        and data[row + size][col] == "#"
                        and data[row + size][col + size] == "#"
                    ):
                        number_of_squares += 1

    return number_of_squares


def part2(data) -> int:
    return 0

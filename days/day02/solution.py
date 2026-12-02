"""Day 2: Fulminating Farmland"""

from utils import ints, lines  # noqa: F401


def parse(text: str):
    return lines(text)


def part1(data) -> int:
    program = data[0]
    repeating_pattern = "roygbv"
    waypoints = repeating_pattern * len(program) * len(repeating_pattern)

    pos = 0
    total_dist = 0
    for instr in program:
        # Store position started out with to calculate distance
        initial_pos = pos

        # For duplication in the program, advance position
        if waypoints[pos] == instr:
            pos += 1

        while waypoints[pos] != instr and pos < len(waypoints):
            pos += 1

        total_dist += pos - initial_pos

    return total_dist


def part2(data) -> int:
    return 0

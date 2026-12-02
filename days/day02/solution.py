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
    program = list(data[0])
    repeating_pattern = "roygbv"
    waypoints = repeating_pattern * len(program) * len(repeating_pattern)

    distance = 0
    pos = 0
    while pos < len(waypoints) and program:
        waypoint = waypoints[pos]
        max_distance = 0
        if waypoint in program:
            initial_pos = pos
            pos = waypoints.find(waypoint, initial_pos + 1)
            max_distance = pos - initial_pos
            program.remove(waypoint)
        else:
            instruction_set = set(program)
            initial_pos = pos
            for instr in instruction_set:
                pos = max(pos, waypoints.find(instr, initial_pos))
                max_distance = max(max_distance, pos - initial_pos)
            program.remove(waypoints[pos])
        distance += max_distance

    return distance

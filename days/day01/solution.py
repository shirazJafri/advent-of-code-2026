import heapq

from utils import ints


def parse(text: str) -> list[int]:
    return ints(text)


def get_number_counts(nums: list[int]) -> list[tuple]:
    result = {}

    for num in nums:
        result[num] = result.get(num, 0) + 1

    heap = [(-value, key) for key, value in result.items()]

    return heap


def invert_values(commons: list[(int, int)]) -> list[int, int]:
    return [(key, -value) for value, key in commons]


def get_result(commons: list[int, int]) -> int:
    result = 1

    for container_id_num, _ in commons:
        result *= container_id_num

    return result


def part1(inputs: list[int]) -> int:
    heap = get_number_counts(inputs)

    most_commons = heapq.nsmallest(3, heap)
    most_commons = invert_values(most_commons)

    return get_result(most_commons)


def part2(inputs: list[int]) -> int:
    heap = get_number_counts(inputs)

    least_commons = heapq.nlargest(3, heap)
    least_commons = invert_values(least_commons)

    return get_result(least_commons)

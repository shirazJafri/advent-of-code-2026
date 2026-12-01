"""2D grid helpers. Coordinates are (row, col)."""

from collections.abc import Iterator

Point = tuple[int, int]
Grid = dict[Point, str]

# Up, right, down, left
DIRS4: list[Point] = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIRS8: list[Point] = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def parse_grid(text: str) -> Grid:
    """Parse a block of text into a {(row, col): char} dict."""
    return {
        (r, c): ch
        for r, line in enumerate(text.splitlines())
        for c, ch in enumerate(line)
    }


def neighbors(point: Point, diagonal: bool = False) -> Iterator[Point]:
    """Yield the 4 (or 8 with diagonal=True) neighbours of a point."""
    r, c = point
    for dr, dc in DIRS8 if diagonal else DIRS4:
        yield r + dr, c + dc

"""2D grid helpers. Coordinates are (row, col); access as grid[r][c]."""

from collections.abc import Iterator

Point = tuple[int, int]
Grid = list[list[str]]

# Up, right, down, left
DIRS4: list[Point] = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIRS8: list[Point] = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def parse_grid(text: str) -> Grid:
    """Parse a block of text into a 2D list of chars, indexed grid[row][col]."""
    return [list(line) for line in text.splitlines()]


def in_bounds(grid: Grid, point: Point) -> bool:
    """True if point lies inside the grid.

    Use this instead of try/except IndexError: negative indices don't raise
    in Python, they silently wrap to the other side of the grid.
    """
    r, c = point
    return 0 <= r < len(grid) and 0 <= c < len(grid[r])


def neighbors(
    point: Point, diagonal: bool = False, *, grid: Grid | None = None
) -> Iterator[Point]:
    """Yield the 4 (or 8 with diagonal=True) neighbours of a point.

    Pass grid= to skip neighbours that fall outside it.
    """
    r, c = point
    for dr, dc in DIRS8 if diagonal else DIRS4:
        p = (r + dr, c + dc)
        if grid is None or in_bounds(grid, p):
            yield p

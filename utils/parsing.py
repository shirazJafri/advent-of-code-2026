"""Input loading and common text parsing helpers."""

import re
from pathlib import Path

DAYS_DIR = Path(__file__).resolve().parent.parent / "days"

_INT_RE = re.compile(r"-?\d+")


def read_input(day: int, example: bool = False) -> str:
    """Return the raw puzzle input for `day` (or its example), trailing newline stripped."""
    name = "example.txt" if example else "input.txt"
    path = DAYS_DIR / f"day{day:02d}" / name
    if not path.exists():
        raise FileNotFoundError(f"Missing {path} - paste your puzzle input there.")
    return path.read_text().rstrip("\n")


def lines(text: str) -> list[str]:
    """Split text into lines."""
    return text.splitlines()


def ints(text: str) -> list[int]:
    """Extract every integer (including negatives) from text, in order."""
    return [int(n) for n in _INT_RE.findall(text)]


def blocks(text: str) -> list[str]:
    """Split text into blank-line separated blocks."""
    return text.split("\n\n")

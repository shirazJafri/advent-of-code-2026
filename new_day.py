"""Scaffold a new day from the template.

    python new_day.py 2
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: python new_day.py <day>")

    day = int(sys.argv[1])
    day_dir = ROOT / "days" / f"day{day:02d}"
    if day_dir.exists():
        sys.exit(f"{day_dir.relative_to(ROOT)} already exists")

    day_dir.mkdir(parents=True)
    template = (ROOT / "templates" / "solution.py").read_text()
    (day_dir / "solution.py").write_text(template.replace("{day}", str(day)))
    for name in ("__init__.py", "input.txt", "example.txt"):
        (day_dir / name).touch()

    print(f"Created {day_dir.relative_to(ROOT)}/ - paste your input into input.txt and example.txt")


if __name__ == "__main__":
    main()

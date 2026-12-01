"""Advent of Code Day 1: Dusty Shed

Run with:
    python solution.py           # uses input.txt
    python solution.py example   # uses example.txt
"""

import sys
from collections import Counter
from math import prod
from pathlib import Path

# Make the common folder importable no matter where this is run from.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.helpers import get_input_path, read_ints, timed


@timed
def part1(ids: list[int]) -> int:
    """Multiply together the three most common IDs."""
    top_three = [id_ for id_, _count in Counter(ids).most_common(3)]
    return prod(top_three)


@timed
def part2(ids: list[int]) -> int:
    """Multiply together the three least common IDs."""
    top_three = [id_ for id_, _count in Counter(ids).most_common()[-3:]]
    return prod(top_three)


def main() -> None:
    ids = read_ints(get_input_path(__file__))
    part1(ids)
    part2(ids)


if __name__ == "__main__":
    main()
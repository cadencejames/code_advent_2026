"""Shared helpers for Advent of Code solutions."""

import sys
import time
from functools import wraps
from pathlib import Path


def get_input_path(script_file: str, name: str | None = None) -> Path:
    """Return the path to an input file that lives next to the calling script.

    If `name` is None, pick based on the command line: `python solution.py example`
    uses example.txt, anything else uses input.txt.
    """
    if name is None:
        name = "example.txt" if "example" in sys.argv[1:] else "input.txt"
    return Path(script_file).resolve().parent / name


def read_text(path: Path) -> str:
    """Whole file as a string, with trailing whitespace stripped."""
    return Path(path).read_text().strip()


def read_lines(path: Path) -> list[str]:
    """File as a list of lines (no blank lines at the ends)."""
    return read_text(path).splitlines()


def read_ints(path: Path) -> list[int]:
    """File with one integer per line, returned as a list of ints."""
    return [int(line) for line in read_lines(path)]


def read_grid(path: Path) -> list[list[str]]:
    """File as a 2D grid of characters."""
    return [list(line) for line in read_lines(path)]


def read_blocks(path: Path) -> list[list[str]]:
    """File split into blocks separated by blank lines, each a list of lines."""
    return [block.splitlines() for block in read_text(path).split("\n\n")]

 
def timed(func):
    """Decorator that prints how long a function took."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__}: {result}  ({elapsed * 1000:.2f} ms)")
        return result

    return wrapper
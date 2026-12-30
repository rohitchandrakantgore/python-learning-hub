"""Demonstrate annotations, protocols, and a generic iterable parameter."""

from collections.abc import Iterable
from typing import Protocol


class Printable(Protocol):
    """Structural interface for values that provide a string representation."""

    def __str__(self) -> str: ...


def average(values: Iterable[float]) -> float:
    """Return the mean of an iterable, or zero for an empty iterable."""
    items = list(values)
    return sum(items) / len(items) if items else 0.0


def main() -> None:
    print(average([10, 20, 30]))


if __name__ == "__main__":
    main()

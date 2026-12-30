"""Show how a timing decorator wraps a function without hiding its signature."""

from collections.abc import Callable
from functools import wraps
from time import perf_counter
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def timed(function: Callable[P, R]) -> Callable[P, R]:
    """Return a wrapper that reports how long a function takes to run."""
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        started = perf_counter()
        result = function(*args, **kwargs)
        elapsed = perf_counter() - started
        print(f"{function.__name__} took {elapsed:.6f} seconds")
        return result

    return wrapper


@timed
def add(left: int, right: int) -> int:
    return left + right


def main() -> None:
    print(add(10, 20))


if __name__ == "__main__":
    main()

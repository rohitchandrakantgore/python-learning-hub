"""Demonstrate resource setup and cleanup through a context manager."""

from contextlib import contextmanager
from collections.abc import Iterator


@contextmanager
def temporary_name(name: str) -> Iterator[None]:
    """Run a block with setup and cleanup guaranteed by the context manager."""
    print(f"before: {name}")
    try:
        yield
    finally:
        print(f"after: {name}")


def main() -> None:
    with temporary_name("learning"):
        print("inside context")


if __name__ == "__main__":
    main()

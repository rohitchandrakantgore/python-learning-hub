"""Demonstrate importing a public helper from a local package."""

from greeting import greet


def main() -> None:
    print(greet("Rohit"))


if __name__ == "__main__":
    main()

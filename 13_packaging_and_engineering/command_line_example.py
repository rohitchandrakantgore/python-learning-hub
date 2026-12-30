"""Define a small argparse interface for a repeatable greeting tool."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser, including positional and optional arguments."""
    parser = argparse.ArgumentParser(description="Greet a Python learner.")
    parser.add_argument("name", help="Name to greet")
    parser.add_argument(
        "--times",
        type=int,
        default=1,
        choices=range(1, 6),
        help="Number of greetings",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    for _ in range(args.times):
        print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()

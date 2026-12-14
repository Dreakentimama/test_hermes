#!/usr/bin/env python3
"""Minimal starter for test_hermes."""

import argparse


def greet(name: str = "world") -> str:
    """Return a greeting for name."""
    return f"Hello, {name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="?", default="world", help="who to greet")
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()
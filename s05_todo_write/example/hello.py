#!/usr/bin/env python3
"""
hello.py - Small refactoring demo target for s05_todo_write.

Kept intentionally trivial: the point of the exercise is the refactor
itself (type hints, docstrings, main guard), not the behavior.
"""


def greet(name: str) -> None:
    """Print a greeting for ``name``.

    Args:
        name: The name to greet.
    """
    message: str = "Hello, " + name
    print(message)


def main() -> None:
    """Entry point: greet the default name."""
    greet("Claude")


if __name__ == "__main__":
    main()

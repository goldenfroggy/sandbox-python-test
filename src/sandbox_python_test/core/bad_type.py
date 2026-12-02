"""Red-test pyright bypass."""

from __future__ import annotations


def bad_return() -> int:
    return "not an int"

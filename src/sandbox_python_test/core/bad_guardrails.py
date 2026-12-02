"""Red-test guardrail bypass."""

from __future__ import annotations


def value() -> int:
    x = 1  # noqa: F841
    return 1

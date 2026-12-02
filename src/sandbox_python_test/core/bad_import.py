"""Red-test illegal core->infra import."""

from __future__ import annotations

from sandbox_python_test.infra.helper import VALUE


def read_value() -> int:
    return VALUE

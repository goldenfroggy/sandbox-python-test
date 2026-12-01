"""Smoke test for initial project setup."""

from __future__ import annotations

from sandbox_python_test import __version__


def test_package_version_is_set() -> None:
    assert __version__ == "0.1.0"

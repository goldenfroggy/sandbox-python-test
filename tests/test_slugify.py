"""Unit tests for the slugify utility."""

from __future__ import annotations

import pytest

from sandbox_python_test.core import slugify


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello World", "hello-world"),
        ("Café & Tiếng Việt: Đồng Nai!", "cafe-tieng-viet-dong-nai"),
        ("--Hello___World--", "hello-world"),
        ("Already-slugged", "already-slugged"),
        ("Python 3.10 & 3.12", "python-3-10-3-12"),
    ],
)
def test_slugify_basic(text: str, expected: str) -> None:
    assert slugify(text) == expected


@pytest.mark.parametrize("text", ["", "   ", "---!!!", "  ---!!!  "])
def test_slugify_empty_and_punctuation_only(text: str) -> None:
    assert slugify(text) == ""


def test_slugify_custom_separator() -> None:
    assert slugify("Hello World", separator="_") == "hello_world"


def test_slugify_truncates_without_trailing_separator() -> None:
    assert slugify("hello world", max_length=6) == "hello"


def test_slugify_does_not_truncate_within_limit() -> None:
    assert slugify("hello world", max_length=11) == "hello-world"


@pytest.mark.parametrize("separator", ["", "--", "a", "1", "—"])
def test_slugify_rejects_invalid_separator(separator: str) -> None:
    with pytest.raises(
        ValueError, match="separator must be a single non-alphanumeric ASCII character"
    ):
        slugify("hello", separator=separator)


@pytest.mark.parametrize("max_length", [0, -5])
def test_slugify_rejects_invalid_max_length(max_length: int) -> None:
    with pytest.raises(ValueError, match="max_length must be >= 1"):
        slugify("hello", max_length=max_length)

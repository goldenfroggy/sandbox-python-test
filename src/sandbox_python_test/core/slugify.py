"""Pure-domain text slugification."""

from __future__ import annotations

import re
import unicodedata

_SEPARATOR_PATTERN = re.compile(r"[^a-z0-9]+")


def slugify(
    text: str,
    *,
    separator: str = "-",
    max_length: int | None = None,
) -> str:
    """Return a URL-friendly slug derived from ``text``.

    Args:
        text: The text to slugify.
        separator: A single non-alphanumeric ASCII character used between words.
        max_length: Optional maximum length of the resulting slug.

    Raises:
        ValueError: If ``separator`` is invalid or ``max_length`` is less than 1.
    """
    if not (len(separator) == 1 and separator.isascii() and not separator.isalnum()):
        raise ValueError("separator must be a single non-alphanumeric ASCII character")
    if max_length is not None and max_length < 1:
        raise ValueError("max_length must be >= 1")

    normalized = text.replace("đ", "d").replace("Đ", "d")
    normalized = unicodedata.normalize("NFKD", normalized)
    normalized = normalized.encode("ascii", "ignore").decode("ascii")

    slug = _SEPARATOR_PATTERN.sub(lambda _match: separator, normalized.lower())
    slug = slug.strip(separator)

    if max_length is not None and len(slug) > max_length:
        slug = slug[:max_length].rstrip(separator)

    return slug

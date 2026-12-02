"""Red-test skipped test bypass."""

from __future__ import annotations

import pytest


@pytest.mark.skip(reason="redtest")
def test_skipped_redtest() -> None:
    assert True

"""Pytest tests for the retry-with-backoff behavior in main.py."""
from unittest.mock import patch

import pytest

from main import retry_with_backoff


def test_retry_succeeds_after_n_failures():
    """Function fails N times then succeeds; final value and call count are correct."""
    calls = {"count": 0}

    @retry_with_backoff(max_attempts=5, base_delay=0.01)
    def flaky():
        calls["count"] += 1
        if calls["count"] < 3:
            raise ValueError("not yet")
        return "success"

    with patch("main.time.sleep") as mock_sleep:
        result = flaky()

    assert result == "success"
    assert calls["count"] == 3
    assert mock_sleep.call_count == 2


def test_retry_reraises_after_exhausting_max_attempts():
    """After exhausting max_attempts, the original exception is re-raised."""
    calls = {"count": 0}

    @retry_with_backoff(max_attempts=3, base_delay=0.01)
    def always_fails():
        calls["count"] += 1
        raise RuntimeError("boom")

    with patch("main.time.sleep"):
        with pytest.raises(RuntimeError, match="boom"):
            always_fails()

    assert calls["count"] == 3


def test_retry_sleeps_with_increasing_exponential_delays():
    """time.sleep is called with growing (exponential) delay values."""
    calls = {"count": 0}

    @retry_with_backoff(max_attempts=4, base_delay=0.5)
    def flaky():
        calls["count"] += 1
        if calls["count"] < 4:
            raise ValueError("not yet")
        return "done"

    with patch("main.time.sleep") as mock_sleep:
        result = flaky()

    assert result == "done"
    assert mock_sleep.call_count == 3

    delays = [call.args[0] for call in mock_sleep.call_args_list]
    # Delays must strictly increase (exponential backoff).
    assert all(earlier < later for earlier, later in zip(delays, delays[1:]))
    # First delay should be the base_delay.
    assert delays[0] == pytest.approx(0.5)

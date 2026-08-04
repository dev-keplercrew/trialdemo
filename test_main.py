"""Unit tests for main.validate_input."""

import pytest

from main import validate_input


def test_empty_string_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        validate_input("")


def test_whitespace_only_string_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        validate_input("   ")


def test_none_raises_value_error():
    with pytest.raises(ValueError, match="None"):
        validate_input(None)


@pytest.mark.parametrize("value", [123, [1, 2]])
def test_non_string_input_raises_value_error(value):
    with pytest.raises(ValueError, match="malformed"):
        validate_input(value)


def test_valid_string_is_stripped():
    assert validate_input("  hello  ") == "hello"


def test_valid_string_unchanged():
    assert validate_input("hello") == "hello"

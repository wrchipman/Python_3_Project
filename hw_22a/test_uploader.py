from collections.abc import Iterator
from unittest.mock import MagicMock, call, patch

import pytest

import uploader


@pytest.fixture
def sleeps() -> Iterator[MagicMock]:
    with patch("uploader.time.sleep") as fake:
        yield fake


def test_first_try(sleeps: MagicMock) -> None:
    with patch("uploader.put", autospec=True) as put:
        assert uploader.upload_with_retry("a.txt") is True
    put.assert_called_once_with("a.txt")
    sleeps.assert_not_called()


def test_two_failures_then_success(sleeps: MagicMock) -> None:
    effects = [ConnectionError, ConnectionError, None]
    with patch("uploader.put", autospec=True, side_effect=effects) as put:
        assert uploader.upload_with_retry("a.txt") is True
    assert put.call_count == 3
    assert sleeps.call_args_list == [call(1), call(2)]


def test_every_try_fails(sleeps: MagicMock) -> None:
    with patch("uploader.put", autospec=True, side_effect=ConnectionError) as put:
        assert uploader.upload_with_retry("a.txt") is False
    assert put.call_count == 3
    assert sleeps.call_args_list == [call(1), call(2)]

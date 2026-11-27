from itertools import count

import pytest

from streams import moving_average, sliding_window, take


def test_windows() -> None:
    assert list(sliding_window([1, 2, 3, 4], 3)) == [(1, 2, 3), (2, 3, 4)]
    assert list(sliding_window([1], 1)) == [(1,)]


def test_short_sources() -> None:
    assert list(sliding_window([], 2)) == []
    assert list(sliding_window([1], 2)) == []


@pytest.mark.parametrize("k", [0, -1])
def test_invalid_window(k: int) -> None:
    with pytest.raises(ValueError):
        next(sliding_window(count(), k))


def test_moving_average() -> None:
    assert take(3, moving_average(count(1), 2)) == [1.5, 2.5, 3.5]

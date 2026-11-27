from collections.abc import Iterator
from itertools import count

import pytest

from streams import drop, take


def test_take_advances_existing_iterator() -> None:
    source = count(1)
    assert take(3, source) == [1, 2, 3]
    assert take(2, source) == [4, 5]


def test_zero_and_empty() -> None:
    assert take(0, count()) == []
    assert list(drop(0, [3])) == [3]
    assert list(drop(4, [])) == []
    assert list(drop(4, [1])) == []


def test_negative_counts() -> None:
    with pytest.raises(ValueError):
        take(-1, [])
    with pytest.raises(ValueError):
        drop(-1, [])


def test_drop_and_take_are_bounded() -> None:
    consumed: list[int] = []

    def source() -> Iterator[int]:
        for item in count():
            consumed.append(item)
            yield item

    remainder = drop(2, source())
    assert take(0, remainder) == []
    assert consumed == []
    assert take(3, remainder) == [2, 3, 4]
    assert consumed == [0, 1, 2, 3, 4]

from collections.abc import Iterator
from itertools import count

import pytest

from streams import chunked, sensor_packets, sensor_stream, take


def test_alarm_and_partial_packet() -> None:
    assert take(10, sensor_packets(sensor_stream(), 10, 18, 3)) == [
        (10, 11, 12),
        (13, 14, 15),
        (16, 17),
    ]


def test_only_initial_noise_is_dropped() -> None:
    readings = [2, 10, 3, 15, 18, 14]
    assert list(sensor_packets(readings, 10, 18, 2)) == [(10, 3), (15,)]


def test_empty_and_immediate_alarm() -> None:
    assert list(sensor_packets([], 10, 18, 2)) == []
    assert list(sensor_packets([2, 18, 12], 10, 18, 2)) == []
    assert list(sensor_packets([2, 4], 10, 18, 2)) == []


def test_packet_consumes_only_its_elements() -> None:
    consumed: list[int] = []

    def source() -> Iterator[int]:
        for value in count(8):
            consumed.append(value)
            yield value

    packets = sensor_packets(source(), 10, 18, 2)
    assert consumed == []
    assert next(packets) == (10, 11)
    assert consumed == [8, 9, 10, 11]
    assert list(packets) == [(12, 13), (14, 15), (16, 17)]
    assert consumed[-1] == 18


def test_invalid_settings() -> None:
    with pytest.raises(ValueError):
        next(chunked(count(), 0))
    with pytest.raises(ValueError):
        sensor_packets([], 18, 18, 2)

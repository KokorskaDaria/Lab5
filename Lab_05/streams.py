from collections import deque
from collections.abc import Callable, Iterable, Iterator
from itertools import accumulate, count, dropwhile, islice, takewhile
from operator import mul
from typing import TypeVar

T = TypeVar("T")


def fib_stream() -> Iterator[int]:
    current, following = 0, 1
    while True:
        yield current
        current, following = following, current + following


def naturals(start: int = 1) -> Iterator[int]:
    yield from count(start)


def take(n: int, items: Iterable[T]) -> list[T]:
    return list(islice(items, n))


def drop(n: int, items: Iterable[T]) -> Iterator[T]:
    return islice(items, n, None)


def sliding_window(items: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    if k <= 0:
        raise ValueError("Window size must be positive")
    source = iter(items)
    window = deque(islice(source, k), maxlen=k)
    if len(window) < k:
        return
    yield tuple(window)
    for item in source:
        window.append(item)
        yield tuple(window)


def moving_average(items: Iterable[int | float], k: int) -> Iterator[float]:
    for window in sliding_window(items, k):
        yield sum(window) / k


def prefix_sums(items: Iterable[int]) -> Iterator[int]:
    return accumulate(items)


def prefix_products(items: Iterable[int]) -> Iterator[int]:
    return accumulate(items, mul)


def take_until(items: Iterable[T], predicate: Callable[[T], bool]) -> Iterator[T]:
    return takewhile(lambda item: not predicate(item), items)


def skip_while(items: Iterable[T], predicate: Callable[[T], bool]) -> Iterator[T]:
    return dropwhile(predicate, items)


def chunked(items: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    if k <= 0:
        raise ValueError("Batch size must be positive")
    source = iter(items)
    while batch := tuple(islice(source, k)):
        yield batch


def sensor_packets(
    readings: Iterable[int], noise_floor: int, alarm: int, packet_size: int
) -> Iterator[tuple[int, ...]]:
    if noise_floor >= alarm:
        raise ValueError("Noise floor must be below the alarm threshold")
    clean = skip_while(readings, lambda reading: reading < noise_floor)
    safe = take_until(clean, lambda reading: reading >= alarm)
    return chunked(safe, packet_size)


def sensor_stream() -> Iterator[int]:
    yield 2
    yield 4
    yield from naturals(10)

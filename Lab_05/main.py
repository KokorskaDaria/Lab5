from streams import (
    drop,
    fib_stream,
    moving_average,
    naturals,
    prefix_products,
    prefix_sums,
    sensor_packets,
    sensor_stream,
    sliding_window,
    take,
)


def main() -> None:
    print("Fibonacci:", take(10, fib_stream()))
    print("Fibonacci after skipping five:", take(8, drop(5, fib_stream())))
    print("Natural numbers after skipping ten:", take(3, drop(10, naturals(0))))
    print("Window sums:", take(5, map(sum, sliding_window(naturals(), 3))))
    print("Moving averages:", take(5, moving_average(naturals(), 3)))
    print("Prefix sums:", list(prefix_sums([1, 2, 3, 4])))
    print("Prefix products:", list(prefix_products([1, 2, 3, 4])))
    print("Sensor packets:", take(10, sensor_packets(sensor_stream(), 10, 18, 3)))


if __name__ == "__main__":
    main()

from streams import naturals, prefix_products, prefix_sums, take


def test_prefix_sums() -> None:
    assert take(4, prefix_sums(naturals())) == [1, 3, 6, 10]


def test_prefix_products() -> None:
    assert list(prefix_products([1, 2, 3, 4])) == [1, 2, 6, 24]
    assert list(prefix_products([])) == []

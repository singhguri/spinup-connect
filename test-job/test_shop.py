from shop import total


def test_plain():
    assert total([{"price": 1000, "qty": 2}]) == 2699


def test_ten_percent():
    assert total([{"price": 1000, "qty": 10}], "TEN") == 9000


def test_free_from_fifty():
    assert total([{"price": 5000, "qty": 1}]) == 5000


def test_code_in_small_letters():
    assert total([{"price": 1000, "qty": 10}], "half") == 5000


def test_unknown_code_changes_nothing():
    assert total([{"price": 1000, "qty": 10}], "NOPE") == 10000


def test_empty_basket_ships_nothing():
    assert total([]) == 0

import pytest

from analytics import calculate_price_change


def test_calculate_price_change():
    prices = [{"close": 200}, {"close": 220}]
    assert calculate_price_change(prices) == 20


def test_calculate_price_change_empty():
    with pytest.raises(ValueError):
        calculate_price_change([])

import pytest

from analytics import (
    calculate_base_100,
    calculate_period_return,
    calculate_price_change,
    calculate_relative_performance,
)


def test_calculate_relative_performance_nominal():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_period_return_known_value():
    prices = [
        {"date": "2026-01-01", "ticker": "AAPL", "close": 250.0},
        {"date": "2026-01-02", "ticker": "AAPL", "close": 266.2},
    ]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_base_100_single_element():
    prices = [{"date": "2026-01-01", "ticker": "AAPL", "close": 250.0}]
    result = calculate_base_100(prices)
    assert len(result) == 1
    assert result[0]["value"] == pytest.approx(100.0)


def test_calculate_price_change_empty_raises():
    with pytest.raises(ValueError):
        calculate_price_change([])

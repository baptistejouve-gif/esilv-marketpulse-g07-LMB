import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    moving_average,
)


# Louis
def test_calculate_period_return_nominal():
    rows = [
        {"date": "2026-01-01", "close": 100.0},
        {"date": "2026-01-02", "close": 110.0},
    ]
    assert calculate_period_return(rows) == pytest.approx(10.0)


def test_calculate_relative_performance_known_value():
    assert calculate_relative_performance(0.12, 0.05) == pytest.approx(0.07)


def test_calculate_base_100_single_point():
    rows = [{"date": "2026-01-01", "ticker": "AAPL", "close": 250.0}]
    result = calculate_base_100(rows)
    assert len(result) == 1
    assert result[0]["value"] == pytest.approx(100.0)


def test_align_series_empty_input():
    aligned_a, aligned_b = align_series([], [])
    assert aligned_a == []
    assert aligned_b == []


# Baptiste
def test_align_series_common_dates():
    instrument = [{"date": "2026-09-01", "close": 100}]
    benchmark = [
        {"date": "2026-09-01", "close": 200},
        {"date": "2026-09-02", "close": 210},
    ]

    aligned_i, aligned_b = align_series(instrument, benchmark)

    assert aligned_i == instrument
    assert aligned_b == [benchmark[0]]


def test_calculate_period_return_known_value():
    prices = [{"close": 100}, {"close": 110}]
    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_base_100_single_price():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250}]
    assert calculate_base_100(prices)[0]["value"] == pytest.approx(100.0)


def test_calculate_period_return_zero_price():
    prices = [{"close": 0}, {"close": 110}]
    with pytest.raises(ZeroDivisionError):
        calculate_period_return(prices)


def test_moving_average_nominal():
    assert moving_average([10.0, 20.0, 30.0], 2) == [pytest.approx(15.0), pytest.approx(25.0)]


def test_moving_average_invalid_window_raises():
    with pytest.raises(ValueError):
        moving_average([10.0, 20.0], 0)


# Maxandre
def test_calculate_relative_performance_maxandre_nominal():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_period_return_maxandre_known_value():
    prices = [
        {"date": "2026-01-01", "ticker": "AAPL", "close": 250.0},
        {"date": "2026-01-02", "ticker": "AAPL", "close": 266.2},
    ]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_base_100_maxandre_single_element():
    prices = [{"date": "2026-01-01", "ticker": "AAPL", "close": 250.0}]
    result = calculate_base_100(prices)
    assert len(result) == 1
    assert result[0]["value"] == pytest.approx(100.0)


def test_calculate_period_return_maxandre_zero_raises():
    prices = [
        {"date": "2026-01-01", "close": 0.0},
        {"date": "2026-01-02", "close": 100.0},
    ]
    with pytest.raises(ZeroDivisionError):
        calculate_period_return(prices)


def test_calculate_spread_maxandre():
    from analytics import calculate_spread

    assert calculate_spread(105.0, 100.0) == pytest.approx(5.0)

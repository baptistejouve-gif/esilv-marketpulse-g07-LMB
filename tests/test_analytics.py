import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
)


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

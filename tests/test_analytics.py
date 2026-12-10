import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_calculate_period_return_nominal():
    rows = [{"date": "2026-01-01", "close": 100.0}, {"date": "2026-01-02", "close": 110.0}]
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

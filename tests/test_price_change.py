from analytics import calculate_price_change


def test_calculate_price_change():
    prices = [{"close": 200}, {"close": 220}]
    assert calculate_price_change(prices) == 20

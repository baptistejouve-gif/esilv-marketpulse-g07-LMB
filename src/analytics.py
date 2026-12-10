def index_by_date(prices):
    return {row["date"]: row for row in prices}


def align_series(instrument_prices, benchmark_prices):
    instrument_by_date = index_by_date(instrument_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(set(instrument_by_date) & set(benchmark_by_date))

    aligned_instrument = [instrument_by_date[date] for date in common_dates]
    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]

    return aligned_instrument, aligned_benchmark


def calculate_period_return(prices):
    first_close = prices[0]["close"]
    last_close = prices[-1]["close"]

    return (last_close / first_close - 1) * 100


def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return - benchmark_return


def calculate_base_100(prices):
    first_close = prices[0]["close"]
    result = []

    for row in prices:
        result.append(
            {
                "date": row["date"],
                "ticker": row["ticker"],
                "value": row["close"] / first_close * 100,
            }
        )

    return result


def calculate_price_change(prices):
    if not prices:
        raise ValueError("prices must not be empty")
    return prices[-1]["close"] - prices[0]["close"]


def moving_average(values, window):
    if window <= 0 or len(values) < window:
        raise ValueError("invalid window")
    return [sum(values[i : i + window]) / window for i in range(len(values) - window + 1)]


def calculate_spread(price_a, price_b):
    if price_a is None or price_b is None:
        raise ValueError("prices cannot be None")
    return price_a - price_b

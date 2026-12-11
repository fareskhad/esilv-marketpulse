# fonctions pour comparer une action (AAPL) avec un indice (SP500)
# un prix = un dict avec date, ticker, close...


# met les prix dans un dict pour retrouver une ligne avec sa date
def index_by_date(prices):
    result = {}
    for row in prices:
        result[row["date"]] = row
    return result


# on garde seulement les dates qui existent dans les 2 series
def align_series(instrument_prices, benchmark_prices):
    instrument_by_date = index_by_date(instrument_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(set(instrument_by_date) & set(benchmark_by_date))

    aligned_instrument = []
    aligned_benchmark = []
    for date in common_dates:
        aligned_instrument.append(instrument_by_date[date])
        aligned_benchmark.append(benchmark_by_date[date])
    return aligned_instrument, aligned_benchmark


# rendement en % entre le premier et le dernier prix
def calculate_period_return(prices):
    if len(prices) == 0:
        raise ValueError("liste de prix vide")
    first_close = prices[0]["close"]
    last_close = prices[-1]["close"]
    return (last_close / first_close - 1) * 100


# rendement action - rendement indice, en points
def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return + benchmark_return


# chaque prix divise par le premier prix x 100, donc ca commence a 100
def calculate_base_100(prices):
    first_close = prices[0]["close"]
    result = []
    for row in prices:
        value = row["close"] / first_close * 100
        result.append({"date": row["date"], "ticker": row["ticker"], "value": value})
    return result


# rendement de chaque jour par rapport a la veille, en %
# 3 prix donnent 2 rendements
def calculate_daily_returns(prices):
    returns = []
    for i in range(1, len(prices)):
        previous_close = prices[i - 1]["close"]
        current_close = prices[i]["close"]
        daily_return = (current_close / previous_close - 1) * 100
        returns.append(daily_return)
    return returns

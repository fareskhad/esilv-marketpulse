import os
# Fonctions de comparaison entre une action (AAPL) et un indice (SP500).
# Chaque prix est un dictionnaire : {"date": ..., "ticker": ..., "close": ..., ...}


# Transforme une liste de prix en dictionnaire {date: ligne de prix}
# pour retrouver facilement le prix d'une date donnée.
def index_by_date(prices):
    result = {}
    for row in prices:
        result[row["date"]] = row
    return result


# Garde uniquement les dates présentes dans les DEUX séries,
# pour comparer l'action et l'indice sur les mêmes jours.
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


# Rendement sur la période, en % : (dernier prix / premier prix - 1) * 100
def calculate_period_return(prices):
    first_close = prices[0]["close"]
    last_close = prices[-1]["close"]
    return (last_close / first_close - 1) * 100


# Performance relative = rendement de l'action - rendement de l'indice (en points)
def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return - benchmark_return


# Base 100 : chaque prix divisé par le premier prix, fois 100.
# La série commence donc toujours à 100.
def calculate_base_100(prices):
    first_close = prices[0]["close"]
    result = []
    for row in prices:
        value = row["close"] / first_close * 100
        result.append({"date": row["date"], "ticker": row["ticker"], "value": value})
    return result

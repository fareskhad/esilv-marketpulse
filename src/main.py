import csv
import json
from pathlib import Path

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import fetch_bloomberg_prices
from providers.yahoo_provider import fetch_prices_for_ticker

DATA_DIR = Path("data/sample")

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"

# valeurs envoyees a Yahoo : 1 mois de prix journaliers
YAHOO_PERIOD = "1mo"
YAHOO_INTERVAL = "1d"

# "yahoo" pour les donnees en ligne, "bloomberg" pour le fichier d'exemple Bloomberg,
# "csv" pour le fichier local si Yahoo ne repond pas
PROVIDER = "yahoo"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# le csv donne du texte, on convertit les nombres pour pouvoir faire les calculs
def normalize_price_row(row):
    return {
        "date": row["date"],
        "ticker": row["ticker"],
        "open": float(row["open"]),
        "high": float(row["high"]),
        "low": float(row["low"]),
        "close": float(row["close"]),
        "volume": int(row["volume"]),
    }


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


# dans le csv tout est du texte, donc on convertit le close en float
def get_first_close(prices):
    return float(prices[0]["close"])


def get_last_close(prices):
    return float(prices[-1]["close"])


# les dates restent du texte, pas besoin de conversion
def get_first_date(prices):
    return prices[0]["date"]


def get_last_date(prices):
    return prices[-1]["date"]


# meme affichage pour l'action et l'indice
def display_market_summary(asset, prices, show_currency=True):
    currency = ""
    if show_currency:
        currency = " " + asset["currency"]

    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Market       : {asset['market']}")
    print(f"Observations : {len(prices)}")
    print(f"First date   : {get_first_date(prices)}")
    print(f"Last date    : {get_last_date(prices)}")
    print(f"First close  : {get_first_close(prices):.2f}{currency}")
    print(f"Last close   : {get_last_close(prices):.2f}{currency}")


# charge les prix de l'action et de l'indice depuis le provider choisi
def load_market_prices(instrument, benchmark):
    if PROVIDER == "yahoo":
        instrument_prices = fetch_prices_for_ticker(
            instrument["ticker"], YAHOO_PERIOD, YAHOO_INTERVAL
        )
        benchmark_prices = fetch_prices_for_ticker(
            benchmark["ticker"], YAHOO_PERIOD, YAHOO_INTERVAL
        )
    elif PROVIDER == "bloomberg":
        instrument_prices = fetch_bloomberg_prices(instrument["ticker"])
        benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"])
    else:
        prices = [normalize_price_row(row) for row in load_prices()]
        instrument_prices = filter_prices(prices, instrument["ticker"])
        benchmark_prices = filter_prices(prices, benchmark["ticker"])
    return instrument_prices, benchmark_prices


def get_provider_label():
    if PROVIDER == "yahoo":
        return "Yahoo Finance via yfinance"
    if PROVIDER == "bloomberg":
        return "Bloomberg stage - APPROVED_SAMPLE"
    return "Local CSV sample"


# tout ce dont le terminal et le dashboard ont besoin, calcule une seule fois
def build_market_snapshot():
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices, benchmark_prices = load_market_prices(instrument, benchmark)

    # on garde seulement les dates presentes dans les deux series
    instrument_prices, benchmark_prices = align_series(instrument_prices, benchmark_prices)

    instrument_return = calculate_period_return(instrument_prices)
    benchmark_return = calculate_period_return(benchmark_prices)

    return {
        "provider": get_provider_label(),
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_prices": instrument_prices,
        "benchmark_prices": benchmark_prices,
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(instrument_return, benchmark_return),
        "instrument_base_100": calculate_base_100(instrument_prices),
        "benchmark_base_100": calculate_base_100(benchmark_prices),
    }


def display_configuration(snapshot):
    print("Provider")
    print(snapshot["provider"])
    print()
    print("Market configuration")
    print(f"Period   : {snapshot['lookback']}")
    print(f"Interval : {snapshot['interval']}")


# affiche les resultats deja calcules dans le snapshot
def display_comparison(snapshot):
    instrument = snapshot["instrument"]["ticker"]
    benchmark = snapshot["benchmark"]["ticker"]
    relative = snapshot["relative_performance"]

    print("Period return")
    print(f"{instrument} : {snapshot['instrument_return']:.2f}%")
    print(f"{benchmark} : {snapshot['benchmark_return']:.2f}%")
    print()
    print("Relative performance")
    print(f"{instrument} vs {benchmark} : {relative:+.2f} percentage points")
    print()
    print("Base 100")
    first = snapshot["instrument_base_100"][0]["value"]
    last = snapshot["instrument_base_100"][-1]["value"]
    print(f"{instrument} : {first:.2f} -> {last:.2f}")
    first = snapshot["benchmark_base_100"][0]["value"]
    last = snapshot["benchmark_base_100"][-1]["value"]
    print(f"{benchmark} : {first:.2f} -> {last:.2f}")


def main():
    snapshot = build_market_snapshot()

    print("=== MarketPulse ===")
    print()
    display_configuration(snapshot)
    print()
    print("Instrument")
    display_market_summary(snapshot["instrument"], snapshot["instrument_prices"])
    print()
    print("Benchmark")
    display_market_summary(snapshot["benchmark"], snapshot["benchmark_prices"], show_currency=False)
    print()
    display_comparison(snapshot)


if __name__ == "__main__":
    main()

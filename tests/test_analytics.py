import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)

# pytest.approx pour comparer des floats sans souci d'arrondi


# prix de 100 a 110 donc +10%
def test_calculate_period_return_simple_case():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
    ]
    result = calculate_period_return(prices)
    assert result == pytest.approx(10.0)


# valeurs de prices.csv, AAPL passe de 250 a 266.20
# calcul a la main : (266.20 / 250 - 1) * 100 = 6.48
def test_calculate_period_return_known_value():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 250.00},
        {"date": "2026-09-30", "ticker": "AAPL", "close": 266.20},
    ]
    result = calculate_period_return(prices)
    assert result == pytest.approx(6.48)


# la base 100 doit commencer a 100, et si le prix double on arrive a 200
def test_calculate_base_100_starts_at_100():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 50.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 100.0},
    ]
    result = calculate_base_100(prices)
    assert result[0]["value"] == pytest.approx(100.0)
    assert result[1]["value"] == pytest.approx(200.0)


# 6.48 - 2.15 = 4.33
def test_calculate_relative_performance():
    result = calculate_relative_performance(6.48, 2.15)
    assert result == pytest.approx(4.33)


# cas limite : pas de prix pour l'indice le 01/09
# il doit rester que le 02/09 des 2 cotes
def test_align_series_keeps_only_common_dates():
    instrument = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 250.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 251.0},
    ]
    benchmark = [
        {"date": "2026-09-02", "ticker": "SP500", "close": 6600.0},
    ]
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert len(aligned_instrument) == 1
    assert len(aligned_benchmark) == 1
    assert aligned_instrument[0]["date"] == "2026-09-02"
    assert aligned_benchmark[0]["date"] == "2026-09-02"


# 100 -> 110 = +10%, puis 110 -> 99 = -10%
def test_calculate_daily_returns():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
        {"date": "2026-09-03", "ticker": "AAPL", "close": 99.0},
    ]
    result = calculate_daily_returns(prices)
    assert len(result) == 2
    assert result[0] == pytest.approx(10.0)
    assert result[1] == pytest.approx(-10.0)


# liste vide -> ValueError attendue
def test_calculate_period_return_empty_list_raises_error():
    with pytest.raises(ValueError):
        calculate_period_return([])

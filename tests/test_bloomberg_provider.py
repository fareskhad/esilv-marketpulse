import json

import pytest

import main
from providers.bloomberg_provider import BLOOMBERG_IDENTIFIERS, fetch_bloomberg_prices


def test_bloomberg_identifiers():
    assert BLOOMBERG_IDENTIFIERS["AAPL"] == "AAPL US Equity"
    assert BLOOMBERG_IDENTIFIERS["SP500"] == "SPX Index"


# les lignes obtenues doivent etre celles du fichier de reference du prof
def test_sample_matches_expected_rows():
    with open("data/sample/bloomberg_reference_expected.json", encoding="utf-8") as file:
        expected = json.load(file)["rows"]

    rows = fetch_bloomberg_prices("AAPL") + fetch_bloomberg_prices("SP500")
    assert rows == expected


def test_unknown_ticker_raises_error():
    with pytest.raises(ValueError):
        fetch_bloomberg_prices("UNKNOWN")


# le snapshot se construit sans internet avec le provider bloomberg
def test_market_snapshot_with_bloomberg(monkeypatch):
    monkeypatch.setattr(main, "PROVIDER", "bloomberg")
    snapshot = main.build_market_snapshot()

    assert snapshot["provider"] == "Bloomberg stage - APPROVED_SAMPLE"
    assert snapshot["instrument"]["ticker"] == "AAPL"
    assert snapshot["benchmark"]["ticker"] == "SP500"
    assert snapshot["instrument_base_100"][0]["value"] == 100.0
    assert snapshot["benchmark_base_100"][0]["value"] == 100.0
    difference = snapshot["instrument_return"] - snapshot["benchmark_return"]
    assert snapshot["relative_performance"] == pytest.approx(difference)

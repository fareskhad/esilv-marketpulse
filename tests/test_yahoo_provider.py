import pytest

from providers.yahoo_provider import YAHOO_SYMBOL_MAPPING, fetch_prices_for_ticker


def test_sp500_uses_yahoo_symbol():
    assert YAHOO_SYMBOL_MAPPING["SP500"] == "^GSPC"
    assert YAHOO_SYMBOL_MAPPING["AAPL"] == "AAPL"


# un ticker inconnu donne une erreur avant meme d'appeler Yahoo
def test_unknown_ticker_raises_error():
    with pytest.raises(ValueError):
        fetch_prices_for_ticker("UNKNOWN")

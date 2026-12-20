# provider Bloomberg en mode APPROVED_SAMPLE
# pas de terminal Bloomberg ici, on lit le fichier d'exemple valide par le prof
import json
from pathlib import Path

REFERENCE_SAMPLE = Path("data/sample/bloomberg_reference_sample.json")

# ticker MarketPulse -> identifiant Bloomberg
BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}


def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    for series in payload["series"]:
        if series["provider_identifier"] == provider_identifier:
            return series
    raise ValueError(f"serie introuvable dans le fichier d'exemple : {provider_identifier}")


# observation_date, close_value... sont des cles pedagogiques, pas des champs Bloomberg
def normalize_reference_series(series):
    rows = []
    for observation in series["observations"]:
        rows.append(
            {
                "date": observation["observation_date"],
                "ticker": series["canonical_ticker"],
                "open": float(observation["open_value"]),
                "high": float(observation["high_value"]),
                "low": float(observation["low_value"]),
                "close": float(observation["close_value"]),
                "volume": int(observation["volume_value"]),
            }
        )
    return rows


# on donne le ticker MarketPulse et on recoit des lignes au format commun
def fetch_bloomberg_prices(ticker):
    if ticker not in BLOOMBERG_IDENTIFIERS:
        raise ValueError(f"ticker inconnu : {ticker}")

    payload = load_bloomberg_reference_sample()
    series = find_reference_series(payload, BLOOMBERG_IDENTIFIERS[ticker])
    return normalize_reference_series(series)


# l'acces LIVE depend de l'environnement Bloomberg du prof, on ne l'invente pas
def fetch_raw_bloomberg_history(identifier, start_date, end_date):
    raise NotImplementedError("acces Bloomberg LIVE non disponible, mode APPROVED_SAMPLE utilise")

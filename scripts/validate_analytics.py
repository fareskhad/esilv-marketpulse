# script de validation du module analytics (exercice TD07)
# on verifie les calculs sur de petites series inventees, sans toucher a analytics.py
import sys
from pathlib import Path

# pour trouver analytics.py qui est dans src/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from analytics import (  # noqa: E402
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)

instrument = [
    {"date": "2026-01-02", "ticker": "AAA", "close": 100.0},
    {"date": "2026-01-05", "ticker": "AAA", "close": 105.0},
    {"date": "2026-01-06", "ticker": "AAA", "close": 110.0},
]
benchmark = [
    {"date": "2026-01-02", "ticker": "IDX", "close": 50.0},
    {"date": "2026-01-05", "ticker": "IDX", "close": 51.0},
    {"date": "2026-01-06", "ticker": "IDX", "close": 52.0},
]

# rendement : 100 -> 110 donne 10 %, 50 -> 52 donne 4 %
instrument_return = calculate_period_return(instrument)
benchmark_return = calculate_period_return(benchmark)
assert round(instrument_return, 6) == 10.0
assert round(benchmark_return, 6) == 4.0

# base 100 : on commence a 100 et on finit a 110
base_100 = calculate_base_100(instrument)
assert base_100[0]["value"] == 100.0
assert round(base_100[-1]["value"], 6) == 110.0

# performance relative : 10 - 4 = 6 points
relative = calculate_relative_performance(instrument_return, benchmark_return)
assert round(relative, 6) == 6.0

# align_series : l'indice n'a pas le 05/01 mais a le 07/01
benchmark_holes = [
    {"date": "2026-01-02", "ticker": "IDX", "close": 50.0},
    {"date": "2026-01-06", "ticker": "IDX", "close": 52.0},
    {"date": "2026-01-07", "ticker": "IDX", "close": 53.0},
]
aligned_instrument, aligned_benchmark = align_series(instrument, benchmark_holes)
assert len(aligned_instrument) == 2
assert len(aligned_benchmark) == 2
assert aligned_instrument[0]["date"] == aligned_benchmark[0]["date"] == "2026-01-02"
assert aligned_instrument[1]["date"] == aligned_benchmark[1]["date"] == "2026-01-06"

# une serie vide doit donner une ValueError
error_raised = False
try:
    calculate_period_return([])
except ValueError:
    error_raised = True
assert error_raised

print("Tous les tests du module analytics ont reussi")

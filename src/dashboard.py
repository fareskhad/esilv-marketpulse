# page Dash qui affiche le snapshot de main.py
# le dashboard ne recupere pas les donnees et ne refait aucun calcul
import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import build_market_snapshot

snapshot = build_market_snapshot()

instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]


# une courbe base 100 a partir des lignes deja calculees
def base_100_line(rows, name):
    return go.Scatter(
        x=[row["date"] for row in rows],
        y=[row["value"] for row in rows],
        mode="lines",
        name=name,
    )


figure = go.Figure()
figure.add_trace(base_100_line(snapshot["instrument_base_100"], instrument["ticker"]))
figure.add_trace(base_100_line(snapshot["benchmark_base_100"], benchmark["ticker"]))
figure.update_layout(
    title="Instrument vs Benchmark - Base 100",
    xaxis_title="Date",
    yaxis_title="Base 100",
)

context = html.Div(
    [
        html.P(f"Provider: {snapshot['provider']}"),
        html.P(f"Instrument: {instrument['ticker']} - {instrument['name']}"),
        html.P(f"Benchmark: {benchmark['ticker']} - {benchmark['name']}"),
        html.P(f"Lookback: {snapshot['lookback']}"),
        html.P(f"Interval: {snapshot['interval']}"),
    ]
)


# un bloc par indicateur, la valeur est seulement mise en forme
def indicator(title, value):
    return html.Div([html.H3(title), html.P(value)])


performance = html.Div(
    [
        indicator("Instrument Return", f"{snapshot['instrument_return']:+.2f}%"),
        indicator("Benchmark Return", f"{snapshot['benchmark_return']:+.2f}%"),
        indicator("Relative Performance", f"{snapshot['relative_performance']:+.2f} pts"),
    ],
    style={"display": "flex", "gap": "60px"},
)

app = Dash(__name__)
app.layout = html.Div(
    [
        html.H1("MarketPulse"),
        context,
        performance,
        dcc.Graph(figure=figure),
    ],
    style={"fontFamily": "Arial", "margin": "20px"},
)

if __name__ == "__main__":
    app.run(debug=False)

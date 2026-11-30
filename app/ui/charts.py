"""Static placeholder charts for the light-mode UI."""

from __future__ import annotations

import plotly.graph_objects as go


def _base_layout(height: int, title: str | None = None) -> dict:
    return {
        "title": {"text": title, "font": {"size": 14, "color": "#0F172A"}} if title else None,
        "template": "plotly_white",
        "paper_bgcolor": "#FFFFFF",
        "plot_bgcolor": "#FFFFFF",
        "height": height,
        "margin": {"l": 14, "r": 14, "t": 40 if title else 16, "b": 16},
        "font": {"family": "Inter, sans-serif", "color": "#64748B", "size": 11},
        "xaxis": {
            "gridcolor": "#F1F5F9",
            "zeroline": False,
            "showline": True,
            "linecolor": "#E2E8F0",
        },
        "yaxis": {
            "gridcolor": "#F1F5F9",
            "zeroline": False,
            "side": "right",
        },
        "showlegend": False,
    }


def overview_chart() -> go.Figure:
    xs = [f"D{i:02d}" for i in range(1, 31)]
    ys = [
        182.4, 183.1, 181.9, 184.2, 185.0, 184.6, 186.3, 187.8, 186.9, 188.4,
        189.2, 188.5, 190.1, 191.4, 190.8, 192.2, 193.5, 192.9, 194.1, 195.0,
        194.4, 196.2, 197.1, 196.5, 198.0, 198.9, 199.4, 198.7, 200.2, 201.5,
    ]
    fig = go.Figure(
        go.Scatter(
            x=xs,
            y=ys,
            mode="lines",
            line={"color": "#2563EB", "width": 2.2},
            fill="tozeroy",
            fillcolor="rgba(37,99,235,0.08)",
            hoverinfo="x+y",
        )
    )
    fig.update_layout(**_base_layout(300, "Price Trajectory"))
    return fig


def forecast_fan_chart() -> go.Figure:
    hist_x = [f"T-{i}" for i in range(15, 0, -1)] + ["T0"]
    hist_y = [191.0, 192.4, 191.8, 193.2, 194.0, 193.5, 195.1, 196.0, 195.4, 196.8, 197.5, 198.1, 197.6, 199.2, 200.4, 201.5]
    fc_x = ["T0", "T+1", "T+3", "T+5", "T+7"]
    fc_y = [201.5, 202.3, 203.1, 203.8, 204.6]
    upper = [201.5, 203.6, 205.4, 206.9, 208.5]
    lower = [201.5, 201.0, 200.8, 200.7, 200.7]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=hist_x, y=hist_y, mode="lines", name="Historical", line={"color": "#64748B", "width": 2}))
    fig.add_trace(
        go.Scatter(
            x=fc_x + fc_x[::-1],
            y=upper + lower[::-1],
            fill="toself",
            fillcolor="rgba(37,99,235,0.10)",
            line={"color": "rgba(0,0,0,0)"},
            hoverinfo="skip",
            name="80% Band",
        )
    )
    fig.add_trace(go.Scatter(x=fc_x, y=fc_y, mode="lines+markers", name="Forecast", line={"color": "#2563EB", "width": 2.4}))
    layout = _base_layout(340, "Multi-Horizon Forecast Fan")
    layout["showlegend"] = True
    layout["legend"] = {"orientation": "h", "y": 1.02, "x": 0}
    fig.update_layout(**layout)
    return fig


def bar_preview(title: str) -> go.Figure:
    labels = ["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN", "META"]
    values = [1.42, 1.18, 0.96, 0.74, -0.35, -0.62]
    colors = ["#059669" if v >= 0 else "#DC2626" for v in values]
    fig = go.Figure(go.Bar(x=labels, y=values, marker_color=colors))
    fig.update_layout(**_base_layout(300, title))
    return fig

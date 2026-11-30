"""StockCast UI-only dashboard (professional dark layout, zero emojis, no working functions)."""

from __future__ import annotations

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import streamlit as st  # noqa: E402

st.set_page_config(
    page_title="StockCast | Equity Return Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

from ui import charts, components as ui, sidebar, theme  # noqa: E402

TAB_LABELS = (
    "Overview",
    "Forecast",
    "Evaluation",
    "Screener",
    "Compare",
    "Watchlist",
    "Data",
    "Models",
    "Methodology",
)


def main() -> None:
    theme.inject_css()
    sidebar.render_sidebar()

    ui.header(
        "Apple Inc.",
        "AAPL",
        "US Equities · Technology · 1-Day & 7-Day Horizon View",
    )
    ui.session_banner(
        "open",
        "US Market Session · Open",
    )

    tabs = st.tabs(list(TAB_LABELS))

    # 1. Overview
    with tabs[0]:
        ui.card_row(
            [
                ui.card("Last Close", "$201.50", delta="+0.84% (1D)", tone="up", sub="Session close placeholder", accent="up"),
                ui.card("1-Day Target", "$202.30", delta="+0.40% est.", tone="up", sub="80% band: $201.00 - $203.60", accent="accent"),
                ui.card("7-Day Target", "$204.60", delta="+1.54% est.", tone="up", sub="80% band: $200.70 - $208.50", accent="accent"),
                ui.card("30D Volatility", "21.4%", delta="Moderate", tone="flat", sub="Annualised log-return std"),
            ]
        )

        left, right = st.columns([7, 5])
        with left:
            st.plotly_chart(charts.overview_chart(), use_container_width=True, config={"displayModeBar": False}, key="chart_overview")
        with right:
            ui.kv_panel(
                "Instrument Summary",
                [
                    ("52-Week High", "$208.40"),
                    ("52-Week Low", "$164.20"),
                    ("30D Avg Volume", "48.2M"),
                    ("Model Coverage", "Placeholder"),
                    ("Execution Mode", "UI-Only (No-Op)"),
                ],
            )
            c1, c2 = st.columns(2)
            with c1:
                st.button("Add to Watchlist", use_container_width=True, key="btn_ov_watch")
            with c2:
                st.button("Export Snapshot", use_container_width=True, key="btn_ov_export")

    # 2. Forecast
    with tabs[1]:
        ui.section("Multi-Horizon Price Forecast", "Static layout preview of historical trajectory and 80% confidence band.")
        st.plotly_chart(charts.forecast_fan_chart(), use_container_width=True, config={"displayModeBar": False}, key="chart_forecast")
        ui.card_row(
            [
                ui.card("Horizon 1D", "$202.30", delta="+0.40%", tone="up", small=True, sub="Target session +1"),
                ui.card("Horizon 7D", "$204.60", delta="+1.54%", tone="up", small=True, sub="Target session +7"),
                ui.card("Residual Std", "0.0112", delta="Validation", tone="flat", small=True, sub="Static placeholder"),
            ]
        )

    # 3. Evaluation
    with tabs[2]:
        ui.section("Model Evaluation & Diagnostics", "Held-out test split comparison against naive and drift baselines.")
        ui.card_row(
            [
                ui.card("Skill vs Naive", "+0.042", delta="Return MSE", tone="up", small=True, accent="accent"),
                ui.card("Directional Acc.", "53.8%", delta="p = 0.24", tone="flat", small=True),
                ui.card("Lag Verdict", "Inconclusive", delta="Sidak 5%", tone="flat", small=True),
                ui.card("Band Coverage", "79.2%", delta="Target 80%", tone="up", small=True),
            ]
        )
        ui.note("All evaluation metrics shown above are static UI placeholders. No model evaluation runs in UI-only mode.")

    # 4. Screener
    with tabs[3]:
        ui.section("Universe Screener", "Risk-adjusted pooled model ranking across tracked equities.")
        c1, c2, c3 = st.columns([2, 2, 1])
        with c1:
            st.selectbox("Sector Filter", ("All Sectors", "Technology", "Financials", "Healthcare"), key="ui_scr_sec")
        with c2:
            st.selectbox("Direction", ("All", "Up", "Flat", "Down"), key="ui_scr_dir")
        with c3:
            st.button("Run Screener", type="primary", use_container_width=True, key="btn_scr_run")
        st.plotly_chart(charts.bar_preview("Top Ranked Model Scores (Static Preview)"), use_container_width=True, config={"displayModeBar": False}, key="chart_screener")

    # 5. Compare
    with tabs[4]:
        ui.section("Cross-Asset Comparison", "Normalised performance and return correlation preview.")
        st.multiselect("Compare Instruments", ["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN"], default=["AAPL", "MSFT", "NVDA"], key="ui_cmp_sel")
        st.plotly_chart(charts.overview_chart(), use_container_width=True, config={"displayModeBar": False}, key="chart_compare")

    # 6. Watchlist
    with tabs[5]:
        ui.section("Saved Watchlist", "Static placeholder for tracked instruments.")
        ui.card_row(
            [
                ui.card("AAPL", "$201.50", delta="+0.84%", tone="up", small=True, sub="Technology"),
                ui.card("MSFT", "$428.10", delta="+0.52%", tone="up", small=True, sub="Technology"),
                ui.card("NVDA", "$134.80", delta="-0.41%", tone="down", small=True, sub="Semiconductors"),
            ]
        )
        st.button("Remove Selected", key="btn_wl_rm")

    # 7. Data
    with tabs[6]:
        ui.section("Market Data & CSV Import", "Static interface for OHLCV inspection and NEPSE CSV upload.")
        c1, c2 = st.columns(2)
        with c1:
            st.button("Download OHLCV CSV", use_container_width=True, key="btn_data_dl")
        with c2:
            st.button("Validate Local CSV", use_container_width=True, key="btn_data_val")
        ui.kv_panel(
            "Latest Bar Summary (Static)",
            [("Date", "2026-11-27"), ("Open", "$199.80"), ("High", "$202.10"), ("Low", "$199.15"), ("Close", "$201.50"), ("Volume", "46,120,400")],
        )

    # 8. Models
    with tabs[7]:
        ui.section("Model Registry & Training", "Static interface for per-ticker and pooled LSTM artifacts.")
        c1, c2 = st.columns([3, 1])
        with c1:
            ui.kv_panel(
                "Active Artifact (Placeholder)",
                [("Model Name", "AAPL_standard"), ("Architecture", "2-Layer LSTM (64, 32)"), ("Window / Horizons", "60 / (1, 7)"), ("Status", "UI-Only (Not Loaded)")],
            )
        with c2:
            st.button("Train Model", type="primary", use_container_width=True, key="btn_mod_train")
            st.button("Delete Artifact", use_container_width=True, key="btn_mod_del")

    # 9. Methodology
    with tabs[8]:
        ui.section("Methodology & Safeguards", "Overview of causal feature engineering, purged splits, and honesty checks.")
        ui.kv_panel(
            "Pipeline Architecture",
            [
                ("1. Features", "12 causal technical indicators (returns, volatility, RSI, MACD, SMA distance)"),
                ("2. Splitting", "Chronological 70 / 15 / 15 split with max(horizon) purge gaps"),
                ("3. Scaling", "StandardScaler fitted strictly on training rows"),
                ("4. Honesty Checks", "Naive/drift baselines, binomial p-value, Sidak lag-check"),
            ],
        )


main()

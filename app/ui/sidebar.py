"""Pure UI sidebar (no emojis, non-functional controls and buttons)."""

from __future__ import annotations

import streamlit as st

from . import components as ui


def render_sidebar() -> None:
    with st.sidebar:
        ui.html(
            '<div class="sc-brand-wrap">'
            '<div class="sc-brand">StockCast</div>'
            '<div class="sc-brand-sub">Quantitative Return UI</div>'
            "</div>"
        )
        st.divider()

        st.radio("Market", ("US", "NEPSE"), index=0, horizontal=True, key="ui_market")
        st.selectbox(
            "Instrument",
            ("AAPL - Apple Inc.", "MSFT - Microsoft Corp.", "NVDA - NVIDIA Corp.", "GOOGL - Alphabet Inc."),
            index=0,
            key="ui_ticker",
        )
        st.radio("Forecast Horizon", ("1 Day", "7 Days", "Both"), index=2, horizontal=True, key="ui_horizon")
        st.select_slider("History Window", ("1Y", "3Y", "5Y", "10Y", "Max"), value="Max", key="ui_range")
        st.selectbox("Model Preset", ("Quick", "Standard", "Thorough"), index=1, key="ui_preset")
        st.toggle("Synthetic Demo Mode", value=False, key="ui_demo")

        col1, col2 = st.columns(2)
        with col1:
            st.button("Refresh", use_container_width=True, key="ui_refresh")
        with col2:
            st.button("Clear Cache", use_container_width=True, key="ui_clear")

        st.caption("Research & educational interface")
        st.divider()
        ui.html(
            '<div class="sc-muted">Model output for research and education. '
            "Not investment advice; past test results do not predict future returns.</div>"
        )

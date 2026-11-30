"""Pure UI components (no emojis, no backend logic)."""

from __future__ import annotations

import html as html_lib
from collections.abc import Sequence

import streamlit as st


def esc(text: object) -> str:
    return html_lib.escape(str(text), quote=True)


def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


def badge(label: str, tone: str = "flat") -> str:
    return f'<span class="sc-badge {esc(tone)}">{esc(label)}</span>'


def badges_html(badges: Sequence[tuple[str, str]]) -> str:
    if not badges:
        return ""
    return '<div class="sc-badges">' + "".join(badge(b, t) for b, t in badges) + "</div>"


def header(
    title: str,
    symbol: str,
    subtitle: str,
    badges: Sequence[tuple[str, str]] = (),
) -> None:
    right = badges_html(badges)
    html(
        f'<div class="sc-header">'
        f'<div class="sc-header-left">'
        f'<h1>{esc(title)} <span class="sc-ticker-tag">{esc(symbol)}</span></h1>'
        f'<p class="sc-header-sub">{esc(subtitle)}</p>'
        f"</div>"
        f'<div class="sc-header-right">{right}</div>'
        f"</div>"
    )


def session_banner(phase: str, message: str, meta: str = "") -> None:
    right = f"<span>{esc(meta)}</span>" if meta else ""
    html(
        f'<div class="sc-banner">'
        f'<div class="sc-banner-left"><span class="sc-dot {esc(phase)}"></span>'
        f"<span>{esc(message)}</span></div>"
        f"{right}</div>"
    )


def section(title: str, caption: str | None = None) -> None:
    cap = f'<div class="sc-caption">{esc(caption)}</div>' if caption else ""
    html(f'<div class="sc-section">{esc(title)}</div>{cap}')


def note(text: str) -> None:
    html(f'<div class="sc-note">{esc(text)}</div>')


def card(
    label: str,
    value: str,
    *,
    delta: str | None = None,
    tone: str = "flat",
    sub: str | None = None,
    accent: str = "",
    small: bool = False,
) -> str:
    pill = f'<div class="sc-delta {esc(tone)}">{esc(delta)}</div>' if delta else ""
    subline = f'<div class="sc-sub">{esc(sub)}</div>' if sub else ""
    size = " sm" if small else ""
    return (
        f'<div class="sc-card {esc(accent)}"><div class="sc-label">{esc(label)}</div>'
        f'<div class="sc-value{size}">{esc(value)}</div>{pill}{subline}</div>'
    )


def card_row(cards: Sequence[str]) -> None:
    cols = st.columns(len(cards))
    for col, markup in zip(cols, cards, strict=True):
        with col:
            html(markup)


def kv_panel(title: str, rows: Sequence[tuple[str, str]]) -> None:
    items = "".join(
        f'<div class="sc-kv"><span class="sc-kv-k">{esc(k)}</span>'
        f'<span class="sc-kv-v">{esc(v)}</span></div>'
        for k, v in rows
    )
    html(f'<div class="sc-panel"><div class="sc-panel-title">{esc(title)}</div>{items}</div>')

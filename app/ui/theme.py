"""Professional institutional light theme stylesheet (white/slate palette, no emojis)."""

from __future__ import annotations

import streamlit as st

ACCENT = "#2563EB"
ACCENT_SOFT = "#1D4ED8"
CYAN = "#0284C7"
UP = "#059669"
DOWN = "#DC2626"
WARN = "#D97706"
MUTED = "#64748B"
TEXT = "#0F172A"
BG = "#F8FAFC"
SURFACE = "#FFFFFF"
CARD_BG = "#FFFFFF"


def _rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


BADGE_TONES: dict[str, tuple[str, str]] = {
    "warn": (WARN, WARN),
    "info": (CYAN, CYAN),
    "accent": (ACCENT, ACCENT),
    "up": (UP, UP),
    "down": (DOWN, DOWN),
    "flat": (MUTED, MUTED),
}

BADGE_CSS = "\n".join(
    f".sc-badge.{tone} {{ color: {text}; background: {_rgba(base, 0.08)}; "
    f"border-color: {_rgba(base, 0.22)}; }}"
    for tone, (text, base) in BADGE_TONES.items()
)

CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

:root {{
  --sc-accent: {ACCENT};
  --sc-accent-soft: {ACCENT_SOFT};
  --sc-cyan: {CYAN};
  --sc-up: {UP};
  --sc-down: {DOWN};
  --sc-warn: {WARN};
  --sc-muted: {MUTED};
  --sc-text: {TEXT};
  --sc-bg: {BG};
  --sc-surface: {SURFACE};
  --sc-card: {CARD_BG};
  --sc-border: #E2E8F0;
  --sc-border-hover: #CBD5E1;
  --sc-radius: 12px;
  --sc-font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --sc-font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}}

html, body, [class*="css"] {{
  font-family: var(--sc-font-sans);
  -webkit-font-smoothing: antialiased;
  color: var(--sc-text);
}}

.stApp {{
  background: #FFFFFF;
  color: var(--sc-text);
}}

header[data-testid="stHeader"] {{ background: transparent; }}
#MainMenu, footer {{ visibility: hidden; }}
.block-container {{ padding-top: 1.25rem; padding-bottom: 3rem; max-width: 1440px; }}

/* Scrollbars */
::-webkit-scrollbar {{ width: 7px; height: 7px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: #CBD5E1; border-radius: 999px; }}
::-webkit-scrollbar-thumb:hover {{ background: #94A3B8; }}

/* Sidebar */
[data-testid="stSidebar"] {{
  background: #F8FAFC;
  border-right: 1px solid var(--sc-border);
}}
[data-testid="stSidebar"] .block-container {{ padding-top: 1.2rem; }}
[data-testid="stSidebar"] hr {{ border-color: var(--sc-border); margin: 0.9rem 0; }}
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] .stRadio label span,
[data-testid="stSidebar"] .stCaptionContainer {{
  color: #334155 !important;
}}
[data-testid="stSidebar"] [data-baseweb="select"] > div {{
  background-color: #FFFFFF !important;
  border-color: var(--sc-border) !important;
  color: #0F172A !important;
}}
[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] svg {{
  color: #0F172A !important;
  fill: #0F172A !important;
}}
.sc-brand-wrap {{ margin-bottom: 4px; }}
.sc-brand {{
  font-size: 1.25rem; font-weight: 700; letter-spacing: -0.02em; color: #0F172A;
}}
.sc-brand-sub {{
  font-size: 0.68rem; font-weight: 600; letter-spacing: 0.10em; text-transform: uppercase;
  color: var(--sc-accent); margin-top: 2px;
}}

/* Top Header */
.sc-header {{
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 16px;
  padding: 20px 24px; margin-bottom: 12px;
  background: #FFFFFF;
  border: 1px solid var(--sc-border);
  border-radius: 14px;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
}}
.sc-header-left h1 {{
  margin: 0; font-size: 1.55rem; font-weight: 700; color: #0F172A; letter-spacing: -0.02em;
  display: flex; align-items: center; gap: 10px;
}}
.sc-ticker-tag {{
  font-family: var(--sc-font-mono); font-size: 0.78rem; font-weight: 600;
  padding: 3px 9px; border-radius: 6px;
  background: rgba(37, 99, 235, 0.08); color: var(--sc-accent);
  border: 1px solid rgba(37, 99, 235, 0.20);
}}
.sc-header-sub {{
  margin: 5px 0 0 0; color: var(--sc-muted); font-size: 0.88rem; font-weight: 400;
}}
.sc-header-right {{
  display: flex; align-items: center; gap: 8px; flex-wrap: wrap;
}}

/* Status Banner */
@keyframes sc-pulse {{
  0%, 100% {{ box-shadow: 0 0 0 0 rgba(5, 150, 105, 0.40); }}
  50% {{ box-shadow: 0 0 0 5px rgba(5, 150, 105, 0); }}
}}
.sc-banner {{
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
  padding: 9px 16px; margin: 0 0 16px 0;
  background: #F8FAFC;
  border: 1px solid var(--sc-border); border-radius: 10px;
  color: var(--sc-muted); font-size: 0.84rem;
}}
.sc-banner-left {{ display: flex; align-items: center; gap: 10px; color: var(--sc-text); font-weight: 500; }}
.sc-dot {{ width: 8px; height: 8px; border-radius: 50%; flex: 0 0 auto; background: var(--sc-muted); }}
.sc-dot.open {{ background: var(--sc-up); animation: sc-pulse 2.4s infinite; }}
.sc-dot.closed {{ background: var(--sc-down); }}

/* Cards */
.sc-card {{
  background: #FFFFFF;
  border: 1px solid var(--sc-border);
  border-radius: var(--sc-radius);
  padding: 16px 18px; margin-bottom: 12px;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
  transition: border-color 0.16s ease, box-shadow 0.16s ease, transform 0.16s ease;
}}
.sc-card:hover {{
  border-color: var(--sc-border-hover);
  box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
  transform: translateY(-1px);
}}
.sc-card.accent {{ border-left: 3px solid var(--sc-accent); }}
.sc-card.up {{ border-left: 3px solid var(--sc-up); }}
.sc-card.down {{ border-left: 3px solid var(--sc-down); }}
.sc-card.warn {{ border-left: 3px solid var(--sc-warn); }}

.sc-label {{
  color: var(--sc-muted); font-size: 0.72rem; font-weight: 600;
  text-transform: uppercase; letter-spacing: 0.06em;
}}
.sc-value {{
  font-family: var(--sc-font-mono); font-variant-numeric: tabular-nums;
  font-size: 1.65rem; font-weight: 700; line-height: 1.2; margin-top: 6px; color: #0F172A;
  letter-spacing: -0.02em;
}}
.sc-value.sm {{ font-size: 1.28rem; }}
.sc-sub {{ color: var(--sc-muted); font-size: 0.80rem; margin-top: 5px; line-height: 1.4; }}
.sc-delta {{
  display: inline-flex; align-items: center;
  font-family: var(--sc-font-mono); font-variant-numeric: tabular-nums;
  font-weight: 600; font-size: 0.78rem; padding: 2px 8px;
  border-radius: 6px; margin-top: 7px; border: 1px solid transparent;
}}
.sc-delta.up {{ color: var(--sc-up); background: rgba(5,150,105,0.08); border-color: rgba(5,150,105,0.20); }}
.sc-delta.down {{ color: var(--sc-down); background: rgba(220,38,38,0.08); border-color: rgba(220,38,38,0.20); }}
.sc-delta.flat {{ color: var(--sc-muted); background: #F1F5F9; border-color: #E2E8F0; }}
.sc-delta.warn {{ color: var(--sc-warn); background: rgba(217,119,6,0.08); border-color: rgba(217,119,6,0.20); }}

/* Key-Value Panel */
.sc-panel {{
  background: #FFFFFF; border: 1px solid var(--sc-border);
  border-radius: var(--sc-radius); padding: 16px 18px; margin-bottom: 12px;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
}}
.sc-panel-title {{
  font-size: 0.78rem; font-weight: 700; color: #0F172A;
  text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 10px;
  padding-bottom: 8px; border-bottom: 1px solid var(--sc-border);
}}
.sc-kv {{
  display: flex; justify-content: space-between; align-items: center;
  padding: 7px 0; border-bottom: 1px solid #F1F5F9;
  font-size: 0.86rem;
}}
.sc-kv:last-child {{ border-bottom: none; padding-bottom: 0; }}
.sc-kv-k {{ color: var(--sc-muted); }}
.sc-kv-v {{ font-family: var(--sc-font-mono); font-variant-numeric: tabular-nums; color: #0F172A; font-weight: 600; }}

/* Badges */
.sc-badges {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.sc-badge {{
  display: inline-block; padding: 3px 10px; border-radius: 6px;
  font-size: 0.72rem; font-weight: 600; letter-spacing: 0.02em;
  border: 1px solid transparent; white-space: nowrap;
}}
{BADGE_CSS}

/* Section headings */
.sc-section {{
  margin: 18px 0 4px 0; font-size: 1.02rem; font-weight: 600; color: #0F172A;
  letter-spacing: -0.01em;
}}
.sc-caption {{ color: var(--sc-muted); font-size: 0.83rem; margin-bottom: 10px; }}
.sc-muted {{ color: var(--sc-muted); font-size: 0.76rem; line-height: 1.45; }}
.sc-note {{
  border-left: 3px solid var(--sc-accent); padding: 10px 14px; margin: 10px 0;
  background: rgba(37,99,235,0.05); border-radius: 0 8px 8px 0;
  font-size: 0.86rem; color: var(--sc-text);
}}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{
  gap: 4px; padding: 4px;
  background: #F1F5F9;
  border: 1px solid var(--sc-border);
  border-radius: 10px; margin-bottom: 14px; overflow-x: auto;
}}
.stTabs [data-baseweb="tab"] {{
  height: 36px; padding: 0 14px;
  border-radius: 7px; color: var(--sc-muted);
  font-weight: 500; font-size: 0.85rem;
}}
.stTabs [data-baseweb="tab"]:hover {{
  color: #0F172A; background: rgba(255,255,255,0.65);
}}
.stTabs [aria-selected="true"] {{
  color: #0F172A !important; font-weight: 600;
  background: #FFFFFF !important;
  border: 1px solid var(--sc-border) !important;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.06);
}}
.stTabs [data-baseweb="tab-highlight"] {{ display: none; }}

/* Buttons & Inputs */
.stButton > button, .stDownloadButton > button {{
  border-radius: 8px; border: 1px solid var(--sc-border);
  background: #FFFFFF; color: var(--sc-text);
  font-weight: 500; font-size: 0.85rem;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
}}
.stButton > button:hover, .stDownloadButton > button:hover {{
  border-color: var(--sc-border-hover); background: #F8FAFC; color: #0F172A;
}}
.stButton > button[kind="primary"] {{
  background: var(--sc-accent); border-color: var(--sc-accent); color: #FFFFFF;
}}
.stButton > button[kind="primary"]:hover {{
  background: #1D4ED8; border-color: #1D4ED8; color: #FFFFFF;
}}
div[data-testid="stDataFrame"] {{
  border-radius: 10px; overflow: hidden; border: 1px solid var(--sc-border);
}}
"""


def inject_css() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

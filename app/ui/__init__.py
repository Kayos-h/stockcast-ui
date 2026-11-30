"""StockCast dashboard UI package.

Only ``ui.helpers`` is importable with the standard library alone; every other module needs
Streamlit (and most need pandas / plotly). Nothing is imported here on purpose, so that
``import ui.helpers`` does not pull in Streamlit.
"""
